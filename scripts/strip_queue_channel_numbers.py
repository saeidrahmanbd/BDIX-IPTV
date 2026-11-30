#!/usr/bin/env python3
"""Remove channel numbers from protected queues without changing primary rows or stream URLs.

Primary channel numbers, group assignments, row order, and every stream URL are
left untouched. Only Backup, Review, and discovery-queue tvg-chno attributes
are removed, matching the owner's Xtream visibility and numbering policy.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

QUEUE_GROUPS = {"backup", "review", "not playing", "new channels", "new backups", "new backup"}
ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


def attributes(info: str) -> dict[str, str]:
    return dict(ATTR.findall(info))


def stream_urls(text: str) -> list[str]:
    return [
        line.strip()
        for line in text.replace("\r", "").splitlines()
        if line.strip().startswith(("http://", "https://"))
    ]


def normalize(text: str) -> tuple[str, int]:
    newline = "\r\n" if "\r\n" in text else "\n"
    had_final_newline = text.endswith(("\n", "\r"))
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    output = []
    changed = 0
    source_lines = normalized.split("\n")
    if had_final_newline and source_lines and source_lines[-1] == "":
        source_lines.pop()
    for line in source_lines:
        if not line.startswith("#EXTINF:"):
            output.append(line)
            continue
        group = attributes(line).get("group-title", "").strip().casefold()
        if group in QUEUE_GROUPS and re.search(r'\s+tvg-chno="[^"]*"', line):
            line = re.sub(r'\s+tvg-chno="[^"]*"', "", line)
            changed += 1
        output.append(line)
    result = newline.join(output)
    if had_final_newline:
        result += newline
    if stream_urls(text) != stream_urls(result):
        raise ValueError("Queue-number cleanup changed the stream URL inventory or order.")
    return result, changed


def main(argv: list[str]) -> int:
    path = Path(argv[1] if len(argv) > 1 else "IPTV-Playlist.m3u")
    if len(argv) > 2:
        raise SystemExit("Usage: strip_queue_channel_numbers.py [PLAYLIST]")
    if not path.is_file():
        raise SystemExit(f"Playlist not found: {path}")
    before = path.read_text(encoding="utf-8-sig")
    after, changed = normalize(before)
    if after != before:
        path.write_text(after, encoding="utf-8", newline="")
    print(f"Queue channel-number cleanup: {changed} row(s) unnumbered; primary rows and stream URLs unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
