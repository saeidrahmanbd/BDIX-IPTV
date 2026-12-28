import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import iptv_metadata_backfill
from iptv_metadata_backfill import parse_catalogue, update_playlist, active_gaps


class MetadataBackfillTests(unittest.TestCase):
    def test_report_fingerprint_can_be_refreshed_without_mutating_playlist(self):
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            report = Path(directory) / "iptv-metadata-backfill.md"
            playlist.write_text("#EXTM3U\n#EXTINF:-1,Sample\nhttps://example.invalid/live.m3u8\n", encoding="utf-8")
            report.write_text(
                "Generated: **2026-10-20T11:00:00+00:00**\n"
                "After playlist SHA-256: **" + ("0" * 64) + "**\n"
                "Entries updated: **5**\n",
                encoding="utf-8",
            )
            before = playlist.read_bytes()
            with patch.object(iptv_metadata_backfill, "PLAYLIST", playlist), patch.object(iptv_metadata_backfill, "REPORT", report):
                self.assertEqual(iptv_metadata_backfill.refresh_report_fingerprint(), 0)
            current_hash = hashlib.sha256(before).hexdigest()
            content = report.read_text(encoding="utf-8")
            self.assertIn("After playlist SHA-256: **" + current_hash + "**", content)
            self.assertIn("Entries updated: **5**", content)
            self.assertEqual(playlist.read_bytes(), before)

    def setUp(self):
        self.catalogue = parse_catalogue(
            "id,name,country,languages\n"
            "Example.in,Example,IN,hin\n"
            "Multi.in,Multi,IN,eng;hin\n"
            "Preserve.in,Preserve,IN,hin\n"
        )

    def test_exact_quality_suffix_match_fills_blank_fields(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Example.in@HD" tvg-name="Example" group-title="Indian Movies",Example\n'
            "https://example.invalid/a.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, self.catalogue)
        self.assertIn('tvg-country="IN"', updated)
        self.assertIn('tvg-language="hin"', updated)
        self.assertIn("https://example.invalid/a.m3u8", updated)
        self.assertEqual(metrics["entries_changed"], 1)
        self.assertEqual(metrics["country_fields_filled"], 1)
        self.assertEqual(metrics["language_fields_filled"], 1)

    def test_multilanguage_does_not_guess_primary_language(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Multi.in" tvg-name="Multi" group-title="International",Multi\n'
            "https://example.invalid/multi.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, self.catalogue)
        self.assertIn('tvg-country="IN"', updated)
        self.assertIn('tvg-language="eng;hin"', updated)
        self.assertNotIn('tvg-language="eng"', updated)
        self.assertNotIn('tvg-language="hin"', updated)
        self.assertEqual(metrics["language_fields_filled"], 1)

    def test_catalogue_without_language_column_uses_group_language_default(self):
        catalogue = parse_catalogue("id,name,country\nExample.in,Example,IN\n")
        self.assertEqual(catalogue["Example.in"], ("IN", ()))
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Example.in" tvg-name="Example" group-title="Indian Movies",Example\n'
            "https://example.invalid/example.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, catalogue)
        self.assertIn('tvg-country="IN"', updated)
        self.assertIn('tvg-language="hin"', updated)
        self.assertEqual(metrics["country_fields_filled"], 1)
        self.assertEqual(metrics["language_fields_filled"], 1)

    def test_existing_metadata_is_never_overwritten(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Preserve.in" tvg-name="Preserve" tvg-country="FR" tvg-language="fra" group-title="International",Preserve\n'
            "https://example.invalid/preserve.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, self.catalogue)
        self.assertIn('tvg-country="FR"', updated)
        self.assertIn('tvg-language="fra"', updated)
        self.assertEqual(metrics["entries_changed"], 0)

    def test_backup_entries_are_backfilled_but_review_queues_remain_untouched(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Example.in" tvg-name="Backup" group-title="Backup",Backup\n'
            "https://example.invalid/backup.m3u8\n"
            '#EXTINF:-1 tvg-id="Unknown.custom" tvg-name="Unknown" group-title="International",Unknown\n'
            "https://example.invalid/unknown.m3u8\n"
            '#EXTINF:-1 tvg-id="Example.in" tvg-name="Review" group-title="Not Playing",Review\n'
            "https://example.invalid/review.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, self.catalogue)
        self.assertIn('tvg-name="Backup" tvg-country="IN" tvg-language="hin" group-title="Backup",Backup', updated)
        self.assertIn('tvg-name="Review" group-title="Not Playing",Review', updated)
        self.assertIn('tvg-id="Unknown.custom" tvg-name="Unknown" tvg-language="und" group-title="International"', updated)
        self.assertNotIn('tvg-country="US"', updated)
        self.assertEqual(len(__import__("iptv_metadata_backfill").unresolved_country_entries(updated)), 1)
        self.assertEqual(
            [x for x in playlist.splitlines() if x.startswith(("http://", "https://"))],
            [x for x in updated.splitlines() if x.startswith(("http://", "https://"))],
        )
        self.assertEqual(metrics["entries_changed"], 2)
        self.assertEqual(metrics["fallback_entries"], 1)
        self.assertEqual(metrics["country_fields_filled"], 1)
        self.assertEqual(metrics["language_fields_filled"], 2)


    def test_known_channel_language_overrides_use_corrected_languages(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="TaazaTV.in@SD" tvg-name="Taaza TV" group-title="Indian Entertainment",Taaza TV\n'
            "https://example.invalid/taaza.m3u8\n"
            '#EXTINF:-1 tvg-id="MeiAlaiTV.in" tvg-name="Mei Alai TV" group-title="Indian Entertainment",Mei Alai TV\n'
            "https://example.invalid/meialai.m3u8\n"
        )
        catalogue = parse_catalogue(
            "id,name,country,languages\n"
            "TaazaTV.in,Taaza TV,IN,tam\n"
            "MeiAlaiTV.in,Mei Alai TV,IN,hin\n"
        )
        updated, _ = update_playlist(playlist, catalogue)
        self.assertIn('tvg-language="hin"', updated)
        self.assertIn('tvg-id="TaazaTV.in@SD"', updated)
        self.assertIn('tvg-language="tam"', updated)
        self.assertIn('tvg-id="MeiAlaiTV.in"', updated)

    def test_backup_channel_language_override_is_used_when_catalogue_has_no_match(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="DurontoTV.bd" tvg-name="Duronto TV" tvg-country="BD" group-title="Backup",Duronto TV\n'
            "https://example.invalid/duronto.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, {})
        self.assertIn('tvg-language="ben"', updated)
        self.assertEqual(metrics["language_fields_filled"], 1)
        self.assertEqual(len(active_gaps(updated)), 0)

    def test_catalogue_uses_channel_and_feed_languages_together(self):
        channels = [{"id": "Multi.in", "country": "IN", "languages": ["tam"]}]
        feeds = [{"channel": "Multi.in", "languages": ["hin", "eng"]}]
        catalogue = parse_catalogue(channels, feeds)
        self.assertEqual(catalogue["Multi.in"], ("IN", ("eng", "hin", "tam")))

    def test_all_original_urls_and_entry_count_are_preserved(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="Example.in" tvg-name="Example" group-title="Indian Movies",Example\n'
            "https://example.invalid/a.m3u8\n"
            '#EXTINF:-1 tvg-id="Unknown.custom" tvg-name="Unknown" group-title="International",Unknown\n'
            "https://example.invalid/b.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, self.catalogue)
        self.assertEqual(
            [x for x in playlist.splitlines() if x.startswith(("http://", "https://"))],
            [x for x in updated.splitlines() if x.startswith(("http://", "https://"))],
        )
        self.assertEqual(
            sum(x.startswith("#EXTINF:") for x in playlist.splitlines()),
            sum(x.startswith("#EXTINF:") for x in updated.splitlines()),
        )
        self.assertEqual(len(active_gaps(updated)), 0)



    def test_verified_exact_overrides_correct_existing_country_and_und_language(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="BiswaBangla24.us@SD" tvg-name="Biswa Bangla 24" tvg-country="BD" tvg-language="ben" group-title="Bangladesh",Biswa Bangla 24\n'
            "https://example.invalid/biswa.m3u8\n"
            '#EXTINF:-1 tvg-id="TakbeerTV.uk" tvg-name="Takbeer TV UK" tvg-country="GB" tvg-language="und" group-title="Religious",Takbeer TV UK\n'
            "https://example.invalid/takbeer.m3u8\n"
            '#EXTINF:-1 tvg-id="ZodiakTV.in@SD" tvg-name="Zodiak TV" tvg-country="IN" tvg-language="und" group-title="Indian Entertainment",Zodiak TV\n'
            "https://example.invalid/zodiak.m3u8\n"
            '#EXTINF:-1 tvg-id="019de785-3a0f-7a8d-aa40-1bc1d60c9817" tvg-name="TNT Sport 1" tvg-language="und" group-title="Sports",TNT Sport 1\n'
            "https://example.invalid/tnt.m3u8\n"
        )
        catalogue = parse_catalogue(
            "id,name,country,languages\n"
            "BiswaBangla24.us@SD,Biswa Bangla 24,BD,ben\n"
            "TakbeerTV.uk,Takbeer TV,GB,ara\n"
            "ZodiakTV.in@SD,Zodiak TV,IN,hin\n"
            "019de785-3a0f-7a8d-aa40-1bc1d60c9817,TNT Sports 1,US,spa\n"
        )
        updated, metrics = update_playlist(playlist, catalogue)
        self.assertIn('tvg-country="US"', updated)
        self.assertNotIn('tvg-country="BD"', updated)
        self.assertIn('tvg-id="TakbeerTV.uk" tvg-name="Takbeer TV UK" tvg-country="GB" tvg-language="urd;eng"', updated)
        self.assertIn('tvg-id="ZodiakTV.in@SD" tvg-name="Zodiak TV" tvg-country="IN" tvg-language="ben"', updated)
        self.assertIn('tvg-name="TNT Sport 1" tvg-country="GB" tvg-language="eng"', updated)
        self.assertEqual(updated.count('tvg-country="US"'), 1)
        self.assertEqual(updated.count('tvg-country="GB"'), 2)
        self.assertEqual(metrics["country_fields_corrected"], 1)
        self.assertEqual(metrics["country_fields_filled"], 1)
        self.assertEqual(metrics["language_fields_corrected"], 3)
        self.assertEqual(
            [line for line in playlist.splitlines() if line.startswith(("http://", "https://"))],
            [line for line in updated.splitlines() if line.startswith(("http://", "https://"))],
        )
        self.assertEqual(
            sum(line.startswith("#EXTINF:") for line in playlist.splitlines()),
            sum(line.startswith("#EXTINF:") for line in updated.splitlines()),
        )


    def test_silent_witness_language_is_corrected_without_url_changes(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="SilentWitness.uk" tvg-name="Silent Witness & New Tricks" tvg-country="GB" tvg-language="und" group-title="International",Silent Witness & New Tricks\n'
            "https://example.invalid/silent.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, {})
        self.assertIn('tvg-id="SilentWitness.uk" tvg-name="Silent Witness & New Tricks" tvg-country="GB" tvg-language="eng"', updated)
        self.assertIn("https://example.invalid/silent.m3u8", updated)
        self.assertEqual(metrics["language_fields_corrected"], 1)


    def test_remaining_verified_yupptv_and_samsung_feed_overrides(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="BestThrillerTV.intl" tvg-language="und" group-title="International",Best Thriller TV\n'
            "https://example.invalid/thriller.m3u8\n"
            '#EXTINF:-1 tvg-id="GBAJ400045P5" tvg-country="GB" tvg-language="und" group-title="International",Popflix\n'
            "https://example.invalid/popflix.m3u8\n"
            '#EXTINF:-1 tvg-id="Wipeout Xtra Powered by Banijay" tvg-country="US" tvg-language="eng" group-title="International",Wipeout Xtra Powered by Banijay\n'
            "https://example.invalid/wipeout.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, {})
        self.assertIn('tvg-id="BestThrillerTV.intl" tvg-language="eng"', updated)
        self.assertIn('tvg-id="GBAJ400045P5" tvg-country="GB" tvg-language="eng"', updated)
        self.assertIn('tvg-id="Wipeout Xtra Powered by Banijay" tvg-country="GB"', updated)
        self.assertEqual(
            [line for line in playlist.splitlines() if line.startswith(("http://", "https://"))],
            [line for line in updated.splitlines() if line.startswith(("http://", "https://"))],
        )

    def test_international_missing_languages_are_filled_from_exact_channel_records(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="CityChannelHD.in@SD" tvg-country="IN" group-title="Indian Entertainment",City Channel\n'
            "https://example.invalid/city.m3u8\n"
            '#EXTINF:-1 tvg-id="MalabarChannelLive.in@SD" tvg-country="IN" group-title="Indian Entertainment",Malabar Channel Live\n'
            "https://example.invalid/malabar.m3u8\n"
            '#EXTINF:-1 tvg-id="Nattuvartha.in@SD" tvg-country="IN" group-title="Indian Entertainment",Nattuvartha\n'
            "https://example.invalid/nattuvartha.m3u8\n"
            '#EXTINF:-1 tvg-id="SonyYay.in@SD" tvg-country="IN" group-title="Indian Entertainment",Sony Yay!\n'
            "https://example.invalid/sonyyay.m3u8\n"
            '#EXTINF:-1 tvg-id="ZeeTamil.in@HD" tvg-country="IN" group-title="Indian Entertainment",Zee Tamil\n'
            "https://example.invalid/zeetamil.m3u8\n"
            '#EXTINF:-1 tvg-id="Primired.ar@HD" tvg-country="AR" group-title="International",Primired\n'
            "https://example.invalid/primired.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, {})
        self.assertIn('tvg-id="CityChannelHD.in@SD" tvg-country="IN" tvg-language="mal"', updated)
        self.assertIn('tvg-id="MalabarChannelLive.in@SD" tvg-country="IN" tvg-language="mal"', updated)
        self.assertIn('tvg-id="Nattuvartha.in@SD" tvg-country="IN" tvg-language="mal"', updated)
        self.assertIn('tvg-id="SonyYay.in@SD" tvg-country="IN" tvg-language="hin;tam;tel;ben;mar;mal;kan;ori;eng"', updated)
        self.assertIn('tvg-id="ZeeTamil.in@HD" tvg-country="IN" tvg-language="tam"', updated)
        self.assertIn('tvg-id="Primired.ar@HD" tvg-country="AR" tvg-language="spa"', updated)
        self.assertEqual(
            [line for line in playlist.splitlines() if line.startswith(("http://", "https://"))],
            [line for line in updated.splitlines() if line.startswith(("http://", "https://"))],
        )

    def test_verified_country_and_language_for_cine_canal_and_dazn3(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="custom.cinecanal" tvg-country="AR" tvg-language="und" group-title="International",Cine Canal\n'
            "https://example.invalid/cinecanal.m3u8\n"
            '#EXTINF:-1 tvg-id="custom.dazn3" tvg-country="ES" tvg-language="und" group-title="Sports",DAZN 3\n'
            "https://example.invalid/dazn3.m3u8\n"
        )
        updated, metrics = update_playlist(playlist, {})
        self.assertIn('tvg-id="custom.cinecanal" tvg-country="AR" tvg-language="spa"', updated)
        self.assertIn('tvg-id="custom.dazn3" tvg-country="ES" tvg-language="spa"', updated)
        self.assertIn("https://example.invalid/cinecanal.m3u8", updated)
        self.assertIn("https://example.invalid/dazn3.m3u8", updated)

if __name__ == "__main__":
    unittest.main()
