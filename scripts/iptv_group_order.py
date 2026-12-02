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


def extract_registry(text):
    lines = [line for line in text.splitlines() if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(lines) != 1:
        raise SystemExit(f"Expected exactly one IPTV Playlist Studio category registry; found {len(lines)}.")
    try:
        registry = json.loads(lines[0].split(":", 1)[1])
    except (ValueError, IndexError) as exc:
        raise SystemExit(f"Invalid IPTV category registry JSON: {exc}")
    if not isinstance(registry, list):
        raise SystemExit("IPTV category registry must be a list.")
    return registry


def extract_groups(text):
    seen = []
    for line in text.splitlines():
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
        raise SystemExit(f"IPTV permanent group order changed; publication blocked. Expected: {expected}; found: {groups_seen}")
    return True


def validate_text(text):
    expected = load_order()
    if extract_registry(text) != expected:
        raise SystemExit("IPTV Playlist Studio registry changed title/order; publication blocked.")
    validate_order(extract_groups(text))
    return True


def validate_playlist(path=None):
    path = Path(path) if path else PLAYLIST
    return validate_text(path.read_text(encoding="utf-8"))


def validate_transition(before_text, after_text):
    validate_text(before_text)
    validate_text(after_text)
    return True


def main():
    validate_playlist()
    print("IPTV permanent group order and Playlist Studio registry: PASS")


if __name__ == "__main__":
    main()
