import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from backfill_cross_playlist_metadata import backfill_text, build_external_indexes, build_indexes


class CrossPlaylistMetadataTests(unittest.TestCase):
    def test_exact_id_backfill_preserves_stream_url_and_existing_fields(self):
        text = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" tvg-logo="bbc.png" tvg-chno="11" group-title="International",BBC News\n'
            'https://example.test/bbc.m3u8\n'
        )
        updated, counts = backfill_text(text, {
            "BBCNews.uk": {"country": "GB", "language": "eng"}
        }, {})
        self.assertIn('tvg-country="GB"', updated)
        self.assertIn('tvg-language="eng"', updated)
        self.assertIn('tvg-chno="11"', updated)
        self.assertIn('https://example.test/bbc.m3u8', updated)
        self.assertEqual(counts["country_fields_filled"], 1)
        self.assertEqual(counts["language_fields_filled"], 1)

    def test_existing_metadata_is_never_overwritten(self):
        text = (
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" tvg-country="GB" tvg-language="eng" group-title="International",BBC News\n'
            'https://example.test/bbc.m3u8\n'
        )
        updated, counts = backfill_text(text, {
            "BBCNews.uk": {"country": "US", "language": "hin"}
        }, {})
        self.assertIn('tvg-country="GB"', updated)
        self.assertIn('tvg-language="eng"', updated)
        self.assertIn('channel-id="BBCNews.uk"', updated)
        self.assertEqual(counts["entries_changed"], 1)
        self.assertEqual(counts["channel_id_fields_filled"], 1)

    def test_backup_entries_are_untouched(self):
        text = (
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" group-title="Backup",BBC News Backup\n'
            'https://example.test/bbc-backup.m3u8\n'
        )
        updated, counts = backfill_text(text, {
            "BBCNews.uk": {"country": "GB", "language": "eng"}
        }, {})
        self.assertEqual(updated, text)
        self.assertEqual(counts["entries_changed"], 0)

    def test_name_propagation_index_requires_unique_id(self):
        a = Path("IPTV-Playlist.m3u")
        b = Path("International-Playlist.m3u")
        first = (
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" tvg-country="GB" tvg-language="eng" group-title="International",BBC News\n'
            'https://example.test/a.m3u8\n'
        )
        second = (
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" tvg-country="GB" tvg-language="eng" group-title="International",BBC News\n'
            'https://example.test/b.m3u8\n'
        )
        by_id, by_name = build_indexes({a: first, b: second})
        self.assertEqual(by_id["BBCNews.uk"]["country"], "GB")
        self.assertEqual(by_name["bbc news"]["country"], "GB")

    def test_channel_id_is_also_used_as_an_exact_identity(self):
        source = (
            '#EXTINF:-1 tvg-id="provider-id" channel-id="shared-channel" tvg-name="Example" tvg-country="IN" tvg-language="hin" group-title="Indian Entertainment",Example\n'
            'https://example.test/source.m3u8\n'
        )
        target = (
            '#EXTINF:-1 tvg-id="other-id" channel-id="shared-channel" tvg-name="Example" group-title="International",Example\n'
            'https://example.test/target.m3u8\n'
        )
        a = Path("IPTV-Playlist.m3u")
        b = Path("International-Playlist.m3u")
        by_id, by_name = build_indexes({a: source, b: target})
        updated, counts = backfill_text(target, by_id, by_name)
        self.assertIn('tvg-country="IN"', updated)
        self.assertIn('tvg-language="hin"', updated)
        self.assertEqual(counts["country_fields_filled"], 1)
        self.assertEqual(counts["language_fields_filled"], 1)


    def test_external_catalogue_uses_feed_languages_and_unique_names(self):
        channels = [
            {"id": "BBCNews.uk", "name": "BBC News", "alt_names": ["BBC World News"], "country": "GB"},
            {"id": "France3.fr", "name": "France 3", "alt_names": ["France Three"], "country": "FR"},
            {"id": "Other.fr", "name": "France 3", "alt_names": [], "country": "FR"},
        ]
        feeds = [
            {"channel": "BBCNews.uk", "languages": ["eng"]},
            {"channel": "BBCNews.uk", "languages": ["fra"]},
            {"channel": "France3.fr", "languages": ["fra"]},
        ]
        by_id, by_name = build_external_indexes(channels, feeds)
        self.assertEqual(by_id["BBCNews.uk"]["language"], "eng;fra")
        self.assertEqual(by_name["bbc world news"]["language"], "eng;fra")
        self.assertNotIn("france 3", by_name)

    def test_quality_suffix_uses_exact_base_channel_metadata(self):
        text = (
            '#EXTINF:-1 tvg-id="BBCNews.uk@HD" tvg-name="BBC News" group-title="International",BBC News\n'
            'https://example.test/bbc-hd.m3u8\n'
        )
        updated, counts = backfill_text(text, {
            "BBCNews.uk": {"country": "GB", "language": "eng"}
        }, {})
        self.assertIn('tvg-language="eng"', updated)
        self.assertIn('tvg-country="GB"', updated)
        self.assertEqual(counts["language_fields_filled"], 1)

    def test_unknown_language_is_marked_und_not_guessed(self):
        text = (
            '#EXTINF:-1 tvg-id="UnknownChannel.us" tvg-name="Unknown Channel" tvg-country="US" group-title="International",Unknown Channel\n'
            'https://example.test/unknown.m3u8\n'
        )
        updated, counts = backfill_text(text, {}, {})
        self.assertIn('tvg-language="und"', updated)
        self.assertNotIn('tvg-language="eng"', updated)
        self.assertEqual(counts["language_fields_marked_undetermined"], 1)
        self.assertEqual(counts["language_fields_filled"], 1)

    def test_adult_entries_are_never_backfilled(self):
        text = (
            '#EXTINF:-1 tvg-id="BBCNews.uk" tvg-name="BBC News" group-title="Adult",BBC News\n'
            'https://example.test/adult.m3u8\n'
        )
        updated, counts = backfill_text(text, {
            "BBCNews.uk": {"country": "GB", "language": "eng"}
        }, {})
        self.assertEqual(updated, text)
        self.assertEqual(counts["entries_changed"], 0)


if __name__ == "__main__":
    unittest.main()
