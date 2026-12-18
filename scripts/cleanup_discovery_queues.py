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
from restore_protected_review import attrs, display_name, is_authorized_removal, url_of


MANUAL_REVIEW_GROUPS = {"review", "new channels", "new backups", "new backup"}


def purge_authorized_nonqueue_removals(text: str) -> tuple[str, list[str]]:
    """Remove only exact owner-authorized removals outside manual discovery queues."""
    lines = text.replace("\\r", "").splitlines()
    first = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), len(lines))
    prefix = lines[:first]
    blocks = []
    if first < len(lines):
        start = first
        for index in range(first + 1, len(lines)):
            if lines[index].startswith("#EXTINF:"):
                blocks.append(lines[start:index])
                start = index
        blocks.append(lines[start:])

    kept, removed = [], []
    for block in blocks:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        group = attrs(info).get("group-title", "").strip().casefold() if info else ""
        if info and group not in MANUAL_REVIEW_GROUPS and is_authorized_removal(info, url_of(block)):
            removed.append(display_name(info) or "(unnamed)")
        else:
            kept.extend(block)
    return "\\n".join(prefix + kept).rstrip() + "\\n", removed


def clean_existing_queue_rows(path: str | Path) -> list[str]:
    playlist = Path(path)
    if not playlist.is_file():
        raise SystemExit(f"{playlist}: playlist not found; refusing discovery cleanup.")
    original = playlist.read_text(encoding="utf-8-sig")
    without_authorized, owner_removed = purge_authorized_nonqueue_removals(original)
    cleaned, queue_removed = purge_forbidden_existing_queue_rows(without_authorized)
    removed = owner_removed + queue_removed
    if cleaned != original:
        playlist.write_text(cleaned, encoding="utf-8")
    print(
        "Discovery preflight: removed "
        f"{len(owner_removed)} exact owner-authorized permanent-removal row(s) from non-queue groups and "
        f"{len(queue_removed)} prohibited, out-of-scope or mismatched legacy discovery-queue row(s) "
        "before baseline snapshot."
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
