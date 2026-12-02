import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from backfill_cross_playlist_metadata import backfill_text, refresh_iptv_backfill_report_fingerprint


class CrossPlaylistMetadataBackfillTests(unittest.TestCase):
    def test_cross_playlist_backfill_refreshes_final_iptv_report_fingerprint(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "iptv-metadata-backfill.md"
            report.write_text(
                "# IPTV Playlist Metadata Backfill\\n"
                "Before playlist SHA-256: **" + "0" * 64 + "**\\n"
                "After playlist SHA-256: **" + "1" * 64 + "**\\n",
                encoding="utf-8",
            )
            final_hash = "a" * 64
            self.assertTrue(refresh_iptv_backfill_report_fingerprint(final_hash, report))
            content = report.read_text(encoding="utf-8")
            self.assertIn("After playlist SHA-256: **" + final_hash + "**", content)
            self.assertIn("Final playlist fingerprint refreshed after cross-playlist metadata reconciliation", content)

    def test_dedicated_country_group_fills_country_and_channel_id_from_tvg_id(self):
        source = (
            '#EXTINF:-1 tvg-id="Example.de" tvg-name="Example" group-title="Germany",Example\n'
            'https://example.invalid/live.m3u8\n'
        )
        updated, counts = backfill_text(source, {}, {})
        self.assertIn('tvg-country="DE"', updated)
        self.assertIn('channel-id="Example.de"', updated)
        self.assertIn('tvg-language="und"', updated)
        self.assertEqual(counts["channel_id_fields_filled"], 1)
        self.assertEqual(counts["country_fields_filled_from_group"], 1)
        self.assertIn("https://example.invalid/live.m3u8", updated)

    def test_generic_genre_group_does_not_guess_country(self):
        source = (
            '#EXTINF:-1 tvg-id="Unknown.custom" tvg-name="Unknown" group-title="Sports",Unknown\n'
            'https://example.invalid/sports.m3u8\n'
        )
        updated, _ = backfill_text(source, {}, {})
        self.assertNotIn('tvg-country=', updated)
        self.assertIn('tvg-language="und"', updated)

    def test_review_adult_and_backup_queues_remain_untouched(self):
        source = (
            '#EXTINF:-1 tvg-id="A.custom" tvg-name="A" group-title="Adult",A\n'
            'https://example.invalid/a.m3u8\n'
            '#EXTINF:-1 tvg-id="B.custom" tvg-name="B" group-title="Review",B\n'
            'https://example.invalid/b.m3u8\n'
            '#EXTINF:-1 tvg-id="C.custom" tvg-name="C" group-title="Backup",C\n'
            'https://example.invalid/c.m3u8\n'
        )
        updated, counts = backfill_text(source, {}, {})
        self.assertEqual(updated, source)
        self.assertEqual(counts["entries_changed"], 0)


    def test_existing_und_language_is_replaced_by_exact_external_evidence(self):
        source = (
            '#EXTINF:-1 tvg-id="CityChannelHD.in@SD" channel-id="CityChannelHD.in@SD" tvg-country="IN" tvg-language="und" group-title="International",City Channel\n'
            "https://example.invalid/city.m3u8\n"
        )
        updated, counts = backfill_text(source, {"CityChannelHD.in@SD": {"country": "IN", "language": "mal"}}, {})
        self.assertIn('tvg-language="mal"', updated)
        self.assertNotIn('tvg-language="und"', updated)
        self.assertEqual(counts["language_fields_corrected"], 1)
        self.assertIn("https://example.invalid/city.m3u8", updated)

    def test_existing_und_is_preserved_when_no_exact_language_evidence_exists(self):
        source = (
            '#EXTINF:-1 tvg-id="Unknown.custom" channel-id="Unknown.custom" tvg-language="und" group-title="International",Unknown\n'
            "https://example.invalid/unknown.m3u8\n"
        )
        updated, counts = backfill_text(source, {}, {})
        self.assertEqual(updated, source)
        self.assertEqual(counts["language_fields_corrected"], 0)

    def test_und_is_not_treated_as_external_feed_language(self):
        from backfill_cross_playlist_metadata import build_external_indexes, valid_languages
        self.assertEqual(valid_languages("und"), "")
        by_id, by_name = build_external_indexes(
            [{"id": "Unknown.custom", "name": "Unknown", "country": "US"}],
            [{"channel": "Unknown.custom", "languages": ["und"]}],
        )
        self.assertEqual(by_id["Unknown.custom"]["language"], "")
        self.assertEqual(by_name["unknown"]["language"], "")

    def test_metadata_only_backfill_preserves_owner_curated_channel_identity(self):
        source = (
            '#EXTINF:-1 tvg-id="Example.us" channel-id="Example.us" tvg-name="Owner Curated Name" tvg-chno="77" tvg-logo="logos/example.png" tvg-language="und" group-title="International",Owner Curated Name\n'
            "https://example.invalid/owner-curated.m3u8\n"
        )
        updated, counts = backfill_text(
            source,
            {"Example.us": {"country": "US", "language": "eng"}},
            {},
        )
        self.assertIn('tvg-country="US"', updated)
        self.assertIn('tvg-language="eng"', updated)
        self.assertNotIn('tvg-language="und"', updated)
        self.assertIn('tvg-name="Owner Curated Name"', updated)
        self.assertIn('tvg-chno="77"', updated)
        self.assertIn('tvg-logo="logos/example.png"', updated)
        self.assertIn('group-title="International"', updated)
        self.assertIn("https://example.invalid/owner-curated.m3u8", updated)
        self.assertEqual(counts["language_fields_corrected"], 1)

if __name__ == "__main__":
    unittest.main()
