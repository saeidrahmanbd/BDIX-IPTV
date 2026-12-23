#!/usr/bin/env python3
"""Third-stage, read-only verification of entries flagged by the first-stage audit."""
from __future__ import annotations
import concurrent.futures, hashlib, json, re, socket, ssl, time
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen, HTTPRedirectHandler, build_opener

PLAYLIST=Path("IPTV-Playlist.m3u")
BASE=Path("reports/iptv-manifest-fingerprint-audit.json")
OUT=Path("reports/iptv-duplicate-third-stage.json")
MD=Path("reports/iptv-duplicate-third-stage.md")
WORKERS=12
TIMEOUT=18
MAX_MANIFEST=1024*1024
MAX_SEGMENTS=12
MAX_SEGMENT_BYTES=128*1024
OPAQUE=re.compile(r"^[A-Za-z0-9_-]{20,}$")
SECRET_MARKERS={"live","movie","series","timeshift"}
ATTR=re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')

def attrs(line): return dict(ATTR.findall(line))
def norm(s): return re.sub(r"[^a-z0-9]+","",(s or "").casefold())
def safe_url(url):
    p=urlsplit(url); parts=p.path.split("/")
    for i,x in enumerate(parts):
        if x.casefold() in SECRET_MARKERS:
            for j in range(i+1,min(i+3,len(parts))): parts[j]="{redacted}"
    parts=["{opaque}" if OPAQUE.fullmatch(x) else x for x in parts]
    host=p.hostname or ""
    try: port=p.port
    except ValueError: port=None
    if port and not ((p.scheme=="https" and port==443) or (p.scheme=="http" and port==80)): host+=f":{port}"
    return urlunsplit((p.scheme,host,"/".join(parts),"",""))

class TraceRedirect(HTTPRedirectHandler):
    def __init__(self): super().__init__(); self.chain=[]
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append({"status":code,"from":safe_url(req.full_url),"to":safe_url(newurl),
                           "from_url_sha256":hashlib.sha256(req.full_url.encode()).hexdigest(),
                           "to_url_sha256":hashlib.sha256(newurl.encode()).hexdigest()})
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def get(url,headers=None,limit=MAX_MANIFEST):
    trace=TraceRedirect(); opener=build_opener(trace)
    h={"User-Agent":"BDIX-IPTV-ThirdStage-Audit/1.0","Accept":"*/*","Connection":"close"}
    if headers: h.update(headers)
    with opener.open(Request(url,headers=h),timeout=TIMEOUT) as r:
        data=r.read(limit+1)[:limit]
        return int(getattr(r,"status",200) or 200),data,r.geturl(),dict(r.headers.items()),trace.chain

def parse_hls(data,base):
    txt=data.decode("utf-8","replace").lstrip("\ufeff")
    lines=[x.strip() for x in txt.splitlines() if x.strip()]
    variants=[]; segments=[]; pending=False; seq=None; durations=[]
    for line in lines:
        if line.startswith("#EXT-X-MEDIA-SEQUENCE:"):
            try: seq=int(line.split(":",1)[1])
            except ValueError: pass
        elif line.startswith("#EXT-X-STREAM-INF:"): pending=True
        elif line.startswith("#EXTINF:"):
            try: durations.append(float(line.split(":",1)[1].split(",",1)[0]))
            except ValueError: durations.append(None)
        elif line.startswith("#"): continue
        else:
            u=urljoin(base,line)
            if pending: variants.append(u); pending=False
            else: segments.append(u)
    return txt.startswith("#EXTM3U"),variants,segments,seq,durations

def playlist_rows(content):
    rows=[]; cur=None
    for line in content.removeprefix(chr(65279)).splitlines():
        if line.startswith("#EXTINF:"):
            if cur: rows.append(cur)
            a=attrs(line); cur={"name":(a.get("tvg-name") or line.rsplit(",",1)[-1]).strip(),"id":a.get("tvg-id","").strip(),"group":a.get("group-title","").strip(),"country":a.get("tvg-country","").strip(),"info":line,"url":None}
        elif cur and line.strip().startswith(("http://","https://")): cur["url"]=line.strip()
    if cur: rows.append(cur)
    return [r for r in rows if r["url"]]

def select_targets():
    old=json.loads(BASE.read_text(encoding="utf-8"))
    import subprocess
    snapshot_commit=old["audit_code_commit"]
    # The workflow uses a shallow checkout; fetch the exact historical commit explicitly.
    subprocess.run(["git","fetch","--no-tags","--depth=1","origin",snapshot_commit],check=True,capture_output=True,text=True)
    snapshot_sha=subprocess.check_output(["git","rev-parse",f"{snapshot_commit}:IPTV-Playlist.m3u"],text=True).strip()
    if snapshot_sha != old["playlist_blob_sha"]:
        raise RuntimeError(f"Historical playlist snapshot mismatch: expected {old['playlist_blob_sha']}, got {snapshot_sha}")
    snapshot=subprocess.check_output(["git","show",f"{snapshot_commit}:IPTV-Playlist.m3u"],text=True,encoding="utf-8")
    targets=[x for x in old["streams"] if x.get("classification","").startswith("Confirmed duplicate")]
    from collections import Counter
    wanted=Counter((x["name"],x["id"],x["group"],x["source"]) for x in targets)
    selected=[]
    for row in playlist_rows(snapshot):
        key=(row["name"],row["id"],row["group"],safe_url(row["url"]))
        if wanted[key] > 0:
            selected.append(row); wanted[key]-=1
    missing=sum(wanted.values())
    if missing:
        raise RuntimeError(f"Could not resolve {missing} flagged source rows against the original audited playlist snapshot; refusing partial audit")
    if len(selected)!=len(targets):
        raise RuntimeError(f"Expected {len(targets)} flagged rows; matched {len(selected)}")
    old["verified_snapshot_commit"]=snapshot_commit
    old["verified_snapshot_blob_sha"]=snapshot_sha
    return selected,old

def probe(row):
    started=time.monotonic()
    out={"name":row["name"],"id":row["id"],"group":row["group"],"country":row["country"],
         "source":safe_url(row["url"]),"source_url_sha256":hashlib.sha256(row["url"].encode()).hexdigest(),
         "host":urlsplit(row["url"]).hostname or "",
         "http_status":0,"final_url":"","final_url_sha256":"","redirect_chain":[],"manifest_type":"unknown",
         "variant_count":0,"variant_urls":[],"media_sequence":None,"segment_count":0,
         "segments":[],"manifest_sha256":"","status":"uncertain","error":""}
    a=attrs(row["info"]); headers={}
    for k,h in (("http-user-agent","User-Agent"),("http-referrer","Referer"),("http-origin","Origin")):
        if a.get(k): headers[h]=a[k]
    try:
        st,data,final,hdr,chain=get(row["url"],headers)
        out.update(http_status=st,final_url=safe_url(final),final_url_sha256=hashlib.sha256(final.encode()).hexdigest(),
                   redirect_chain=chain,manifest_sha256=hashlib.sha256(data).hexdigest())
        if not data: out["error"]="empty response"; return done(out,started)
        ok,variants,segs,seq,durs=parse_hls(data,final)
        ctype=hdr.get("Content-Type","").casefold()
        if not ok and "mpegurl" not in ctype and not final.casefold().split("?")[0].endswith(".m3u8"):
            out["status"]="reachable-non-HLS"; out["error"]="response did not identify as HLS"; return done(out,started)
        out["manifest_type"]="master" if variants else "media"; out["variant_count"]=len(variants)
        all_samples=[]
        # Probe up to two variants. Resolve every media segment against that variant's FINAL URL,
        # not the parent master URL (the earlier first-stage implementation got this wrong).
        if variants:
            for variant in variants[:2]:
                try:
                    vst,child,cf,vhdr,vchain=get(variant,headers)
                    cok,cv,cs,cseq,cdurs=parse_hls(child,cf)
                    out["variant_urls"].append({"url":safe_url(variant),"final_url":safe_url(cf),
                        "final_url_sha256":hashlib.sha256(cf.encode()).hexdigest(),"redirect_chain":vchain,
                        "http_status":vst,"manifest_sha256":hashlib.sha256(child).hexdigest(),"media_sequence":cseq})
                    if vst<400 and cok and cs:
                        all_samples.extend((u,cf,cseq) for u in cs[-MAX_SEGMENTS:])
                    elif cv:
                        for nested in cv[:1]:
                            nst,nd,nf,_,nchain=get(nested,headers)
                            nok,_,ns,nseq,_=parse_hls(nd,nf)
                            if nok: all_samples.extend((u,nf,nseq) for u in ns[-MAX_SEGMENTS:])
                except Exception as e:
                    out["variant_urls"].append({"url":safe_url(variant),"error":type(e).__name__})
        else:
            all_samples=[(u,final,seq) for u in segs[-MAX_SEGMENTS:]]
        seen=set()
        for seg,base,media_seq in all_samples:
            if seg in seen: continue
            seen.add(seg)
            try:
                sst,blob,sfinal,shdr,schain=get(seg,headers,MAX_SEGMENT_BYTES)
                if sst<400 and blob:
                    out["segments"].append({"url":safe_url(seg),"final_url":safe_url(sfinal),"redirect_chain":schain,
                       "sha256":hashlib.sha256(blob).hexdigest(),"bytes_sampled":len(blob),
                       "media_sequence":media_seq,"content_type":shdr.get("Content-Type","")})
            except Exception as e:
                out["segments"].append({"url":safe_url(seg),"error":type(e).__name__})
        out["segment_count"]=sum(1 for x in out["segments"] if "sha256" in x)
        out["status"]="hls-with-segments" if out["segment_count"] else "hls-no-segment-sample"
        if not out["segment_count"]: out["error"]="manifest fetched; no media segment sample"
    except HTTPError as e: out["http_status"]=e.code; out["error"]=f"HTTP {e.code}"
    except URLError as e:
        why=e.reason
        out["error"]="DNS" if isinstance(why,socket.gaierror) else "TLS" if isinstance(why,ssl.SSLError) else "timeout" if isinstance(why,(TimeoutError,socket.timeout)) else "network"
    except (TimeoutError,socket.timeout): out["error"]="timeout"
    except ssl.SSLError: out["error"]="TLS"
    except Exception as e: out["error"]=type(e).__name__+": "+str(e)[:180]
    return done(out,started)

def done(out,started):
    out["elapsed_ms"]=round((time.monotonic()-started)*1000)
    return out

def pair_evidence(rows):
    groups=defaultdict(list)
    for r in rows: groups[norm(r["id"]) or norm(r["name"])].append(r)
    pairs=[]
    for group in groups.values():
        for i,a in enumerate(group):
            for b in group[i+1:]:
                ah={x["sha256"] for x in a["segments"] if "sha256" in x}
                bh={x["sha256"] for x in b["segments"] if "sha256" in x}
                common=sorted(ah & bh)
                ca=[(x.get("status"),x.get("from_url_sha256"),x.get("to_url_sha256")) for x in a["redirect_chain"]]
                cb=[(x.get("status"),x.get("from_url_sha256"),x.get("to_url_sha256")) for x in b["redirect_chain"]]
                same_manifest=bool(a["manifest_sha256"] and a["manifest_sha256"]==b["manifest_sha256"])
                verdict=("Strong duplicate evidence — identical manifest bytes" if same_manifest else
                         "Strong duplicate evidence — matching segment fingerprints" if len(common)>=3 else
                         "Possible overlap; insufficient to conclude" if common else
                         "No sampled overlap; not proof of independent programming")
                pairs.append({"channel":a["name"],"id":a["id"],"source_a":a["source"],"source_b":b["source"],
                  "shared_segment_hashes":len(common),"shared_hashes":common,
                  "same_source_url_exact":bool(a["source_url_sha256"] and a["source_url_sha256"]==b["source_url_sha256"]),
                  "same_final_url_exact":bool(a["final_url_sha256"] and a["final_url_sha256"]==b["final_url_sha256"]),
                  "same_manifest_hash":same_manifest,
                  "same_redirect_chain_exact":bool(ca and cb and ca==cb),
                  "verdict":verdict})
    return pairs

def main():
    rows,old=select_targets()
    results=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        fs=[pool.submit(probe,r) for r in rows]
        for i,f in enumerate(concurrent.futures.as_completed(fs),1):
            results.append(f.result())
            if i%10==0: print(f"Verified {i}/{len(rows)}",flush=True)
    results.sort(key=lambda x:(x["name"].casefold(),x["source"]))
    pairs=pair_evidence(results)
    counts=Counter(r["status"] for r in results)
    payload={"generated_utc":datetime.now(timezone.utc).isoformat(),"playlist":"IPTV-Playlist.m3u",
      "playlist_blob_sha":__import__("subprocess").check_output(["git","rev-parse","HEAD:IPTV-Playlist.m3u"],text=True).strip(),
      "first_stage_report_generated_utc":old["generated_utc"],"target_entries":len(results),
      "sampling":{"max_segments_per_media_playlist":MAX_SEGMENTS,"max_segment_bytes":MAX_SEGMENT_BYTES,
       "max_variants_per_master":2,"segment_selection":"last 12 listed media segments","redirects":"every HTTP redirect hop captured, redacted",
       "relative_segment_resolution":"against each child media playlist final URL"},
      "probe_status_counts":dict(counts),"pair_count":len(pairs),
      "pair_verdict_counts":dict(Counter(p["verdict"].split(" — ")[0] for p in pairs)),
      "pairs":pairs,"streams":results,
      "read_only":True,"caveats":["Sampling is a single live time window; no overlap does not prove distinct feeds.",
       "Matching content segments are strong overlap evidence but do not prove full-stream identity.",
       "URLs, redirect paths, and segment paths are redacted; credentials and query strings are never published.",
       "No playlist entries are modified."]}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[f"# Third-stage verification: {len(results)} stream entries","",f"- Generated UTC: {payload['generated_utc']}",
      f"- Playlist blob SHA: {payload['playlist_blob_sha']}",f"- Entries verified: **{len(results)}**",
      f"- Pair comparisons: **{len(pairs)}**","", "## Probe outcomes","",
      "| Outcome | Entries |","|---|---:|"]+[f"| {k} | {v} |" for k,v in sorted(counts.items())]
    lines += ["","## Pair-by-pair comparison","","| Channel | Source A | Source B | Shared segment hashes | Exact final URL | Same manifest bytes | Same redirect chain | Verdict |","|---|---|---|---:|---|---|---|---|"]
    for p in pairs:
        lines.append("| "+" | ".join([p["channel"],p["source_a"],p["source_b"],str(p["shared_segment_hashes"]),str(p["same_final_url_exact"]),str(p["same_manifest_hash"]),str(p["same_redirect_chain_exact"]),p["verdict"]])+" |")
    lines += ["","## Per-entry evidence","","| Channel | Source | HTTP | Redirect hops | Manifest | Segments sampled | Error |","|---|---|---:|---:|---|---:|---|"]
    for r in results:
        lines.append("| "+" | ".join([r["name"],r["source"],str(r["http_status"]),str(len(r["redirect_chain"])),r["manifest_type"],str(r["segment_count"]),r["error"].replace("|","/")])+" |")
    lines += ["","## Safety and interpretation","",
      "- Read-only: this verification does not edit, reorder, replace, promote, demote, or delete playlist entries.",
      "- Redirect hops are captured separately for original manifests, child variants, and sampled segments.",
      "- Relative segment references are resolved against the final URL of the child media playlist.",
      "- A pair with three or more identical segment fingerprints has strong duplicate evidence; this is not proof that the entire stream is identical.",
      "- No matching samples are inconclusive because streams may be time-shifted, transcoded, or sampled at different live windows.",
      "- Query strings and opaque credential-like path components are redacted."]
    MD.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Third-stage complete: {len(results)} entries, {len(pairs)} pairs, statuses={dict(counts)}",flush=True)

if __name__=="__main__": main()
