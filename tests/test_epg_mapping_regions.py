"""Regression tests for regional EPG source-ID mapping."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from epg_mapping_policy import mapping_id_region_compatible
import epg_coverage
import generate_epg
import augment_epg_mapping_from_additional_sources as augment_epg


INDIA_FEED = "https://epgshare01.online/epgshare01/epg_ripper_IN4.xml.gz"
FREEEPG_GLOBAL_LITE = "https://www.free-epg.de/api/epg"


class EpgMappingRegionTests(unittest.TestCase):
    def test_foreign_country_suffix_is_rejected_even_on_exact_id_match(self):
        self.assertFalse(mapping_id_region_compatible("US", "IN", {"IN"}))

    def test_unqualified_numeric_id_from_a_foreign_regional_feed_is_rejected(self):
        self.assertFalse(mapping_id_region_compatible("US", "", {"IN"}))

    def test_id_suffix_matching_the_target_is_authoritative_in_a_mixed_feed(self):
        self.assertTrue(mapping_id_region_compatible("US", "US", {"IN"}))

    def test_target_and_source_id_with_same_region_are_accepted(self):
        self.assertTrue(mapping_id_region_compatible("IN", "IN", {"US"}))

    def test_explicit_curated_global_alias_overrides_region_mismatch(self):
        self.assertTrue(mapping_id_region_compatible("US", "GB", {"GB"}, explicit_override=True))

    def test_coverage_builder_rejects_discovery_channel_india_id_for_us_target(self):
        channel = {"tvg_id": "DiscoveryChannel.us", "country": "US"}
        self.assertFalse(epg_coverage.source_id_mapping_compatible(
            channel, "DISCOVERY.CHANNEL.in", INDIA_FEED
        ))
        self.assertFalse(epg_coverage.source_id_mapping_compatible(
            channel, "100869", INDIA_FEED
        ))

    def test_generator_rejects_discovery_channel_india_id_for_us_target(self):
        countries = {"DiscoveryChannel.us": "US"}
        self.assertFalse(generate_epg.source_mapping_id_compatible(
            "DiscoveryChannel.us", "DISCOVERY.CHANNEL.in", INDIA_FEED, countries
        ))
        self.assertFalse(generate_epg.source_mapping_id_compatible(
            "DiscoveryChannel.us", "100869", INDIA_FEED, countries
        ))

    def test_verified_global_aliases_remain_available(self):
        countries = {"TravelxpEnglish.us": "US", "WorldWarTV.us": "US"}
        uk_feed = "https://epgshare01.online/epgshare01/epg_ripper_UK1.xml.gz"
        self.assertTrue(generate_epg.source_mapping_id_compatible(
            "TravelxpEnglish.us", "Travelxp.uk", uk_feed, countries
        ))
        self.assertTrue(generate_epg.source_mapping_id_compatible(
            "WorldWarTV.us", "WorldWarTV.uk", uk_feed, countries
        ))

    def test_m3u_edit_targeted_feeds_have_explicit_regions(self):
        cases = {
            "BG1.xml.gz": "BG",
            "FR1.xml.gz": "FR",
            "HU1.xml.gz": "HU",
            "ID1.xml.gz": "ID",
            "LT1.xml.gz": "LT",
            "UA1.xml.gz": "UA",
            "US2.xml.gz": "US",
        }
        for filename, country in cases.items():
            with self.subTest(filename=filename):
                url = f"https://m3u-edit.com/epg-source.php?file={filename}"
                self.assertEqual(generate_epg.source_country_codes(url), {country})

    def test_freeepg_global_lite_is_targeted_but_not_mislabelled_as_a_country_feed(self):
        self.assertEqual(generate_epg.source_country_codes(FREEEPG_GLOBAL_LITE), set())
        self.assertIn(FREEEPG_GLOBAL_LITE, generate_epg.TARGETED_DISCOVERY_SOURCES)
        self.assertTrue(generate_epg.source_mapping_id_compatible(
            "AnandaTV.bd", "AnandaTV.bd", FREEEPG_GLOBAL_LITE, {"AnandaTV.bd": "BD"}
        ))
        self.assertFalse(generate_epg.source_mapping_id_compatible(
            "AnandaTV.bd", "AnandaTV.in", FREEEPG_GLOBAL_LITE, {"AnandaTV.bd": "BD"}
        ))

    def test_global_provider_feeds_are_not_assigned_a_country(self):
        for filename in ("BEIN1.xml.gz", "PLEX1.xml.gz"):
            with self.subTest(filename=filename):
                url = f"https://m3u-edit.com/epg-source.php?file={filename}"
                self.assertEqual(generate_epg.source_country_codes(url), set())

    def test_targeted_discovery_feeds_are_retained_for_custom_playlist_ids(self):
        self.assertIn(
            "https://m3u-edit.com/epg-source.php?file=UA1.xml.gz",
            generate_epg.TARGETED_DISCOVERY_SOURCES,
        )
        self.assertIn(
            "https://m3u-edit.com/epg-source.php?file=PLEX1.xml.gz",
            generate_epg.TARGETED_DISCOVERY_SOURCES,
        )

    def test_existing_bhi_channel_primary_is_preserved_with_optional_distinct_backup(self):
        playlist = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        lines = playlist.splitlines()
        entries = [
            (line, lines[index + 1].strip())
            for index, line in enumerate(lines[:-1])
            if line.startswith("#EXTINF:") and 'tvg-id="BHI.Channel.in"' in line
            and lines[index + 1].strip().startswith(("http://", "https://"))
        ]
        primary = [(line, url) for line, url in entries if 'group-title="Indian Bangla"' in line]
        backups = [(line, url) for line, url in entries if 'group-title="Backup"' in line]
        self.assertEqual(len(primary), 1, "Existing BHI Channel primary must be retained; discovery-only exclusions cannot remove it")
        self.assertLessEqual(len(backups), 1, "At most one distinct BHI alternate should be kept")
        if backups:
            self.assertNotEqual(primary[0][1], backups[0][1], "A backup must be a distinct stream, not a duplicate of the primary")
        self.assertIn('tvg-country="IN"', primary[0][0])
        self.assertIn('channel-id="BHI.Channel.in"', primary[0][0])
    def test_international_only_aliases_are_not_in_public_epg_registry(self):
        self.assertNotIn("custom.mggtv", epg_coverage.EPG_ALIASES)
        self.assertNotIn("custom.sport2ukraine", epg_coverage.EPG_ALIASES)

    def test_coverage_and_generator_share_the_same_region_policy(self):
        self.assertIs(epg_coverage.mapping_id_region_compatible, mapping_id_region_compatible)
        self.assertIs(generate_epg.mapping_id_region_compatible, mapping_id_region_compatible)

    def test_pakistan_freeepg_mapping_requires_exact_pk_source_ids(self):
        source = augment_epg.FREEEPG_PAKISTAN_SOURCE
        rows = [{
            "group": "Pakistani", "channel": "Geo News", "tvg_id": "GeoNews.pk",
            "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": "",
        }]
        channels = [{"tvg_id": "GeoNews.pk", "name": "Geo News", "group": "Pakistani", "country": "PK"}]
        hits = {source: {"geonews": {"GeoNews.pk"}}}
        updated, added, changed = augment_epg.apply_exact_source_matches(rows, channels, hits)
        self.assertEqual((added, changed), (1, 1))
        self.assertEqual(updated[0]["epg_id"], "GeoNews.pk")
        self.assertIn(source, updated[0]["source"])

    def test_pakistan_freeepg_mapping_rejects_indian_or_unqualified_ids(self):
        source = augment_epg.FREEEPG_PAKISTAN_SOURCE
        for source_id in ("GeoNews.in", "12345"):
            with self.subTest(source_id=source_id):
                rows = [{
                    "group": "Pakistani", "channel": "Geo News", "tvg_id": "GeoNews.pk",
                    "epg_id": "", "source": "", "status": "NO_GUIDE_HIT", "note": "",
                }]
                channels = [{"tvg_id": "GeoNews.pk", "name": "Geo News", "group": "Pakistani", "country": "PK"}]
                hits = {source: {"geonews": {source_id}}}
                updated, added, changed = augment_epg.apply_exact_source_matches(rows, channels, hits)
                self.assertEqual((added, changed), (0, 0))
                self.assertEqual(updated[0]["epg_id"], "")


if __name__ == "__main__":
    unittest.main()
