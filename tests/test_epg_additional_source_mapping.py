import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from augment_epg_mapping_from_additional_sources import (
    FREEEPG_GLOBAL_LITE_SOURCE, apply_exact_source_matches, playlist_channels,
)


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

    def test_playlist_channel_discovery_includes_active_bd_and_in_groups_only(self):
        content = "\n".join([
            '#EXTM3U',
            '#EXTINF:-1 tvg-id="AnandaTV.bd" tvg-name="Ananda TV" group-title="Bangladesh",Ananda TV',
            'https://stream.example/ananda.m3u8',
            '#EXTINF:-1 tvg-id="ColorsBangla.in" tvg-name="Colors Bangla" group-title="Indian Bangla",Colors Bangla',
            'https://stream.example/colors.m3u8',
            '#EXTINF:-1 tvg-id="ReviewChannel.bd" tvg-name="Review Channel" group-title="Review",Review Channel',
            'https://stream.example/review.m3u8',
            '#EXTINF:-1 tvg-id="UKChannel.uk" tvg-name="UK Channel" group-title="International",UK Channel',
            'https://stream.example/uk.m3u8',
        ])
        with tempfile.TemporaryDirectory() as folder:
            playlist = Path(folder) / "IPTV-Playlist.m3u"
            playlist.write_text(content, encoding="utf-8")
            with patch("augment_epg_mapping_from_additional_sources.PLAYLISTS", (playlist,)):
                channels = playlist_channels()

        self.assertEqual({item["tvg_id"] for item in channels}, {"AnandaTV.bd", "ColorsBangla.in"})
        self.assertEqual({item["country"] for item in channels}, {"BD", "IN"})

    def test_freeepg_global_lite_adds_only_exact_bangladesh_suffix_ids(self):
        rows = [{
            "group": "Bangladesh",
            "channel": "Ananda TV",
            "tvg_id": "AnandaTV.bd",
            "epg_id": "",
            "source": "",
            "status": "NO_GUIDE_HIT",
            "note": "",
        }]
        channels = [{
            "tvg_id": "AnandaTV.bd",
            "name": "Ananda TV",
            "country": "BD",
        }]
        source_hits = {
            FREEEPG_GLOBAL_LITE_SOURCE: {
                "ananda": {"AnandaTV.bd", "AnandaTV.in"}
            },
            "https://india.example/epg.xml": {
                "ananda": {"AnandaTV.in"}
            },
        }

        updated, added_ids, updated_channels = apply_exact_source_matches(
            rows, channels, source_hits, locked_targets=set()
        )

        self.assertEqual(updated[0]["epg_id"], "AnandaTV.bd")
        self.assertEqual(updated[0]["source"], FREEEPG_GLOBAL_LITE_SOURCE)
        self.assertEqual(updated[0]["status"], "MAPPED_ID_ONLY")
        self.assertEqual(added_ids, 1)
        self.assertEqual(updated_channels, 1)

    def test_freeepg_global_lite_rejects_unqualified_and_foreign_ids_for_bd(self):
        rows = [{
            "group": "Bangladesh", "channel": "Ananda TV", "tvg_id": "AnandaTV.bd",
            "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": "",
        }]
        channels = [{"tvg_id": "AnandaTV.bd", "name": "Ananda TV", "country": "BD"}]
        for source_ids in ({"AnandaTV"}, {"AnandaTV.in"}, {"AnandaTV.uk"}):
            with self.subTest(source_ids=source_ids):
                source_hits = {FREEEPG_GLOBAL_LITE_SOURCE: {"ananda": source_ids}}
                updated, added_ids, _ = apply_exact_source_matches(
                    [dict(rows[0])], channels, source_hits, locked_targets=set()
                )
                self.assertEqual(updated[0]["epg_id"], "")
                self.assertEqual(added_ids, 0)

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
