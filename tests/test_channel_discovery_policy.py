import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
# [manual-new-channel-discovery] Retry expanded production discovery after guard-only skip (2026-12-18).
# [manual-new-channel-discovery] Run the expanded source sweep after the permanent denylist repair (2026-12-18).
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discover_bd_in_new_queues import (
    PERMANENTLY_BANNED_CHANNEL_NAMES, PERMANENTLY_BANNED_CHANNEL_IDS, DISCOVERY_COUNTRY_REVIEW_HOLD_NAMES, canonical_channel_name, SOURCES,
    evaluate, extinf, explicit_foreign_country, prohibited_channel, purge_forbidden_existing_queue_rows,
    is_indian_discovery_candidate, known_indian_forbidden_category, iptv_discovery_genre,
    normalize_queue_logo, normalize_existing_queue_roles, channel_identity_keys, identity_id_conflicts, parse, queue_extinf, insert_queue_rows,
    url_identity_index, with_url_corroboration,
)


class ChannelDiscoveryPolicyTests(unittest.TestCase):
    def test_indian_farming_and_agriculture_are_not_eligible_primary_genres(self):
        for name in ("Indian Farming TV", "Krishi Darshan", "Agri World", "Agriculture Today", "Horticulture Channel"):
            with self.subTest(name=name):
                attrs = {"tvg-country": "IN", "tvg-id": "SampleChannel.in", "group-title": "Agriculture"}
                candidate, reason = evaluate("India", attrs, name, "https://example.org/live/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_permanently_banned_names_are_blocked_with_quality_and_country_suffixes(self):
        names = [
            "E-Vidya 10 (576p) (India)", "E-Vidya 11 (576p) (India)",
            "E-Vidya 12 (576p) (India)", "E-Vidya 4 (576p) (India)",
            "E-Vidya 5 (576p) (India)", "E-Vidya 6 (576p) (India)",
            "E-Vidya 7 (576p) (India)", "E-Vidya 8 (576p) (India)",
            "E-Vidya 9 (576p) (India)", "Friends TV (1080p) (India)", "Friends TV KB",
            "Bangla Jago TV", "DD Bharati", "Food Food",
            "XXTreme Jobs Hindi", "Power Turk",
            "Safari TV Tamil (Not 24/7)", "CVR Health", "Vokta TV (720p)",
            "NM Media Channel HD (1080p) [Not 24/7]",
            "BTV HD", "Zodiak TV (1080p)", "Nepal 1 (396p)",
        ]
        self.assertEqual(len(PERMANENTLY_BANNED_CHANNEL_NAMES), 54)
        self.assertEqual(len(PERMANENTLY_BANNED_CHANNEL_IDS), 36)
        for name in names:
            with self.subTest(name=name):
                self.assertIn(canonical_channel_name(name), PERMANENTLY_BANNED_CHANNEL_NAMES)
                self.assertEqual(prohibited_channel({"tvg-name": name}, name), "permanently banned channel")

    def test_permanently_banned_ids_block_renamed_aliases_and_quality_suffixes(self):
        examples = [
            ("Nepal1.in@SD", "Nepal 1 news feed"),
            ("4SiDESTV.in@HD", "Renamed regional feed"),
            ("DDIndia.in@SD", "Renamed news feed"),
            ("GlobalPunjab.in", "Punjabi alternative stream"),
            ("JanTV.in@SD", "Education HD"),
            ("KaumudyTV.in@HD", "Alternate Kaumudy"),
            ("JeevanTV.in@SD", "Generic Malayalam TV"),
            ("MeiAlaiTV.in", "Tamil entertainment"),
            ("MadhimugamTV.in", "Regional feed"),
            ("BanglaJagoTV.in@HD", "Bangla Jago alternate"),
            ("DDBharati.in@HD", "DD Bharati alternate"),
            ("FoodFood.in@HD", "Food Food alternate"),
            ("XXTremeJobsHindi.in@SD", "XXTreme Jobs alternate"),
            ("PowerTurkTV.tr@HD", "Power Turk alternate"),
            ("CVRHealth.in@SD", "Renamed CVR Health feed"),
            ("VoktaTV.bd@SD", "Renamed Vokta TV feed"),
            ("NMMediaChannelHD.in@SD", "Renamed NM Media feed"),
            ("ZodiakTV.in@SD", "Renamed Zodiak feed"),
            ("JaihindTV.in@SD", "Jaihind Malayalam news feed"),
        ]
        for channel_id, alias in examples:
            with self.subTest(channel_id=channel_id):
                self.assertEqual(
                    prohibited_channel(
                        {"tvg-id": channel_id, "channel-id": channel_id,
                         "tvg-country": "IN", "group-title": "New Channels"},
                        alias,
                    ),
                    "permanently banned channel",
                )

    def test_exceptional_international_news_channels_remain_curated_but_are_not_discovery_candidates(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        exceptions = {
            "AlJazeera.qa": ("QA", "Al Jazeera"),
            "custom.bbcworld": ("GB", "BBC World"),
            "CNN.us": ("US", "CNN"),
            "DWNews.de": ("DE", "DW News"),
        }
        for channel_id, (country, name) in exceptions.items():
            with self.subTest(channel_id=channel_id):
                rows = [line for line in playlist.splitlines() if line.startswith("#EXTINF:") and f'tvg-id="{channel_id}"' in line]
                self.assertTrue(rows, f"owner-curated row missing: {channel_id}")
                attrs = {"tvg-id": channel_id, "channel-id": channel_id, "tvg-country": country, "group-title": "News"}
                reason = prohibited_channel(attrs, name, iptv_discovery=True)
                self.assertIsNotNone(reason)
                candidate, reason = evaluate(country, attrs, name, "https://example.org/news/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_jaihind_tv_remains_removed_and_permanently_excluded(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertNotIn('tvg-id="JaihindTV.in@SD"', playlist)
        self.assertEqual(
            prohibited_channel({"tvg-id": "JaihindTV.in@SD", "channel-id": "JaihindTV.in@SD",
                                "tvg-country": "IN", "group-title": "New Channels"},
                               "Jaihind TV", iptv_discovery=True),
            "permanently banned channel",
        )

    def test_programme_based_indian_group_corrections_and_language_metadata(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        expected = {
            "AlankarTV.in@SD": "Indian Entertainment",
            "TabbarHits.in": "Indian Music",
            "MahuaPlay.in@SD": "Indian Movies",
            "TamilVisionTV.ca@SD": "Indian Entertainment",
        }
        for channel_id, group in expected.items():
            with self.subTest(channel_id=channel_id):
                rows = [line for line in playlist.splitlines() if line.startswith("#EXTINF:") and f'tvg-id="{channel_id}"' in line]
                primary = [
                    line for line in rows
                    if 'tvg-chno="' in line and 'group-title="Backup"' not in line
                    and 'group-title="Review"' not in line
                    and 'group-title="New Channels"' not in line
                    and 'group-title="New Backups"' not in line
                ]
                self.assertEqual(len(primary), 1)
                self.assertIn(f'group-title="{group}"', primary[0])
                primary_number = re.search(r'tvg-chno="([^"]+)"', primary[0]).group(1)
                backups = [line for line in rows if 'group-title="Backup"' in line]
                for backup in backups:
                    # Backup is a protected non-primary queue and is intentionally
                    # unnumbered by strip_queue_channel_numbers.py.
                    self.assertNotIn('tvg-chno="', backup)
        international_playlist = (Path(__file__).resolve().parents[1] / "International-Playlist.m3u").read_text(encoding="utf-8")
        mbc_rows = [
            line for line in international_playlist.splitlines()
            if line.startswith("#EXTINF:") and 'tvg-id="MBCBollywood.ae"' in line
        ]
        self.assertEqual(len(mbc_rows), 1)
        mbc_language = re.search(r'tvg-language="([^"]+)"', mbc_rows[0])
        self.assertIsNotNone(mbc_language)
        self.assertIn("ara", mbc_language.group(1).split(";"))
        self.assertRegex(playlist, r'tvg-id="NTCTV.in@SD".*tvg-language="tam"|tvg-language="tam".*tvg-id="NTCTV.in@SD"')

    def test_safari_tv_tamil_is_blocked_without_blocking_main_safari_tv(self):
        attrs = {"tvg-id": "SafariTV.in@SD", "tvg-name": "Safari TV Tamil (Not 24/7)"}
        self.assertEqual(
            prohibited_channel(attrs, "Safari TV Tamil (Not 24/7)"),
            "permanently banned channel",
        )
        self.assertIsNone(
            prohibited_channel({"tvg-id": "SafariTV.in@SD", "tvg-name": "Safari TV"}, "Safari TV")
        )

    def test_permanently_banned_channels_are_purged_from_existing_review_queues(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="TaazaTV.in@SD" tvg-name="Taaza TV" tvg-country="IN" group-title="New Channels",Taaza TV\n'
            "https://example.invalid/taaza.m3u8\n"
            '#EXTINF:-1 tvg-id="PulariTV.in@SD" tvg-name="Pulari TV" tvg-country="IN" group-title="New Channels",Pulari TV\n'
            "https://example.invalid/pulari.m3u8\n"
            '#EXTINF:-1 tvg-id="Nepal1.in@SD" tvg-name="Nepal 1" tvg-country="IN" group-title="Review",Nepal 1\n'
            "https://example.invalid/nepal1.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(removed, ["Taaza TV", "Pulari TV", "Nepal 1"])
        self.assertNotIn("Taaza TV", filtered)
        self.assertNotIn("Nepal 1", filtered)
        self.assertNotIn("Pulari TV", filtered)

    def test_discovery_preflight_cleanup_preserves_valid_queue_and_primary_rows(self):
        from cleanup_discovery_queues import clean_existing_queue_rows

        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            playlist.write_text(
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-id="Owner.bd" tvg-name="Owner Channel" tvg-country="BD" group-title="Bangladesh",Owner Channel\n'
                "https://example.org/owner.m3u8\n"
                '#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh Channel" tvg-country="BD" group-title="New Channels",Fresh Channel\n'
                "https://example.org/fresh.m3u8\n"
                '#EXTINF:-1 tvg-id="BTLTV.nl@SD" tvg-name="BTL TV" tvg-country="NL" x-discovery-source-country="BD" group-title="New Channels",BTL TV\n'
                "https://example.org/btl.m3u8\n"
                '#EXTINF:-1 tvg-id="ZodiakTV.in@SD" tvg-name="Zodiak TV" tvg-country="IN" group-title="New Backups",Zodiak TV\n'
                "https://example.org/zodiak.m3u8\n"
                '#EXTINF:-1 tvg-id="OldReview.bd" tvg-name="Old Review" group-title="Review",Old Review\n'
                "https://example.org/review.m3u8\n",
                encoding="utf-8",
            )
            removed = clean_existing_queue_rows(playlist)
            result = playlist.read_text(encoding="utf-8")

        self.assertEqual(set(removed), {"BTL TV", "Zodiak TV"})
        self.assertIn("Owner Channel", result)
        self.assertIn("Fresh Channel", result)
        self.assertIn("Old Review", result)
        self.assertNotIn("BTL TV", result)
        self.assertNotIn("Zodiak TV", result)

    def test_discovery_preflight_removes_exact_owner_authorized_rows_from_every_group(self):
        from cleanup_discovery_queues import clean_existing_queue_rows

        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            playlist.write_text(
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-id="HistoryHunters.us@HD" tvg-name="History Hunters" group-title="Documentaries",History Hunters\n'
                "https://example.org/history-hunters.m3u8\n"
                '#EXTINF:-1 tvg-id="bhi.channel.in" tvg-name="BHI Channel" group-title="Backup",BHI Channel\n'
                "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8\n"
                '#EXTINF:-1 tvg-id="bhi.channel.in" tvg-name="BHI Channel" group-title="Backup",BHI Channel alternate\n'
                "https://different.example/bhichannel/alternate.m3u8\n"
                '#EXTINF:-1 tvg-id="SafeerTV.uk" tvg-name="Safeer TV" group-title="Review",Safeer TV\n'
                "https://example.org/safeer.m3u8\n"
                '#EXTINF:-1 tvg-id="Owner.bd" tvg-name="Owner Channel" group-title="Bangladesh",Owner Channel\n'
                "https://example.org/owner.m3u8\n"
                '#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh Channel" group-title="New Channels",Fresh Channel\n'
                "https://example.org/fresh.m3u8\n",
                encoding="utf-8",
            )
            removed = clean_existing_queue_rows(playlist)
            result = playlist.read_text(encoding="utf-8")

        self.assertEqual(removed, ["History Hunters", "BHI Channel", "Safeer TV"])
        self.assertNotIn('tvg-name="History Hunters"', result)
        self.assertNotIn('tvg-name="Safeer TV"', result)
        self.assertNotIn("https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8", result)
        self.assertIn("https://different.example/bhichannel/alternate.m3u8", result)
        self.assertIn("Owner Channel", result)
        self.assertIn("Fresh Channel", result)

    def test_indian_news_and_unverified_or_non_islamic_religious_channels_are_rejected(self):
        examples = [
            ("Sample News Channel", "News"),
            ("Sample Religious Channel", "Religious"),
            ("Christian TV", "Religious"),
            ("Network 10", "New Channels"),
            ("Saam TV", "New Backups"),
            ("Total TV Haryana", "New Backups"),
            ("Calvary TV", "New Channels"),
            ("Santvani Channel", "New Channels"),
            ("Sharnam TV", "New Channels"),
            ("Sai TV", "New Channels"),
            ("Zee Business", "New Channels"),
        ]
        for name, group in examples:
            with self.subTest(name=name, group=group):
                attrs = {"group-title": group, "tvg-country": "IN"}
                self.assertIsNotNone(prohibited_channel(attrs, name, iptv_discovery=True))
    def test_darshana_tv_is_classified_as_indian_religious(self):
        attrs = {"tvg-country": "IN", "tvg-id": "DarshanaTV.in@SD", "group-title": "Indian Entertainment"}
        reason = prohibited_channel(attrs, "Darshana TV", iptv_discovery=True)
        self.assertIsNotNone(reason)
        self.assertIn("religious", reason)

    def test_mh_one_music_is_allowed_but_mh_one_prime_remains_blocked(self):
        music = {"tvg-country": "IN", "tvg-id": "Mh1Music.in@SD", "group-title": "Indian Music"}
        prime = {"tvg-country": "IN", "tvg-id": "MH1Prime.in@SD", "group-title": "Indian Entertainment"}
        self.assertIsNone(prohibited_channel(music, "MH One Music", iptv_discovery=True))
        self.assertIn("MH One Prime", prohibited_channel(prime, "MH One Prime", iptv_discovery=True))

    def test_explicit_foreign_country_is_rejected_even_when_name_matches_indian_alias(self):
        attrs = {"tvg-country": "US", "tvg-id": "Doraemon.us@SD", "group-title": "New Channels"}
        self.assertEqual(
            prohibited_channel(attrs, "Doraemon", iptv_discovery=True),
            "channel country US is outside Bangladesh/India/Pakistan",
        )

    def test_explicit_foreign_ids_are_rejected_even_when_listed_in_bd_feed(self):
        examples = [
            ("BTLTV.nl@SD", "BTL TV", "NL", "BD"),
            ("QelloConcertsbyStingray.ca@SD", "Qello Concerts by Stingray", "CA", "IN"),
        ]
        for channel_id, name, country, source in examples:
            with self.subTest(channel_id=channel_id):
                attrs = {"tvg-id": channel_id, "x-discovery-source-country": source}
                self.assertEqual(explicit_foreign_country(attrs, name), country)
                self.assertIn("outside Bangladesh/India/Pakistan", prohibited_channel(
                    attrs, name, source, discovery=True, iptv_discovery=True
                ))

    def test_regional_diaspora_channel_with_ca_id_is_excluded_from_india_feed(self):
        # Owner policy (PR #647 / this repair): other countries are excluded from
        # automatic discovery, and a source feed's label is never country proof.
        # A CA-identified channel therefore cannot enter through an India feed.
        attrs = {
            "tvg-id": "GaundaPunjabTV.ca@SD", "tvg-country": "CA",
            "tvg-language": "pan", "group-title": "Entertainment",
            "x-discovery-source-country": "IN",
        }
        candidate, reason = evaluate("India", attrs, "Gaunda Punjab TV", "https://example.org/punjabi/live.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("outside", reason)
    def test_indian_id_suffix_applies_indian_genre_restrictions_even_in_bd_source_feed(self):
        for channel_id, name, genre in [
            ("NationalGeographic.in@HD", "National Geographic", "Documentary"),
            ("NationalGeographicWild.in@HD", "National Geographic Wild", "Documentary"),
            ("AnimalPlanet.in@SD", "Animal Planet", "Documentary"),
            ("DiscoveryChannel.in@HD", "Discovery Channel", "Documentary"),
            ("HistoryTV18.in@HD", "History TV18", "Documentary"),
            ("DiscoveryTurbo.in@HD", "Discovery Turbo India", "Documentary"),
            ("NickJr.in@SD", "Nick Jr.", "Kids"),
        ]:
            with self.subTest(channel_id=channel_id):
                attrs = {"tvg-id": channel_id, "x-discovery-source-country": "BD", "group-title": genre}
                self.assertTrue(is_indian_discovery_candidate(attrs, name))
                candidate, reason = evaluate("Bangladesh", attrs, name, "https://example.org/channel/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_queue_country_metadata_uses_explicit_id_before_source_feed(self):
        line = extinf(
            {"tvg-id": "NationalGeographic.in@HD", "tvg-name": "National Geographic"},
            "National Geographic", "New Channels", "BD",
        )
        self.assertIn('tvg-country="IN"', line)

    def test_foreign_country_queue_rows_are_purged(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="BTLTV.nl@SD" x-discovery-source-country="BD" group-title="New Channels",BTL TV\n'
            "https://example.org/btl.m3u8\n"
            '#EXTINF:-1 tvg-id="ValidBD.bd@SD" x-discovery-source-country="BD" group-title="New Channels",Valid BD\n'
            "https://example.org/valid-bd.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(removed, ["BTL TV"])
        self.assertNotIn("BTL TV", filtered)
        self.assertIn("Valid BD", filtered)

    def test_indian_id_suffix_overrides_stale_foreign_metadata_and_rejects_kids(self):
        attrs = {"tvg-country": "US", "tvg-id": "DisneyChannel.in@HD", "group-title": "Kids"}
        candidate, reason = evaluate("India", attrs, "Disney Channel", "https://example.org/disney/index.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("kids", reason)
    def test_indian_channel_id_overrides_source_feed_and_rejects_kids_genre(self):
        attrs = {
            "x-discovery-source-country": "BD", "tvg-country": "IN",
            "tvg-id": "DisneyChannel.in@HD", "group-title": "Kids",
        }
        candidate, reason = evaluate("Bangladesh", attrs, "Disney Channel", "https://example.org/disney/index.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("kids", reason)
    def test_indian_religious_channels_are_not_eligible_even_when_islamic(self):
        examples = [
            ("Islamic TV", "SampleChannel.in"), ("Q TV", "QTV.in"),
            ("Madani TV", "MadaniTV.in"), ("Peace TV", "PeaceTV.in"),
            ("Quran TV", "QuranTV.in"), ("Al Huda", "AlHuda.in"),
            ("FGN Channel", "FGNChannel.in"), ("iPlus TV", "iPlusTV.in"),
            ("Channel WIN", "ChannelWIN.in"),
        ]
        for name, channel_id in examples:
            attrs = {"group-title": "Religious", "tvg-country": "IN", "tvg-id": channel_id}
            with self.subTest(name=name):
                candidate, reason = evaluate("India", attrs, name, "https://example.org/religious/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_indian_kids_are_rejected_for_new_discovery(self):
        for name, group in [
            ("Kids TV", "Kids"), ("Cartoon Network", "Entertainment"),
            ("Green Gold TV", "Entertainment"), ("Pogo", "Entertainment"),
            ("Disney Channel", "Kids"), ("Nick Jr.", "Kids"),
        ]:
            with self.subTest(name=name, group=group):
                attrs = {"group-title": group, "tvg-country": "IN", "tvg-id": "SampleChannel.in"}
                candidate, reason = evaluate("India", attrs, name, "https://example.org/kids/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_indian_only_movies_music_and_entertainment_are_eligible(self):
        for name, group in [
            ("Star Sports", "Sports"), ("Sony Sports Ten 1 HD", "Entertainment"),
            ("Unite8 Sports 1", "Entertainment"), ("Kabaddi 24x7", "Entertainment"),
            ("Pickleball Now", "Entertainment"), ("Eurosport India", "Entertainment"),
            ("Cricket 24", "Cricket"), ("Football Live", "Football"),
            ("Discovery Channel", "Knowledge"), ("National Geographic", "Documentary"),
            ("National Geographic Wild", "Documentary"), ("Animal Planet", "Entertainment"),
            ("History TV18", "Documentary"), ("Discovery Turbo India", "Documentary"),
            ("Corporate Channel", "Business"), ("Money TV", "Finance"),
            ("Education TV", "Education"), ("Krishi Darshan", "Agriculture"),
            ("Kids TV", "Kids"), ("Islamic TV", "Religious"),
        ]:
            attrs = {"group-title": group, "tvg-country": "IN", "tvg-id": "SampleChannel.in"}
            with self.subTest(name=name, group=group):
                candidate, reason = evaluate("India", attrs, name, "https://example.org/not-eligible/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
        for name, group in [
            ("Drama Entertainment", "Entertainment"), ("Hindi Movies", "Movies"),
            ("Bollywood Music", "Music"),
        ]:
            attrs = {"group-title": group, "tvg-country": "IN", "tvg-id": "SampleChannel.in"}
            with self.subTest(name=name, group=group):
                candidate, reason = evaluate("India", attrs, name, "https://example.org/eligible/index.m3u8")
                self.assertIsNotNone(candidate, reason)
    def test_bangladesh_channels_of_prohibited_indian_genres_remain_eligible(self):
        for name, group in [
            ("Bangla News", "News"), ("Bangla Sports", "Sports"), ("Kids Bangla", "Kids"),
            ("Education Bangladesh", "Education"), ("Knowledge Bangla", "Knowledge"),
            ("Business Bangladesh", "Business"), ("Islamic Bangla", "Religious"),
        ]:
            attrs = {"group-title": group, "tvg-country": "BD", "tvg-id": "SampleChannel.bd"}
            with self.subTest(name=name):
                self.assertIsNone(prohibited_channel(attrs, name, iptv_discovery=True))

    def test_existing_prohibited_indian_education_queue_rows_are_purged(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="Vyas Channel" tvg-country="IN" group-title="New Channels",Vyas Channel\n'
            "https://example.invalid/vyas.m3u8\n"
            '#EXTINF:-1 tvg-name="Shiksha TV" tvg-id="ShikshaTV.in" group-title="New Backups",Shiksha TV\n'
            "https://example.invalid/shiksha.m3u8\n"
            '#EXTINF:-1 tvg-name="Gyandarshan HD" tvg-country="IN" group-title="New Backups",Gyandarshan HD\n'
            "https://example.invalid/gyandarshan.m3u8\n"
            '#EXTINF:-1 tvg-name="Channel 24" tvg-country="BD" group-title="New Channels",Channel 24\n'
            "https://example.invalid/channel24.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(removed, ["Vyas Channel", "Channel 24"])
        self.assertIn("Shiksha TV", filtered)
        self.assertIn("Gyandarshan HD", filtered)
        self.assertNotIn("Channel 24", filtered)

    def test_new_backups_are_not_subject_to_discovery_country_or_genre_filter(self):
        playlist = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="SonySportsTen1.in" tvg-country="IN" group-title="New Channels",'
            'Sony Sports Ten 1\n'
            'https://example.invalid/sony-sports-new.m3u8\n'
            '#EXTINF:-1 tvg-id="SonySportsTen1.in" tvg-country="IN" group-title="New Backups",'
            'Sony Sports Ten 1 Alternate\n'
            'https://example.invalid/sony-sports-backup.m3u8\n'
        )
        filtered, removed = purge_forbidden_existing_queue_rows(playlist)
        self.assertEqual(removed, ["Sony Sports Ten 1"])
        self.assertNotIn('group-title="New Channels",Sony Sports Ten 1', filtered)
        self.assertIn('group-title="New Backups",Sony Sports Ten 1 Alternate', filtered)

    def test_existing_indian_sports_queue_rows_are_purged_but_bangladeshi_sports_are_kept(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="Sony Sports Ten 1" tvg-country="IN" group-title="New Channels",Sony Sports Ten 1\n'
            "https://example.org/sony-sports.m3u8\n"
            '#EXTINF:-1 tvg-name="Kabaddi 24x7" tvg-country="IN" group-title="New Backups",Kabaddi 24x7\n'
            "https://example.org/kabaddi.m3u8\n"
            '#EXTINF:-1 tvg-name="T Sports" tvg-country="BD" group-title="New Backups",T Sports\n'
            "https://example.org/t-sports.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(removed, ["Sony Sports Ten 1"])
        self.assertNotIn("Sony Sports Ten 1", filtered)
        # New Backups are alternates for existing identities, so Indian sports
        # and other genres are not filtered by the new-channel discovery rule.
        self.assertIn("Kabaddi 24x7", filtered)
        self.assertIn("T Sports", filtered)
    def test_existing_queue_roles_are_normalized_by_channel_identity(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="ApnaPunjabTV.ca@SD" tvg-name="Apna Punjab TV" group-title="Indian Entertainment",Apna Punjab TV\n'
            "https://example.org/apna-primary.m3u8\n"
            '#EXTINF:-1 tvg-id="ApnaPunjabTV.in@HD" tvg-name="Apna Punjab TV (India) HD" group-title="New Backups",Apna Punjab TV (India) HD\n'
            "https://example.org/apna-alt.m3u8\n"
            '#EXTINF:-1 tvg-id="Existing.in" tvg-name="Existing Channel" group-title="Indian Entertainment",Existing Channel\n'
            "https://example.org/existing-primary.m3u8\n"
            '#EXTINF:-1 tvg-id="Existing.in@HD" tvg-name="Existing Channel HD" group-title="New Channels",Existing Channel HD\n'
            "https://example.org/existing-alt.m3u8\n"
            '#EXTINF:-1 tvg-id="SonyMax.in@HD" tvg-name="Sony Max HD" group-title="New Backups",Sony Max HD\n'
            "https://example.org/sony-max.m3u8\n"
            '#EXTINF:-1 tvg-id="SonyMax.in@SD" tvg-name="Sony Max (720p)" group-title="New Backups",Sony Max (720p)\n'
            "https://example.org/sony-max-alt.m3u8\n"
        )
        normalized, moved_to_channels, moved_to_backups, removed = normalize_existing_queue_roles(text)
        self.assertEqual(moved_to_channels, ["Sony Max HD"])
        self.assertEqual(moved_to_backups, ["Existing Channel HD"])
        self.assertEqual(removed, ["Sony Max (720p)"])
        self.assertIn('group-title="New Backups",Apna Punjab TV (India) HD', normalized)
        self.assertIn('group-title="New Backups",Existing Channel HD', normalized)
        self.assertIn('group-title="New Channels",Sony Max HD', normalized)
        self.assertNotIn("Sony Max (720p)", normalized)
        self.assertIn("name:apnapunjabtv", channel_identity_keys({"tvg-id":"ApnaPunjabTV.in@HD"}, "Apna Punjab TV (India) HD"))

    def test_queue_logo_normalizer_keeps_only_existing_local_repository_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "logos"
            root.mkdir()
            (root / "broadcaster.png").write_bytes(b"authentic-local-logo")
            raw = (
                '#EXTINF:-1 tvg-name="Broadcaster" '
                'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/broadcaster.png" '
                'group-title="New Channels",Broadcaster'
            )
            normalized = normalize_queue_logo(raw, root)
            self.assertIn('tvg-logo="logos/broadcaster.png"', normalized)
            missing = raw.replace("broadcaster.png", "missing.png")
            self.assertNotIn("tvg-logo=", normalize_queue_logo(missing, root))
            external = raw.replace(
                "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/broadcaster.png",
                "https://example.net/placeholder.png",
            )
            self.assertNotIn("tvg-logo=", normalize_queue_logo(external, root))

    def test_new_queue_rows_strip_external_or_missing_logo_and_keep_verified_local_logo(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "logos"
            root.mkdir()
            (root / "broadcaster.png").write_bytes(b"authentic-local-logo")
            attrs = {
                "tvg-name": "Broadcaster",
                "tvg-logo": "https://example.net/logo.png",
                "tvg-id": "Broadcaster.in",
            }
            normalized = queue_extinf(attrs, "Broadcaster", "New Channels", "India", root)
            self.assertNotIn("tvg-logo=", normalized)
            attrs["tvg-logo"] = "logos/broadcaster.png"
            normalized = queue_extinf(attrs, "Broadcaster", "New Channels", "India", root)
            self.assertIn('tvg-logo="logos/broadcaster.png"', normalized)
            attrs["tvg-logo"] = "logos/missing.png"
            normalized = queue_extinf(attrs, "Broadcaster", "New Backups", "India", root)
            self.assertNotIn("tvg-logo=", normalized)

    def test_bangladesh_discovery_channels_are_unrestricted_by_genre(self):
        examples = [
            ("T Sports", "Sports"),
            ("Discovery Bangladesh", "Knowledge"),
            ("Business Bangladesh", "Business"),
            ("News Bangladesh", "News"),
            ("Kids Bangladesh", "Kids"),
        ]
        for name, group in examples:
            with self.subTest(name=name, group=group):
                self.assertIsNone(prohibited_channel(
                    {"group-title": group, "tvg-country": "BD", "tvg-id": "SampleChannel.bd"},
                    name, discovery=True, iptv_discovery=True,
                ))
    def test_indian_education_aliases_are_rejected_even_with_misleading_genre_metadata(self):
        examples = [
            ("Vyas Channel", "General", {}),
            ("Shiksha TV", "Entertainment", {}),
            ("Gyandarshan", "General", {}),
            ("DD Gyan Darshan", "Entertainment", {}),
            ("Kite Victers", "General", {}),
            ("Generic TV", "Entertainment", {"tvg-description": "24x7 higher education television channel"}),
            ("Generic TV", "Entertainment", {"tvg-genre": "Education"}),
            ("Generic TV", "Entertainment", {"tvg-id": "UniversityEducation.in"}),
        ]
        for name, group, extra in examples:
            attrs = {"group-title": group, "tvg-country": "IN", "tvg-id": "SampleChannel.in", **extra}
            with self.subTest(name=name, extra=extra):
                self.assertIsNotNone(prohibited_channel(attrs, name, iptv_discovery=True))

    def test_compact_indian_news_brands_are_rejected(self):
        for name in ("News18 Bangla", "TV9 Bangla", "Aaj Tak", "India Today", "Times Now", "Republic Bangla", "ABP Ananda", "Zee News", "WION"):
            attrs = {"group-title": "General", "tvg-country": "IN", "tvg-id": "GenericChannel.in"}
            with self.subTest(name=name):
                reason = prohibited_channel(attrs, name, iptv_discovery=True)
                self.assertIsNotNone(reason)
                self.assertIn("news", reason)

    def test_known_indian_news_non_islamic_religious_and_vtu_aliases_are_rejected(self):
        examples = [
            ("TV 100", {"tvg-id": "TV100.in@SD"}, "news"),
            ("R Plus", {"tvg-id": "RPlus.in@SD"}, "news"),
            ("Disha TV", {"tvg-id": "DishaTV.in@SD"}, "religious"),
            ("VTU", {"tvg-id": "VTU.in@SD"}, "education"),
            ("Disha TV", {}, "religious"),
            ("BHI Channel", {"tvg-id": "BHI.Channel.in"}, "news"),
            ("Shekinah TV", {"tvg-id": "ShekinahTV.in@SD"}, "religious"),
            ("CVR Health", {"tvg-id": "CVRHealth.in@SD"}, "knowledge"),
            ("APN", {"tvg-id": "APN.in@SD"}, "news"),
            ("Nijam TV KB", {"tvg-id": "NijamTV.in"}, "religious"),
        ]
        self.assertIsNone(known_indian_forbidden_category(
            {"tvg-id": "RPlusGold.in@SD", "tvg-country": "IN"}, "R Plus Gold"
        ))
        self.assertIsNone(prohibited_channel(
            {"tvg-id": "RPlusGold.in@SD", "tvg-country": "IN", "group-title": "Indian Bangla"},
            "R Plus Gold", iptv_discovery=True
        ))
        for name, extra, category in examples:
            attrs = {"group-title": "General", **extra}
            with self.subTest(name=name, extra=extra):
                reason = prohibited_channel(attrs, name, iptv_discovery=True)
                self.assertIsNotNone(reason)
                if name == "CVR Health":
                    self.assertEqual(reason, "permanently banned channel")
                else:
                    self.assertIn(category, reason)
                self.assertEqual(known_indian_forbidden_category(attrs, name), category)
        self.assertIsNone(known_indian_forbidden_category({"tvg-id": "SonyYay.in@SD"}, "Sony Yay!"))
    def test_apn_news_and_nijam_religious_candidates_are_purged_from_new_channels(self):
        queue = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="APN.in@SD" tvg-name="APN" tvg-country="IN" group-title="New Channels",APN\n'
            "https://example.org/apn.m3u8\n"
            '#EXTINF:-1 tvg-id="NijamTV.in" tvg-name="Nijam TV KB" tvg-country="IN" group-title="New Channels",Nijam TV KB\n'
            "https://example.org/nijam.m3u8\n"
            '#EXTINF:-1 tvg-id="PermittedMusic.in" tvg-name="Permitted Music" tvg-country="IN" group-title="New Channels",Permitted Music\n'
            "https://example.org/music.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(queue)
        self.assertEqual(removed, ["APN", "Nijam TV KB"])
        self.assertNotIn(",APN", filtered)
        self.assertNotIn(",Nijam TV KB", filtered)
        self.assertIn(",Permitted Music", filtered)

    def test_discovery_queue_display_names_drop_resolution_but_keep_official_branding(self):
        queue = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="AbzyDhakad.in@SD" tvg-name="Abzy Dhakad (480p)" group-title="New Channels",Abzy Dhakad (480p)\n'
            "https://example.org/abzy.m3u8\n"
            '#EXTINF:-1 tvg-id="ZeeTamil.in@HD" tvg-name="Zee Tamil HD (720p)" group-title="New Channels",Zee Tamil HD (720p)\n'
            "https://example.org/zee-tamil.m3u8\n"
            '#EXTINF:-1 tvg-id="Primary.in@SD" tvg-name="Primary (720p)" group-title="Indian Movies",Primary (720p)\n'
            "https://example.org/primary.m3u8\n"
        )
        normalized, moved_to_channels, moved_to_backups, removed = normalize_existing_queue_roles(queue)
        self.assertEqual(moved_to_channels, [])
        self.assertEqual(moved_to_backups, [])
        self.assertEqual(removed, [])
        self.assertIn('tvg-name="Abzy Dhakad"', normalized)
        self.assertIn(",Abzy Dhakad\n", normalized)
        self.assertIn('tvg-name="Zee Tamil HD"', normalized)
        self.assertIn(",Zee Tamil HD\n", normalized)
        self.assertIn('tvg-name="Primary (720p)"', normalized)
        self.assertIn(",Primary (720p)\n", normalized)

    def test_exact_provider_id_logo_fallback_uses_only_existing_local_assets(self):
        mappings = {
            "AbzyDhakad.in@SD": "abzy-dhakad-7dca30448c8821ab3ced.png",
            "CineJomjomat.in@SD": "cine-jomjomat.png",
            "FilamchiBhojpuri.in@SD": "filamchi-bhojpuri.png",
            "ZeeBiskope.in@SD": "zee-biskope.png",
            "ZeeTamil.in@HD": "zee-tamil.png",
            "SRKTV.in": "srk-tv-f30ff7145477e90b31d8.png",
            "SteelbirdMusic.in": "steelbird-music.png",
            "TLC.in": "tlc-india.png",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "logos"
            root.mkdir()
            for filename in mappings.values():
                (root / filename).write_bytes(b"verified local test image")
            for channel_id, filename in mappings.items():
                with self.subTest(channel_id=channel_id):
                    line = queue_extinf(
                        {"tvg-id": channel_id, "tvg-name": filename.rsplit(".", 1)[0]},
                        filename.rsplit(".", 1)[0],
                        "New Channels",
                        "India",
                        root,
                    )
                    self.assertIn(f'tvg-logo="logos/{filename}"', line)
                    self.assertTrue((root / filename).is_file())
            unknown = queue_extinf(
                {"tvg-id": "UnmappedChannel.in", "tvg-name": "Abzy Dhakad"},
                "Abzy Dhakad",
                "New Channels",
                "India",
                root,
            )
            self.assertNotIn("tvg-logo=", unknown)

    def test_cvr_health_and_vokta_tv_are_permanently_rejected_and_purged(self):
        examples = [("CVR Health (576p)", "CVRHealth.in@SD"), ("Vokta TV (720p)", "voktatv.bd@SD")]
        for name, channel_id in examples:
            with self.subTest(name=name):
                attrs = {"tvg-id": channel_id, "group-title": "New Channels"}
                self.assertEqual(prohibited_channel(attrs, name), "permanently banned channel")
        queue = "#EXTM3U\n"
        for name, channel_id in examples:
            queue += '#EXTINF:-1 tvg-id="' + channel_id + '" group-title="New Channels",' + name + '\n'
            queue += 'https://example.org/' + channel_id + '.m3u8\n'
        filtered, removed = purge_forbidden_existing_queue_rows(queue)
        self.assertEqual(removed, [name for name, _ in examples])
        self.assertNotIn("CVR Health", filtered)
        self.assertNotIn("Vokta TV", filtered)
    def test_cvr_health_is_rejected_as_indian_knowledge_and_purged_from_queue(self):
        attrs = {"tvg-id": "CVRHealth.in@SD", "group-title": "New Channels"}
        candidate, reason = evaluate(
            "India", attrs, "CVR Health (576p)", "https://example.org/cvrhealth.m3u8"
        )
        self.assertIsNone(candidate)
        self.assertEqual(reason, "permanently banned channel")

        queue = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="CVRHealth.in@SD" group-title="New Channels",CVR Health (576p)\n'
            "https://example.org/cvrhealth.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(queue)
        self.assertEqual(removed, ["CVR Health (576p)"])
        self.assertNotIn("CVR Health", filtered)
    def test_indian_identity_uses_source_then_country_then_known_alias(self):
        self.assertTrue(is_indian_discovery_candidate({"tvg-id": "DishaTV.in@SD"}, "Disha TV"))
        self.assertTrue(is_indian_discovery_candidate(
            {"tvg-country": "BD", "tvg-id": "DishaTV.in@SD"}, "Disha TV"
        ))
        self.assertTrue(is_indian_discovery_candidate(
            {"x-discovery-source-country": "BD", "tvg-id": "SonyYay.in@SD"}, "Sony Yay!"
        ))
        attrs = {"x-discovery-source-country": "BD", "tvg-id": "SonyYay.in@SD", "group-title": "Kids"}
        self.assertIsNone(prohibited_channel(attrs, "Sony Yay!", iptv_discovery=True))
        self.assertTrue(is_indian_discovery_candidate(
            {"x-discovery-source-country": "IN", "tvg-country": "BD"}, "Sony Yay!"
        ))
    def test_legacy_queue_purge_removes_known_indian_nonpermitted_categories_without_country_metadata(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="TV100.in@SD" group-title="New Channels",TV 100\n'
            "https://example.invalid/tv100.m3u8\n"
            '#EXTINF:-1 tvg-id="RPlus.in@SD" group-title="New Channels",R Plus\n'
            "https://example.invalid/rplus.m3u8\n"
            '#EXTINF:-1 tvg-id="SonyYay.in@SD" group-title="New Backups",Sony Yay!\n'
            "https://example.invalid/sonyyay.m3u8\n"
            '#EXTINF:-1 tvg-id="DishaTV.in@SD" group-title="New Backups",Disha TV\n'
            "https://example.invalid/disha.m3u8\n"
            '#EXTINF:-1 tvg-id="VTU.in@SD" group-title="New Backups",VTU\n'
            "https://example.invalid/vtu.m3u8\n"
            '#EXTINF:-1 tvg-id="DDKisan.in@SD" group-title="New Channels",DD Kisan (1080p)\n'
            "https://example.invalid/dd-kisan.m3u8\n"
            '#EXTINF:-1 tvg-id="Gyandarshan.in@SD" group-title="New Channels",Gyandarshan (720p)\n'
            "https://example.invalid/gyandarshan.m3u8\n"
            '#EXTINF:-1 tvg-id="KiteVicters.in@SD" group-title="New Channels",Kite Victers (720p)\n'
            "https://example.invalid/kite-victers.m3u8\n"
            '#EXTINF:-1 tvg-id="ShikshaTV.in@SD" group-title="New Channels",Shiksha TV (720p)\n'
            "https://example.invalid/shiksha.m3u8\n"
            '#EXTINF:-1 tvg-id="VyasChannel.in@SD" group-title="New Channels",Vyas Channel (576p)\n'
            "https://example.invalid/vyas.m3u8\n"
            '#EXTINF:-1 tvg-id="NickJr.in@SD" group-title="New Backups",Nick Jr. (India) (576p)\n'
            "https://example.invalid/nick-jr.m3u8\n"
            '#EXTINF:-1 tvg-id="DiscoveryChannel.in@HD" group-title="New Backups",Discovery Channel (India) HD (1080p)\n'
            "https://example.invalid/discovery.m3u8\n"
            '#EXTINF:-1 tvg-id="HistoryTV18.in@HD" group-title="New Backups",History TV18 HD (1080p)\n'
            "https://example.invalid/history.m3u8\n"
            '#EXTINF:-1 tvg-id="SafariTV.in@SD" group-title="New Backups",Safari TV (576p)\n'
            "https://example.invalid/safari.m3u8\n"
            '#EXTINF:-1 tvg-country="BD" tvg-id="Channel24.bd" group-title="New Channels",Channel 24\n'
            "https://example.invalid/channel24.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(set(removed), {
            "TV 100", "R Plus", "DD Kisan (1080p)",
            "Gyandarshan (720p)", "Kite Victers (720p)", "Shiksha TV (720p)",
            "Vyas Channel (576p)",
        })
        # New Backups are existing-channel alternatives, even when their
        # country/genre would be ineligible for a fresh discovery.
        for retained in ("Sony Yay!", "Disha TV", "VTU", "Nick Jr. (India) (576p)",
                         "Discovery Channel (India) HD (1080p)", "History TV18 HD (1080p)",
                         "Safari TV (576p)"):
            self.assertIn(retained, filtered)
        self.assertIn("Channel 24", filtered)
    def test_iptv_evaluate_does_not_let_an_india_feed_label_make_a_us_channel_eligible(self):
        attrs = {"tvg-country": "US", "tvg-id": "VyasChannel.us", "group-title": "General"}
        candidate, reason = evaluate(
            "India", attrs, "Vyas Channel", "https://example.org/vyas.m3u8"
        )
        self.assertIsNone(candidate)
        self.assertIn("outside", reason)


    def test_non_islamic_indian_religious_channels_are_rejected(self):
        for name in ("Aastha", "Disha TV", "Shekinah TV", "Santvani Channel", "Calvary TV"):
            attrs = {"group-title": "Religious", "tvg-country": "IN", "tvg-id": "SampleChannel.in"}
            with self.subTest(name=name):
                self.assertIsNotNone(prohibited_channel(attrs, name, iptv_discovery=True))


    def test_indian_sports_are_rejected(self):
        attrs = {"tvg-id": "Candidate.in", "tvg-country": "IN", "group-title": "Sports"}
        candidate, reason = evaluate("India", attrs, "Cricket 24", "https://example.org/live/index.m3u8")
        self.assertIsNone(candidate)
        self.assertTrue(reason)
    def test_indian_and_pakistani_entertainment_are_allowed_but_adult_is_rejected(self):
        for country, ident in (("India", "Entertainment.in"), ("Pakistan", "Entertainment.pk")):
            attrs = {"tvg-id": ident, "tvg-country": "IN" if country == "India" else "PK", "group-title": "Entertainment"}
            candidate, reason = evaluate(country, attrs, "Drama Entertainment", "https://example.org/entertainment.m3u8")
            self.assertIsNotNone(candidate, reason)
        adult = {"tvg-id": "Adult.pk", "tvg-country": "PK", "group-title": "Adult"}
        candidate, reason = evaluate("Pakistan", adult, "Adult Channel", "https://example.org/adult.m3u8")
        self.assertIsNone(candidate)
        self.assertTrue(reason)
    def test_indian_cricket_and_football_sports_channels_are_rejected(self):
        for name in ("Cricket 24", "Test Cricket HD", "Football Live", "Football Sports"):
            with self.subTest(name=name):
                attrs = {"tvg-id": "ExampleChannel.in", "tvg-country": "IN", "group-title": "Sports"}
                candidate, reason = evaluate("India", attrs, name, "https://example.org/sports/live/index.m3u8")
                self.assertIsNone(candidate)
                self.assertTrue(reason)
    def test_bangladeshi_news_is_allowed(self):
        attrs = {"group-title": "News", "tvg-country": "BD", "tvg-id": "Channel24.bd"}
        self.assertIsNone(prohibited_channel(attrs, "Channel 24"))
        self.assertIsNone(prohibited_channel(
            {"group-title": "New Channels", "tvg-country": "BD", "tvg-id": "SomoyTV.bd"},
            "Somoy TV"
        ))

    def test_bangladeshi_sports_kids_and_islamic_religious_channels_are_allowed(self):
        examples = [
            ("Sports Bangla", "Sports"),
            ("Kids Bangla", "Kids"),
            ("Islamic Bangla", "Religious"),
        ]
        for name, group in examples:
            with self.subTest(name=name, group=group):
                self.assertIsNone(prohibited_channel(
                    {"group-title": group, "tvg-country": "BD"}, name, iptv_discovery=True
                ))
    def test_indian_category_is_inferred_from_id_when_country_attribute_is_missing(self):
        self.assertIsNotNone(prohibited_channel(
            {"group-title": "News", "tvg-id": "SampleNews.in"},
            "Sample News"
        ))
        self.assertIsNone(prohibited_channel(
            {"group-title": "News", "tvg-id": "Channel24.bd"},
            "Channel 24"
        ))

    def test_ordinary_general_entertainment_is_not_blocked(self):
        self.assertIsNone(prohibited_channel(
            {"group-title": "Entertainment", "tvg-country": "IN"}, "Mahua Play"
        ))

    def test_existing_prohibited_indian_queue_rows_are_purged_but_bd_news_and_canonical_rows_are_preserved(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="E-Vidya 4 (576p) (India)" tvg-country="IN" group-title="New Channels",E-Vidya 4 (576p) (India)\n'
            "https://example.invalid/evidya.m3u8\n"
            '#EXTINF:-1 tvg-name="Sansad TV 2" tvg-id="SansadTV2.in" tvg-country="IN" group-title="New Backups",Sansad TV 2\n'
            "https://example.invalid/sansad.m3u8\n"
            '#EXTINF:-1 tvg-name="Channel 24" tvg-id="Channel24.bd" tvg-country="BD" group-title="New Channels",Channel 24\n'
            "https://example.invalid/channel24.m3u8\n"
            '#EXTINF:-1 tvg-name="Mahua Play" tvg-country="IN" group-title="New Channels",Mahua Play\n'
            "https://example.invalid/mahua.m3u8\n"
            '#EXTINF:-1 tvg-name="E-Vidya 4" tvg-country="IN" group-title="Indian Entertainment",E-Vidya 4\n'
            "https://example.invalid/active-evidya.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(len(removed), 2)
        self.assertNotIn('group-title="New Channels",E-Vidya 4', filtered)
        self.assertIn('group-title="New Backups",Sansad TV 2', filtered)
        self.assertIn('group-title="New Channels",Channel 24', filtered)
        self.assertNotIn('group-title="New Channels",Mahua Play', filtered)
        self.assertIn('group-title="Indian Entertainment",E-Vidya 4', filtered)

    def test_pakistani_music_queue_is_kept_and_religious_or_foreign_rows_are_purged(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="ARY Music" tvg-country="PK" tvg-id="ARYMusic.pk" group-title="New Channels",ARY Music\n'
            "https://example.invalid/ary-music.m3u8\n"
            '#EXTINF:-1 tvg-name="Madani Channel" tvg-country="PK" tvg-id="MadaniChannel.pk" group-title="New Channels",Madani Channel\n'
            "https://example.invalid/madani.m3u8\n"
            '#EXTINF:-1 tvg-name="Gopal Bhar" tvg-country="IN" group-title="New Channels",Gopal Bhar\n'
            "https://example.invalid/gopal-bhar.m3u8\n"
            '#EXTINF:-1 tvg-name="Channel 24" tvg-id="Channel24.bd" tvg-country="BD" group-title="New Channels",Channel 24\n'
            "https://example.invalid/channel24.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(set(removed), {"Madani Channel", "Gopal Bhar"})
        self.assertIn('group-title="New Channels",ARY Music', filtered)
        self.assertNotIn('group-title="New Channels",Madani Channel', filtered)
        self.assertNotIn('group-title="New Channels",Gopal Bhar', filtered)
        self.assertIn('group-title="New Channels",Channel 24', filtered)
    def test_only_bd_in_pk_source_feeds_are_allowed_with_country_genre_rules(self):
        bd, bd_reason = evaluate("Bangladesh", {"tvg-id": "Channel24.bd", "group-title": "News"}, "Channel 24", "https://example.org/channel24.m3u8")
        self.assertIsNotNone(bd, bd_reason)
        india, india_reason = evaluate("India", {"tvg-id": "Cinema.in", "group-title": "Movies"}, "Cinema", "https://example.org/cinema.m3u8")
        self.assertIsNotNone(india, india_reason)
        rejected, rejected_reason = evaluate("India", {"tvg-id": "AajTak.in", "group-title": "News"}, "Aaj Tak", "https://example.org/aajtak.m3u8")
        self.assertIsNone(rejected)
        self.assertTrue(rejected_reason)
        pakistan, pakistan_reason = evaluate("Pakistan", {"tvg-id": "Music.pk", "tvg-country": "PK", "group-title": "Music"}, "Pakistan Music", "https://example.org/music.m3u8")
        self.assertIsNotNone(pakistan, pakistan_reason)
        pakistan_news, pakistan_news_reason = evaluate("Pakistan", {"tvg-id": "News.pk", "tvg-country": "PK", "group-title": "News"}, "Pakistan News", "https://example.org/news.m3u8")
        self.assertIsNone(pakistan_news)
        self.assertTrue(pakistan_news_reason)
        foreign, foreign_reason = evaluate("Nepal", {"tvg-id": "ExampleNews.np", "group-title": "News"}, "Example News", "https://example.org/news.m3u8")
        self.assertIsNone(foreign)
        self.assertEqual(foreign_reason, "unknown source feed")

    def test_expiry_timestamps_are_not_mistaken_for_auth_tokens(self):
        attrs = {"tvg-id": "SampleChannel.in", "group-title": "Indian Movies"}
        for parameter in ("expires=1790000000", "e=1790000000"):
            with self.subTest(parameter=parameter):
                entry, reason = evaluate(
                    "India", attrs, "Sample Channel",
                    f"https://example.org/channel.m3u8?{parameter}",
                )
                self.assertIsNotNone(entry, reason)

        # Expiry metadata is safe to preserve; credential-bearing URLs still
        # require a separate owner-approved/manual path.
        entry, reason = evaluate(
            "India", attrs, "Sample Channel",
            "https://example.org/channel.m3u8?token=secret",
        )
        self.assertIsNone(entry)
        self.assertEqual(reason, "tokenized URL")


    def test_existing_indian_kids_keep_playback_review_assignments(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        expected_primary = ["Disney Channel", "Green Gold TV"]
        removed_review = ["WOW Kidz Hindi", "WOW Kidz Tamil", "WOW Kidz Telugu"]

        for name in expected_primary:
            with self.subTest(name=name):
                self.assertRegex(
                    playlist,
                    rf'tvg-name="{re.escape(name)}".*group-title="Kids"|group-title="Kids".*tvg-name="{re.escape(name)}"',
                )

        for name in removed_review:
            with self.subTest(name=name):
                rows = [
                    line for line in playlist.splitlines()
                    if line.startswith("#EXTINF:") and f'tvg-name="{name}"' in line
                ]
                # No verified active feed is currently retained; don't revive a
                # stale Review row merely to satisfy a historical fixture.
                self.assertEqual(rows, [])

        # Discovery eligibility is independent of whether a verified stream is
        # currently available in the maintained playlist.
        for name in expected_primary + removed_review:
            attrs = {"tvg-id": "SampleChannel.in", "tvg-country": "IN", "group-title": "Kids"}
            self.assertIsNone(prohibited_channel(attrs, name))
            self.assertIsNone(prohibited_channel(attrs, name, iptv_discovery=True))

    def test_bollywood_old_is_consolidated_under_hindi_movie_classic_and_not_rediscovered(self):
        from stream_url_identity import stream_endpoint_family_key
        a = {"tvg-id": "mov.bollywood.old.in", "channel-id": "mov.bollywood.old.in"}
        b = {"tvg-id": "new.hindi.movie.classic.24", "channel-id": "new.hindi.movie.classic.24"}
        self.assertTrue(channel_identity_keys(a, "Bollywood OLD") & channel_identity_keys(b, "Hindi Movie Classic 24"))
        url_old = "https://vods2.aynaott.com/hindimovies/tracks-v1a1/mono.ts.m3u8"
        url_master = "https://vods2.aynaott.com/hindimovies/index.m3u8"
        self.assertEqual(stream_endpoint_family_key(url_old), stream_endpoint_family_key(url_master))

        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        rows = parse(playlist)
        matching = [(attrs, name, url) for attrs, name, url in rows
                    if channel_identity_keys(attrs, name) & channel_identity_keys(a, "Bollywood OLD")]
        self.assertEqual(len(matching), 1)
        attrs, name, url = matching[0]
        self.assertEqual(name, "Hindi Movie Classic 24")
        self.assertEqual(attrs.get("tvg-name"), "Hindi Movie Classic 24")
        self.assertEqual(url, url_master)
        self.assertEqual(attrs.get("group-title"), "Indian Movies")

    def test_r_plus_gold_is_not_classified_as_indian_news(self):
        attrs = {"tvg-id": "RPlusGold.in@SD", "channel-id": "RPlusGold.in@SD", "tvg-country": "IN", "tvg-language": "ben", "group-title": "Indian Bangla"}
        self.assertIsNone(known_indian_forbidden_category(attrs, "R Plus Gold"))
        self.assertIsNone(prohibited_channel(attrs, "R Plus Gold", iptv_discovery=True))
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertRegex(playlist, r'tvg-name="R Plus Gold".*group-title="Indian Bangla"|group-title="Indian Bangla".*tvg-name="R Plus Gold"')


    def test_owner_excluded_indian_news_and_knowledge_channels_stay_out_of_discovery(self):
        cases = (
            ({"tvg-id": "MetroTV.in@SD", "channel-id": "MetroTV.in@SD", "tvg-country": "IN"}, "Metro TV (India)", "news"),
            ({"tvg-id": "AyushNextCommunicationNetwork.in@SD", "channel-id": "AyushNextCommunicationNetwork.in@SD", "tvg-country": "IN"}, "Ayush Next Communication Network", "knowledge"),
        )
        for attrs, name, category in cases:
            with self.subTest(name=name):
                self.assertEqual(known_indian_forbidden_category(attrs, name), category)
                self.assertIn(f"Indian {category} channel is prohibited", prohibited_channel(attrs, name, iptv_discovery=True))
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertNotIn('tvg-id="MetroTV.in@SD"', playlist)
        self.assertNotIn('tvg-id="AyushNextCommunicationNetwork.in@SD"', playlist)

    def test_disney_channel_is_already_in_kids_group(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        rows = [line for line in playlist.splitlines() if line.startswith("#EXTINF:") and 'tvg-id="DisneyChannel.in@HD"' in line]
        self.assertTrue(any('group-title="Kids"' in line for line in rows))



    def test_owner_approved_fashion_channels_are_preserved_in_international_group(self):
        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        expected = {
            "FashionBox", "FashionTV",
            "FashionTV Paris L'Original", "FashionTV Secrets", "Global Fashion Channel",
        }
        found = set()
        for line in playlist.splitlines():
            if not line.startswith("#EXTINF:") or 'group-title="International"' not in line:
                continue
            name = line.rsplit(",", 1)[-1].strip()
            if name in expected:
                found.add(name)
        self.assertEqual(found, expected)


    def test_indian_bangla_is_only_eligible_when_genre_is_permitted(self):
        bangla = {"tvg-id": "BanglaPlus.in", "tvg-country": "IN", "tvg-language": "ben", "group-title": "Entertainment"}
        candidate, reason = evaluate("India", bangla, "Bangla Plus", "https://example.org/bangla/index.m3u8")
        self.assertIsNotNone(candidate, reason)
        not_genre = {**bangla, "group-title": "Indian Bangla"}
        candidate, reason = evaluate("India", not_genre, "Bangla Plus", "https://example.org/bangla/index.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("genre is not positively verified", reason)
        news = {**bangla, "group-title": "News"}
        candidate, reason = evaluate("India", news, "Bangla News", "https://example.org/bangla-news/index.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("news", reason)

    def test_bangladesh_discovery_remains_broad_across_genres(self):
        for genre in ("News", "Sports", "Kids", "Documentaries", "Education", "Business", "Knowledge", "Movies", "Music", "Entertainment"):
            with self.subTest(genre=genre):
                attrs = {"tvg-id": "SampleChannel.bd", "tvg-country": "BD", "group-title": genre}
                candidate, reason = evaluate("Bangladesh", attrs, f"Bangladesh {genre} Channel", "https://example.org/live/index.m3u8")
                self.assertIsNotNone(candidate, reason)

    def test_india_and_pakistan_only_allow_movies_music_and_entertainment(self):
        allowed = ("Movies", "Music", "Entertainment")
        rejected = ("News", "Sports", "Kids", "Documentaries", "Religious", "Education", "Business", "Knowledge", "Fashion", "Indian Bangla")
        for country, suffix in (("India", "in"), ("Pakistan", "pk")):
            for genre in allowed:
                with self.subTest(country=country, genre=genre):
                    attrs = {"tvg-id": f"SampleChannel.{suffix}", "tvg-country": suffix.upper(), "group-title": genre}
                    candidate, reason = evaluate(country, attrs, f"Sample {genre} Channel", "https://example.org/live/index.m3u8")
                    self.assertIsNotNone(candidate, reason)
            for genre in rejected:
                with self.subTest(country=country, genre=genre):
                    attrs = {"tvg-id": f"SampleChannel.{suffix}", "tvg-country": suffix.upper(), "group-title": genre}
                    candidate, reason = evaluate(country, attrs, f"Sample {genre} Channel", "https://example.org/live/index.m3u8")
                    self.assertIsNone(candidate)
                    self.assertTrue(reason)

    def test_unverified_country_identity_candidates_are_held(self):
        for name in ("Steelbird Music", "Colors Bangla Cinema", "Amar Bangla", "News 21 Bangla", "Disney International HD", "EET TV"):
            with self.subTest(name=name):
                country = "BD" if name == "News 21 Bangla" else "IN"
                candidate, reason = evaluate(
                    "Bangladesh" if country == "BD" else "India",
                    {"tvg-country": country},
                    name,
                    "https://example.org/live/index.m3u8",
                    strict_country_provenance=True,
                )
                self.assertIsNone(candidate)
                self.assertIn("held from automatic discovery", reason)

    def test_bare_country_metadata_requires_independent_exact_stream_corroboration(self):
        url = "https://stream.example/live/index.m3u8"
        attrs = {"tvg-country": "IN", "group-title": "Movies"}
        name = "Verified Cinema"
        single = url_identity_index([(attrs, name, url, "https://one-source.example/list.m3u")])
        unverified = with_url_corroboration(attrs, name, url, single)
        candidate, reason = evaluate("India", unverified, name, url, strict_country_provenance=True)
        self.assertIsNone(candidate)
        self.assertIn("not independently corroborated", reason)

        independent = url_identity_index([
            (attrs, name, url, "https://one-source.example/list.m3u"),
            (attrs, name, url, "https://second-source.example/playlist.m3u"),
        ])
        verified = with_url_corroboration(attrs, name, url, independent)
        candidate, reason = evaluate("India", verified, name, url, strict_country_provenance=True)
        self.assertIsNotNone(candidate, reason)

    def test_legacy_queue_rows_without_country_coded_ids_are_purged(self):
        queue = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="Foreign Movie" tvg-country="IN" group-title="New Channels",Foreign Movie\n'
            "https://example.org/foreign.m3u8\n"
            '#EXTINF:-1 tvg-id="ValidMovie.in" tvg-country="IN" group-title="New Channels",Valid Movie\n'
            "https://example.org/valid.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(queue)
        self.assertEqual(removed, ["Foreign Movie"])
        self.assertNotIn("group-title=\"New Channels\",Foreign Movie", filtered)
        self.assertIn("group-title=\"New Channels\",Valid Movie", filtered)

    def test_bangladesh_metadata_only_legacy_queue_row_is_purged(self):
        queue = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-name="False BD Claim" tvg-country="BD" group-title="New Channels",False BD Claim\n'
            "https://example.org/false-bd.m3u8\n"
            '#EXTINF:-1 tvg-id="Valid.bd" tvg-country="BD" group-title="New Channels",Valid BD\n'
            "https://example.org/valid-bd.m3u8\n"
        )
        filtered, removed = purge_forbidden_existing_queue_rows(queue)
        self.assertEqual(removed, ["False BD Claim"])
        self.assertNotIn("False BD Claim", filtered)
        self.assertIn("Valid BD", filtered)
    def test_foreign_country_id_cannot_be_overridden_by_false_indian_metadata(self):
        attrs = {"tvg-id": "CaliforniaMusicChannel.us", "tvg-country": "IN", "group-title": "Music"}
        candidate, reason = evaluate("India", attrs, "California Music Channel", "https://example.org/live.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("outside Bangladesh/India/Pakistan", reason)

    def test_bangladesh_country_metadata_alone_is_not_proof_but_country_id_is(self):
        for genre in ("News", "Sports", "Kids", "Education", "Business", "Knowledge"):
            with self.subTest(genre=genre):
                attrs = {"tvg-country": "BD", "group-title": genre}
                candidate, reason = evaluate("Bangladesh", attrs, f"BD {genre}", "https://example.org/live.m3u8", strict_country_provenance=True)
                self.assertIsNone(candidate)
                self.assertIn("not independently corroborated", reason)
                verified = {**attrs, "tvg-id": "VerifiedChannel.bd"}
                candidate, reason = evaluate("Bangladesh", verified, f"BD {genre}", "https://example.org/live.m3u8", strict_country_provenance=True)
                self.assertIsNotNone(candidate, reason)

    def test_mislabelled_bd_candidates_without_bd_identity_are_rejected(self):
        for name, channel_id in (("77.Discovery Kids", "DiscoveryKids.in"), ("ANN News", "ANNNews.in"), ("ARY News", "ARYNews.pk"), ("Sports Legends", "SportsLegends.us")):
            with self.subTest(name=name):
                attrs = {"tvg-country": "BD", "tvg-id": channel_id, "group-title": "Entertainment"}
                candidate, reason = evaluate("Bangladesh", attrs, name, "https://example.org/live.m3u8", strict_country_provenance=True)
                self.assertIsNone(candidate)
    def test_foreign_fashion_channel_is_not_eligible_for_south_asian_discovery(self):
        attrs = {"tvg-id": "FashionTV.fr", "tvg-country": "FR", "group-title": "Fashion"}
        candidate, reason = evaluate("India", attrs, "Fashion TV", "https://example.org/fashion/index.m3u8")
        self.assertIsNone(candidate)
        self.assertTrue(reason)
    def test_named_non_islamic_religious_channels_are_rejected_for_india_even_without_genre_metadata(self):
        examples = [
            ("Bhagyam TV KB", "BhagyamTV.in", "IN"),
            ("Shri Shyam TV KB", "ShriShyamTV.in", "IN"),
            ("Hare Krsna Music", "HareKrsnaMusic.in", "IN"),
        ]
        for name, channel_id, country in examples:
            with self.subTest(name=name):
                attrs = {"tvg-id": channel_id, "tvg-country": country}
                reason = prohibited_channel(attrs, name, country, iptv_discovery=True)
                self.assertIn("non-Islamic", reason)

    def test_channel_id_only_overlap_with_different_display_name_is_not_a_backup(self):
        existing = channel_identity_keys({"tvg-id": "rtv.bd"}, "RTV")
        candidate = channel_identity_keys({"tvg-id": "rtv.bd"}, "SportOutdoor.tv")
        self.assertTrue(identity_id_conflicts(candidate, existing))
        legitimate_variant = channel_identity_keys({"tvg-id": "tsports.bd"}, "T Sports HD")
        legitimate_existing = channel_identity_keys({"tvg-id": "tsports.bd"}, "T Sports")
        self.assertFalse(identity_id_conflicts(legitimate_variant, legitimate_existing))

    def test_existing_queue_rows_with_identity_conflicts_are_preserved_for_manual_inspection(self):
        text = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="rtv.bd" tvg-country="BD" group-title="Bangladesh",RTV\n'
            'https://primary.example/rtv.m3u8\n'
            '#EXTINF:-1 tvg-id="rtv.bd" tvg-country="BD" group-title="New Backups",SportOutdoor.tv\n'
            'https://candidate.example/sportoutdoor.m3u8\n'
            '#EXTINF:-1 tvg-id="tsports.bd" tvg-country="BD" group-title="Sports",T Sports\n'
            'https://primary.example/tsports.m3u8\n'
            '#EXTINF:-1 tvg-id="tsports.bd" tvg-country="BD" group-title="New Backups",T Sports HD\n'
            'https://candidate.example/tsports-hd.m3u8\n'
        )
        filtered, removed = purge_forbidden_existing_queue_rows(text)
        self.assertEqual(removed, [])
        self.assertIn("SportOutdoor.tv", filtered)
        self.assertIn("T Sports HD", filtered)

    def test_bangladesh_religious_channels_require_positive_islamic_identity(self):
        # Bangladesh is eligible across genres, but religious channels must be
        # positively Islamic. Non-Islamic and unconfirmed religious rows are rejected.
        islamic = (
            ("Quran TV", "QuranTV.bd"),
            ("Islamic Bangladesh", "IslamicBangladesh.bd"),
        )
        for name, channel_id in islamic:
            with self.subTest(name=name):
                attrs = {"tvg-id": channel_id, "tvg-country": "BD", "group-title": "Religious"}
                self.assertIsNone(prohibited_channel(attrs, name, "BD", iptv_discovery=True))
        rejected = (
            ("Christian TV", "ChristianTV.bd", "non-Islamic religious channel is prohibited"),
            ("Disha TV", "DishaTV.bd", "non-Islamic religious channel is prohibited"),
            ("Religious Bangladesh", "UnknownReligious.bd", "religious channel is not confirmed Islamic"),
        )
        for name, channel_id, reason in rejected:
            with self.subTest(name=name):
                attrs = {"tvg-id": channel_id, "tvg-country": "BD", "group-title": "Religious"}
                self.assertEqual(prohibited_channel(attrs, name, "BD", iptv_discovery=True), reason)



    def test_discovery_uses_multiple_independent_source_collections(self):
        urls = {url for _, url in SOURCES}
        # GitHub Pages and raw.githubusercontent.com may host unrelated
        # repositories under one hostname; assert independent collections,
        # not a brittle count of DNS hostnames.
        self.assertEqual(len(SOURCES), 44)
        self.assertGreaterEqual(len({url.split("/")[3] for url in urls if "github.io/" in url}), 1)
        self.assertGreaterEqual(sum("raw.githubusercontent.com/" in url for url in urls), 3)
        self.assertTrue(any("nexonic-technologies.github.io" in url for url in urls))
        self.assertTrue(any("raw.githubusercontent.com/Free-TV/IPTV/" in url for url in urls))
        self.assertTrue(any("raw.githubusercontent.com/gnaidu05/iptv/" in url for url in urls))
        self.assertIn(("Bangladesh", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u"), SOURCES)
        self.assertIn(("Pakistan", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/pk.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/ttmttm/iptv_2026/master/streams/in.m3u"), SOURCES)
        self.assertIn(("Bangladesh", "https://raw.githubusercontent.com/amazeyourself/m3u/main/akashgo.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/amazeyourself/m3u/main/ashokadigital.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/amazeyourself/m3u/main/ektv.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/Zaman-Topu/Ip-tv-Collection/main/FINAL_IPTV_ACTIVE.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/Zaman-Topu/Ip-tv-Collection/main/FINAL_IPTV_COMPLETE.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist-hindi.m3u"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist-english-india.m3u"), SOURCES)
        self.assertTrue(any("raw.githubusercontent.com/abusaeeidx/Mrgify-BDIX-IPTV/" in url for url in urls))
        self.assertTrue(any("raw.githubusercontent.com/Rayyan98/my-curated-iptv/" in url for url in urls))
        self.assertTrue(any("raw.githubusercontent.com/SC-MX02/IPTV-BD/" in url for url in urls))
        # Keep country-specific and regional/language indexes alongside each other.
        self.assertTrue(any(country == "Bangladesh" for country, _ in SOURCES))
        self.assertTrue(any(country == "India" for country, _ in SOURCES))
        self.assertTrue(any(country == "Pakistan" for country, _ in SOURCES))
        self.assertTrue(any(country == "South Asia" for country, _ in SOURCES))
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/time2shine/Rokon-IPTV/main/playlist.m3u"), SOURCES)
        self.assertIn(("Bangladesh", "https://raw.githubusercontent.com/Mrbotrx/BDXI_KB/main/playlists/Bangladesh.m3u8"), SOURCES)
        self.assertIn(("India", "https://raw.githubusercontent.com/Mrbotrx/BDXI_KB/main/playlists/India.m3u8"), SOURCES)
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/Mrbotrx/BD-OTT-PLAYLIST/main/india/India_vip.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://raw.githubusercontent.com/tunnabri-ops/BDIX-IPTV/main/bdix/playlist.m3u"), SOURCES)

    def test_parser_preserves_only_safe_source_player_headers(self):
        sample = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="Sample.bd" tvg-name="Sample TV",Sample TV\n'
            '#EXTVLCOPT:http-referrer=https://origin.example/player/\n'
            '#EXTVLCOPT:http-origin=https://origin.example\n'
            '#EXTVLCOPT:http-user-agent=ExamplePlayer/1.0\n'
            '#EXTVLCOPT:http-cookie=session=secret\n'
            '#KODIPROP:inputstream.adaptive.license_key=secret\n'
            'https://stream.example/live/index.m3u8\n'
        )
        rows = parse(sample)
        self.assertEqual(len(rows), 1)
        options = rows[0][0].get("_discovery-player-options")
        self.assertEqual(options, [
            "#EXTVLCOPT:http-referrer=https://origin.example/player/",
            "#EXTVLCOPT:http-origin=https://origin.example",
            "#EXTVLCOPT:http-user-agent=ExamplePlayer/1.0",
        ])
        self.assertNotIn("secret", " ".join(options))

    def test_queue_insertion_keeps_required_player_headers_inside_the_channel_block(self):
        current = [
            "#EXTM3U",
            '#PLAYLIST-STUDIO-CATEGORIES:["New Channels","New Backups","Review","Backup"]',
        ]
        additions = [
            '#EXTINF:-1 tvg-id="Sample.bd" group-title="New Channels",Sample TV',
            "#EXTVLCOPT:http-referrer=https://origin.example/player/",
            "#EXTVLCOPT:http-user-agent=ExamplePlayer/1.0",
            "https://stream.example/live/index.m3u8",
        ]
        result = insert_queue_rows(current, "New Channels", additions,
                                   ["New Channels", "New Backups", "Review", "Backup"])
        self.assertEqual(result[-4:], additions)
        self.assertEqual(result.count("https://stream.example/live/index.m3u8"), 1)

    def test_supplemental_south_asia_feeds_are_used_without_trusting_feed_country(self):
        self.assertIn(("South Asia", "https://iptv-org.github.io/iptv/regions/sas.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://iptv-org.github.io/iptv/languages/ben.m3u"), SOURCES)
        self.assertIn(("South Asia", "https://iptv-org.github.io/iptv/languages/tam.m3u"), SOURCES)
        attrs = {"tvg-id": "ExampleMovie.in@HD", "tvg-country": "IN", "group-title": "Movies"}
        candidate, reason = evaluate("South Asia", attrs, "Example Movie Channel", "https://example.org/live/index.m3u8")
        self.assertIsNotNone(candidate, reason)
        candidate, reason = evaluate("South Asia", {"group-title": "Movies"}, "Unknown Movie Channel", "https://example.org/live/index.m3u8")
        self.assertIsNone(candidate)
        self.assertIn("country is unknown", reason)

    def test_nm_media_and_zodiak_are_permanently_banned(self):
        for channel_id, name in (
            ("NMMediaChannelHD.in@SD", "NM Media Channel HD"),
            ("ZodiakTV.in@SD", "Zodiak TV"),
        ):
            with self.subTest(channel_id=channel_id):
                self.assertEqual(
                    prohibited_channel({"tvg-id": channel_id, "channel-id": channel_id}, name, iptv_discovery=True),
                    "permanently banned channel",
                )
        for playlist_name in ("IPTV-Playlist.m3u", "International-Playlist.m3u"):
            playlist = (Path(__file__).resolve().parents[1] / playlist_name).read_text(encoding="utf-8")
            self.assertNotIn("NMMediaChannelHD.in", playlist)
            self.assertNotIn("ZodiakTV.in", playlist)


if __name__ == "__main__":
    unittest.main()
