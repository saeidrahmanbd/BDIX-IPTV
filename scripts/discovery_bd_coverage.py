#!/usr/bin/env python3
"""Print Bangladesh primary coverage: backups, new verified alternates and hosts."""
from __future__ import annotations
import sys
from pathlib import Path
from urllib.parse import urlparse

import discover_bd_in_new_queues as d


def coverage(text: str) -> str:
    entries = d.parse(text)
    skip = {"review", "backup", "backups", "new channels", "new backup", "new backups"}
    rows = []
    for a, name, url in entries:
        if (a.get("group-title") or "").casefold() in skip or d.channel_country(a) != "BD":
            continue
        keys = {k for k in d.channel_identity_keys(a, name) if k.startswith("name:")}
        alts = {"backup": set(), "new": set()}
        for other, other_name, other_url in entries:
            group = (other.get("group-title") or "").casefold()
            if other_url == url or not keys & d.channel_identity_keys(other, other_name):
                continue
            if group in {"backup", "backups"}:
                alts["backup"].add(other_url)
            elif group in {"new backup", "new backups"}:
                alts["new"].add(other_url)
        hosts = sorted({urlparse(u).hostname or "?" for u in alts["new"]})
        rows.append((name, len(alts["backup"]), len(alts["new"]), ", ".join(hosts) or "-"))
    out = ["## Bangladesh coverage", "",
           "Existing Backup rows are not re-probed by this run.", "",
           "| Primary | Existing Backup | New verified | New hosts |", "|---|---|---|---|"]
    out += [f"| {n} | {b} | {c} | {h} |" for n, b, c, h in sorted(rows)]
    missing = sorted(n for n, b, c, _ in rows if not b and not c)
    out += ["", f"Primaries with no alternate at all ({len(missing)}): {', '.join(missing) or 'none'}"]
    return "\n".join(out)


if __name__ == "__main__":
    print(coverage(Path(sys.argv[1] if len(sys.argv) > 1 else "IPTV-Playlist.m3u").read_text(encoding="utf-8-sig")))
