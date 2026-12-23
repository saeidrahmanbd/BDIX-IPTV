#!/usr/bin/env python3
"""Refresh the README statistics block from current playlists and generated reports."""
from __future__ import annotations
import hashlib
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
MASTER = ROOT / "IPTV-Playlist.m3u"
INTERNATIONAL = ROOT / "International-Playlist.m3u"
UPDATE_REPORT = ROOT / "reports" / "Update Report.md"
EPG_REPORT = ROOT / "reports" / "epg-coverage.md"
FRESHNESS_REPORT = ROOT / "reports" / "epg-publish-freshness.md"
START = "<!-- REPOSITORY_STATS:START -->"
END = "<!-- REPOSITORY_STATS:END -->"
QUEUES = {"Backup", "Review", "New Channels", "New Backups"}

def parse_playlist(path: Path) -> tuple[int, int, Counter[str]]:
    rows = 0
    primary_rows = 0
    groups: Counter[str] = Counter()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        rows += 1
        group_match = re.search(r'group-title="([^"]+)"', line)
        group = group_match.group(1) if group_match else "(ungrouped)"
        groups[group] += 1
        if group not in QUEUES:
            primary_rows += 1
    return rows, primary_rows, groups

def metric(report: str, pattern: str, label: str) -> str:
    match = re.search(pattern, report, re.I | re.M)
    if not match:
        raise SystemExit(f"Could not read {label} from its generated report.")
    return match.group(1)

def format_time(value: str) -> str:
    if value.endswith(" UTC"):
        parsed = datetime.strptime(value, "%Y-%m-%d %H:%M UTC")
    else:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed.strftime("%d %b %Y, %H:%M UTC")

def build_block() -> str:
    master_rows, master_primary, master_groups = parse_playlist(MASTER)
    intl_rows, intl_primary, intl_groups = parse_playlist(INTERNATIONAL)
    update = UPDATE_REPORT.read_text(encoding="utf-8")
    epg = EPG_REPORT.read_text(encoding="utf-8")
    freshness = FRESHNESS_REPORT.read_text(encoding="utf-8")
    fingerprint = re.search(
        r"(?m)^- IPTV-Playlist\.m3u SHA-256:\s*\*\*([a-f0-9]{64})\*\*\s*$",
        epg,
        re.I,
    )
    freshness_status = metric(freshness, r"Status:\s*\*\*([^*]+)\*\*", "EPG freshness status")
    epg_current = bool(
        fingerprint
        and fingerprint.group(1).lower() == hashlib.sha256(MASTER.read_bytes()).hexdigest()
        and freshness_status == "PASS"
    )
    epg_audited = metric(epg, r"Active unique playlist channel IDs audited:\s*\*\*(\d+)\*\*", "EPG audited IDs") if epg_current else "PENDING"
    epg_mapped = metric(epg, r"IDs with an EPG source mapping:\s*\*\*([^*]+)\*\*", "EPG mapped IDs") if epg_current else "PENDING"
    epg_covered = metric(epg, r"IDs with usable current/future source schedules[^:]*:\s*\*\*([^*]+)\*\*", "EPG programme coverage") if epg_current else "PENDING"
    logo = metric(update, r"IPTV Local Logos\s*\|\s*\*\*([^*]+)\*\*", "local logo coverage")
    tested = metric(update, r"Stream Health Tested\s*\|\s*\*\*([^*]+)\*\*", "streams tested")
    failures = metric(update, r"Stream Health Failures\s*\|\s*\*\*([^*]+)\*\*", "stream health failures")
    gate = metric(update, r"Pre-Publish Gate\s*\|\s*\*\*([^*]+)\*\*", "pre-publish gate")
    update_time = metric(update, r"_Last generated:\s*\*\*([^*]+)\*\*", "Update Report timestamp")
    epg_time = metric(epg, r"Generated:\s*\*\*([^*]+)\*\*", "EPG report timestamp")
    fresh_time = metric(freshness, r"Checked:\s*\*\*([^*]+)\*\*", "EPG freshness timestamp")
    fresh_status = freshness_status if epg_current else ("STALE INPUTS" if freshness_status == "PASS" else freshness_status)
    lines = [
        "<a id=\"repository-snapshot\"></a>", "## 📊 Live Repository Snapshot", "",
        "Automatically generated from the current playlist files and latest published reports. Playlist totals count M3U stream rows; primary entries exclude the four maintenance queues.", "",
        "| Metric | Master Playlist | International Playlist |", "|---|---:|---:|",
        f"| Playlist entries / stream rows | {master_rows:,} | {intl_rows:,} |",
        f"| Primary entries (excluding queues) | {master_primary:,} | {intl_primary:,} |",
    ]
    for queue in ("Backup", "Review", "New Channels", "New Backups"):
        lines.append(f"| {queue} | {master_groups[queue]:,} | {intl_groups[queue]:,} |")
    lines.extend([
        "", "### Master Playlist EPG & quality snapshot", "",
        "| Metric | Latest reported value |", "|---|---:|",
        f"| Channel IDs audited | {epg_audited} |",
        f"| IDs with EPG mapping | {epg_mapped} |",
        f"| IDs with current/future source schedules | {epg_covered} |",
        f"| Local logo coverage | {logo} |",
        f"| Streams health-tested | {tested} |",
        f"| Stream health failures | {failures} |",
        f"| Pre-publish quality gate | {gate} |",
        f"| EPG publish freshness | {fresh_status} |",
        f"| EPG report generated | {format_time(epg_time)} |",
        f"| EPG freshness checked | {format_time(fresh_time)} |",
        f"| Update report generated | {format_time(update_time)} |", "",
        "[Update Report](reports/Update%20Report.md) · [EPG Coverage & Mapping](reports/epg-coverage.md) · [EPG Publish Freshness](reports/epg-publish-freshness.md) · [Stream Health](reports/stream-health.md)", "",
        "> Statistics are snapshots, not uptime guarantees. Stream availability can change at any time. EPG mapping means a source mapping exists; programme coverage means current/future schedule data was found. Neither guarantees that every player displays a guide."
    ])
    return "\n".join([START, *lines, END])

def main() -> None:
    readme = README.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise SystemExit("README statistics markers must each appear exactly once.")
    block = build_block()
    updated, count = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, count=1, flags=re.S)
    if count != 1:
        raise SystemExit("Could not uniquely update the README statistics block.")
    if updated != readme:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("README repository statistics refreshed.")
    else:
        print("README repository statistics are already current.")

if __name__ == "__main__":
    main()
