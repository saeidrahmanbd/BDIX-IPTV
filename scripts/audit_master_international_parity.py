#!/usr/bin/env python3
"""Audit whether every active master channel is represented in the International playlist.

This is deliberately read-only: it never copies, deletes, reclassifies, or rewrites streams.
An exact stream URL is strongest evidence; an exact stable tvg-id is an acceptable
identity fallback when the same channel is carried from a different endpoint.
Display names alone are never used to claim parity.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

MASTER = Path("IPTV-Playlist.m3u")
INTERNATIONAL = Path("International-Playlist.m3u")
EXCLUDED_MASTER_GROUPS = {"backup", "review", "new channels", "new backup", "new backups"}
EXCLUDED_INTERNATIONAL_GROUPS = {"backup", "review", "new channels", "new backup", "new backups", "not playing"}
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


def parse_entries(content: str) -> list[dict[str, str]]:
    """Parse EXTINF records and their first following HTTP(S) stream URL."""
    entries: list[dict[str, str]] = []
    current: str | None = None
    for raw in content.replace("\r", "").splitlines():
        if raw.startswith("#EXTINF:"):
            current = raw
            continue
        if current is None:
            continue
        url = raw.strip()
        if not url.startswith(("http://", "https://")):
            continue
        attrs = dict(ATTR_RE.findall(current))
        entries.append({
            "name": current.rsplit(",", 1)[-1].strip(),
            "group": attrs.get("group-title", "").strip(),
            "tvg_id": attrs.get("tvg-id", "").strip(),
            "url": url,
        })
        current = None
    return entries


def stream_identity(url: str) -> tuple[str, str, str, str, str]:
    """Normalize only URL scheme/host; path, query and fragment remain case-sensitive."""
    parsed = urlsplit(url.strip())
    return (
        parsed.scheme.casefold(),
        parsed.netloc.casefold(),
        parsed.path,
        parsed.query,
        parsed.fragment,
    )


def audit_parity(master_content: str, international_content: str) -> dict:
    master_entries = [
        row for row in parse_entries(master_content)
        if row["group"].casefold() not in EXCLUDED_MASTER_GROUPS
    ]
    international_entries = parse_entries(international_content)
    international_primary = [
        row for row in international_entries
        if row["group"].casefold() not in EXCLUDED_INTERNATIONAL_GROUPS
    ]
    represented_urls = {stream_identity(row["url"]) for row in international_primary}
    represented_ids = {row["tvg_id"] for row in international_primary if row["tvg_id"]}
    missing = [
        row for row in master_entries
        if stream_identity(row["url"]) not in represented_urls
        and (not row["tvg_id"] or row["tvg_id"] not in represented_ids)
    ]
    return {
        "master_primary_count": len(master_entries),
        "international_entry_count": len(international_entries),
        "represented_master_count": len(master_entries) - len(missing),
        "missing_count": len(missing),
        "missing": missing,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    args = parser.parse_args()
    if not MASTER.is_file() or not INTERNATIONAL.is_file():
        parser.error("Both IPTV-Playlist.m3u and International-Playlist.m3u must exist.")
    result = audit_parity(
        MASTER.read_text(encoding="utf-8-sig"),
        INTERNATIONAL.read_text(encoding="utf-8-sig"),
    )
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(
            f"Master primary streams: {result['master_primary_count']} | "
            f"represented in International: {result['represented_master_count']} | "
            f"missing: {result['missing_count']}"
        )
        for row in result["missing"]:
            print(f"- [{row['group']}] {row['name']} | {row['tvg_id']} | {row['url']}")
    return 1 if result["missing_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
