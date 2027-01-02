#!/usr/bin/env python3
"""Alphabetize IPTV channels within approved groups and assign contiguous primary numbers.

Backup, Review, New Channels and New Backups remain unnumbered. Legacy Not Playing
rows are normalized to Review; stream URLs are never rewritten.
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path

CATEGORY_ORDER = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International", "Documentaries",
    "Kids", "Religious", "Backup", "New Channels", "New Backups", "Review",
]
CATEGORY_RANK = {name: index for index, name in enumerate(CATEGORY_ORDER)}
REVIEW_GROUPS = {"Backup", "Review", "Not Playing", "New Channels", "New Backups", "New Backup", "Adult"}
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


def attrs(info: str) -> dict[str, str]:
    return dict(ATTR_RE.findall(info))


def natural_key(value: str):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold().strip()
    value = re.sub(r"\s+(?=\d)", "", value)
    return tuple((0, int(part)) if part.isdigit() else (1, part) for part in re.split(r"(\d+)", value) if part)


def display_name(record: list[str]) -> str:
    metadata = attrs(record[0])
    return metadata.get("tvg-name", "").strip() or record[0].rsplit(",", 1)[-1].strip()


def stream_url(record: list[str]) -> str:
    return next((line.strip() for line in record[1:] if line.strip().startswith(("http://", "https://"))), "")


def set_channel_number(info: str, number: int) -> str:
    replacement = f'tvg-chno="{number}"'
    if re.search(r'\s+tvg-chno="[^"]*"', info):
        return re.sub(r'\s+tvg-chno="[^"]*"', " " + replacement, info, count=1)
    match = re.search(r'\s+group-title="', info)
    if match:
        return info[:match.start()] + " " + replacement + info[match.start():]
    comma = info.find(",")
    if comma >= 0:
        return info[:comma] + " " + replacement + info[comma:]
    raise ValueError(f"Cannot insert tvg-chno into malformed EXTINF: {info[:120]}")



def fill_missing_primary_numbers_preserving_order(text: str) -> tuple[str, int]:
    """Fill blank primary numbers after the current maximum without changing owner numbers or row order.

    Backup, Review, discovery queues and Adult rows remain unnumbered. Existing
    numbers, EXTINF order, group membership and stream URLs are immutable.
    """
    newline = "\r\n" if "\r\n" in text else "\n"
    had_final_newline = text.endswith(("\n", "\r"))
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    preamble, records = parse_records(normalized)

    used: set[int] = set()
    for record in records:
        metadata = attrs(record[0])
        group = metadata.get("group-title", "").strip()
        raw_number = metadata.get("tvg-chno", "").strip()
        if group in REVIEW_GROUPS or not raw_number:
            continue
        if raw_number.isdigit() and int(raw_number) > 0:
            used.add(int(raw_number))

    next_number = max(used, default=0) + 1
    assigned = 0
    original_urls = url_inventory(records)
    original_numbers = [
        attrs(record[0]).get("tvg-chno", "").strip()
        for record in records
    ]

    for record in records:
        metadata = attrs(record[0])
        group = metadata.get("group-title", "").strip()
        if group in REVIEW_GROUPS or metadata.get("tvg-chno", "").strip():
            continue
        while next_number in used:
            next_number += 1
        record[0] = set_channel_number(record[0], next_number)
        used.add(next_number)
        next_number += 1
        assigned += 1

    for index, record in enumerate(records):
        before = original_numbers[index]
        after = attrs(record[0]).get("tvg-chno", "").strip()
        if before and before != after:
            raise ValueError("Existing owner-assigned channel number changed.")
        # Legacy owner-assigned numbers in protected queues are immutable.
        # Reject only a number newly introduced by this function; do not fail
        # maintenance merely because an existing Backup/Review row is numbered.
        if (
            attrs(record[0]).get("group-title", "").strip() in REVIEW_GROUPS
            and after
            and not before
        ):
            raise ValueError("A protected queue row received a new channel number.")

    if sorted(url_inventory(records)) != sorted(original_urls):
        raise ValueError("Stream URL inventory changed while filling blank channel numbers.")

    result = newline.join(preamble + [line for record in records for line in record])
    if had_final_newline:
        result += newline
    return result, assigned


def parse_records(text: str):
    lines = text.splitlines()
    preamble: list[str] = []
    records: list[list[str]] = []
    current: list[str] | None = None
    for line in lines:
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


def url_inventory(records: list[list[str]]) -> list[str]:
    return [url for url in (stream_url(record) for record in records) if url]


def normalize_playlist_text(text: str) -> tuple[str, int]:
    newline = "\r\n" if "\r\n" in text else "\n"
    had_final_newline = text.endswith(("\n", "\r"))
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    preamble, records = parse_records(normalized)
    # Keep Playlist Studio's registry aligned with the owner's approved category order.
    registry_prefix = "#PLAYLIST-STUDIO-CATEGORIES:"
    registry_positions = [i for i, line in enumerate(preamble) if line.startswith(registry_prefix)]
    if len(registry_positions) > 1:
        raise ValueError("Multiple category registries; refusing ambiguous rewrite.")
    registry_line = registry_prefix + json.dumps(CATEGORY_ORDER, ensure_ascii=False)
    if registry_positions:
        preamble[registry_positions[0]] = registry_line
    else:
        header_index = next((i + 1 for i, line in enumerate(preamble) if line.startswith("#EXTM3U")), len(preamble))
        preamble.insert(header_index, registry_line)
    original_urls = url_inventory(records)
    for record in records:
        if attrs(record[0]).get("group-title", "").strip() == "Not Playing":
            record[0] = re.sub(r'group-title="Not Playing"', 'group-title="Review"', record[0], count=1)
    grouped: dict[str, list[list[str]]] = {}
    for record in records:
        group = attrs(record[0]).get("group-title", "").strip()
        if group not in CATEGORY_RANK:
            raise ValueError(f"Unknown IPTV category; refusing to reorder: {group!r}")
        if group in REVIEW_GROUPS:
            record[0] = re.sub(r'\s+tvg-chno="[^"]*"', "", record[0], count=1)
        grouped.setdefault(group, []).append(record)

    # Alphabetize within each approved category and assign contiguous primary
    # channel numbers in final display order. Protected queues stay unnumbered.
    ordered: list[list[str]] = []
    next_number = 1
    for group in CATEGORY_ORDER:
        rows = grouped.get(group, [])
        rows.sort(key=lambda record: (
            natural_key(display_name(record)),
            attrs(record[0]).get("tvg-id", "").casefold(),
            stream_url(record).casefold(),
        ))
        if group not in REVIEW_GROUPS:
            for record in rows:
                record[0] = set_channel_number(record[0], next_number)
                next_number += 1
        ordered.extend(rows)
    if sorted(url_inventory(ordered)) != sorted(original_urls):
        raise ValueError("Stream URL inventory changed during primary ordering/numbering.")
    result = newline.join(preamble + [line for record in ordered for line in record])
    if had_final_newline:
        result += newline
    return result, next_number - 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("playlist", nargs="?", default="IPTV-Playlist.m3u")
    parser.add_argument("--check", action="store_true", help="fail if the playlist is not already canonical")
    parser.add_argument(
        "--fill-missing-only",
        action="store_true",
        help="fill blank primary channel numbers after the current maximum without changing existing values, order, groups or URLs",
    )
    args = parser.parse_args()
    if args.check and args.fill_missing_only:
        parser.error("--check cannot be combined with --fill-missing-only")
    path = Path(args.playlist)
    if not path.is_file():
        raise SystemExit(f"Playlist not found: {path}")
    before = path.read_text(encoding="utf-8-sig")
    if args.fill_missing_only:
        after, count = fill_missing_primary_numbers_preserving_order(before)
        if after != before:
            path.write_text(after, encoding="utf-8", newline="")
        print(
            f"Blank primary channel numbers filled: {count}; "
            "existing assigned numbers, row order, groups and stream URLs preserved."
        )
        return 0
    after, count = normalize_playlist_text(before)
    if args.check:
        if after != before:
            raise SystemExit("Category registry, alphabetical group order, or contiguous channel numbering is not canonical.")
        print(f"OK: {count} active channels are alphabetized and contiguously numbered.")
        return 0
    if after != before:
        path.write_text(after, encoding="utf-8", newline="")
        print(f"Alphabetized {count} active channels and assigned contiguous primary numbers; all stream URLs were preserved.")
    else:
        print(f"No changes needed: {count} active channels are already canonical.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
