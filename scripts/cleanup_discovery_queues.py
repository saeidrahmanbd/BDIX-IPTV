#!/usr/bin/env python3
"""Apply the discovery-queue policy cleanup before the protected run baseline is captured.

This is deliberately separate from discovery: removed legacy queue rows must be
excluded from the run's baseline so the later probe guard can still guarantee
that every remaining pre-existing playlist row is preserved byte-for-byte.
"""
from __future__ import annotations

import sys
from pathlib import Path

from discover_bd_in_new_queues import purge_forbidden_existing_queue_rows


def clean_existing_queue_rows(path: str | Path) -> list[str]:
    playlist = Path(path)
    if not playlist.is_file():
        raise SystemExit(f"{playlist}: playlist not found; refusing discovery cleanup.")
    original = playlist.read_text(encoding="utf-8-sig")
    cleaned, removed = purge_forbidden_existing_queue_rows(original)
    if cleaned != original:
        playlist.write_text(cleaned, encoding="utf-8")
    print(
        f"Discovery queue preflight: removed {len(removed)} prohibited, "
        "out-of-scope or mismatched legacy queue row(s) before baseline snapshot."
    )
    for name in removed:
        print(f" - removed: {name}")
    return removed


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: cleanup_discovery_queues.py <playlist.m3u>")
    clean_existing_queue_rows(sys.argv[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
