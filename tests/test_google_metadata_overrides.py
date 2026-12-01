import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import iptv_metadata_backfill as metadata


class GoogleMetadataOverrideTests(unittest.TestCase):
    def test_verified_language_overrides_are_exact_id_scoped(self):
        expected = {
            "1mus": ("rus",),
            "firstmusicchannel.by@sd": ("rus",),
            "avaseries": ("fas",),
            "custom.biz-music-uz-music": ("uzb",),
            "custom.ds9music": ("tel",),
            "sristitv.in@sd": ("ben",),
            "acetv.us": ("eng",),
            "amgtv.us": ("eng",),
            "artflixmovieclassics.us": ("eng",),
            "axnmovies.pt": ("por",),
            "019de785-3bec-7c6d-aa44-9cee1291ec86": ("eng",),
            "bplustv.rw@sd": ("eng", "kin"),
            "discopolomusic.pl@sd": ("pol",),
            "goldenpremier2.mx": ("spa",),
            "mnplus.mn": ("mon",),
            "ocko.cz": ("ces",),
            "nostvbonaire2.bq": ("pap", "nld"),
            "persianakore.us": ("fas",),
            "amozhgarytv.iq": ("kur",),
            "eslahtv.af": ("pus",),
            "fastfunbox.nl@sd": ("eng",),
            "fightbox.nl@hd": ("eng",),
            "tjiltv.na@sd": ("eng", "afr"),
            "custom.keytvflorida": ("eng",),
        }
        for channel_id, languages in expected.items():
            with self.subTest(channel_id=channel_id):
                self.assertEqual(metadata.FORCED_LANGUAGE_OVERRIDES[channel_id], languages)

    def test_exact_country_corrections_are_id_scoped(self):
        expected = {
            "ocko.cz": "CZ",
            "nostvbonaire2.bq": "BQ",
            "custom.keytvflorida": "US",
            "mnplus.mn": "MN",
        }
        for channel_id, country in expected.items():
            with self.subTest(channel_id=channel_id):
                self.assertEqual(metadata.FORCED_COUNTRY_OVERRIDES[channel_id], country)

    def test_unresolved_multilingual_or_unknown_feeds_are_not_guessed(self):
        for channel_id in ("bangbangtv", "custom.musicreload", "custom.musictime",
                           "672a67138e0fe64b11195701", "pickletv",
                           "custom.skysportsgt", "tennis tv classics"):
            with self.subTest(channel_id=channel_id):
                self.assertNotIn(channel_id, metadata.FORCED_LANGUAGE_OVERRIDES)
                self.assertNotIn(channel_id, metadata.FORCED_COUNTRY_OVERRIDES)


if __name__ == "__main__":
    unittest.main()
