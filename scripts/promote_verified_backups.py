#!/usr/bin/env python3
"""Promote only exact owner-authorized Backup streams after a live HLS/TS probe.

This is deliberately fail-closed: unlisted URLs, ambiguous identities, invalid
logos, unreachable streams and identity/group mismatches remain in Backup.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

try:
    # Support both direct script execution (scripts/ on sys.path) and package imports
    # used by the maintenance regression suite (scripts.promote_verified_backups).
    from .restore_protected_review import authorized_backup_migration_target
except ImportError:  # pragma: no cover - exercised by direct workflow invocation
    from restore_protected_review import authorized_backup_migration_target

PLAYLIST = Path("IPTV-Playlist.m3u")
ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
PRIMARY = {
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International",
    "Documentaries", "Kids", "Religious",
}
ORDER = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International",
    "Documentaries", "Kids", "Religious", "Backup", "New Channels",
    "New Backups", "Review",
]


def parse_records(text: str):
    preamble, records, current = [], [], None
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            if current is not None:
                records.append(current)
            current = [line]
        elif current is None:
            preamble.append(line)
        else:
            current.append(line)
    if current is not None:
        records.append(current)
    return preamble, records


def metadata(record):
    return dict(ATTR.findall(record[0]))


def stream_url(record):
    return next((line.strip() for line in record[1:]
                 if line.strip().lower().startswith(("http://", "https://"))), "")


QUALITY_ID_SUFFIX = re.compile(
    r"@(?:SD|HD|FHD|UHD|4K|8K|360P|480P|576P|720P|1080P|1440P|2160P)$",
    re.IGNORECASE,
)


def canonical_identity(value: str) -> str:
    return QUALITY_ID_SUFFIX.sub("", value.strip()).casefold()


def identity(record):
    a = metadata(record)
    return {
        canonical_identity(v)
        for v in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if v.strip()
    }


def replace_group(info: str, group: str, number: str | None = None) -> str:
    info = re.sub(r'\s+group-title="[^"]*"', f' group-title="{group}"', info, count=1)
    if number is None:
        info = re.sub(r'\s+tvg-chno="[^"]*"', "", info)
    elif re.search(r'\btvg-chno="[^"]*"', info):
        info = re.sub(r'\btvg-chno="[^"]*"', f' tvg-chno="{number}"', info, count=1)
    else:
        info = info.replace("#EXTINF:-1", f'#EXTINF:-1 tvg-chno="{number}"', 1)
    return info


def probe(url: str, timeout: int = 12) -> bool:
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0 BDIX-IPTV-maintenance/1.0", "Range": "bytes=0-4095"})
        with urlopen(req, timeout=timeout) as response:
            if response.status < 200 or response.status >= 300:
                return False
            sample = response.read(4096)
            ctype = response.headers.get("Content-Type", "").lower()
            return b"#EXTM3U" in sample[:1024] or sample[:1] == b"G" or (
                sample[:1] == b"\x47" and ("mpeg" in ctype or "octet-stream" in ctype)
            )
    except Exception:
        return False


def local_logo_verified(info: str) -> bool:
    logo = metadata([info]).get("tvg-logo", "").strip()
    if not logo:
        return False
    name = logo.rsplit("/", 1)[-1].split("?", 1)[0]
    return bool(name and (Path("logos") / name).is_file())


def is_authorized_promotion(info: str, url: str, target_group: str) -> bool:
    """Expose the promotion writer's exact URL/name allowlist to final validation."""
    return authorized_backup_migration_target(info, url) == str(target_group or "").strip()


def serialize(preamble, records):
    return "\n".join(preamble + [line for record in records for line in record]).rstrip() + "\n"


def promote(text: str, probe_fn=probe):
    preamble, records = parse_records(text)
    candidates = []
    used_numbers = {
        int(value)
        for row in records
        if metadata(row).get("group-title", "").strip() in PRIMARY
        for value in [metadata(row).get("tvg-chno", "").strip()]
        if value.isdigit()
    }
    next_number = max(used_numbers, default=0) + 1
    claimed_candidate_ids = set()
    claimed_primary_indices = set()

    for i, row in enumerate(records):
        a = metadata(row)
        if a.get("group-title", "").strip() != "Backup":
            continue
        url = stream_url(row)
        target = authorized_backup_migration_target(row[0], url)
        if target not in PRIMARY or not url:
            continue
        ids = identity(row)
        if not ids or ids & claimed_candidate_ids:
            continue
        if not local_logo_verified(row[0]) or not probe_fn(url):
            continue
        matches = [
            j for j, other in enumerate(records)
            if j != i
            and metadata(other).get("group-title", "").strip() in PRIMARY
            and bool(ids & identity(other))
        ]
        if len(matches) > 1 or (matches and matches[0] in claimed_primary_indices):
            continue
        if matches:
            old = records[matches[0]]
            if metadata(old).get("group-title", "").strip() != target:
                continue
            old_number = metadata(old).get("tvg-chno", "").strip()
            if not old_number.isdigit():
                continue
            number = old_number
        else:
            while next_number in used_numbers:
                next_number += 1
            number = str(next_number)
            used_numbers.add(next_number)
            next_number += 1
        candidates.append((i, matches[0] if matches else None, target, number))
        claimed_candidate_ids.update(ids)
        if matches:
            claimed_primary_indices.add(matches[0])

    if not candidates:
        return text, []
    # Rebuild in canonical group blocks; retain all non-migrated row data.
    promoted = []
    remove = set()
    for i, old_i, target, number in candidates:
        row = list(records[i])
        row[0] = replace_group(row[0], target, number)
        promoted.append((target, row))
        remove.add(i)
        if old_i is not None:
            old = list(records[old_i])
            old[0] = replace_group(old[0], "Backup", None)
            records[old_i] = old
    kept = [row for i, row in enumerate(records) if i not in remove]
    buckets = {g: [] for g in ORDER}
    for row in kept:
        group = metadata(row).get("group-title", "").strip()
        buckets.setdefault(group, []).append(row)
    for group, row in promoted:
        buckets.setdefault(group, []).append(row)
    rebuilt = []
    for group in ORDER:
        bucket = buckets.pop(group, [])
        if group in PRIMARY:
            bucket.sort(key=lambda row: metadata(row).get("tvg-name", "").casefold())
        rebuilt.extend(bucket)
    for group in sorted(buckets):
        rebuilt.extend(buckets[group])
    return serialize(preamble, rebuilt), [
        {"name": metadata(records[i]).get("tvg-name", ""), "target": target, "url": stream_url(records[i])}
        for i, _, target, _ in candidates
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="write verified promotions to the playlist")
    args = parser.parse_args()
    original = PLAYLIST.read_text(encoding="utf-8-sig")
    updated, promoted = promote(original)
    for item in promoted:
        print(f"VERIFIED PROMOTION: {item['name']} -> {item['target']}")
    if args.apply and promoted:
        PLAYLIST.write_text(updated, encoding="utf-8")
    print(f"Verified Backup promotions: {len(promoted)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
