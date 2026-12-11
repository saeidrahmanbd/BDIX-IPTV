import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from augment_epg_mapping_from_additional_sources import apply_exact_source_matches, playlist_channels


class AdditionalIndianSourceMappingTests(unittest.TestCase):
    def test_appends_unique_provider_ids_and_sources_to_existing_mapping(self):
        rows = [{
            "group": "Indian Bangla",
            "channel": "Colors Bangla",
            "tvg_id": "ColorsBangla.in",
            "epg_id": "legacy.colors.bangla",
            "source": "https://legacy.example/epg.xml",
            "status": "MAPPED",
            "note": "Existing verified mapping.",
        }]
        channels = [{"tvg_id": "ColorsBangla.in", "name": "Colors Bangla"}]
        source_hits = {
            "https://provider-a.example/epg.xml": {
                "colorsbangla": {"ColorsBangla.in@SD"}
            },
            "https://provider-b.example/epg.xml": {
                "colorsbangla": {"ColorsBangla.in@HD"}
            },
            "https://provider-c.example/epg.xml": {
                "colorsbangla": {"ColorsBangla.in@HD"}
            },
        }

        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set()
        )

        row = updated[0]
        self.assertEqual(
            row["epg_id"],
            "legacy.colors.bangla | ColorsBangla.in@HD | ColorsBangla.in@SD",
        )
        self.assertEqual(
            row["source"],
            "https://legacy.example/epg.xml | "
            "https://provider-a.example/epg.xml | "
            "https://provider-b.example/epg.xml | "
            "https://provider-c.example/epg.xml",
        )
        self.assertEqual(row["status"], "MAPPED")
        self.assertIn("Existing verified mapping.", row["note"])
        self.assertEqual(added_ids, 2)
        self.assertEqual(updated_channels, 1)

    def test_new_exact_match_creates_mapping_without_claiming_schedule_coverage(self):
        rows = [{
            "group": "Indian Movies",
            "channel": "Goldmines Movies",
            "tvg_id": "GoldminesMovies.in@SD",
            "epg_id": "",
            "source": "",
            "status": "NO_GUIDE_HIT",
            "note": "",
        }]
        channels = [{
            "tvg_id": "GoldminesMovies.in@SD",
            "name": "Goldmines Movies",
        }]
        source_hits = {
            "https://provider.example/epg.xml": {
                "goldminesmovies": {"GoldminesMovies.in"}
            }
        }

        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set()
        )

        self.assertEqual(updated[0]["epg_id"], "GoldminesMovies.in")
        self.assertEqual(updated[0]["status"], "MAPPED_ID_ONLY")
        self.assertEqual(added_ids, 1)
        self.assertEqual(updated_channels, 1)

    def test_pakistan_exact_names_map_only_from_pakistan_open_epg_feed(self):
        source = "https://www.open-epg.com/files/pakistan.xml.gz"
        rows = [
            {"group": "Pakistani", "channel": "PTV Home", "tvg_id": "PTVHome.pk@SD",
             "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": ""},
            {"group": "Pakistani", "channel": "PTV Sports", "tvg_id": "PTVSports.pk@SD",
             "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": ""},
            {"group": "Pakistani", "channel": "Green Entertainment", "tvg_id": "green.entertainment.pk",
             "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": ""},
        ]
        channels = [
            {"tvg_id": "PTVHome.pk@SD", "name": "PTV Home", "country": "PK"},
            {"tvg_id": "PTVSports.pk@SD", "name": "PTV Sports", "country": "PK"},
            {"tvg_id": "green.entertainment.pk", "name": "Green Entertainment", "country": "PK"},
        ]
        source_hits = {source: {
            "ptvhome": {"PTVHome.pk"},
            "ptvsports": {"PTVSports.pk"},
            "greenentertainment": {"GreenEntertainment.pk"},
        }}
        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set(), source_countries={source: {"PK"}}
        )
        self.assertEqual([row["epg_id"] for row in updated], [
            "PTVHome.pk", "PTVSports.pk", "GreenEntertainment.pk"
        ])
        self.assertTrue(all(row["status"] == "MAPPED_ID_ONLY" for row in updated))
        self.assertTrue(all(source in row["source"] for row in updated))
        self.assertEqual(added_ids, 3)
        self.assertEqual(updated_channels, 3)

    def test_country_mismatch_does_not_map_same_display_name(self):
        india_source = "https://epgshare01.online/epgshare01/epg_ripper_IN1.xml.gz"
        rows = [{
            "group": "Pakistani", "channel": "PTV Home", "tvg_id": "PTVHome.pk@SD",
            "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": "",
        }]
        channels = [{"tvg_id": "PTVHome.pk@SD", "name": "PTV Home", "country": "PK"}]
        source_hits = {india_source: {"ptvhome": {"PTVHome.in"}}}
        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set(), source_countries={india_source: {"IN"}}
        )
        self.assertEqual(updated[0]["epg_id"], "")
        self.assertEqual(added_ids, 0)
        self.assertEqual(updated_channels, 0)

    def test_playlist_mapping_discovery_excludes_review_and_new_queues(self):
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        with TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "IPTV-Playlist.m3u"
            playlist.write_text(
                '#EXTM3U\\n'
                '#EXTINF:-1 tvg-id="Active.pk" tvg-name="Active PTV" tvg-country="PK" group-title="Pakistani",Active PTV\\n'
                'https://example.test/active.m3u8\\n'
                '#EXTINF:-1 tvg-id="Review.pk" tvg-name="Review PTV" group-title="Review",Review PTV\\n'
                'https://example.test/review.m3u8\\n'
                '#EXTINF:-1 tvg-id="Queue.pk" tvg-name="Queue PTV" group-title="New Channels",Queue PTV\\n'
                'https://example.test/queue.m3u8\\n'
                '#EXTINF:-1 tvg-id="Backup.pk" tvg-name="Backup PTV" group-title="Backup",Backup PTV\\n'
                'https://example.test/backup.m3u8\\n',
                encoding="utf-8",
            )
            with patch("augment_epg_mapping_from_additional_sources.PLAYLISTS", (playlist,)):
                channels = playlist_channels()
        self.assertEqual([channel["tvg_id"] for channel in channels], ["Active.pk"])
        self.assertEqual(channels[0]["country"], "PK")

    def test_strict_locked_identity_is_never_extended(self):
        rows = [{
            "group": "Indian Entertainment",
            "channel": "Locked Channel",
            "tvg_id": "LockedChannel.in",
            "epg_id": "trusted.locked.id",
            "source": "https://trusted.example/epg.xml",
            "status": "MAPPED",
            "note": "Strict identity lock.",
        }]
        channels = [{"tvg_id": "LockedChannel.in", "name": "Locked Channel"}]
        source_hits = {
            "https://other.example/epg.xml": {
                "lockedchannel": {"other.provider.id"}
            }
        }

        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets={"LockedChannel.in"}
        )

        self.assertEqual(updated[0]["epg_id"], "trusted.locked.id")
        self.assertEqual(updated[0]["source"], "https://trusted.example/epg.xml")
        self.assertEqual(added_ids, 0)
        self.assertEqual(updated_channels, 0)

    def test_ambiguous_source_name_is_not_added(self):
        rows = [{
            "group": "Indian Entertainment",
            "channel": "Colors Cineplex",
            "tvg_id": "ColorsCineplex.in",
            "epg_id": "",
            "source": "",
            "status": "NO_GUIDE_HIT",
            "note": "",
        }]
        channels = [{"tvg_id": "ColorsCineplex.in", "name": "Colors Cineplex"}]
        source_hits = {
            "https://ambiguous.example/epg.xml": {
                "colorscineplex": {"ColorsCineplex.in", "ColorsCineplexHD.in"}
            }
        }

        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set()
        )

        self.assertEqual(updated[0]["epg_id"], "")
        self.assertEqual(added_ids, 0)
        self.assertEqual(updated_channels, 0)


if __name__ == "__main__":
    unittest.main()
