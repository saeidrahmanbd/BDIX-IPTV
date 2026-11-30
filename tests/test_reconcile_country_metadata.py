"""Tests for exact-ID country reconciliation (no fuzzy matching)."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import reconcile_country_metadata as rc  # noqa: E402

CATALOGUE_ROWS = [
    {"id": "CinemaxEast.us", "name": "Cinemax East", "country": "US"},
    {"id": "Bravo.intl", "name": "Bravo", "country": "US"},
    {"id": "MultiFeed.x", "name": "Multi Feed", "country": "US"},
    {"id": "MultiFeed.x", "name": "Multi Feed Copy", "country": "GB"},
    {"id": "Blank.x", "name": "Blank", "country": ""},
    {"id": "DAZN3.uk", "name": "DAZN 3", "country": "UK"},
]


def write_catalogue(directory):
    path = Path(directory) / "channels.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "name", "country"])
        writer.writeheader()
        writer.writerows(CATALOGUE_ROWS)
    return path


def extinf(tvg_id, name, country=None, group="International"):
    attrs = f'tvg-id="{tvg_id}" '
    if country is not None:
        attrs += f'tvg-country="{country}" '
    return f'#EXTINF:-1 {attrs}group-title="{group}",{name}'


class ReconcileCountryTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.catalogue = rc.load_catalogue(write_catalogue(self._tmp.name))

    def tearDown(self):
        self._tmp.cleanup()

    def test_exact_id_match_assigns_single_country(self):
        lines = [extinf("Bravo.intl", "Bravo")]
        updated, rows = rc.reconcile(lines, self.catalogue, {})
        self.assertIn('tvg-country="US"', updated[0])
        self.assertEqual(rows[0]["decision"], "assign")
        self.assertEqual(rows[0]["match_method"], "exact_id")


    def test_uk_catalogue_code_normalizes_to_iso_gb(self):
        self.assertEqual(self.catalogue["DAZN3.uk"], {"GB"})
        updated, rows = rc.reconcile([extinf("DAZN3.uk", "DAZN 3")], self.catalogue, {})
        self.assertIn('tvg-country="GB"', updated[0])
        self.assertEqual(rows[0]["country"], "GB")

    def test_alias_match_assigns_only_when_alias_is_explicit(self):
        aliases = {"CINEMAXEAST": ("CinemaxEast.us", "same channel listed under this id")}
        updated, rows = rc.reconcile([extinf("CINEMAXEAST", "Cinemax East")], self.catalogue, aliases)
        self.assertIn('tvg-country="US"', updated[0])
        self.assertEqual(rows[0]["match_method"], "alias")

    def test_conflicting_catalogue_countries_stay_blank(self):
        updated, rows = rc.reconcile([extinf("MultiFeed.x", "Multi Feed")], self.catalogue, {})
        self.assertNotIn("tvg-country", updated[0])
        self.assertEqual(rows[0]["decision"], "blank")
        self.assertIn("ambiguous", rows[0]["note"])

    def test_no_fuzzy_name_match(self):
        # Name matches "Cinemax East" but the id does not; must not assign.
        updated, rows = rc.reconcile([extinf("Cinemax East HD", "Cinemax East")], self.catalogue, {})
        self.assertNotIn("tvg-country", updated[0])
        self.assertEqual(rows[0]["decision"], "blank")

    def test_existing_country_is_never_overwritten(self):
        line = extinf("Bravo.intl", "Bravo", country="GB")
        updated, rows = rc.reconcile([line], self.catalogue, {})
        self.assertEqual(updated[0], line)
        self.assertEqual(rows, [])

    def test_blank_or_missing_catalogue_country_is_not_used(self):
        updated, rows = rc.reconcile([extinf("Blank.x", "Blank")], self.catalogue, {})
        self.assertNotIn("tvg-country", updated[0])
        self.assertEqual(rows[0]["decision"], "blank")

    def test_alias_to_unknown_catalogue_id_stays_blank(self):
        aliases = {"X": ("Missing.id", "reason")}
        updated, rows = rc.reconcile([extinf("X", "X")], self.catalogue, aliases)
        self.assertNotIn("tvg-country", updated[0])
        self.assertEqual(rows[0]["decision"], "blank")

    def test_stream_url_line_is_untouched(self):
        lines = [extinf("Bravo.intl", "Bravo"), "https://example.invalid/stream/index.m3u8"]
        updated, _ = rc.reconcile(lines, self.catalogue, {})
        self.assertEqual(updated[1], lines[1])

    def test_empty_tvg_id_is_blank(self):
        updated, rows = rc.reconcile(['#EXTINF:-1 group-title="Sports",Nothing'], self.catalogue, {})
        self.assertEqual(rows[0]["decision"], "blank")


if __name__ == "__main__":
    unittest.main()
