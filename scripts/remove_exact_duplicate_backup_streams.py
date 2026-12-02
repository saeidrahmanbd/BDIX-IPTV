#!/usr/bin/env python3
"""Remove only Backup rows that repeat an identical primary stream URL and channel ID.

A matching primary row retains the stream URL, so this removes a redundant copy,
not a unique stream or an alternative backup route. Distinct Backup URLs and
ambiguous/mismatched identities are preserved.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

from stream_url_identity import stream_url_key

ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
PRIMARY_GROUPS = {
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "International",
    "Documentary & Wildlife", "Kids", "Religious", "Sports",
}


@dataclass
class Block:
    lines: list[str]
    info: str = ""
    url: str = ""
    group: str = ""
    name: str = ""
    ids: set[str] | None = None


def parse_blocks(text: str) -> tuple[list[str], list[Block]]:
    lines = text.splitlines(keepends=True)
    preamble: list[str] = []
    blocks: list[Block] = []
    current: Block | None = None
    for line in lines:
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = Block(lines=[line], info=line.rstrip("\r\n"))
            continue
        if current is None:
            preamble.append(line)
        else:
            current.lines.append(line)
    if current is not None:
        blocks.append(current)
    for block in blocks:
        metadata = dict(ATTR.findall(block.info))
        block.group = metadata.get("group-title", "").strip()
        block.name = metadata.get("tvg-name") or block.info.rsplit(",", 1)[-1].strip()
        block.ids = {
            value.strip().casefold()
            for value in (metadata.get("tvg-id", ""), metadata.get("channel-id", ""))
            if value.strip()
        }
        block.url = next(
            (line.strip() for line in block.lines[1:] if line.strip().lower().startswith(("http://", "https://"))),
            "",
        )
    return preamble, blocks


def cleanup(text: str) -> tuple[str, list[str]]:
    preamble, blocks = parse_blocks(text)
    primary_keys = {
        (stream_url_key(block.url), identity)
        for block in blocks
        if block.group in PRIMARY_GROUPS and block.url and block.ids
        for identity in block.ids
    }
    removed: list[str] = []
    kept: list[Block] = []
    for block in blocks:
        duplicate_primary = (
            block.group == "Backup"
            and bool(block.url)
            and bool(block.ids)
            and any((stream_url_key(block.url), identity) in primary_keys for identity in block.ids)
        )
        if duplicate_primary:
            removed.append(block.name)
        else:
            kept.append(block)

    before_url_keys = {
        stream_url_key(block.url) for block in blocks if block.url
    }
    after_url_keys = {
        stream_url_key(block.url) for block in kept if block.url
    }
    if before_url_keys != after_url_keys:
        raise ValueError("Duplicate Backup cleanup removed a URL not retained by a primary row.")

    before_primary = [
        block.lines for block in blocks if block.group in PRIMARY_GROUPS
    ]
    after_primary = [
        block.lines for block in kept if block.group in PRIMARY_GROUPS
    ]
    if before_primary != after_primary:
        raise ValueError("Duplicate Backup cleanup modified or reordered primary rows.")

    result = "".join(preamble + [line for block in kept for line in block.lines])
    return result, removed


def main(argv: list[str]) -> int:
    path = Path(argv[1] if len(argv) > 1 else "IPTV-Playlist.m3u")
    if len(argv) > 2:
        raise SystemExit("Usage: remove_exact_duplicate_backup_streams.py [PLAYLIST]")
    if not path.is_file():
        raise SystemExit(f"Playlist not found: {path}")
    original = path.read_text(encoding="utf-8-sig")
    cleaned, removed = cleanup(original)
    if cleaned != original:
        path.write_text(cleaned, encoding="utf-8", newline="")
    if removed:
        print(f"Removed {len(removed)} exact duplicate Backup row(s): " + "; ".join(removed))
    else:
        print("No exact duplicate Backup rows found.")
    print("Unique stream URL inventory and all primary rows remain unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
