#!/usr/bin/env python3
"""Research-only sweep for Bangladesh alternates. Never writes a playlist in the repo root.

Identity is matched by exact normalized name (or a listed alias); the picture
itself is not inspected, so every VERIFIED_LIVE link still needs a viewing check.
"""
from __future__ import annotations
import concurrent.futures, csv, difflib, json, re, sys, urllib.parse, urllib.request
from collections import Counter, defaultdict
from pathlib import Path

import discover_bd_in_new_queues as d
import stream_status

RAW = "https://raw.githubusercontent.com/"
# Probation feeds: promoted into discovery only if they yield verified links.
PROBATION = [RAW + p for p in (
    "justjibon/NAZ-IPTV/main/playlist.m3u",
    "mdmonirulislam6118-ui/Monirul99-/main/README.md",
    "Masum3035/Masum/refs/heads/main/My%20file",
    "BDSTVHUB/BDStreamHub/refs/heads/main/index.html",
    "rubence/LiveBanglaTV/master/m3u",
)]
# Same channel under another published name. Keep this explicit and short.
ALIASES = {"somoynewstv": "somoytv", "maasranga": "maasrangatv", "banglavisiontv": "banglavision",
           "ntvbangla": "ntv", "ekattor": "ekattortv", "jamuna": "jamunatv", "rtvbangla": "rtv"}


def key(name):
    name = d.canonical_channel_name(name).replace(" ", "")
    return ALIASES.get(name, name)


# Country domains where a short name such as NTV, News 24 or Global TV is a different station.
FOREIGN_TLDS = {"al", "at", "au", "br", "ca", "de", "it", "mn", "mv", "np", "pe", "pl", "ru", "sk", "tr", "ua", "ug", "ke"}
FOREIGN_NAMES = re.compile(r"\((canada|maldives|kenya|uganda|albania|usa|uk)\)|^n-tv\b|skynews|israel|news24/livestream", re.I)


def identity(a, name, url, source_country):
    """'foreign', 'bd' (something besides the name says Bangladesh) or 'name-only'."""
    suffix = re.search(r"\.([a-z]{2})(?:@|$)", a.get("tvg-id", "").casefold())
    suffix = suffix.group(1) if suffix else ""
    tld = (urllib.parse.urlparse(url).hostname or "").rsplit(".", 1)[-1]
    if tld in FOREIGN_TLDS or suffix not in {"", "bd"} or FOREIGN_NAMES.search(name) or FOREIGN_NAMES.search(url):
        return "foreign"
    group = a.get("group-title", "").casefold()
    if suffix == "bd" or tld == "bd" or source_country == "Bangladesh" or re.search(r"bangla|^bd\b", group):
        return "bd"
    return "name-only"


# Names this short or generic are shared by unrelated stations.
AMBIGUOUS_KEYS = {"ntv", "rtv", "satv", "mytv", "news24", "channel24", "globaltv", "channel1", "channels", "channel9"}


def base(tvg_id):
    return tvg_id.casefold().split("@")[0]


def identity_level(k, feed_id, primary_id, who):
    """'ID match', 'Bangladesh context' or 'name only'. None of them is a picture check."""
    if primary_id and base(feed_id) == base(primary_id):
        return "ID match"
    return "Bangladesh context" if who == "bd" and k not in AMBIGUOUS_KEYS else "name only"


def site(url):
    host = urllib.parse.urlparse(url).hostname or "?"
    if re.fullmatch(r"[\d.]+", host):
        return host
    labels = host.split(".")
    keep = 3 if len(labels) > 2 and len(labels[-1]) == 2 and labels[-2] in {"com", "net", "org", "gov", "co"} else 2
    return ".".join(labels[-keep:])


def duplicate_paths(urls):
    """Index groups whose specific path appears on more than one host."""
    seen = defaultdict(list)
    for i, url in enumerate(urls):
        p = urllib.parse.urlparse(url)
        parts = [x for x in p.path.casefold().split("/") if x]
        generic = {"live", "hls", "index.m3u8", "playlist.m3u8", "master.m3u8", "stream", "play"}
        if any(x not in generic for x in parts) and len(parts) >= 2:
            seen["/".join(parts)].append((i, p.netloc.casefold()))
    return [[i for i, _ in group] for group in seen.values() if len({h for _, h in group}) > 1]


def safe(url):
    p = urllib.parse.urlparse(url)
    return (not any(k.casefold() in stream_status.EXPIRY_KEYS for k, _ in urllib.parse.parse_qsl(p.query))
            and p.scheme in {"http", "https"} and bool(p.netloc)
            and not d.has_account_credentials(url)
            and not any(k.casefold() in d.BAD_QUERY_KEYS for k, _ in urllib.parse.parse_qsl(p.query))
            and not any(h in p.netloc.casefold() for h in d.BAD_HOSTS))


def headers_of(a):
    out = {}
    for option in a.get("_discovery-player-options", []):
        k, _, value = option.partition(":")[2].partition("=")
        out[{"http-referrer": "Referer", "http-origin": "Origin", "http-user-agent": "User-Agent"}[k]] = value
    return out


def fetch_feed(url):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "BDIX-IPTV-discovery/4.0"})
            with urllib.request.urlopen(req, timeout=35) as r:
                return url, d.parse(r.read().decode("utf-8", "replace"))
        except Exception:
            pass
    return url, None


def main(input_file, out_dir):
    playlist = Path("IPTV-Playlist.m3u").read_text(encoding="utf-8-sig")
    entries = d.parse(playlist)
    known = {d.stream_url_key(u) for *_, u in entries}
    queues = {"Backup", "Review", "New Channels", "New Backups"}
    primaries = {key(n): (n, a.get("tvg-id", "")) for a, n, _ in entries
                 if a.get("group-title") not in queues and d.channel_country(a) == "BD"}
    taken = {key(n) for a, n, _ in entries if a.get("group-title") != "Review"}
    epg_ids = set(re.findall(r'<channel id="([^"]+)"', Path("epg/epg.xml").read_text(encoding="utf-8")))

    countries = {u: c for c, u in d.SOURCES}
    feeds = [u for _, u in d.SOURCES] + PROBATION + [Path(input_file).resolve().as_uri()]
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        fetched = dict(pool.map(fetch_feed, feeds))

    candidates, unsafe, foreign = {}, 0, set()
    for source, rows in fetched.items():
        label = "manual-input" if source.startswith("file:") else "/".join(source.split("/")[3:5])
        for a, name, url in rows or []:
            k = key(name)
            bd = a.get("tvg-id", "").casefold().split("@")[0].endswith(".bd")
            if k in primaries:
                kind = "alternate"
            elif bd or label == "manual-input":
                kind = "new" if k not in taken else "other"
            else:
                continue
            if d.stream_url_key(url) in known or kind == "other" or d.prohibited_channel(
                    a, name, "BD", discovery=True, iptv_discovery=True):
                continue
            if not safe(url):
                unsafe += 1
                continue
            who = identity(a, name, url, "Bangladesh" if label == "manual-input" else countries.get(source))
            if who == "foreign":
                foreign.add(d.stream_url_key(url))
                continue
            # One row per stream: renditions of one address are not separate alternates.
            c = candidates.setdefault(d.stream_endpoint_family_key(url), dict(
                name=name, key=k, url=url, kind=kind, headers=headers_of(a),
                options=a.get("_discovery-player-options", []), feeds=set(), bd=False, names=set(), levels=set(),
                tvg_id=primaries.get(k, ("", a.get("tvg-id", "")))[1]))
            c["feeds"].add(label)
            c["names"].add(name)
            c["levels"].add(identity_level(k, a.get("tvg-id", ""), primaries.get(k, ("", ""))[1], who))
            c["bd"] = c["bd"] or who == "bd"

    rows = list(candidates.values())
    with concurrent.futures.ThreadPoolExecutor(24) as pool:
        for c, result in zip(rows, pool.map(lambda c: stream_status.check(c["url"], c["headers"]), rows)):
            c["status"], c["reason"] = result

    host = lambda c: urllib.parse.urlparse(c["url"]).hostname or "?"
    live = [c for c in rows if c["status"] == "VERIFIED_LIVE"]
    status = Counter(c["status"] for c in rows)
    report = ["# Bangladesh alternative research", "",
              "Run on a GitHub-hosted runner (outside Bangladesh). Names are matched, pictures are not inspected.", "",
              f"- Feeds inspected: {len(feeds)}; failed: {sum(v is None for v in fetched.values())}",
              f"- Existing Bangladesh channels investigated: {len(primaries)}",
              f"- Alternate URLs not already in the playlist: {sum(c['kind'] == 'alternate' for c in rows)}",
              f"- Unique hosts among them: {len({host(c) for c in rows if c['kind'] == 'alternate'})}",
              f"- Links that answered, alternates with Bangladesh evidence: {sum(c['kind'] == 'alternate' and c['bd'] for c in live)}",
              f"- Links that answered, alternates matched by name only: {sum(c['kind'] == 'alternate' and not c['bd'] for c in live)}",
              f"- Links set aside as another country's station: {len(foreign)}",
              f"- New identities found: {len({c['key'] for c in rows if c['kind'] == 'new'})}",
              f"- New identities with a verified link: {len({c['key'] for c in live if c['kind'] == 'new'})}",
              f"- Links refused (credentials, tokens, proxies): {unsafe}",
              *(f"- {s}: {n}" for s, n in sorted(status.items())), "",
              "## Existing channels", "",
              "| Channel | Found | Verified | Verified hosts | Other results | In epg.xml |", "|---|---|---|---|---|---|"]
    for k, (name, tvg_id) in sorted(primaries.items(), key=lambda i: i[1][0].casefold()):
        mine = [c for c in rows if c["key"] == k]
        good = [c for c in mine if c["status"] == "VERIFIED_LIVE"]
        other = Counter(c["status"] for c in mine if c not in good)
        why = ", ".join(f"{s} {n}" for s, n in other.items()) or ("-" if good else "no source lists it")
        report.append(f"| {name} | {len(mine)} | {len(good)} | {', '.join(sorted({host(c) for c in good})) or '-'} "
                      f"| {why} | {'yes' if tvg_id in epg_ids else 'no'} |")
    report += ["", "## Verified links", ""]
    report += [f"- [{c['kind']}, {'BD evidence' if c['bd'] else 'name only'}] {c['name']} — {host(c)} — from {', '.join(sorted(c['feeds']))}" for c in live] or ["- none"]
    report += ["", "## Verified links per feed", ""]
    report += [f"- {f}: {n}" for f, n in Counter(f for c in live for f in c["feeds"]).most_common()] or ["- none"]
    close = sorted({(c["name"], primaries[m][0]) for c in rows if c["kind"] == "new"
                    for m in difflib.get_close_matches(c["key"], list(primaries), 1, 0.85)})
    report += ["", "## Similar names, deliberately not merged", ""] + ([f"- {a} ~ {b}" for a, b in close] or ["- none"])

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "bd-research.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    write_outputs(out, playlist, entries, primaries, epg_ids, queues, rows, fetched, known)
    print("\n".join(report))


RANKS = {"ID match": 0, "Bangladesh context": 1, "name only": 2}


def tier(c):
    if c["status"] == "VERIFIED_LIVE":
        return "TEST 1 runner-verified"
    if c["status"] == "TEMPORARY_FAILURE":
        return "TEST 5 temporary failure"
    return {"ID match": "TEST 2 unconfirmed - ID match", "Bangladesh context": "TEST 3 unconfirmed - Bangladesh context",
            "name only": "TEST 4 unconfirmed - name only"}[c["level"]]


def next_action(cands):
    if any(c["status"] == "VERIFIED_LIVE" and c["level"] != "name only" for c in cands):
        return "Check the picture, then propose for Backup"
    if any(c["status"] == "VERIFIED_LIVE" for c in cands):
        return "Confirm the station first; only the name matches"
    if any(c["level"] != "name only" for c in cands):
        return "Test from Bangladesh"
    if cands:
        return "Test from Bangladesh and confirm the station"
    return "No candidate; use the official page or ask the broadcaster"


def write_outputs(out, playlist, entries, primaries, epg_ids, queues, rows, fetched, known):
    for c in rows:
        c["level"] = min(c["levels"], key=RANKS.get)
    wanted = ("VERIFIED_LIVE", "GEO_OR_NETWORK_UNCONFIRMED", "TEMPORARY_FAILURE")
    test = sorted((c for c in rows if c["status"] in wanted), key=lambda c: (tier(c), c["name"].casefold(), c["url"]))
    for i, c in enumerate(test, 1):
        c["id"] = f"B{i:03}"
        c["notes"] = []
        others = sorted({n for n in c["names"] if key(n) != c["key"]})
        if others:
            c["notes"].append("same URL also listed as " + ", ".join(others))
    for group in duplicate_paths([c["url"] for c in test]):
        for i in group:
            test[i]["notes"].append("same path as " + ", ".join(test[j]["id"] for j in group if j != i))

    m3u = [next(l for l in playlist.splitlines() if l.startswith("#EXTM3U"))]
    for c in test:
        tvg_id = "" if c["level"] == "name only" else c["tvg_id"]
        m3u += [f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{c["name"]}" group-title="{tier(c)}",{c["name"]} [{c["id"]}]',
                *c["options"], c["url"]]
    (out / "bd-manual-test.m3u").write_text("\n".join(m3u) + "\n", encoding="utf-8")

    with (out / "bd-test-log.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["test_id", "channel", "tvg_id", "group", "identity", "host", "runner_status", "duplicates",
                         "url", "picture_matches", "plays", "start_seconds", "stable_5min", "stable_30min",
                         "tested_date", "isp", "notes"])
        for c in test:
            writer.writerow([c["id"], c["name"], c["tvg_id"], tier(c), c["level"],
                             urllib.parse.urlparse(c["url"]).hostname, c["status"], "; ".join(c["notes"]), c["url"],
                             "", "", "", "", "", "", "", ""])

    official_file = Path("config/bd-official-sources.csv")
    official = ({key(r["channel"]): r for r in csv.DictReader(official_file.open(encoding="utf-8"))}
                if official_file.exists() else {})
    current = defaultdict(list)
    for a, n, u in entries:
        if key(n) in primaries and a.get("group-title") not in queues:
            current[key(n)].append(u)
    urls = [u for us in current.values() for u in us]
    with concurrent.futures.ThreadPoolExecutor(16) as pool:
        primary_status = dict(zip(urls, pool.map(lambda u: stream_status.check(u)[0], urls)))

    head = ["channel", "existing_primary", "candidates", "independent_sites", "status", "epg", "identity_evidence",
            "official_page", "next_action"]
    matrix = []
    for k, (name, tvg_id) in sorted(primaries.items(), key=lambda i: i[1][0].casefold()):
        mine = [c for c in test if c["key"] == k]
        own_sites = {site(u) for u in current[k]}
        other = official.get(k, {})
        matrix.append([
            name,
            "; ".join(f"{urllib.parse.urlparse(u).hostname} ({primary_status[u]})" for u in current[k]),
            " ".join(c["id"] for c in mine) or "none",
            "; ".join(sorted({site(c["url"]) for c in mine} - own_sites)) or "none",
            "; ".join(f"{s} {n}" for s, n in Counter(c["status"] for c in mine).items()) or "-",
            f"{tvg_id or 'no ID'} ({'has guide' if tvg_id in epg_ids else 'not in epg.xml'})",
            "; ".join(f"{s} {n}" for s, n in Counter(c["level"] for c in mine).items()) or "-",
            other.get("official_live_page") or other.get("official_site") or "not researched" if k not in official
            else other.get("official_live_page") or other.get("official_site") or "not found",
            next_action(mine)])
    with (out / "bd-channel-matrix.csv").open("w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows([head, *matrix])
    table = lambda h, body: ["| " + " | ".join(h) + " |", "|" + "---|" * len(h),
                             *("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |" for r in body)]
    (out / "bd-channel-matrix.md").write_text("\n".join(
        ["# Bangladesh backup matrix (existing channels only)", "",
         "Statuses are from a runner outside Bangladesh. No picture has been checked.", "",
         *table(head, matrix)]) + "\n", encoding="utf-8")

    new = [[c["id"], c["name"], c["level"], c["status"], urllib.parse.urlparse(c["url"]).hostname]
           for c in test if c["kind"] == "new"]
    (out / "bd-new-channels.md").write_text("\n".join(
        ["# New Bangladesh channel candidates (not backups)", "",
         *table(["test_id", "channel", "identity", "status", "host"], new)]) + "\n", encoding="utf-8")

    ids = {stream_status_key(c["url"]): c for c in test}
    manual = []
    for a, n, u in next((v for s, v in fetched.items() if s.startswith("file:") and v), []):
        if d.stream_url_key(u) in known:
            result = "already in the playlist"
        elif not safe(u):
            result = "excluded: login, token, expiring or proxy link"
        else:
            c = ids.get(stream_status_key(u))
            result = f"{c['id']} {c['status']}" if c else "excluded: dead, invalid, login required or filtered"
        manual.append([len(manual) + 1, n, result])
    (out / "bd-manual-file-results.md").write_text("\n".join(
        ["# Results for the supplied link file", "", *table(["#", "name", "result"], manual)]) + "\n", encoding="utf-8")


def stream_status_key(url):
    return d.stream_endpoint_family_key(url)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
