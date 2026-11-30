#!/usr/bin/env python3
"""Enforce playlist attribution and the Bangladesh-local update date."""
from datetime import datetime
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

BASE_BLOCK = (
    "#=================================",
    "# Developed by: SAEID RAHMAN",
    "# Facebook: https://www.facebook.com/saeid.rahman.sr",
    "# Email: saeidrahman.mkt@gmail.com",
    "#=================================",
)
IPTV_BLOCK_PREFIX = (
    "#=================================",
    "# Playlist Name: IPTV-Playlist",
    "# Developed by: SAEID RAHMAN",
    "# Facebook: https://www.facebook.com/saeid.rahman.sr",
    "# Email: saeidrahman.mkt@gmail.com",
)
BD_TZ = ZoneInfo("Asia/Dhaka")


def expected_block(path: Path) -> tuple[str, ...]:
    if path.name == "IPTV-Playlist.m3u":
        updated = datetime.now(BD_TZ).strftime("%d-%m-%Y")
        return IPTV_BLOCK_PREFIX + (f"# Last Updated: {updated} (BD Time)", BASE_BLOCK[-1])
    return BASE_BLOCK


def enforce(path: Path) -> bool:
    if not path.is_file():
        raise SystemExit(f"{path}: playlist not found")
    old = path.read_text(encoding="utf-8-sig").replace("\\r", "")
    lines = old.splitlines()
    if not lines or not lines[0].startswith("#EXTM3U"):
        raise SystemExit(f"{path}: missing #EXTM3U first line; refusing to rewrite.")

    block = expected_block(path)
    # Remove legacy and current variants before inserting one canonical block.
    i = 1
    while i < len(lines):
        if tuple(lines[i:i + len(BASE_BLOCK)]) == BASE_BLOCK:
            del lines[i:i + len(BASE_BLOCK)]
            continue
        if path.name == "IPTV-Playlist.m3u" and tuple(lines[i:i + len(IPTV_BLOCK_PREFIX)]) == IPTV_BLOCK_PREFIX:
            end = i + len(IPTV_BLOCK_PREFIX)
            if end < len(lines) and lines[end].startswith("# Last Updated: "):
                end += 1
            if end < len(lines) and lines[end] == BASE_BLOCK[-1]:
                end += 1
            del lines[i:end]
            continue
        i += 1

    lines[1:1] = list(block)
    content = "\\n".join(lines).rstrip("\\n") + "\\n"
    if old != content:
        path.write_text(content, encoding="utf-8")
        print(f"{path}: refreshed attribution block" + (" and Bangladesh-local date." if path.name == "IPTV-Playlist.m3u" else "."))
    else:
        print(f"{path}: attribution block verified.")

    check = path.read_text(encoding="utf-8").splitlines()
    if tuple(check[1:1 + len(block)]) != block or sum(line == block[1] for line in check) != 1:
        raise SystemExit(f"{path}: attribution verification failed.")
    return True


if __name__ == "__main__":
    paths = sys.argv[1:] or ["IPTV-Playlist.m3u"]
    for name in paths:
        enforce(Path(name))
