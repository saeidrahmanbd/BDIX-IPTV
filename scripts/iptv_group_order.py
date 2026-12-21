#!/usr/bin/env python3
"""Permanent, independent group-order contract for IPTV-Playlist.m3u."""
import json
import re
import sys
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
    unexpected = [group for group in groups_seen if group not in expected]
    if unexpected:
        raise SystemExit("Unexpected IPTV group(s); update contract only after approval: " + ", ".join(unexpected))
    expected_present = [group for group in expected if group in set(groups_seen)]
    if groups_seen != expected_present:
        raise SystemExit(
            "IPTV permanent group order changed; publication blocked. "
            f"Expected populated groups in contract order: {expected_present}; found: {groups_seen}"
        )
    return True


def validate_text(text):
    expected = load_order()
    if extract_registry(text) != expected:
        raise SystemExit("IPTV Playlist Studio registry changed title/order; publication blocked.")
    validate_order(extract_groups(text))
    return True


def normalize_text(text):
    """Merge split group blocks into the permanent order without changing row data."""
    expected = load_order()
    if extract_registry(text) != expected:
        raise SystemExit("IPTV Playlist Studio registry changed title/order; normalization blocked.")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    first_entry = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), None)
    if first_entry is None:
        raise SystemExit("IPTV playlist contains no EXTINF entries; normalization blocked.")
    prefix, blocks, current = lines[:first_entry], [], None
    for line in lines[first_entry:]:
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
    if current is not None:
        blocks.append(current)
    rank = {group: index for index, group in enumerate(expected)}
    ranked = []
    for index, block in enumerate(blocks):
        match = re.search(r'group-title="([^"]*)"', block[0])
        group = match.group(1).strip() if match else ""
        if not group:
            raise SystemExit("IPTV entry is missing group-title; normalization blocked.")
        if group not in rank:
            raise SystemExit("Unexpected IPTV group; normalization blocked: " + group)
        ranked.append((rank[group], index, block))
    ranked.sort(key=lambda item: (item[0], item[1]))
    normalized = "\n".join(prefix + [line for _, _, block in ranked for line in block]).rstrip() + "\n"
    validate_text(normalized)
    return normalized


def normalize_playlist(path=None):
    path = Path(path) if path else PLAYLIST
    original = path.read_text(encoding="utf-8-sig")
    normalized = normalize_text(original)
    if normalized != original:
        path.write_text(normalized, encoding="utf-8")
    return normalized != original


def validate_playlist(path=None):
    path = Path(path) if path else PLAYLIST
    return validate_text(path.read_text(encoding="utf-8"))


def validate_transition(before_text, after_text):
    """Ensure discovery preserves its baseline registry and populated group order."""
    before_registry = extract_registry(before_text)
    after_registry = extract_registry(after_text)
    if before_registry != after_registry:
        raise SystemExit("IPTV discovery changed the Playlist Studio category registry.")
    after_groups = extract_groups(after_text)
    expected_present = [group for group in after_registry if group in set(after_groups)]
    if after_groups != expected_present:
        raise SystemExit("IPTV discovery changed the populated group order.")
    return True


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--normalize"):
        raise SystemExit("Usage: iptv_group_order.py [--normalize]")
    if len(sys.argv) == 2:
        changed = normalize_playlist()
        print("IPTV group blocks normalized." if changed else "IPTV group blocks already canonical.")
    validate_playlist()
    print("IPTV permanent group order and Playlist Studio registry: PASS")


if __name__ == "__main__":
    main()
