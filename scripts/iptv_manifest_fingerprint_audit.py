#!/usr/bin/env python3
"""Read-only HLS manifest/redirect/segment fingerprint audit for IPTV-Playlist.m3u."""
from __future__ import annotations
import concurrent.futures, hashlib, json, re, socket, ssl, time
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

PLAYLIST=Path("IPTV-Playlist.m3u")
OUT_MD=Path("reports/iptv-manifest-fingerprint-audit.md")
OUT_JSON=Path("reports/iptv-manifest-fingerprint-audit.json")
WORKERS=24
TIMEOUT=12
MAX_MANIFEST=512*1024
MAX_SEGMENTS=3
SECRET_MARKERS={"live","movie","series","timeshift"}
OPAQUE=re.compile(r"^[A-Za-z0-9_-]{20,}$")
ATTR=re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')

def attrs(line): return dict(ATTR.findall(line))
def norm(s): return re.sub(r"[^a-z0-9]+","",(s or "").casefold())

def safe_url(url):
    p=urlsplit(url); parts=p.path.split("/")
    for i,part in enumerate(parts):
        if part.casefold() in SECRET_MARKERS:
            for j in range(i+1,min(i+3,len(parts))): parts[j]="{redacted}"
    parts=["{opaque}" if OPAQUE.fullmatch(x) else x for x in parts]
    host=p.hostname or ""
    try: port=p.port
    except ValueError: port=None
    if port and not ((p.scheme=="https" and port==443) or (p.scheme=="http" and port==80)): host+=f":{port}"
    return urlunsplit((p.scheme,host,"/".join(parts),"",""))

def get(url,headers=None,limit=MAX_MANIFEST):
    h={"User-Agent":"BDIX-IPTV-Manifest-Audit/1.0","Accept":"*/*","Connection":"close"}
    if headers: h.update(headers)
    with urlopen(Request(url,headers=h),timeout=TIMEOUT) as r:
        return int(getattr(r,"status",200) or 200),r.read(limit+1)[:limit],r.geturl(),dict(r.headers.items())

def read_playlist():
    rows=[]; cur=None
    for line in PLAYLIST.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("#EXTINF:"):
            if cur: rows.append(cur)
            a=attrs(line); cur={"name":(a.get("tvg-name") or line.rsplit(",",1)[-1]).strip(),"id":a.get("tvg-id","").strip(),"group":a.get("group-title","").strip(),"country":a.get("tvg-country","").strip(),"info":line,"url":None}
        elif cur and line.strip().startswith(("http://","https://")): cur["url"]=line.strip()
    if cur: rows.append(cur)
    return [r for r in rows if r["url"]]

def parse_hls(data,base):
    txt=data.decode("utf-8","replace").lstrip("\ufeff")
    lines=[x.strip() for x in txt.splitlines() if x.strip()]
    variants=[]; segments=[]; pending=False
    for line in lines:
        if line.startswith("#EXT-X-STREAM-INF:"): pending=True; continue
        if line.startswith("#"): continue
        u=urljoin(base,line)
        if pending: variants.append(u); pending=False
        else: segments.append(u)
    return txt.startswith("#EXTM3U"),variants,segments

def probe(row):
    t=time.monotonic()
    r={"name":row["name"],"id":row["id"],"group":row["group"],"country":row["country"],"source":safe_url(row["url"]),"host":urlsplit(row["url"]).hostname or "","status":"uncertain","http_status":0,"final_url":"","manifest_type":"unknown","variant_count":0,"segment_count":0,"segment_hashes":[],"error":"","elapsed_ms":0}
    a=attrs(row["info"]); headers={}
    for k,h in (("http-user-agent","User-Agent"),("http-referrer","Referer"),("http-origin","Origin")):
        if a.get(k): headers[h]=a[k]
    try:
        status,data,final,hdr=get(row["url"],headers)
        r["http_status"]=status; r["final_url"]=safe_url(final)
        if not data: r["error"]="empty response"; return finish(r,t)
        is_hls,variants,segs=parse_hls(data,final)
        ctype=hdr.get("Content-Type","").casefold()
        if not is_hls and "mpegurl" not in ctype and not final.casefold().split("?")[0].endswith(".m3u8"):
            r["manifest_type"]="non-HLS-or-opaque"; r["status"]="reachable-non-HLS"; r["error"]="response did not identify as HLS"; return finish(r,t)
        r["manifest_type"]="master" if variants else "media"; r["variant_count"]=len(variants)
        samples=[]
        if variants:
            for v in variants[:2]:
                try:
                    st,child,cf,_=get(v,headers)
                    ok,_,childsegs=parse_hls(child,cf)
                    if st<400 and ok: samples.extend(childsegs[:MAX_SEGMENTS])
                except Exception: pass
        else: samples=segs[:MAX_SEGMENTS]
        for seg in dict.fromkeys(samples):
            try:
                st,blob,_,_=get(urljoin(final,seg),headers,32768)
                if st<400 and blob: r["segment_hashes"].append(hashlib.sha256(blob).hexdigest())
            except Exception: pass
        r["segment_count"]=len(r["segment_hashes"])
        r["status"]="hls-with-segments" if r["segment_count"] else "hls-no-segment-sample"
        if not r["segment_count"]: r["error"]="manifest reachable; segment sample unavailable"
    except HTTPError as e: r["http_status"]=e.code; r["error"]=f"HTTP {e.code}"
    except URLError as e:
        why=e.reason
        r["error"]="DNS" if isinstance(why,socket.gaierror) else "TLS" if isinstance(why,ssl.SSLError) else "timeout" if isinstance(why,(TimeoutError,socket.timeout)) else "network"
    except (TimeoutError,socket.timeout): r["error"]="timeout"
    except ssl.SSLError: r["error"]="TLS"
    except Exception as e: r["error"]=type(e).__name__
    return finish(r,t)

def finish(r,t):
    r["elapsed_ms"]=round((time.monotonic()-t)*1000); return r

def classify(rows):
    groups=defaultdict(list)
    for r in rows: groups[norm(r["id"]) or norm(r["name"])].append(r)
    for group in groups.values():
        for r in group: r["classification"]="Uncertain — insufficient manifest/segment evidence"
        for i,a in enumerate(group):
            for b in group[i+1:]:
                common=set(a["segment_hashes"]) & set(b["segment_hashes"])
                if len(common)>=2:
                    a["classification"]=b["classification"]="Confirmed duplicate — matching segment fingerprints"
                    a["matched_with"]=b["source"]; b["matched_with"]=a["source"]
                elif a["status"].startswith("hls-") and b["status"].startswith("hls-") and a["host"]!=b["host"] and a["segment_count"] and b["segment_count"]:
                    if a["classification"].startswith("Uncertain"): a["classification"]="Same channel, likely independent source — no sampled segment match"
                    if b["classification"].startswith("Uncertain"): b["classification"]="Same channel, likely independent source — no sampled segment match"
        if len(group)==1 and group[0]["status"].startswith("hls-"):
            group[0]["classification"]="Uncertain — only one source sampled; no duplicate comparison"
    for r in rows:
        if re.search(r"\b(UK|USA|US|EUROPE|EU|ASIA|MIDDLE EAST|CANADA)\b",r["name"],re.I) and r["classification"].startswith("Uncertain"):
            r["classification"]="Different regional feed candidate — retained; identity not merged"
    return rows

def main():
    rows=read_playlist(); results=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures=[pool.submit(probe,x) for x in rows]
        for i,f in enumerate(concurrent.futures.as_completed(futures),1):
            results.append(f.result())
            if i%50==0: print(f"Probed {i}/{len(rows)}",flush=True)
    results.sort(key=lambda x:(x["group"].casefold(),x["name"].casefold(),x["source"]))
    classify(results)
    counts=Counter(r["classification"].split(" — ")[0] for r in results)
    statuses=Counter(r["status"] for r in results)
    now=datetime.now(timezone.utc).isoformat()
    import subprocess
    sha=subprocess.check_output(["git","rev-parse","HEAD:IPTV-Playlist.m3u"],text=True).strip()
    code_commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
    payload={"generated_utc":now,"playlist":"IPTV-Playlist.m3u","playlist_blob_sha":sha,"audit_code_commit":code_commit,"entry_count":len(results),"classification_counts":dict(counts),"probe_status_counts":dict(statuses),"streams":results,"method":"Follow HTTP redirects; inspect HLS master/media manifests; sample up to 2 variants and 3 segments per source; SHA-256 of up to 32 KiB per segment. Read-only; no playlist changes."}
    OUT_JSON.parent.mkdir(parents=True,exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# IPTV Manifest & Segment Fingerprint Audit","",f"- Generated UTC: {now}",f"- Playlist blob SHA-1: {sha}",f"- Audit code commit: {code_commit}",f"- Entries probed: **{len(results)}**","","## Classification summary","","| Classification | Streams |","|---|---:|"]
    lines += [f"| {k} | {v} |" for k,v in sorted(counts.items())]
    lines += ["","## Probe outcomes","","| Outcome | Streams |","|---|---:|"]
    lines += [f"| {k} | {v} |" for k,v in sorted(statuses.items())]
    lines += ["","## Channel-by-channel evidence","","| Group | Channel | tvg-id | Source (redacted) | Redirect (redacted) | HTTP | Manifest | Segments | Classification | Evidence / error |","|---|---|---|---|---|---:|---|---:|---|---|"]
    for r in results:
        ev=r["error"] or (f'{r["segment_count"]} sampled segment fingerprint(s)' if r["segment_count"] else "No segment evidence")
        vals=[r["group"],r["name"],r["id"],r["source"],r["final_url"],r["http_status"],r["manifest_type"],r["segment_count"],r["classification"],ev]
        lines.append("| "+" | ".join(str(x).replace("|","\\|").replace("\n"," ") for x in vals)+" |")
    lines += ["","## Interpretation and safety","",
      "- Read-only: no playlist entries are edited, reordered, promoted, demoted, or deleted.",
      "- Confirmed duplicate requires at least two identical sampled segment SHA-256 fingerprints within the same normalized channel identity; it is strong evidence, not proof of full-stream identity.",
      "- Different sources without sampled matches are labelled likely independent-source candidates only; a non-match at one live sampling window is not proof of independent programming.",
      "- Summary counts are stream rows, not unique duplicate pairs.",
      "- Regional-feed candidates are retained; name suffixes alone do not prove different programming.",
      "- Query strings and long opaque path tokens are omitted/redacted. Raw stream URLs and media payloads are not published.",
      "- Network, geo-block, token-expiry, anti-bot, and transient failures are inconclusive—not proof a stream is dead."]
    OUT_MD.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Completed {len(results)} probes; classifications={dict(counts)}; outcomes={dict(statuses)}",flush=True)

if __name__=="__main__": main()
