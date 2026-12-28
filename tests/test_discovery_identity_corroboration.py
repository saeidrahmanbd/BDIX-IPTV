"""Regression tests for channel-level country evidence, religious policy and stream-level corroboration.

These tests call pure functions only. They never fetch a source, probe a stream,
dispatch a workflow or write a production playlist.
"""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import discover_bd_in_new_queues as discovery  # noqa: E402

URL = "https://example.org/live/stream.m3u8"
NAME = "Alpha"


def ev(country, attrs, name, url=URL):
    return discovery.evaluate(country, dict(attrs), name, url)


class DiasporaAndFeedLabelCannotOverrideCountryTests(unittest.TestCase):
    def test_south_asian_language_without_country_evidence_is_rejected(self):
        result, reason = ev("South Asia", {"tvg-language": "ben", "group-title": "Entertainment"}, "Bangla Entertainment")
        self.assertIsNone(result)
        self.assertIn("country is unknown", reason)

    def test_bangla_language_with_foreign_tvg_country_is_rejected(self):
        result, reason = ev("South Asia", {"tvg-language": "ben", "tvg-country": "CA", "tvg-genre": "Entertainment"}, "Bangla Canada")
        self.assertIsNone(result)
        self.assertIn("outside", reason)

    def test_regional_feed_label_alone_does_not_establish_country(self):
        result, reason = ev("Bangladesh", {"group-title": "Entertainment"}, "Unlabelled Channel")
        self.assertIsNone(result)
        self.assertIn("country is unknown", reason)

    def test_india_feed_label_with_foreign_channel_id_is_rejected(self):
        result, reason = ev("India", {"tvg-id": "MovieChannel.us", "tvg-genre": "Movies"}, "Movie Channel")
        self.assertIsNone(result)
        self.assertIn("outside", reason)

    def test_diaspora_language_with_conflicting_ids_cannot_bypass_the_country_check(self):
        attrs = {"tvg-id": "BanglaTV.in", "channel-id": "BanglaTV.ca", "tvg-language": "ben", "tvg-genre": "Entertainment"}
        result, reason = ev("India", attrs, "Bangla TV")
        self.assertIsNone(result)
        self.assertIn("country is unknown", reason)

    def test_agreeing_id_suffix_takes_precedence_over_stale_tvg_country(self):
        # Documented precedence (docs/PLAYLIST-AUTOMATION-POLICY.md): a channel ID
        # suffix that agrees with the resolved identity wins over conflicting
        # tvg-country metadata. The diaspora language plays no part in this.
        attrs = {"tvg-id": "BanglaTV.in", "tvg-country": "CA", "tvg-language": "ben", "tvg-genre": "Entertainment"}
        result, reason = ev("India", attrs, "Bangla TV")
        self.assertIsNotNone(result, reason)
        self.assertEqual(discovery.channel_country(result), "IN")

    def test_conflicting_tvg_country_without_agreeing_id_is_rejected(self):
        # Without a channel ID to confirm the resolved country, a conflicting
        # tvg-country is not accepted, whatever the diaspora language says.
        attrs = {"tvg-country": "CA", "tvg-language": "ben", "tvg-genre": "Entertainment"}
        result, reason = ev("Bangladesh", attrs, "Bangla TV")
        self.assertIsNone(result)
        self.assertIn("outside", reason)

    def test_fashion_channel_with_foreign_country_is_rejected(self):
        result, reason = ev("South Asia", {"tvg-country": "FR", "tvg-genre": "Fashion"}, "FashionTV")
        self.assertIsNone(result)
        self.assertIn("outside", reason)


class BangladeshReligiousPolicyTests(unittest.TestCase):
    def test_bangladesh_non_religious_channels_are_eligible_across_genres(self):
        for genre in ("Sports", "Kids", "News", "Education", "Business", "Knowledge"):
            with self.subTest(genre=genre):
                result, reason = ev("Bangladesh", {"tvg-country": "BD", "tvg-genre": genre}, f"BD {genre}")
                self.assertIsNotNone(result, reason)

    def test_bangladesh_islamic_religious_channel_is_allowed(self):
        result, reason = ev("Bangladesh", {"tvg-country": "BD", "tvg-genre": "Religious"}, "Islamic Bangla")
        self.assertIsNotNone(result, reason)

    def test_bangladesh_non_islamic_religious_channel_is_rejected(self):
        result, reason = ev("Bangladesh", {"tvg-country": "BD", "tvg-genre": "Religious"}, "Christian Bangla")
        self.assertIsNone(result)
        self.assertIn("non-Islamic", reason)

    def test_bangladesh_unconfirmed_religious_channel_is_rejected(self):
        result, reason = ev("Bangladesh", {"tvg-country": "BD", "tvg-genre": "Religious"}, "Shanti Bangla")
        self.assertIsNone(result)
        self.assertIn("not confirmed Islamic", reason)


class IndiaPakistanGenreAllowlistTests(unittest.TestCase):
    def test_movies_music_entertainment_are_allowed(self):
        for country, code in (("India", "IN"), ("Pakistan", "PK")):
            for genre in ("Movies", "Music", "Entertainment"):
                with self.subTest(country=country, genre=genre):
                    result, reason = ev(country, {"tvg-country": code, "tvg-genre": genre}, f"{country} {genre} Channel")
                    self.assertIsNotNone(result, reason)

    def test_other_genres_are_rejected(self):
        blocked = ("News", "Kids", "Sports", "Education", "Knowledge", "Business", "Religious")
        for country, code in (("India", "IN"), ("Pakistan", "PK")):
            for genre in blocked:
                with self.subTest(country=country, genre=genre):
                    result, reason = ev(country, {"tvg-country": code, "tvg-genre": genre}, f"{country} {genre} Channel")
                    self.assertIsNone(result)
                    self.assertTrue(reason)


class StreamLevelCorroborationTests(unittest.TestCase):
    def setUp(self):
        self.bd = {"tvg-id": "AlphaTV.bd", "tvg-country": "BD"}

    def index_for(self, *entries):
        return discovery.url_identity_index(entries)

    def test_identical_url_with_unanimous_identity_inherits_country(self):
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for(({"tvg-id": "AlphaTV.bd"}, "Alpha", URL), (bare, "Alpha", URL))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        result, reason = ev("India", record, "Alpha")
        self.assertIsNotNone(result, reason)
        self.assertEqual(discovery.channel_country(result), "BD")

    def test_identical_url_but_different_name_does_not_inherit_country(self):
        # Exact URL alone is not enough: the display name must also match.
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for(({"tvg-id": "AlphaTV.bd"}, "Alpha", URL))
        record = discovery.with_url_corroboration(bare, "Zylo Alpha", URL, index)
        self.assertNotIn(discovery.URL_CORROBORATED_COUNTRY_KEY, record)
        self.assertIsNone(discovery.channel_country(record))

    def test_conflicting_identity_on_the_same_url_blocks_inheritance(self):
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for(({"tvg-id": "AlphaTV.bd"}, "A", URL), ({"tvg-id": "AlphaTV.in"}, "A", URL), (bare, "A copy", URL))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        self.assertIsNone(discovery.channel_country(record))

    def test_ambiguous_copy_poisons_the_url(self):
        bare = {"tvg-genre": "Entertainment"}
        ambiguous = {"tvg-id": "AlphaTV.bd", "channel-id": "AlphaTV.in"}
        index = self.index_for((self.bd, "A", URL), (ambiguous, "A", URL), (bare, "A copy", URL))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        self.assertIsNone(discovery.channel_country(record))

    def test_foreign_identity_on_the_same_url_is_inherited_and_rejected(self):
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for(({"tvg-id": "AlphaTV.ca"}, "A", URL), (bare, "A copy", URL))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        result, reason = ev("India", record, "A copy")
        self.assertIsNone(result)
        self.assertIn("outside", reason)

    def test_record_with_its_own_claim_is_never_overridden(self):
        own_foreign = {"tvg-country": "CA", "tvg-genre": "Entertainment"}
        index = self.index_for((self.bd, "A", URL), (own_foreign, "A copy", URL))
        record = discovery.with_url_corroboration(own_foreign, NAME, URL, index)
        self.assertNotIn(discovery.URL_CORROBORATED_COUNTRY_KEY, record)
        self.assertEqual(discovery.channel_country(record), "CA")

    def test_ambiguous_own_ids_are_not_rescued_by_another_copy(self):
        ambiguous = {"tvg-id": "AlphaTV.bd", "channel-id": "AlphaTV.in"}
        index = self.index_for((self.bd, "A", URL))
        record = discovery.with_url_corroboration(ambiguous, NAME, URL, index)
        self.assertNotIn(discovery.URL_CORROBORATED_COUNTRY_KEY, record)
        self.assertIsNone(discovery.channel_country(record))

    def test_source_supplied_internal_key_is_discarded(self):
        spoofed = {discovery.URL_CORROBORATED_COUNTRY_KEY: "BD", "tvg-genre": "Entertainment"}
        record = discovery.with_url_corroboration(spoofed, NAME, "https://elsewhere.example/x.m3u8", {})
        self.assertNotIn(discovery.URL_CORROBORATED_COUNTRY_KEY, record)
        self.assertIsNone(discovery.channel_country(record))

    def test_different_url_with_the_same_name_is_not_corroboration(self):
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for((self.bd, "Alpha", "https://other.example/alpha.m3u8"))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        self.assertIsNone(discovery.channel_country(record))

    def test_corroborated_key_is_not_written_into_the_queue_row(self):
        bare = {"tvg-genre": "Entertainment"}
        index = self.index_for((self.bd, "Alpha", URL))
        record = discovery.with_url_corroboration(bare, NAME, URL, index)
        row = discovery.extinf(record, "Alpha", "New Channels", "Bangladesh")
        self.assertNotIn("_url-corroborated-country", row)
        self.assertIn('tvg-country="BD"', row)

    def test_feed_label_still_does_not_establish_country_without_identity(self):
        result, reason = ev("India", {"tvg-genre": "Movies"}, "MovieSphere")
        self.assertIsNone(result)
        self.assertIn("country is unknown", reason)


class MainUsesCorroborationContractTests(unittest.TestCase):
    def test_main_builds_the_url_index_and_corroborates_before_evaluate(self):
        text = (ROOT / "scripts" / "discover_bd_in_new_queues.py").read_text(encoding="utf-8")
        self.assertIn("url_index = url_identity_index(", text)
        self.assertIn("record = with_url_corroboration(a, name, url, url_index)", text)
        self.assertIn("normalized, reason = evaluate(source_country, record, name, url, strict_country_provenance=True)", text)


if __name__ == "__main__":
    unittest.main()
