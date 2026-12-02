#!/usr/bin/env python3
"""Permanent, independent group-order contract for IPTV-Playlist.m3u."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "config" / "iptv-group-order.json"
PLAYLIST = ROOT / "IPTV-Playlist.m3u"


def load_order():
    data = json.loads(CONTRACT.read_text(encoding="utf-8"))
    if data.get("playlist") != "IPTV-Playlist.m3u":
        raise SystemExit("IPTV group-order contract targets the wrong playlist.")
    groups = data.get("groups")
    if not isinstance(groups, list) or not groups or len(groups) != len(set(groups)):
        raise SystemExit("Invalid permanent IPTV group-order contract.")
    return groups


def extract_groups(text):
    seen = []
    for line in text.replace("\\r", "").splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        match = re.search(r'group-title="([^"]*)"', line)
        group = match.group(1).strip() if match else ""
        if not group:
            raise SystemExit("IPTV entry is missing group-title; publication blocked.")
        if not seen or seen[-1] != group:
            if group in seen:
                raise SystemExit(f"IPTV group is split across playlist rows: {group}")
            seen.append(group)
    return seen


def validate_order(groups_seen):
    expected = load_order()
    if groups_seen != expected:
        missing = [group for group in expected if group not in groups_seen]
        unexpected = [group for group in groups_seen if group not in expected]
        if missing:
            raise SystemExit("IPTV permanent group(s) missing/renamed: " + ", ".join(missing))
        if unexpected:
            raise SystemExit("Unexpected IPTV group(s); update contract only after approval: " + ", ".join(unexpected))
        raise SystemExit(
            "IPTV permanent group order changed; publication blocked. "
            f"Expected: {expected}; found: {groups_seen}"
        )
    return True


def validate_playlist(path=None):
    path = Path(path) if path else PLAYLIST
    return validate_order(extract_groups(path.read_text(encoding="utf-8")))


def validate_transition(before_text, after_text):
    validate_order(extract_groups(before_text))
    validate_order(extract_groups(after_text))
    return True


def main():
    validate_playlist()
    print("IPTV permanent group order: PASS")


if __name__ == "__main__":
    main()
