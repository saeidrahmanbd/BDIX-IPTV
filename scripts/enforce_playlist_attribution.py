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
PLAYLIST_NAMES = {
    "IPTV-Playlist.m3u": "IPTV-Playlist",
    "International-Playlist.m3u": "International-Playlist",
}
BD_TZ = ZoneInfo("Asia/Dhaka")


def expected_block(path: Path) -> tuple[str, ...]:
    if path.name in PLAYLIST_NAMES:
        updated = datetime.now(BD_TZ).strftime("%d-%m-%Y")
        return (
            "#=================================",
            f"# Playlist Name: {PLAYLIST_NAMES[path.name]}",
            "# Developed by: SAEID RAHMAN",
            "# Facebook: https://www.facebook.com/saeid.rahman.sr",
            "# Email: saeidrahman.mkt@gmail.com",
            f"# Last Updated: {updated} (BD Time)",
            "#=================================",
        )
    return BASE_BLOCK


def enforce(path: Path) -> bool:
    if not path.is_file():
        raise SystemExit(f"{path}: playlist not found")
    old = path.read_text(encoding="utf-8-sig").replace("\r", "")
    lines = old.splitlines()
    if not lines or not lines[0].startswith("#EXTM3U"):
        raise SystemExit(f"{path}: missing #EXTM3U first line; refusing to rewrite.")

    block = expected_block(path)
    i = 1
    while i < len(lines):
        if tuple(lines[i:i + len(BASE_BLOCK)]) == BASE_BLOCK:
            del lines[i:i + len(BASE_BLOCK)]
            continue
        # Remove any prior dated heading for either playlist before inserting
        # the canonical heading for this filename.
        if path.name in PLAYLIST_NAMES and lines[i] == "#=================================":
            if i + 1 < len(lines) and lines[i + 1].startswith("# Playlist Name:"):
                end = i + 1
                while end < len(lines) and lines[end] != "#=================================":
                    end += 1
                if end < len(lines):
                    del lines[i:end + 1]
                    continue
        i += 1

    lines[1:1] = list(block)
    content = "\n".join(lines).rstrip("\n") + "\n"
    if old != content:
        path.write_text(content, encoding="utf-8")
        print(f"{path}: refreshed attribution block and Bangladesh-local date.")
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
