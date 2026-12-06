"""Regression tests for evidence-backed final IPTV playlist metadata repairs."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = ROOT / "IPTV-Playlist.m3u"
ATTR_RE = re.compile(r'([\\w-]+)="([^"]*)"')


def entries():
    result = []
    pending = None
    for line in PLAYLIST.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("#EXTINF:"):
            pending = dict(ATTR_RE.findall(line.split(",", 1)[0]))
        elif pending is not None and line.strip() and not line.startswith("#"):
            pending["_url"] = line.strip()
            result.append(pending)
            pending = None
    return result


class FinalIPTVMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = entries()

    def named(self, name):
        return [row for row in self.rows if row.get("tvg-name") == name]

    def test_fuego_tv_uses_exact_catalogue_and_feed_metadata(self):
        (row,) = self.named("Fuego TV")
        self.assertEqual(row.get("tvg-id"), "FuegoTV.do")
        self.assertEqual(row.get("channel-id"), "FuegoTV.do")
        self.assertEqual(row.get("tvg-country"), "DO")
        self.assertEqual(row.get("tvg-language"), "spa")
        self.assertEqual(row.get("tvg-content"), "Music")

    def test_comedy_categories_are_applied_to_all_etv_comedy_feeds(self):
        etv_rows = self.named("ETV Comedy")
        self.assertEqual(len(etv_rows), 2)
        self.assertTrue(all(row.get("tvg-content") == "Comedy" for row in etv_rows))
        (comedy_central,) = self.named("Comedy Central")
        self.assertEqual(comedy_central.get("tvg-content"), "Comedy")

    def test_cinevault_westerns_is_classified_as_movies(self):
        (row,) = self.named("Cinevault Westerns")
        self.assertEqual(row.get("tvg-id"), "CinevaultWesterns.us")
        self.assertEqual(row.get("tvg-content"), "Movies")

    def test_regional_kids_feeds_have_verified_identity_and_locale(self):
        (cbeebies,) = self.named("BBC CBeebies (Poland)")
        self.assertEqual(cbeebies.get("tvg-id"), "CBeebies.pl")
        self.assertEqual(cbeebies.get("channel-id"), "CBeebies.pl")
        self.assertEqual(cbeebies.get("tvg-country"), "PL")
        self.assertEqual(cbeebies.get("tvg-language"), "pol")

        (nickelodeon,) = self.named("Nickelodeon Germany")
        self.assertEqual(nickelodeon.get("tvg-id"), "Nickelodeon.de")
        self.assertEqual(nickelodeon.get("channel-id"), "Nickelodeon.de")
        self.assertEqual(nickelodeon.get("tvg-country"), "DE")
        self.assertEqual(nickelodeon.get("tvg-language"), "deu")

    def test_discovery_kids_brazil_has_locale_but_no_guessed_epg_id(self):
        (row,) = self.named("Discovery Kids Brazil")
        self.assertEqual(row.get("tvg-country"), "BR")
        self.assertEqual(row.get("tvg-language"), "por")
        self.assertNotIn("tvg-id", row)


if __name__ == "__main__":
    unittest.main()
