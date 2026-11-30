#!/usr/bin/env python3
"""Reconcile missing tvg-country values from an exact-ID catalogue, safely.

Rules (approved policy):
- Match only on exact tvg-id (case-sensitive), then on explicit aliases
  listed in config/country_aliases.csv. No fuzzy name matching.
- Brand-origin policy: an entry is assigned only when the catalogue country is
  unambiguous for that identity. Multinational identities with no single
  origin stay blank.
- Existing tvg-country values are never overwritten.
- Conflicting or ambiguous evidence leaves the value blank.
- Dry-run by default. Writes only when --apply is given.
- Every decision is written to a ledger CSV with source, method and confidence.

Usage:
  python scripts/reconcile_country_metadata.py --catalogue channels.csv
  python scripts/reconcile_country_metadata.py --catalogue channels.csv --apply \
      --ledger docs/country-reconciliation-ledger.csv
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
ISO_RE = re.compile(r"^[A-Z]{2}$")
COUNTRY_CODE_NORMALIZATION = {"UK": "GB"}
DEFAULT_ALIASES = ROOT / "config" / "country_aliases.csv"
LEDGER_FIELDS = [
    "line", "group", "tvg_id", "channel_name", "decision", "country",
    "match_method", "source", "confidence", "note",
]


def load_catalogue(path: Path) -> dict[str, set[str]]:
    """Map exact catalogue channel id -> set of ISO country codes (blank excluded)."""
    by_id: dict[str, set[str]] = defaultdict(set)
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            cid = (row.get("id") or "").strip()
            country = (row.get("country") or "").strip().upper()
            country = COUNTRY_CODE_NORMALIZATION.get(country, country)
            if cid and ISO_RE.match(country):
                by_id[cid].add(country)
    return by_id


def load_aliases(path: Path) -> dict[str, tuple[str, str]]:
    """Map playlist tvg-id -> (catalogue id, reason). Explicit only."""
    if not path.exists():
        return {}
    aliases: dict[str, tuple[str, str]] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            pid = (row.get("playlist_tvg_id") or "").strip()
            cid = (row.get("catalogue_id") or "").strip()
            reason = (row.get("reason") or "").strip()
            if pid and cid and reason:
                aliases[pid] = (cid, reason)
    return aliases


def decide(tvg_id: str, catalogue: dict[str, set[str]], aliases: dict[str, tuple[str, str]]):
    """Return (decision, country, method, note) for one entry missing tvg-country."""
    if not tvg_id:
        return "blank", "", "none", "no tvg-id"
    if tvg_id in catalogue:
        countries = catalogue[tvg_id]
        if len(countries) == 1:
            return "assign", next(iter(countries)), "exact_id", "single catalogue country"
        return "blank", "", "exact_id", "ambiguous: catalogue lists " + ",".join(sorted(countries))
    if tvg_id in aliases:
        cid, reason = aliases[tvg_id]
        countries = catalogue.get(cid, set())
        if len(countries) == 1:
            return "assign", next(iter(countries)), "alias", reason
        return "blank", "", "alias", f"alias {cid} has {len(countries)} countries"
    return "blank", "", "none", "no exact catalogue id or alias"


def parse_line(line: str) -> dict[str, str]:
    return dict(ATTR_RE.findall(line))


def reconcile(lines: list[str], catalogue: dict[str, set[str]], aliases: dict[str, tuple[str, str]]):
    """Return (updated_lines, ledger_rows). Does not mutate input."""
    out = list(lines)
    rows: list[dict[str, str]] = []
    for idx, line in enumerate(lines):
        if not line.startswith("#EXTINF"):
            continue
        attrs = parse_line(line)
        if attrs.get("tvg-country", "").strip():
            continue
        tvg_id = attrs.get("tvg-id", "").strip()
        name = line.rsplit(",", 1)[-1].strip() if "," in line else ""
        decision, country, method, note = decide(tvg_id, catalogue, aliases)
        rows.append({
            "line": str(idx + 1), "group": attrs.get("group-title", ""),
            "tvg_id": tvg_id, "channel_name": name, "decision": decision,
            "country": country, "match_method": method,
            "source": "IPTV-org channels catalogue" if method in {"exact_id", "alias"} else "",
            "confidence": "high" if decision == "assign" else "",
            "note": note,
        })
        if decision == "assign":
            out[idx] = line.replace(f'tvg-id="{tvg_id}"', f'tvg-id="{tvg_id}" tvg-country="{country}"', 1)
    return out, rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--playlist", type=Path, default=ROOT / "IPTV-Playlist.m3u")
    parser.add_argument("--catalogue", type=Path, required=True, help="IPTV-org channels.csv")
    parser.add_argument("--aliases", type=Path, default=DEFAULT_ALIASES)
    parser.add_argument("--ledger", type=Path, default=None)
    parser.add_argument("--apply", action="store_true", help="write the playlist (default: dry run)")
    args = parser.parse_args(argv)

    raw = args.playlist.read_bytes().decode("utf-8")
    lines = raw.split("\n")
    catalogue = load_catalogue(args.catalogue)
    aliases = load_aliases(args.aliases)
    updated, rows = reconcile(lines, catalogue, aliases)
    assigned = sum(1 for r in rows if r["decision"] == "assign")
    print(f"missing tvg-country checked={len(rows)} assign={assigned} blank={len(rows) - assigned}")
    if args.ledger:
        with args.ledger.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=LEDGER_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    if args.apply and assigned:
        args.playlist.write_bytes("\n".join(updated).encode("utf-8"))
        print(f"wrote {assigned} tvg-country values to {args.playlist}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
