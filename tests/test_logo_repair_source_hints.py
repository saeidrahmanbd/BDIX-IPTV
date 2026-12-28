"""Source regression tests for exact active-channel logo repairs."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import re
import sys
import unittest
import tempfile
import hashlib
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import repair_playlist_logos as logo_repair
import logo_source_catalog as logo_source_catalog


class LogoRepairSourceTests(unittest.TestCase):
    def test_samsung_channel_logos_use_exact_region_ids_and_official_cdn_assets(self):
        expected = {
            "Xplore": "INBA4900023QJ_20220427T054726SQUARE.png_20220427054727.png",
            "Mattel Jr.": "US4500002UB_20260421T141738SQUARE.png",
            "Al-Ataba Al-Alawiya Quran TV": "tv_logo.webp",
        }
        for channel, filename in expected.items():
            with self.subTest(channel=channel):
                hint = logo_source_catalog.DIRECT_LOGO_HINTS[channel]
                if channel == "Al-Ataba Al-Alawiya Quran TV":
                    self.assertEqual(hint["url"], "https://www.imamali.net/design/image/temp/tv_logo.webp")
                else:
                    self.assertTrue(hint["url"].startswith("https://tvpnlogopus.samsungcloud.tv/"))
                    self.assertTrue(hint["url"].endswith(filename))
                self.assertIn("Alawi Shrine" if channel == "Al-Ataba Al-Alawiya Quran TV" else "Samsung", hint["source"])
                self.assertTrue(hint["page"])
                self.assertTrue(hint["license"])

    @patch("logo_source_catalog.fetch_bytes")
    def test_find_page_logo_parses_img_attributes(self, fetch_bytes):
        fetch_bytes.return_value = (
            b'<html><img src="/assets/shikor-logo.png" alt="Shikor TV Canada logo"></html>',
            "text/html",
        )
        self.assertEqual(
            logo_source_catalog.find_page_logo("https://example.org/channel"),
            "https://example.org/assets/shikor-logo.png",
        )

    @patch("logo_source_catalog.fetch_bytes")
    def test_find_page_logo_parses_open_graph_attributes(self, fetch_bytes):
        fetch_bytes.return_value = (
            b'<html><head><meta property="og:image" content="/assets/channel-logo.png"></head></html>',
            "text/html",
        )
        self.assertEqual(
            logo_source_catalog.find_page_logo("https://example.org/channel", allow_og_image=True),
            "https://example.org/assets/channel-logo.png",
        )

    def test_barbie_and_discovery_kids_use_exact_regional_artwork(self):
        barbie = logo_source_catalog.DIRECT_LOGO_HINTS["Barbie and Friends"]
        self.assertIn("provider-static.plex.tv", barbie["url"])
        self.assertIn("PLEX_Barbie_and_Friends_Horizontal_Cover_Art", barbie["url"])
        self.assertEqual(barbie["format"], "JPG")
        self.assertIn("worldscreen.com", barbie["page"])
        self.assertIn("Mattel", barbie["source"])
        self.assertIn("cover artwork", barbie["license"])

        self.assertIn("friends-tv.png", logo_repair.MISASSIGNED_LOCAL_LOGOS["barbie and friends"])
        self.assertNotIn("friends-tv.png", logo_repair.BAD_ASSETS)
        self.assertNotIn("friends-tv.png", logo_repair.MISASSIGNED_LOCAL_LOGOS.get("friends tv", set()))

        four_in_a_bed = logo_source_catalog.DIRECT_LOGO_HINTS["Four in a Bed"]
        self.assertIn("metadata-static.plex.tv", four_in_a_bed["url"])
        self.assertIn("watch.plex.tv/en-GB/live-tv/channel/four-in-a-bed", four_in_a_bed["page"])
        self.assertIn("Four in a Bed", four_in_a_bed["source"])
        self.assertIn("cover artwork", four_in_a_bed["license"])

        discovery = logo_source_catalog.DIRECT_LOGO_HINTS["Discovery Kids Brazil"]
        self.assertIn("Discovery_Kids_2021_2D_sin_wordmark.svg", discovery["url"])
        self.assertIn("commons.wikimedia.org/wiki/File:", discovery["page"])
        self.assertIn("Latin America Discovery Kids logo", discovery["source"])
        self.assertIn("PD-textlogo", discovery["license"])

    def test_new_missing_logo_sources_are_exact_and_attributed(self):
        direct = logo_source_catalog.DIRECT_LOGO_HINTS
        names = [
            "Bangla Jago TV", "Xplore", "Mattel Jr.", "Al-Ataba Al-Alawiya Quran TV", "SportOutdoor tv", "That's 80s", "EN | FX2",
            "Tennis TV Classics", "Nick Jr East", "ID Investigation Discovery",
            "Trace Gospel Nigeria and East Africa", "Trace Gospel Southern Africa",
            "Travel Channel East", "DanceTV EDM Mainstage", "DanceTV Minimal Tech",
            "Persiana Latino", "First Music Channel Russia", "Barbie and Friends", "Discovery Kids Brazil", "Four in a Bed",
        ]
        for name in names:
            with self.subTest(name=name):
                self.assertTrue(direct[name]["url"])
                self.assertTrue(direct[name]["page"])
                self.assertTrue(direct[name]["source"])
                self.assertTrue(direct[name]["license"])

    def test_image_magic_signature_overrides_mismatched_mime_when_format_is_not_pinned(self):
        png = b"\x89PNG\r\n\x1a\n" + (b"\x00" * 256)
        jpeg = b"\xff\xd8\xff" + (b"\x00" * 256)
        self.assertTrue(logo_source_catalog.valid_image(png, "image/jpeg"))
        self.assertTrue(logo_source_catalog.valid_image(jpeg, "image/png"))
        self.assertFalse(logo_source_catalog.valid_image(png, "image/jpeg", "JPEG"))

    def test_logo_only_render_preserves_nonlogo_content_and_trailing_newlines(self):
        for original in (
            "#EXTM3U\n#EXTINF:-1 tvg-name=\"Channel\" group-title=\"Review\",Channel\nhttps://example.org/live.m3u8\n",
            "#EXTM3U\n#EXTINF:-1 tvg-name=\"Channel\" group-title=\"Review\",Channel\nhttps://example.org/live.m3u8\n\n",
        ):
            lines = original.splitlines()
            output = [
                logo_repair.set_logo(line, "https://raw.githubusercontent.com/example/logos/channel.png")
                if line.startswith("#EXTINF:") else line
                for line in lines
            ]
            updated = logo_repair.render_updated_playlist(output, original)
            strip_logo = lambda value: re.sub(r'\s+tvg-logo="[^"]*"', "", value)
            self.assertEqual(strip_logo(updated), strip_logo(original))
            self.assertEqual(len(updated) - len(updated.rstrip("\n")), len(original) - len(original.rstrip("\n")))

    def test_wow_kidz_tamil_uses_official_brand_wordmark_without_hindi_suffix(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["WOW Kidz Tamil"]
        self.assertIn("yt3.ggpht.com", hint["url"])
        self.assertIn("youtube.com/channel/", hint["page"])
        self.assertIn("without the incorrect Hindi-language suffix", hint["license"])

    def test_channel_52_uses_published_original_logo_source(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["Channel 52"]
        self.assertEqual(hint["url"], "https://wsrv.nl/?url=cdn.risingbd.com%2Fmedia%2FimgAll%2F2013December%2F4420131228144155.jpg")
        self.assertIn("risingbd.com", hint["page"])
        self.assertIn("logo", hint["license"].casefold())

    def test_superseded_placeholder_assets_are_quarantined_but_verified_channel_52_is_allowed(self):
        self.assertNotIn("channel-52.png", logo_repair.BAD_ASSETS)
        for name in ("channel-52-converted-56518832e7.png", "jtv-bangla.png", "classic-movies-27994c39.png", "wow-kidz-tamil.png"):
            with self.subTest(asset=name):
                self.assertIn(name, logo_repair.BAD_ASSETS)

    def test_alone_uses_a_direct_validated_commons_asset_url(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["Alone"]
        self.assertTrue(hint["url"].startswith("https://upload.wikimedia.org/wikipedia/commons/"))
        self.assertIn("Alone_%28Leftfield_Pictures_TV_series%29_logo.svg", hint["url"])
        self.assertIn("commons.wikimedia.org/wiki/File:Alone_", hint["page"])
        self.assertIn("history.com/shows/alone", hint["license_url"])

    def test_zainabia_logo_source_is_identity_attributed(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["Zainabia Channel"]
        self.assertIn("ZAINABIA", hint["license"].upper())
        self.assertIn("zainabiachannel.co.in", hint["license_url"])
        self.assertIn("shialivetv.com", hint["url"])

    @patch("repair_playlist_logos.file_is_valid", return_value=True)
    @patch("logo_source_catalog.valid_image", return_value=True)
    @patch("logo_source_catalog.fetch_bytes")
    def test_canonical_name_collision_preserves_existing_asset_and_uses_digest_name(
        self, fetch_bytes, valid_image, file_is_valid
    ):
        raw = b"\\x89PNG\\r\\n\\x1a\\nverified-new-logo-bytes"
        fetch_bytes.return_value = (raw, "image/png")
        with tempfile.TemporaryDirectory() as directory:
            logo_repair.LOGOS = Path(directory)
            canonical = Path(directory) / "colors-gujarati.png"
            canonical.write_bytes(b"existing-different-logo")
            result = logo_repair.download_exact_asset(
                "Colors Gujarati", {"url": "https://example.org/logo.png", "format": "PNG"},
                canonical_name=True,
            )
            self.assertNotEqual(result, canonical.name)
            self.assertTrue(result.startswith("colors-gujarati-"))
            self.assertEqual(canonical.read_bytes(), b"existing-different-logo")
            self.assertEqual((Path(directory) / result).read_bytes(), raw)

    def test_image_extension_is_sniffed_when_source_uses_octet_stream(self):
        self.assertEqual(
            logo_repair.detected_image_extension(b"\xff\xd8\xff" + b"jpeg", "application/octet-stream"),
            ".jpg",
        )
        self.assertEqual(
            logo_repair.detected_image_extension(b"RIFF0000WEBP" + b"webp", "application/octet-stream"),
            ".webp",
        )
        self.assertEqual(
            logo_repair.detected_image_extension(b"\x89PNG\r\n\x1a\n" + b"png", "application/octet-stream"),
            ".png",
        )

    def test_recovered_local_logo_overrides_are_exact_existing_assets(self):
        expected = {
            "asian sony max 2": "sony-max-2.png",
            "raj music telugu": "raj-musix-telugu-720p-e8fd0fb178.png",
            "rengoni tv": "rengoni.png",
            "allo cine": "allo-cine-1080p.png",
            "news 21 bangla": "news-21-bangla-tv.png",
        }
        for channel, filename in expected.items():
            with self.subTest(channel=channel):
                self.assertEqual(logo_repair.LOCAL_OVERRIDES[channel], filename)
                self.assertTrue(logo_repair.file_is_valid(ROOT / "logos" / filename))

    def test_ekids_and_floracing_have_exact_attributed_logo_sources(self):
        ekids = logo_repair.EXTRA_DIRECT_HINTS["EKids"]
        self.assertEqual(ekids["url"], "https://upload.wikimedia.org/wikipedia/commons/8/8f/E-Kids_logo_2024.svg")
        self.assertEqual(ekids["page"], "https://commons.wikimedia.org/wiki/File:E-Kids_logo_2024.svg")
        self.assertIn("Creative Commons Attribution 4.0", ekids["license"])
        self.assertEqual(ekids["license_url"], "https://creativecommons.org/licenses/by/4.0/")
        floracing = logo_repair.EXTRA_DIRECT_HINTS["FloRacing"]
        self.assertEqual(floracing["url"], "https://a.jsrdn.com/hls/22883/floracing-247/logo_20231219_225054_24.png")
        self.assertEqual(floracing["page"], "https://github.com/iptv-org/database/issues/27573")
        self.assertIn("FloRacing 24/7", floracing["license"])

    def test_international_logo_sources_are_exact_and_attributed(self):
        expected = {
            "Diema": (
                "https://upload.wikimedia.org/wikipedia/commons/d/d5/Diema_Bulgaria_logo.svg",
                "https://commons.wikimedia.org/wiki/File:Diema_Bulgaria_logo.svg",
            ),
            "MBC Mood": (
                "https://upload.wikimedia.org/wikipedia/commons/1/12/MBC_Mood_Logo.png",
                "https://commons.wikimedia.org/wiki/File:MBC_Mood_Logo.png",
            ),
            "Cinecanal Panregional": (
                "https://upload.wikimedia.org/wikipedia/commons/e/e6/CinecanalLA.png",
                "https://commons.wikimedia.org/wiki/File:CinecanalLA.png",
            ),
        }
        for channel, (asset_url, source_page) in expected.items():
            with self.subTest(channel=channel):
                hint = logo_repair.EXTRA_DIRECT_HINTS[channel]
                self.assertEqual(hint["url"], asset_url)
                self.assertEqual(hint["page"], source_page)
                self.assertTrue(hint["license"])

    def test_new_official_logo_sources_are_exact_and_attributed(self):
        direct = logo_source_catalog.DIRECT_LOGO_HINTS
        self.assertEqual(direct["RiC today"]["url"], "https://www.dwdl.de/images/1612969583_rictoday.jpg")
        self.assertEqual(direct["RiC today"]["format"], "JPG")
        self.assertEqual(direct["Comedy Tadka"]["url"], "https://blr1.vultrobjects.com/images/trademark/6309201/imageshrine/87714ed108b8a456e0ee3c50185f2c49.jpg")
        self.assertEqual(direct["Comedy Tadka"]["format"], "JPG")
        self.assertIn("2724565-comedy-tadka", direct["Comedy Tadka"]["page"])
        self.assertIn("Sarthak Entertainment", direct["Comedy Tadka"]["source"])
        self.assertIn("dwdl.de/nachrichten/81489", direct["RiC today"]["page"])
        self.assertIn("Your Family Entertainment", direct["RiC today"]["source"])
        self.assertEqual(direct["Arena Life"]["url"], "https://www.cem.bg/files/176457840753645.png")
        self.assertNotIn("Sky Sport LaLiga", direct)  # TVCL file is community-uploaded, not an official broadcaster asset.
        self.assertEqual(direct["Eliminatorias CONCACAF"]["url"], "https://www.concacaf.com/media/1u3p4uhx/concacaf_qualifiers_logo_primary_pos.png")
        self.assertEqual(direct["Hum Sitarey"]["url"], "https://humnetwork.tv/wp-content/uploads/2018/12/sitaray.jpg")
        self.assertEqual(direct["Hum Sitarey"]["format"], "JPEG")
        self.assertIn("humnetwork.tv/channels-2", direct["Hum Sitarey"]["page"])
        self.assertEqual(direct["Velayat TV"]["url"], "https://raw.githubusercontent.com/shayanline/iptv-iran/main/assets/logos/VelayatTV.ir.png")
        self.assertIn("velayat.tv/aboutus", direct["Velayat TV"]["license_url"])
        pages = logo_source_catalog.DIRECT_PAGE_HINTS
        self.assertEqual(pages["Tarab"], ("https://shahid.mbc.net/en/livestream/Tarab/livechannel-49922763510387", True))
        self.assertEqual(pages["Al Sunnah TV"], ("https://www.youtube.com/channel/UCROKYPep-UuODNwyipe6JMw", True))
        self.assertEqual(direct["Chikitoonz"]["url"], "https://chikitoonz.com/cdn/shop/t/36/assets/logo-ct.webp?v=107293329233434205971792114251")
        self.assertEqual(
            pages["Racing Victoria"],
            ("https://www.racingvictoria.com.au/about-us/who-we-are", False),
        )
        self.assertNotIn("Persiana Vibe", pages)

    def test_wwe_superstar_central_uses_exact_trademark_image_asset(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["WWE Superstar Central"]
        self.assertEqual(hint["url"], "https://static.trademarkia.com/images/99048431")
        self.assertIn("ww-superstar-central-99048431", hint["page"])
        self.assertIn("World Wrestling Entertainment", hint["license"])

    def test_shikor_prefers_explicit_logo_on_official_site_then_partner_page(self):
        hints = logo_source_catalog.DIRECT_PAGE_HINTS["Shikor TV Canada"]
        self.assertEqual(hints[0], ("https://shikortvcanada.com/", False))
        self.assertEqual(hints[1], ("https://www.jagobd.com/shikortv", True))

    def test_channel16_ru_asset_is_quarantined_from_general_reuse(self):
        self.assertIn("16-a308b78988.png", logo_repair.BAD_ASSETS)

    def test_generated_fallback_art_is_disabled(self):
        self.assertFalse(logo_repair.ALLOW_GENERATED_FALLBACKS)
        self.assertTrue(callable(logo_repair.make_generated_fallback))

    def test_4_sides_tv_asset_is_quarantined_as_a_misapplied_generic(self):
        self.assertIn("4-sides-tv-6a436fa007.png", logo_repair.GENERIC_ASSETS)

    def test_hi_yah_uses_exact_channel_logo_from_plex_catalogue(self):
        hint = logo_repair.EXTRA_DIRECT_HINTS["Hi-Yah!"]
        self.assertEqual(hint["url"], "https://provider-static.plex.tv/discover/logos/f/439.png")
        self.assertIn("hi-yah", hint["page"])
        self.assertIn("Plex", hint["license"])

    def test_registry_lookup_without_channel_id_requires_exact_channel_name(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            logo_dir = root / "logos"
            logo_dir.mkdir()
            logo = logo_dir / "4-sides-tv-6a436fa007.png"
            logo.write_bytes(b"placeholder")
            registry_path = root / "registry.json"
            raw_url = logo_repair.raw_url(logo.name)
            registry_path.write_text(
                __import__("json").dumps({
                    f"IPTV-Playlist.m3u||4 SiDES TV|{raw_url}": {
                        "status": "third_party_verified",
                        "source_url": "https://jiotvimages.cdn.jio.com/dare_images/images/4sites.png",
                        "notes": "Exact 4 SiDES TV logo",
                    }
                }),
                encoding="utf-8",
            )
            with patch.object(logo_repair, "REGISTRY_PATH", registry_path), patch.object(logo_repair, "is_valid_local_logo_reference", return_value=True):
                self.assertIsNone(
                    logo_repair.find_registered_logo("IPTV-Playlist.m3u", {}, "Raatdin Bangla")
                )

    def test_registry_lookup_returns_exact_name_match(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            logo_dir = root / "logos"
            logo_dir.mkdir()
            logo = logo_dir / "raatdin-bangla.png"
            logo.write_bytes(b"verified-logo")
            registry_path = root / "registry.json"
            raw_url = logo_repair.raw_url(logo.name)
            registry_path.write_text(
                __import__("json").dumps({
                    f"IPTV-Playlist.m3u||Raatdin Bangla|{raw_url}": {
                        "status": "third_party_verified",
                        "source_url": "https://raatdinbangla.com/",
                        "notes": "Official broadcaster logo",
                    }
                }),
                encoding="utf-8",
            )
            with patch.object(logo_repair, "LOGOS", logo_dir), patch.object(logo_repair, "REGISTRY_PATH", registry_path), patch.object(logo_repair, "is_valid_local_logo_reference", return_value=True), patch.object(logo_repair, "file_is_valid", return_value=True):
                self.assertEqual(
                    logo_repair.find_registered_logo("IPTV-Playlist.m3u", {}, "Raatdin Bangla"),
                    "raatdin-bangla.png",
                )

    def test_recovered_logo_hints_are_identity_attributed(self):
        expected = {
            "Raatdin Bangla": ("raatdinbangla.com", "raatdin-logo-transparent.png"),
            "KTN TV": ("iptv-org.github.io/channels/pk/KTN", "Sindhi_TV_KTN.jpg"),
            "Fazal TV": ("FazalTV.pk@SD", "c0fvKia.png"),
        }
        for channel, (source_marker, asset_marker) in expected.items():
            with self.subTest(channel=channel):
                hint = logo_repair.EXTRA_DIRECT_HINTS[channel]
                self.assertIn(source_marker, hint["page"] + hint["license"])
                self.assertIn(asset_marker, hint["url"])

    def test_adult_backup_channels_are_exempt_from_logo_repair(self):
        for name in ("Evil Angel", "Pink Erotic 2", "Pink Erotic 3", "Pink Erotic 5", "Pink Erotic 7", "Pink Erotic 8"):
            with self.subTest(channel=name):
                self.assertTrue(
                    logo_repair.is_adult_playlist_entry(
                        "International-Playlist.m3u", "Backup", "custom." + logo_repair.norm_key(name), logo_repair.norm_key(name)
                    )
                )
        self.assertFalse(
            logo_repair.is_adult_playlist_entry(
                "International-Playlist.m3u", "Backup", "custom.news", logo_repair.norm_key("MBC Mood")
            )
        )

    def test_invalid_relative_logo_is_removed_only_from_protected_review_queues(self):
        line = (
            '#EXTINF:-1 tvg-id="review.channel" tvg-name="Review Channel" '
            'tvg-logo="logos/missing-review-logo.png" group-title="Review",Review Channel'
        )
        with patch.object(logo_repair, "is_valid_local_logo_reference", return_value=False):
            updated, removed = logo_repair.strip_invalid_review_logo_reference(
                line, "Review", "logos/missing-review-logo.png"
            )
        self.assertTrue(removed)
        self.assertNotIn("tvg-logo=", updated)
        self.assertIn('group-title="Review"', updated)
        self.assertIn('tvg-id="review.channel"', updated)

    def test_invalid_relative_logo_is_not_removed_from_primary_groups(self):
        line = '#EXTINF:-1 tvg-id="primary.channel" tvg-name="Primary" tvg-logo="logos/missing.png" group-title="Sports",Primary'
        with patch.object(logo_repair, "is_valid_local_logo_reference", return_value=False):
            updated, removed = logo_repair.strip_invalid_review_logo_reference(
                line, "Sports", "logos/missing.png"
            )
        self.assertFalse(removed)
        self.assertEqual(updated, line)

    def test_existing_logo_replacement_preserves_noncanonical_attribute_order(self):
        line = (
            '#EXTINF:-1 group-title="International" tvg-language="eng" '
            'tvg-logo="https://old.example/logo.jpg" tvg-name="Diema" '
            'tvg-id="Diema.bg@SD",Diema'
        )
        updated = logo_repair.set_logo(
            line, "https://raw.githubusercontent.com/example/logos/diema.png"
        )
        strip_logo = lambda value: re.sub(r'\s+tvg-logo="[^"]*"', "", value)
        self.assertEqual(strip_logo(updated), strip_logo(line))
        self.assertLess(updated.index('group-title="'), updated.index('tvg-language="'))
        self.assertLess(updated.index('tvg-name="'), updated.index('tvg-id="'))
        self.assertIn('tvg-logo="https://raw.githubusercontent.com/example/logos/diema.png"', updated)

    def test_new_logo_attribute_preserves_existing_attribute_order(self):
        line = '#EXTINF:-1 group-title="International" tvg-name="Diema" tvg-id="Diema.bg@SD",Diema'
        updated = logo_repair.set_logo(
            line, "https://raw.githubusercontent.com/example/logos/diema.png"
        )
        strip_logo = lambda value: re.sub(r'\s+tvg-logo="[^"]*"', "", value)
        self.assertEqual(strip_logo(updated), strip_logo(line))
        self.assertLess(updated.index('group-title="'), updated.index('tvg-name="'))
        self.assertLess(updated.index('tvg-name="'), updated.index('tvg-id="'))

    def test_render_updated_playlist_preserves_crlf_endings(self):
        original = (
            "#EXTM3U\r\n"
            '#EXTINF:-1 group-title="International" tvg-name="Diema",Diema\r\n'
            "https://example.invalid/live.m3u8\r\n"
        )
        lines = original.splitlines()
        lines[1] = logo_repair.set_logo(
            lines[1], "https://raw.githubusercontent.com/example/logos/diema.png"
        )
        updated = logo_repair.render_updated_playlist(lines, original)
        self.assertEqual(updated.count("\r\n"), original.count("\r\n"))
        self.assertNotIn("\n", updated.replace("\r\n", ""))

    def test_new_logo_attribute_is_inserted_before_group_title(self):
        line = '#EXTINF:-1 tvg-id="sample.bd" tvg-name="Sample TV" group-title="New Channels",Sample TV'
        updated = logo_repair.set_logo(
            line, "https://raw.githubusercontent.com/example/logos/sample.png"
        )
        keys = re.findall(r'([A-Za-z0-9_-]+)="([^"]*)"', updated)
        self.assertEqual([key for key, _ in keys], ["tvg-id", "tvg-name", "tvg-logo", "group-title"])


    def test_official_sky_tudn_accn_cooking_and_globetrotters_logos_are_identity_matched(self):
        expected = {
            "Sky Cinema Action": "Sky_Cinema_Action_-_2021_logo.png",
            "Sky Cinema Collection": "Sky_Cinema_Collection_-_2021_logo.png",
            "Sky Cinema Family": "Sky_Cinema_Family_-_2021_logo.png",
            "Sky Cinema Suspense": "Sky_Cinema_Suspense_-_Logo_2021.png",
            "Sky Cinema Uno": "Sky_Cinema_Uno_-_Logo_2020.svg",
            "TUDN": "TUDN_Logo.svg",
            "TUDN MX": "TUDN_Logo.svg",
            "USA ACCN": "ACC_Network_ESPN_logo.svg",
            "Harlem Globetrotters": "Harlem_Globetrotters_Logo.png",
            "Cooking Channel": "Cooking_Channel.svg",
        }
        for channel, asset in expected.items():
            with self.subTest(channel=channel):
                hint = logo_repair.EXTRA_DIRECT_HINTS[channel]
                self.assertIn(asset, hint["url"])
                self.assertIn("commons.wikimedia.org/wiki/File:", hint["page"])
                self.assertTrue(hint["license"])


    def test_verified_international_and_religious_logo_sources_are_exact(self):
        expected = {
            "Travel XP Bangla": "Txphd_logo_2015.png",
            "Saudi Quran": "86vzT1LT.jpg",
            "CRTV (Chile)": "WhatsApp-Image-2026-06-06-at-13.49.04.jpeg",
            "Quran Radio TV SMC": "fullhd_ce9abfb9b99a2a7aa2a605386ac93f22e74ec48e.png",
        }
        for channel, asset in expected.items():
            with self.subTest(channel=channel):
                hint = logo_repair.EXTRA_DIRECT_HINTS[channel]
                self.assertIn(asset, hint["url"])
                self.assertTrue(hint["page"])
                self.assertTrue(hint["license"])

    def test_mytime_us_variant_reuses_the_same_verified_local_brand_logo(self):
        self.assertEqual(
            logo_repair.LOCAL_OVERRIDES["mytime movie network us"],
            "mytime-movie-network.png",
        )
        self.assertTrue(logo_repair.file_is_valid(ROOT / "logos" / "mytime-movie-network.png"))


    def test_peace_tv_and_floracing_use_exact_existing_local_assets(self):
        expected = {
            "peace tv": "peace-tv-english.png",
            "floracing": "floracing-24-7.png",
        }
        for channel, asset in expected.items():
            with self.subTest(channel=channel):
                self.assertEqual(logo_repair.LOCAL_OVERRIDES[channel], asset)
                self.assertTrue(logo_repair.file_is_valid(ROOT / "logos" / asset))


    def test_exact_logo_downloads_forward_source_referer_headers(self):
        class Response:
            headers = {"Content-Type": "image/png"}

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self, limit):
                return b"\\x89PNG\\r\\n\\x1a\\n"

        with patch.object(logo_source_catalog, "urlopen", return_value=Response()) as mocked:
            logo_source_catalog.fetch_bytes(
                "https://assets.mbcmood.com/channels/test.png",
                referer="https://mbcmood.com/",
            )
        request = mocked.call_args.args[0]
        self.assertEqual(request.get_header("Referer"), "https://mbcmood.com/")


    def test_researched_exact_logo_sources_match_channel_identities(self):
        direct = logo_source_catalog.DIRECT_LOGO_HINTS
        expected = {
            "Chrono": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/imwzux.png",
            "Colour Blind": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/idvans.png",
            "Best Thriller TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/ewehpt.png",
            "Horror TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/horror-tv.png",
            "Kung Fu+": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/kung-fu.png",
            "Love 2 Hate TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/vfjgky.png",
            "Outer Vision TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/ewwdxf.png",
            "Sci-Fi World": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/oxsgsi.png",
            "Space Series": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/epxndj.png",
            "Tensions TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/tensions-tv.png",
            "Unchained TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/gjwmjv.png",
            "Urban Action": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/urban-action.png",
            "Oye Music": "https://jiotvimages.cdn.jio.com/dare_images/images/channel/f61c3b5bb79f9be2c6ac08a6f93fa59e.png",
            "Genie K-Drama": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/US2000012KX_20260819T010653SQUARE.png",
            "Genie K-Movie": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/US200001137_20260819T010646SQUARE.png",
            "Popflix": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/GBAJ400045P5_20250107T025757SQUARE.png",
            "Wipeout Xtra Powered by Banijay": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/GBBD3000001QB_20250107T030832SQUARE.png",
            "Rana Cable Music": "http://ranacabletv.alwaysdata.net/images/rana%20_cable_music.png",
            "Al Wafa Tarim TV": "https://i.ibb.co/3yfMjmf/logo-3.png",
            "Win+ Sport": "https://upload.wikimedia.org/wikipedia/commons/b/b0/Win_Sports%2B_logo.svg",
            "DSports 1": "https://upload.wikimedia.org/wikipedia/commons/4/42/DSports.svg",
            "RugbyPass TV": "https://info.rugbypass.tv/images/rptv-logo-new.svg",
            "Muslim Network TV": "https://www.muslimnetwork.tv/wp-content/uploads/2020/12/MNTV_White_Logo%404x.png",
            "The Islamic Network (TIN TV)": "https://www.theislamicnetwork.org/data/media/page_691dc254194131.56694355.png",
        }
        for channel, asset_url in expected.items():
            with self.subTest(channel=channel):
                self.assertEqual(direct[channel]["url"], asset_url)
                self.assertTrue(direct[channel]["page"])
                self.assertTrue(direct[channel]["source"])
                self.assertTrue(direct[channel]["license"])
        self.assertEqual(
            logo_source_catalog.DIRECT_PAGE_HINTS["SportOutdoor tv"],
            ("https://www.sportoutdoor.tv/chi_siamo", False),
        )



    def test_second_wave_exact_logo_sources_are_attributed(self):
        direct = logo_source_catalog.DIRECT_LOGO_HINTS
        expected = {
            "Vevo Schlager Pop": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/DEBC21000022L_20250107T024438SQUARE.png",
            "DanceTV Algorhythm": "https://www.lyngsat.com/logo/tv/dd/dance-tv-nl.png",
            "Persiana Vibe": "https://www.lyngsat.com/logo/tv/pp/persiana-vibe-fr.png",
            "Wild West TV": "https://image.xumo.com/v1/channels/channel/99951356/168x168.png?type=color_onBlack",
            "NASCAR": "https://image.xumo.com/v1/channels/channel/99951413/168x168.png?type=color_onBlack",
            "Silent Witness & New Tricks": "https://canvas-lb.tubitv.com/opts/Nbi04He3-VcD9g==/2601f920-7f1b-4a8f-a583-00b77ede189e/CHgQeDoFMS4xLjZAAQ==",
            "Cornhole TV": "https://cdn.tvpassport.com/image/station/240x135/v2/s125196_h15_aa.png",
            "Qatar Quran TV": "https://gulf-times.com/gulftimes/uploads/images/2026/02/16/417825.jpg",
            "FrankenPlus": "https://commons.wikimedia.org/wiki/Special:Redirect/file/Franken_Plus_Logo_2021.svg",
            "RUBY": "https://images.seeklogo.com/logo-png/48/1/perviy-muzikalny-logo-png_seeklogo-489994.png",
            "Cowboy Channel": "https://a.jsrdn.com/hls/23180/cowboy-channel/poster_20250512_172554.jpg",
            "Rana Cable Movie": "http://ranacabletv.alwaysdata.net/images/Rana_Cable_Movie.png",
            "Bang Bang TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/dxqsmq.png",
            "Best Action TV": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/qxnpms.png",
            "Pickle TV": "https://media.unreel.me/prod/freelivesports/logo/63fba2fd-ea9b-485f-bc45-44b1eef221a5",
        }
        for channel, asset_url in expected.items():
            with self.subTest(channel=channel):
                self.assertEqual(direct[channel]["url"], asset_url)
                self.assertTrue(direct[channel]["page"])
                self.assertTrue(direct[channel]["source"])
                self.assertTrue(direct[channel]["license"])
        for channel, expected_page in {
            "MVMT Culture": ("https://thegrapplingnetwork.com/", False),
            "Rana Cable TV": ("http://ranacabletv.alwaysdata.net/", False),
            "Tennis TV Classics": ("https://www.tennistv.com/", False),
        }.items():
            with self.subTest(channel=channel):
                self.assertEqual(logo_source_catalog.DIRECT_PAGE_HINTS[channel], expected_page)


    def test_additional_exact_channel_page_hints(self):
        expected = {
            "FX2": ("https://shernik.com/live/fx2/", True),
            "EN | FX2": ("https://shernik.com/live/fx2/", True),
            "Highway Thru Hell": ("https://www.weathergroup.com/shows/highway-thru-hell", False),
            "Comedy Tadka": ("https://www.yupptv.com/channels/comedy-tadka/live", False),
            "Bang Bang TV": ("https://www.yupptv.com/channels/bang-bang-tv/live", False),
            "Best Action TV": ("https://www.yupptv.com/channels/best-action-tv/live", False),
            "RiC today": ("https://www.yfe.tv/ric-today", False),
            "RS Sports 2": ("https://www.rsnewswebtv.com.br/pagina/historia-dos-canais-da-rs-news", False),
            "Channel 16 Israel": ("https://ch16.co.il/", False),
        }
        for channel, page in expected.items():
            with self.subTest(channel=channel):
                self.assertEqual(logo_source_catalog.DIRECT_PAGE_HINTS[channel], page)
        self.assertNotIn("Escape TV", logo_source_catalog.DIRECT_LOGO_HINTS)

if __name__ == "__main__":
    unittest.main()
