"""Permanent group-order contract for International-Playlist.m3u.

This contract is intentionally independent of IPTV-Playlist.m3u.
Existing groups and titles are immutable; newly approved groups are appended.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "config" / "international-group-order.json"
FORBIDDEN_GROUPS = {"new channels", "new backups", "new backup"}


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
    present = {str(group).strip() for group in present_groups if str(group).strip()}
    forbidden = sorted(group for group in present if group.casefold() in FORBIDDEN_GROUPS)
    if forbidden:
        raise SystemExit("Obsolete International discovery queue group(s) are forbidden: " + ", ".join(forbidden))
    additions = sorted(present - set(baseline), key=str.casefold)
    return baseline + additions


def extract_registry(text):
    lines = text.replace("\r", "").splitlines()
    matches = [line.split(":", 1)[1] for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(matches) != 1:
        raise SystemExit(f"Expected one International category registry; found {len(matches)}.")
    registry = json.loads(matches[0])
    if not isinstance(registry, list):
        raise SystemExit("International category registry must be a list.")
    groups_seen = []
    import re
    for line in lines:
        if line.startswith("#EXTINF:"):
            match = re.search(r'group-title="([^"]*)"', line)
            group = match.group(1).strip() if match else ""
            if group and (not groups_seen or groups_seen[-1] != group):
                if group in groups_seen:
                    raise SystemExit(f"International group is split across playlist rows: {group}")
                groups_seen.append(group)
    return registry, groups_seen


def extract_registry_from_rows(text):
    groups_seen = []
    import re
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            match = re.search(r'group-title="([^"]*)"', line)
            group = match.group(1).strip() if match else ""
            if group and (not groups_seen or groups_seen[-1] != group):
                if group in groups_seen:
                    raise SystemExit(f"International group is split across playlist rows: {group}")
                groups_seen.append(group)
    return None, groups_seen


def validate_transition(before_text, after_text):
    before_has_registry = "#PLAYLIST-STUDIO-CATEGORIES:" in before_text
    after_has_registry = "#PLAYLIST-STUDIO-CATEGORIES:" in after_text
    if before_has_registry != after_has_registry:
        raise SystemExit("Candidate added or removed the International category registry.")
    if not before_has_registry:
        # Minimal synthetic fixtures used by isolated engine tests have no Studio
        # registry. Still enforce preservation of every existing group and order.
        _, before_seen = extract_registry_from_rows(before_text)
        _, after_seen = extract_registry_from_rows(after_text)
        cursor = iter(after_seen)
        if not all(any(candidate == group for candidate in cursor) for group in before_seen):
            raise SystemExit("Candidate removed or reordered an existing International group.")
        return True
    before_registry, before_seen = extract_registry(before_text)
    after_registry, after_seen = extract_registry(after_text)
    validate_order(before_registry, before_seen)
    validate_order(after_registry, after_seen)
    baseline = load_order()
    if after_registry[:len(baseline)] != baseline:
        raise SystemExit("Candidate changed permanent International groups.")
    return True


def validate_playlist(path=None):
    """Validate the published International playlist against its own contract."""
    path = Path(path) if path else ROOT / "International-Playlist.m3u"
    text = path.read_text(encoding="utf-8")
    registry, groups_seen = extract_registry(text)
    validate_order(registry, groups_seen)
    return True


def main():
    validate_playlist()
    print("International permanent group order: PASS")


def validate_order(registry, groups_seen):
    baseline = load_order()
    forbidden_registry = sorted(
        str(group) for group in registry
        if str(group).strip().casefold() in FORBIDDEN_GROUPS
    )
    forbidden_rows = sorted(
        str(group) for group in groups_seen
        if str(group).strip().casefold() in FORBIDDEN_GROUPS
    )
    if forbidden_registry or forbidden_rows:
        found = sorted(set(forbidden_registry + forbidden_rows), key=str.casefold)
        raise SystemExit(
            "Obsolete International discovery queue group(s) are forbidden: "
            + ", ".join(found)
        )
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


if __name__ == "__main__":
    raise SystemExit(main() or 0)
