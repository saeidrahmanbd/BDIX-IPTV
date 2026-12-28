"""Read-only audit of International stream-health history against live playlist identities.

The health history is keyed by a stream identity (tvg-id, tvg-country, normalised
name and URL) produced by international_stream_health.stream_key. Records whose
key matches no live row are orphans: they are kept for audit and never read by
discovery or classification, but a future live row with the identical identity
would reattach to them. This script reports orphans and identity conflicts
without changing any file.

Usage: python scripts/audit_health_history_identity.py [--history PATH] [--playlist PATH ...]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import international_stream_health as health  # noqa: E402

DEFAULT_HISTORY = ROOT / "reports" / "international-stream-health-history.json"
DEFAULT_PLAYLISTS = [ROOT / "International-Playlist.m3u"]


def live_rows(text: str):
    """Yield (key, tvg_id, country, name) for each playable #EXTINF + URL pair."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("#EXTINF"):
            continue
        url = next((candidate.strip() for candidate in lines[index + 1:index + 3]
                    if candidate.strip().startswith(("http://", "https://"))), "")
        if not url:
            continue
        attrs = health.attrs(line)
        tvg_id = attrs.get("tvg-id") or attrs.get("channel-id", "")
        yield health.stream_key(line, url), tvg_id, attrs.get("tvg-country", ""), health.name_of(line)


def audit(history: dict, playlist_texts: list[str]) -> dict:
    entries = history.get("entries", {}) if isinstance(history.get("entries"), dict) else {}
    live = {}
    for text in playlist_texts:
        for key, tvg_id, country, name in live_rows(text):
            live[key] = (tvg_id, country, name)
    orphans = []
    for key, record in entries.items():
        if key in live:
            continue
        orphans.append({
            "key": key[:16],
            "tvg_id": record.get("tvg_id", ""),
            "country": record.get("country", ""),
            "name": record.get("name", ""),
            "removed": bool(record.get("removed")),
            "last_checked_date": record.get("last_checked_date", ""),
            "last_status": record.get("last_status", ""),
        })
    countries = defaultdict(set)
    for tvg_id, country, _name in live.values():
        if tvg_id:
            countries[tvg_id.casefold()].add(country.upper())
    conflicts = sorted(
        tvg_id for tvg_id, values in countries.items() if len(values) > 1
    )
    return {
        "live_rows": len(live),
        "history_entries": len(entries),
        "orphan_entries": sorted(orphans, key=lambda item: (item["tvg_id"].casefold(), item["key"])),
        "live_identity_country_conflicts": conflicts,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--history", type=Path, default=DEFAULT_HISTORY)
    parser.add_argument("--playlist", type=Path, action="append")
    args = parser.parse_args(argv)
    history = json.loads(args.history.read_text(encoding="utf-8"))
    playlists = args.playlist or DEFAULT_PLAYLISTS
    texts = [path.read_text(encoding="utf-8-sig") for path in playlists]
    print(json.dumps(audit(history, texts), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
