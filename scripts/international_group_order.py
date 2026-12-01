"""Permanent group-order contract for International-Playlist.m3u.

This contract is intentionally independent of IPTV-Playlist.m3u.
Existing groups and titles are immutable; newly approved groups are appended.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "config" / "international-group-order.json"


def load_order():
    data = json.loads(CONTRACT.read_text(encoding="utf-8"))
    if data.get("playlist") != "International-Playlist.m3u":
        raise SystemExit("International group-order contract targets the wrong playlist.")
    groups = data.get("groups")
    if not isinstance(groups, list) or not groups or len(groups) != len(set(groups)):
        raise SystemExit("Invalid permanent International group-order contract.")
    return groups


def merge_order(present_groups):
    baseline = load_order()
    additions = sorted(set(present_groups) - set(baseline), key=str.casefold)
    return baseline + additions


def validate_order(registry, groups_seen):
    baseline = load_order()
    if registry[:len(baseline)] != baseline:
        raise SystemExit("International group registry changed a permanent title/order; publication blocked.")
    if len(registry) != len(set(registry)):
        raise SystemExit("International group registry contains duplicate titles.")
    missing = [group for group in groups_seen if group not in registry]
    if missing:
        raise SystemExit("International playlist contains groups missing from its registry: " + ", ".join(missing))
    expected_present = [group for group in registry if group in set(groups_seen)]
    if groups_seen != expected_present:
        raise SystemExit("International playlist group sequence does not match its own registry.")
    return True
