import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
#!/usr/bin/env python3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import discover_international_channels as discovery
import reorganize_international_playlist as reorg
import validate_international_playlist as intl_validator
import repair_international_playlist as legacy_repair


class InternationalDiscoveryPolicyTests(unittest.TestCase):
    def test_master_index_keys_cover_id_first_and_name_fallback_matches(self):
        master_rows = [
            {"tvg-id": "provider.channel.one", "tvg-name": "Master Alias", "group-title": "International"},
            {"tvg-id": "provider.channel.two", "tvg-name": "Master Exact", "group-title": "Pakistani"},
        ]
        index = discovery.existing_primary_index([
            ['#EXTINF:-1 tvg-id="provider.channel.one" tvg-name="Master Alias" group-title="International",Master Alias', "http://one"],
            ['#EXTINF:-1 tvg-id="provider.channel.two" tvg-name="Master Exact" group-title="Pakistani",Master Exact', "http://two"],
        ])
        international_keys = {
            key for key, records in index.items()
            if any(record.get("group-title", "").casefold() == "international" for record in records)
        }
        self.assertIn("masteralias", international_keys)
        self.assertIn("id:provider.channel.one", international_keys)
        self.assertNotIn("id:provider.channel.two", international_keys)

    def test_master_owned_international_rows_do_not_trigger_country_threshold_promotion(self):
        master_keys = discovery.identity_index_keys(
            {"tvg-id": "cumbia.mix.ar", "tvg-name": "Cumbia Mix"}, "Cumbia Mix"
        )
        blocks = [
            ['#EXTINF:-1 tvg-id="cumbia.mix.ar" tvg-name="Cumbia Mix" tvg-country="AR" tvg-content="Music" group-title="International",Cumbia Mix',
             "http://cumbia.example/live.m3u8"]
        ] + [
            [f'#EXTINF:-1 tvg-name="Argentina Music {i}" tvg-country="AR" tvg-content="Music" group-title="International",Argentina Music {i}',
             f"http://ar.example/{i}.m3u8"]
            for i in range(1, 5)
        ]
        self.assertTrue(discovery.country_group_threshold_issues(blocks))
        self.assertEqual(
            discovery.country_group_threshold_issues(blocks, master_international_keys=master_keys),
            [],
        )

    def setUp(self):
        # These tests build isolated International fixtures. Keep the production
        # Master/International parity gate enabled, but give fixture tests an
        # intentionally empty Master playlist unless a test supplies its own.
        self._master_fixture_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._master_fixture_dir.cleanup)
        self._master_fixture = Path(self._master_fixture_dir.name) / "IPTV-Playlist.m3u"
        self._master_fixture.write_text("#EXTM3U\\n", encoding="utf-8")
        self._master_playlist_patch = patch.object(
            intl_validator, "MASTER_PLAYLIST", self._master_fixture
        )
        self._master_playlist_patch.start()
        self.addCleanup(self._master_playlist_patch.stop)

    def test_discovery_registry_uses_permanent_international_order_and_only_appends(self):
        baseline = reorg.group_order_policy.load_order()
        actual = discovery.category_registry(
            {"Argentina", "International", "Review", "Backup", "Newly Approved Country"}
        )
        self.assertEqual(actual[:len(baseline)], baseline)
        self.assertEqual(actual[len(baseline):], ["Newly Approved Country"])

    def test_international_superset_recognizes_inherited_master_channels(self):
        master = [
            ['#EXTINF:-1 tvg-id="custom.historytv18hindi" tvg-name="History TV18 Hindi" tvg-country="IN" group-title="Documentaries",History TV18 Hindi',
             "https://example.org/history-master.m3u8"],
        ]
        international = [
            ['#EXTINF:-1 tvg-id="custom.historytv18hindi" tvg-name="History TV18 Hindi" tvg-country="IN" group-title="Documentary & Wildlife",History TV18 Hindi',
             "https://example.org/history-international.m3u8"],
        ]
        self.assertEqual(
            intl_validator.expected_international_group("Documentaries"),
            "Documentary & Wildlife",
        )
        self.assertEqual(
            intl_validator.missing_master_primary_identities(master, international),
            [],
        )
        self.assertEqual(
            intl_validator.missing_master_primary_identities(master, []),
            ["History TV18 Hindi"],
        )

    def test_international_superset_counts_master_identity_retained_in_review(self):
        master = [
            ['#EXTINF:-1 tvg-id="custom.radiobrunotv" tvg-name="Radio Bruno TV" tvg-country="INT" group-title="International",Radio Bruno TV',
             "https://example.org/radio-bruno.m3u8"],
        ]
        international = [
            ['#EXTINF:-1 tvg-id="custom.radiobrunotv" tvg-name="Radio Bruno TV" tvg-country="INT" group-title="Review",Radio Bruno TV',
             "https://example.org/radio-bruno.m3u8"],
        ]
        self.assertEqual(
            intl_validator.missing_master_primary_identities(master, international),
            [],
        )

    def test_turkiye_country_name_matches_permanent_group_title(self):
        self.assertEqual(discovery.country_group("TR"), "Türkiye")

    def test_dominican_republic_iso_code_maps_to_permanent_group_title(self):
        self.assertEqual(discovery.country_group("DO"), "Dominican Republic")

    def test_retired_endpoint_hash_is_stable_and_opaque(self):
        url = "https://example.org/live/movie.m3u8?token=secret"
        digest = discovery.retired_endpoint_hash(url)
        self.assertEqual(len(digest), 64)
        self.assertEqual(digest, discovery.retired_endpoint_hash(url))
        self.assertNotIn("secret", digest)

    def test_report_states_strict_worldwide_movies_music_only_policy(self):
        summary = discovery.INTERNATIONAL_DISCOVERY_POLICY_SUMMARY
        self.assertIn("any verified country", summary)
        self.assertNotIn("Adult", summary)
        self.assertIn("only clearly identified Movies and Music", summary)
        self.assertNotIn("accept all genres", summary)
        self.assertIn("verified alternate streams for represented identities enter Backup", summary)

    def test_bd_in_pk_do_not_receive_non_movie_music_discovery_exemptions(self):
        cases = [
            ("BD", "Bangladesh News", "BangladeshNews.bd"),
            ("IN", "India News", "IndiaNews.in"),
            ("PK", "Pakistan News", "PakistanNews.pk"),
            ("BD", "Bangladesh General Entertainment", "BangladeshEntertainment.bd"),
            ("IN", "India General Entertainment", "IndiaEntertainment.in"),
            ("PK", "Pakistan General Entertainment", "PakistanEntertainment.pk"),
        ]
        for country, name, ident in cases:
            with self.subTest(country=country, name=name):
                attrs = {
                    "tvg-country": country,
                    "tvg-id": ident,
                    "group-title": "News" if "News" in name else "Entertainment",
                    "tvg-content": "News" if "News" in name else "Entertainment",
                }
                target, reason, verified = discovery.discovery_eligibility(attrs, name)
                self.assertIsNone(target)
                self.assertTrue(reason)
                self.assertEqual(verified, country)

    def test_identity_index_includes_primary_backup_review_and_both_discovery_queues(self):
        blocks = [
            ['#EXTINF:-1 tvg-id="star.gold.in" tvg-name="Star Gold" group-title="Review",Star Gold', "https://example.org/star-gold-review.m3u8"],
            ['#EXTINF:-1 tvg-id="star.movies.in" tvg-name="Star Movies Select" group-title="Backup",Star Movies Select', "https://example.org/star-movies-select-backup.m3u8"],
            ['#EXTINF:-1 tvg-id="new.candidate.us" tvg-name="New Candidate" group-title="New Channels",New Candidate', "https://example.org/new-candidate.m3u8"],
            ['#EXTINF:-1 tvg-id="queued.alternate.us" tvg-name="Queued Alternate" group-title="New Backups",Queued Alternate', "https://example.org/queued-alternate.m3u8"],
            ['#EXTINF:-1 tvg-id="ignored.test" tvg-name="Ignored Test" group-title="Test",Ignored Test', "https://example.org/test.m3u8"],
        ]
        index = discovery.existing_primary_index(blocks)
        for name in ("Star Gold", "Star Movies Select", "New Candidate", "Queued Alternate", "Ignored Test"):
            self.assertIn(discovery.norm(name), index)
        self.assertIn("id:star.gold.in", index)
        self.assertIn("id:queued.alternate.us", index)

    def test_identity_match_uses_provider_id_when_display_name_differs(self):
        index = discovery.existing_primary_index([
            ['#EXTINF:-1 tvg-id="shared.channel.in" tvg-name="Canonical Name" group-title="Review",Canonical Name',
             "https://example.org/canonical.m3u8"],
        ])
        candidate = {"tvg-id": "shared.channel.in"}
        matches = discovery.matching_identity_records(index, candidate, "Different Source Name")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["tvg-name"], "Canonical Name")

    def test_review_backup_and_queue_only_identities_cannot_authorize_new_backups(self):
        blocks = [
            ['#EXTINF:-1 tvg-id="review.movie.us" tvg-name="Review Movie" group-title="Review",Review Movie', "https://example.org/review.m3u8"],
            ['#EXTINF:-1 tvg-id="backup.music.us" tvg-name="Backup Music" group-title="Backup",Backup Music', "https://example.org/backup.m3u8"],
            ['#EXTINF:-1 tvg-id="queued.primary.us" tvg-name="Queued Primary" group-title="New Channels",Queued Primary', "https://example.org/queued-primary.m3u8"],
            ['#EXTINF:-1 tvg-id="queued.alternate.us" tvg-name="Queued Alternate" group-title="New Backups",Queued Alternate', "https://example.org/queued-alternate.m3u8"],
            ['#EXTINF:-1 tvg-id="adult.channel.us" tvg-name="Adult Channel" group-title="Adult",Adult Channel', "https://example.org/adult.m3u8"],
        ]
        all_index = discovery.existing_primary_index(blocks)
        primary_index = discovery.existing_primary_group_index(blocks)
        for channel_id, name in [
            ("review.movie.us", "Review Movie"), ("backup.music.us", "Backup Music"),
            ("queued.primary.us", "Queued Primary"), ("queued.alternate.us", "Queued Alternate"),
            ("adult.channel.us", "Adult Channel"),
        ]:
            with self.subTest(channel_id=channel_id):
                target, canonical, reason = discovery.classify_discovery_identity({"tvg-id": channel_id}, name, all_index, primary_index)
                self.assertIsNone(target)
                self.assertIsNone(canonical)
                self.assertIn("non-primary/holding", reason)
        target, _, reason = discovery.classify_discovery_identity({"tvg-id": "first.time.us"}, "First Time", all_index, primary_index)
        self.assertEqual(target, "permanent group")
        self.assertIsNone(reason)

    def test_infer_genre_recognizes_indian_and_international_movie_music_group_titles(self):
        self.assertEqual(discovery.infer_genre({"group-title": "Indian Music"}, "Balle Balle"), "Music")
        self.assertEqual(discovery.infer_genre({"group-title": "Indian Movies"}, "Bhojpuri Cinema"), "Movies")
        self.assertEqual(discovery.infer_genre({"group-title": "International Music"}, "Radio"), "Music")
        self.assertEqual(discovery.infer_genre({"group-title": "International Movies"}, "Cinema"), "Movies")

    def test_existing_primary_identity_routes_verified_alternate_to_new_backups(self):
        blocks = [
            ['#EXTINF:-1 tvg-id="primary.music.us" tvg-name="Primary Music" group-title="United States" tvg-content="Music",Primary Music', "https://example.org/primary.m3u8"],
        ]
        all_index = discovery.existing_primary_index(blocks)
        primary_index = discovery.existing_primary_group_index(blocks)
        target, canonical, reason = discovery.classify_discovery_identity({"tvg-id": "primary.music.us"}, "Primary Music", all_index, primary_index)
        self.assertEqual(target, "Backup")
        self.assertEqual(canonical["tvg-name"], "Primary Music")
        self.assertIsNone(reason)

    def test_non_movie_music_primary_cannot_authorize_a_new_backup(self):
        blocks = [
            ['#EXTINF:-1 tvg-id="sports.channel.us" tvg-name="Sports Channel" group-title="Sports" tvg-content="Sports",Sports Channel', "https://example.org/sports.m3u8"],
        ]
        all_index = discovery.existing_primary_index(blocks)
        primary_index = discovery.existing_primary_group_index(blocks)
        target, canonical, reason = discovery.classify_discovery_identity({"tvg-id": "sports.channel.us"}, "Sports Channel", all_index, primary_index)
        self.assertIsNone(target)
        self.assertIsNone(canonical)
        self.assertIn("non-Movies/Music", reason)

    def test_ctv_and_busuioc_are_classified_as_music_for_permanent_placement(self):
        cases = [
            ("CTV (India)", "IN", "CTV.in"),
            ("Busuioc TV", "MD", "BusuiocTV.md"),
        ]
        for name, country, ident in cases:
            with self.subTest(name=name):
                attrs = {"tvg-country": country, "tvg-id": ident, "group-title": "Music", "tvg-content": "Music"}
                target, reason, verified = discovery.discovery_eligibility(attrs, name)
                self.assertEqual((target, reason, verified), ("International Music", None, country))
                self.assertEqual(discovery.infer_genre(attrs, name), "Music")
                self.assertEqual(discovery.discovery_queue_target(False), "permanent group")
                self.assertEqual(discovery.discovery_queue_target(True), "Backup")
    def test_new_international_copy_of_master_documentary_is_not_discovery_candidate(self):
        import json

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            master = root / "IPTV-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join([
                "#EXTM3U",
                *intl_validator.expected_attribution(),
                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry),
            ]) + "\n"
            master_row = (
                '#EXTINF:-1 tvg-id="custom.historytv18hindi" '
                'tvg-name="History TV18 Hindi" tvg-country="IN" '
                'tvg-content="Documentary" group-title="Documentaries",History TV18 Hindi\n'
                'https://example.org/history-master.m3u8\n'
            )
            international_row = (
                '#EXTINF:-1 tvg-id="custom.historytv18hindi" '
                'tvg-name="History TV18 Hindi" tvg-country="IN" '
                'tvg-content="Documentary" group-title="Documentary & Wildlife",History TV18 Hindi\n'
                'https://example.org/history-international.m3u8\n'
            )
            master.write_text("#EXTM3U\n" + master_row, encoding="utf-8")
            playlist.write_text(header + international_row, encoding="utf-8")
            baseline.write_text(header, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist), patch.object(intl_validator, "MASTER_PLAYLIST", master):
                # India documentary discovery is not permitted, but this exact
                # channel is already owner-curated in the Master Playlist.
                intl_validator.main(["--baseline", str(baseline)])

    def test_health_validation_preserves_legacy_non_movie_rows_but_rejects_new_ones(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "International-Playlist.m3u"
            master = Path(tmp) / "IPTV-Playlist.m3u"
            master.write_text("#EXTM3U\\n", encoding="utf-8")
            baseline = Path(tmp) / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(), "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            legacy = '#EXTINF:-1 tvg-id="AS3SportTV.us" tvg-name="AS3 Sport TV" tvg-country="US" tvg-content="Sports" group-title="International",AS3 Sport TV\nhttps://example.org/as3-sport.m3u8\n'
            playlist.write_text(header + legacy, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist), patch.object(intl_validator, "MASTER_PLAYLIST", master):
                intl_validator.main([])
                baseline.write_text(header, encoding="utf-8")
                new_queue_row = '#EXTINF:-1 tvg-id="NewSport.us" tvg-name="New Sports Channel" tvg-country="US" tvg-content="Sports" group-title="New Channels",New Sports Channel\nhttps://example.org/new-sports.m3u8\n'
                playlist.write_text(header + new_queue_row, encoding="utf-8")
                with self.assertRaises(SystemExit):
                    intl_validator.main(["--baseline", str(baseline)])
    def test_new_international_review_alternate_matching_primary_is_accepted(self):
        import json

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join([
                "#EXTM3U",
                *intl_validator.expected_attribution(),
                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry),
            ]) + "\n"
            primary = (
                '#EXTINF:-1 tvg-id="HBOSignatureLatinAmerica.us@SD" '
                'tvg-name="HBO Signature Latin America" tvg-country="US" '
                'tvg-content="Movies" group-title="United States",HBO Signature Latin America\n'
                'https://primary.example/hbo-signature.m3u8\n'
            )
            review_alternate = (
                '#EXTINF:-1 tvg-id="HBOSignatureLatinAmerica.us@SD" '
                'tvg-name="HBO Signature Latin America" tvg-country="US" '
                'tvg-content="Movies" group-title="Review",HBO Signature Latin America\n'
                'https://alternate.example/hbo-signature.m3u8\n'
            )
            baseline.write_text(header + primary, encoding="utf-8")
            playlist.write_text(header + primary + review_alternate, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                intl_validator.main(["--baseline", str(baseline)])

    def test_international_review_candidate_cannot_authorize_a_new_backup(self):
        import json

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join([
                "#EXTM3U",
                *intl_validator.expected_attribution(),
                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry),
            ]) + "\n"
            review_candidate = (
                '#EXTINF:-1 tvg-id="FirstTimeMovie.us@SD" tvg-name="First Time Movie" '
                'tvg-country="US" tvg-content="Movies" group-title="Review",First Time Movie\n'
                'https://candidate.example/first-time.m3u8\n'
            )
            unrepresented_backup = (
                '#EXTINF:-1 tvg-id="FirstTimeMovie.us@SD" tvg-name="First Time Movie" '
                'tvg-country="US" tvg-content="Movies" group-title="Backup",First Time Movie\n'
                'https://backup.example/first-time.m3u8\n'
            )
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + review_candidate + unrepresented_backup, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(
                    SystemExit, "New Backup stream has no represented permanent primary identity"
                ):
                    intl_validator.main(["--baseline", str(baseline)])

    def test_safe_url_rejects_proxy_and_worker_routes(self):
        self.assertFalse(discovery.safe_url("https://rundle.tv/proxy5.php?src=https://origin.example/live.m3u8"))
        self.assertFalse(discovery.safe_url("https://relay.example/worker/live.m3u8"))
        self.assertFalse(discovery.safe_url("https://example.workers.dev/live.m3u8"))
        self.assertTrue(discovery.safe_url("https://cdn.example/live/channel.m3u8"))

    def test_queue_candidate_without_local_logo_is_kept_without_external_reference(self):
        name = "Unique Channel Without Local Art 2026"
        url = "https://example.org/unique-channel-without-local-art.m3u8"
        block = [
            f'#EXTINF:-1 tvg-name="{name}" tvg-logo="https://logos.example.test/fake.png" group-title="New Channels",{name}',
            url,
        ]
        kept, repaired, removed = discovery.localize_discovery_queue_logos(
            [block], {url}, []
        )
        self.assertEqual(len(kept), 1)
        self.assertNotIn("tvg-logo=", kept[0][0])
        self.assertEqual(repaired, 0)
        self.assertEqual(removed, 1)


    def classify(self, name, group, country=None, tvg_id=None, language=None):
        attrs = {"group-title": group}
        if country:
            attrs["tvg-country"] = country
        if tvg_id:
            attrs["tvg-id"] = tvg_id
        if language:
            attrs["tvg-language"] = language
        return discovery.policy(attrs, name)


    def test_primary_identity_index_rejects_reused_tvg_ids_and_review_rows(self):
        primary = [
            {"country": "US", "key": "espn", "group": "Sports", "a": {"tvg-id": "shared.us"}},
            {"country": "US", "key": "other-channel", "group": "Movies", "a": {"tvg-id": "shared.us"}},
            {"country": "US", "key": "unique-channel", "group": "Sports", "a": {"tvg-id": "unique.us"}},
            {"country": "US", "key": "quarantined", "group": "Review", "a": {"tvg-id": "review.us"}},
        ]
        by_name, by_id, ambiguous_ids = reorg.build_primary_identity_indexes(primary)
        self.assertNotIn(("US", "espn"), by_name)
        self.assertNotIn(("US", "other-channel"), by_name)
        self.assertNotIn("shared.us", by_id)
        self.assertIn("shared.us", ambiguous_ids)
        self.assertIs(by_id["unique.us"], primary[2])
        self.assertNotIn("review.us", by_id)
        self.assertNotIn("review.us", ambiguous_ids)


    def test_registering_conflicting_promoted_primary_removes_backup_authority(self):
        by_name, by_id, ambiguous = {}, {}, set()
        first = {"country": "US", "key": "first", "group": "Movies", "a": {"tvg-id": "reused.us"}}
        second = {"country": "US", "key": "second", "group": "Sports", "a": {"tvg-id": "reused.us"}}
        self.assertTrue(reorg.register_primary_identity(first, by_name, by_id, ambiguous))
        self.assertFalse(reorg.register_primary_identity(second, by_name, by_id, ambiguous))
        self.assertIn("reused.us", ambiguous)
        self.assertNotIn("reused.us", by_id)
        self.assertNotIn(("US", "first"), by_name)
        self.assertNotIn(("US", "second"), by_name)

    def test_matching_backup_alternate_inherits_primary_metadata_and_stays_backup(self):
        primary = {
            "country": "US", "key": "espn", "group": "Sports",
            "kind": "sports", "content_kind": "sports", "keep_logo": "logos/espn.png",
        }
        alternate = {
            "country": "US", "key": "espn", "group": "Backup",
            "kind": None, "content_kind": None, "keep_logo": "",
            "url": "https://backup.example/espn.m3u8",
        }
        result = reorg.retain_matching_backup_alternate(alternate, primary)
        self.assertEqual(result["group"], "Backup")
        self.assertEqual(result["content_kind"], "sports")
        self.assertEqual(result["keep_logo"], "logos/espn.png")
        self.assertEqual(result["url"], "https://backup.example/espn.m3u8")

    def test_exact_provider_id_and_same_name_match_primary_across_country_metadata_mismatch(self):
        primary = {
            "country": "US", "key": "dhe", "group": "United States",
            "a": {"tvg-id": "DHE.us@SD"},
        }
        alternate = {
            "country": "ZZ", "key": "dhe", "group": "Backup",
            "a": {"tvg-id": "DHE.us@SD"},
        }
        by_name, by_id, ambiguous_ids = reorg.build_primary_identity_indexes([primary])
        self.assertIs(reorg.find_primary_match(alternate, by_name, by_id, ambiguous_ids), primary)

    def test_indian_news_is_quarantined_even_inside_curated_indian_bangla_group(self):
        attrs = {
            "group-title": "Indian Bangla",
            "tvg-country": "IN",
            "tvg-id": "TV9Bangla.in@SD",
            "tvg-name": "TV9 Bangla",
        }
        self.assertEqual(
            reorg.classify(attrs, "TV9 Bangla", "Indian Bangla", "IN"),
            ("Review", None, None),
        )

    def test_curated_adult_group_is_preserved_but_backup_alternates_stay_backup(self):
        adult_attrs = {
            "group-title": "Adult",
            "tvg-country": "US",
            "tvg-id": "AdultChannelAlpha.us",
        }
        self.assertEqual(
            reorg.classify(adult_attrs, "Adult Channel Alpha", "Adult", "US"),
            ("Adult", None, None),
        )

        # The correction must not promote an alternate stream out of Backup.
        backup_attrs = dict(adult_attrs, **{"group-title": "Backup"})
        self.assertEqual(
            reorg.classify(backup_attrs, "Adult Channel Alpha", "Backup", "US"),
            ("Backup", None, None),
        )
        self.assertEqual(
            reorg.classify(backup_attrs, "Adult Channel Alpha", "Backup", "US", promote_backup=True),
            ("Adult", None, None),
        )

    def test_new_adult_candidates_are_not_eligible_for_international_discovery(self):
        attrs = {"tvg-country": "US", "tvg-id": "adult.us", "group-title": "Adult", "tvg-content": "Adult"}
        target, reason, country = discovery.discovery_eligibility(attrs, "Adult Channel")
        self.assertIsNone(target)
        self.assertIn("Adult channels are outside", reason)
        self.assertEqual(country, "US")

    def test_explicit_adult_backup_ids_are_restored_to_adult_group(self):
        attrs = {"group-title": "Backup", "tvg-id": "custom.xxx-bang-bus", "tvg-content": ""}
        self.assertEqual(reorg.classify(attrs, "Bang Bus", "Backup", "US"), ("Adult", None, None))

    def test_generic_adult_word_does_not_reclassify_backup(self):
        attrs = {"group-title": "Backup", "tvg-id": "AdultChannelAlpha.us"}
        self.assertEqual(reorg.classify(attrs, "Adult Channel Alpha", "Backup", "US"), ("Backup", None, None))
    def test_known_channel_aliases_share_one_identity_key(self):
        pairs = [
            ("Rupasi Bangla", "Ruposhi Bangla"),
            ("Mastiii", "Music Mastii"),
            ("Discovery Channel", "Discovery Channel East"),
            ("Disney Channel India", "DISNEY CHANNEL [IN]"),
            ("Animal Planet", "Animal Planet (India)"),
            ("TLC", "TLC (India) (720p)"),
            ("Zee Anmol TV", "Anmol TV (720p)"),
        ]
        for left, right in pairs:
            with self.subTest(left=left, right=right):
                self.assertEqual(reorg.channel_key(left), reorg.channel_key(right))

    def test_primary_id_reuse_for_different_channels_is_rejected(self):
        seen = {}
        reorg.register_primary_id(seen, {
            "a": {"tvg-id": "travel.us"}, "key": "travelchanneleast", "name": "Travel Channel East"
        })
        self.assertFalse(reorg.register_primary_id(seen, {
            "a": {"tvg-id": "travel.us"}, "key": "4ktravel", "name": "4K Travel"
        }))

    def test_same_primary_id_for_same_channel_is_not_a_conflicting_identity(self):
        seen = {}
        first = {"a": {"tvg-id": "gazitv.bd"}, "key": "gtv", "name": "G TV"}
        second = {"a": {"tvg-id": "gazitv.bd"}, "key": "gtv", "name": "G TV"}
        reorg.register_primary_id(seen, first)
        reorg.register_primary_id(seen, second)
        self.assertIs(seen["gazitv.bd"], first)

    def test_discovery_workflow_is_append_only_and_validates_before_commit(self):
        workflow = Path(".github/workflows/international-channel-discovery.yml").read_text(encoding="utf-8")
        reorganize = workflow.index("python scripts/reorganize_international_playlist.py")
        discovery_step = workflow.index("python scripts/discover_international_channels.py")
        validation = workflow.index("python scripts/validate_international_playlist.py --baseline")
        protected_check = workflow.index("python scripts/verify_international_protected.py verify")
        self.assertLess(discovery_step, reorganize)
        self.assertLess(reorganize, validation)
        self.assertLess(validation, protected_check)
        lines = workflow.splitlines()
        commit_index = next(i for i, line in enumerate(lines) if line.strip() == "- name: Commit discovery changes")
        self.assertEqual(lines[commit_index + 1].strip(), "if: always() && steps.validate_international_playlist.outcome != 'skipped'")

    def test_international_validator_accepts_repository_relative_local_logo(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            logos = root / "logos"
            logos.mkdir()
            (logos / "test.svg").write_text("<svg/>", encoding="utf-8")
            playlist = root / "International-Playlist.m3u"
            import international_group_order as group_order_policy
            registry = group_order_policy.load_order()
            content = (
                "#EXTM3U\n"
                + "\n".join(intl_validator.ATTRIBUTION)
                + "\n#PLAYLIST-STUDIO-CATEGORIES:"
                + json.dumps(registry)
                + '\n#EXTINF:-1 tvg-id="LocalLogo.bd" tvg-name="Local Logo Test" tvg-country="BD" tvg-logo="logos/test.svg" group-title="Bangladesh",Local Logo Test'
                + "\nhttps://example.org/test.m3u8\n"
            )
            playlist.write_text(content, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist), patch.object(intl_validator, "LOGOS", logos):
                intl_validator.main([])

    def test_international_validator_rejects_external_logo_url(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            logos = root / "logos"
            logos.mkdir()
            (logos / "test.svg").write_text("<svg/>", encoding="utf-8")
            playlist = root / "International-Playlist.m3u"
            registry = intl_validator.FIXED + intl_validator.TAIL
            content = (
                "#EXTM3U\n"
                + "\n".join(intl_validator.ATTRIBUTION)
                + "\n#PLAYLIST-STUDIO-CATEGORIES:"
                + json.dumps(registry)
                + '\n#EXTINF:-1 tvg-id="LocalLogo.bd" tvg-name="Local Logo Test" tvg-country="BD" tvg-logo="https://example.org/test.svg" group-title="Bangladesh",Local Logo Test'
                + "\nhttps://example.org/test.m3u8\n"
            )
            playlist.write_text(content, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist), patch.object(intl_validator, "LOGOS", logos):
                with self.assertRaisesRegex(SystemExit, "local /logos asset"):
                    intl_validator.main([])

    def test_movies_and_music_are_allowed_for_international_countries(self):
        self.assertEqual(self.classify("Cinema World", "Movies", "NP", "CinemaWorld.np"),
                         ("International Movies", None, "NP"))
        self.assertEqual(self.classify("World Music", "Music", "TH", "WorldMusic.th"),
                         ("International Music", None, "TH"))

    def test_movie_music_content_keeps_existing_region_grouping(self):
        self.assertEqual(self.classify("Star Movies", "Movies", "IN", "StarMovies.in")[0], "Indian Movies")
        self.assertEqual(self.classify("V2BEAT", "Music", "IN", "V2BEAT.in")[0], "Indian Music")
        self.assertEqual(self.classify("Cinema Bangla", "Movies", "BD", "CinemaBangla.bd")[0], "Bangladesh")
        self.assertEqual(self.classify("World Music", "Music", "PK", "WorldMusic.pk")[0], "Pakistani")

    def test_pakistani_movie_music_entries_keep_content_tag_for_validator(self):
        source = (
            '#EXTINF:-1 tvg-id="8xm.pk@sd" tvg-name="8XM" '
            'group-title="Pakistani",8XM'
        )
        attrs = reorg.attrs(source)
        group, kind, reason = reorg.classify(attrs, "8XM", "Pakistani", "PK")
        self.assertEqual((group, kind, reason), ("Pakistani", "music", None))

        rendered = reorg.set_extinf(
            [source, "https://example.invalid/8xm.m3u8"],
            "8XM",
            group,
            "PK",
            kind,
            keep_logo=True,
        )
        self.assertIn('tvg-content="Music"', rendered)
        self.assertIn('group-title="Pakistani"', rendered)

    def test_axn_movies_is_allowed_but_general_axn_channels_remain_rejected(self):
        self.assertEqual(
            self.classify("AXN Movies (Portugal)", "Movies", "PT", "AXNMovies.pt")[0],
            "International Movies",
        )
        self.assertIsNone(
            self.classify("AXN Latin America South", "Movies", "US", "AXNLatinAmerica.us")[0]
        )

    def test_general_entertainment_or_other_source_categories_are_rejected_even_with_movie_music_names(self):
        for group in ("General", "Entertainment", "Variety", "Series", "Lifestyle", "Education", "International"):
            with self.subTest(group=group):
                self.assertIsNone(self.classify("Cinema World", group, "US", "CinemaWorld.us")[0])
                self.assertIsNone(self.classify("World Music", group, "US", "WorldMusic.us")[0])

    def test_news_channels_are_grouped_by_genre_regardless_of_country(self):
        for country, tvg_id, name in (
            ("BD", "Channel24.bd", "Channel 24"),
            ("BD", "SomoyTV.bd", "Somoy TV"),
            ("PK", "PakistanNews.pk", "Pakistan News"),
            ("IN", "WorldNews.in", "World News"),
            ("US", "WorldNews.us", "World News"),
            ("GB", "BBCNews.uk", "BBC News"),
        ):
            with self.subTest(country=country, name=name):
                self.assertEqual(self.classify(name, "News", country, tvg_id)[0], "News")

    def test_indian_genres_take_precedence_over_country_group(self):
        examples = [
            ("Aaj Tak", "News", "AajTak.in", "News"),
            ("Madani TV", "Religious", "MadaniTV.in", "Religious"),
            ("Peace TV", "Religious", "PeaceTV.in", "Religious"),
            ("Education TV", "Education", "EducationTV.in", "Indian Entertainment"),
            ("DD Gyan Darshan", "General", "GyanDarshan.in", "Religious"),
            ("Cartoon Network", "Kids", "CartoonNetwork.in", "Kids"),
            ("Pogo", "Kids", "Pogo.in", "Kids"),
            ("DD Sports", "Sports", "DDSports.in", "Sports"),
            ("Colors Cineplex", "Entertainment", "ColorsCineplex.in", "Indian Movies"),
        ]
        for name, group, tvg_id, expected in examples:
            with self.subTest(name=name):
                self.assertEqual(self.classify(name, group, "IN", tvg_id)[0], expected)

    def test_indian_prohibited_genres_override_curated_groups_during_reorganization(self):
        examples = [
            ("TV9 Bangla", "Indian Bangla", "TV9Bangla.in@SD"),
            ("Aaj Tak", "Indian Bangla", "AajTak.in@SD"),
            ("Madani TV", "Indian Entertainment", "MadaniTV.in@SD"),
            ("Education TV", "Indian Entertainment", "EducationTV.in@SD"),
            ("Discovery Turbo", "Documentary & Wildlife", "DiscoveryTurbo.in@SD"),
        ]
        for name, group, tvg_id in examples:
            attrs = {"group-title": group, "tvg-country": "IN", "tvg-id": tvg_id}
            with self.subTest(name=name):
                self.assertEqual(
                    reorg.classify(attrs, name, group, "IN"),
                    ("Review", None, None),
                )

    def test_indian_news_in_curated_indian_bangla_group_is_quarantined(self):
        attrs = {
            "group-title": "Indian Bangla",
            "tvg-country": "IN",
            "tvg-id": "TV9Bangla.in@SD",
        }
        self.assertEqual(
            reorg.classify(attrs, "TV9 Bangla", "Indian Bangla", "IN"),
            ("Review", None, None),
        )

    def test_indian_documentary_legacy_rows_are_quarantined_before_curated_group_preservation(self):
        attrs = {
            "group-title": "Documentary & Wildlife",
            "tvg-country": "IN",
            "tvg-id": "DiscoveryTurbo.in@SD",
        }
        self.assertEqual(
            reorg.classify(attrs, "Discovery Turbo", "Documentary & Wildlife", "IN"),
            ("Review", None, None),
        )

    def test_country_specific_discovery_policy(self):
        eligible = [
            ({"group-title":"Movies","tvg-content":"Movies","tvg-country":"BD","tvg-id":"Cinema.bd"}, "Cinema Bangla"),
            ({"group-title":"Music","tvg-content":"Music","tvg-country":"PK","tvg-id":"Music.pk"}, "Pakistan Music"),
            ({"group-title":"Movies","tvg-content":"Movies","tvg-country":"IN","tvg-id":"Cinema.in"}, "India Cinema"),
            ({"group-title":"Music","tvg-content":"Music","tvg-country":"US","tvg-id":"Music.us"}, "World Music"),
        ]
        for attrs, name in eligible:
            with self.subTest(name=name):
                self.assertIn(discovery.discovery_eligibility(attrs, name)[0], {"International Movies", "International Music"})
        rejected = [
            ({"group-title":"News","tvg-country":"BD","tvg-id":"Channel24.bd"}, "Channel 24"),
            ({"group-title":"Religious","tvg-country":"PK","tvg-id":"Faith.pk"}, "Faith TV"),
            ({"group-title":"Kids","tvg-country":"IN","tvg-id":"Pogo.in"}, "Pogo"),
            ({"group-title":"Sports","tvg-country":"IN","tvg-id":"StarSports.in"}, "Star Sports"),
            ({"group-title":"Entertainment","tvg-country":"BD","tvg-id":"Entertainment.bd"}, "Drama Entertainment"),
        ]
        for attrs, name in rejected:
            with self.subTest(name=name):
                self.assertIsNone(discovery.discovery_eligibility(attrs, name)[0])

    
    def test_validator_enforces_country_specific_genres(self):
        self.assertIn("fixed Bangladesh group", intl_validator.genre_group_policy_error({"tvg-country":"BD"}, "Bangladesh News", "News"))
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"BD"}, "Bangladesh News", "Bangladesh"), "")
        self.assertIn("Pakistan channels must use the Pakistani group", intl_validator.genre_group_policy_error({"tvg-country":"PK"}, "Pakistan Religious", "Religious"))
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"PK"}, "Pakistan Religious", "Pakistani"), "")
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"IN"}, "Pogo", "Kids"), "")
        self.assertIn("India excludes", intl_validator.genre_group_policy_error({"tvg-country":"IN"}, "Madani TV", "Religious"))
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"US"}, "World Sports", "Sports"), "")
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"ES","tvg-content":"Sports"}, "Sports TV", "Spain"), "")
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"US"}, "Fashion TV", "Fashion TV"), "")
        self.assertEqual(intl_validator.genre_group_policy_error({"tvg-country":"IN","tvg-id":"NDTVGoodTimes.in@SD"}, "NDTV Good Times", "Indian Entertainment"), "")
        self.assertIn("India excludes", intl_validator.genre_group_policy_error({"tvg-country":"IN","tvg-id":"NDTV.in"}, "NDTV 24x7", "Indian Entertainment"))
        self.assertTrue(intl_validator.genre_group_policy_error({"tvg-country":"US"}, "World Music", "Fashion TV"))
        self.assertEqual(reorg.classify({"tvg-country":"US"}, "Fashion TV", "Fashion TV", "US")[0], "Fashion TV")
        from unittest.mock import patch
        with patch.object(reorg, "local_logo_path", return_value="logos/fashion-tv.png"):
            self.assertEqual(
                reorg.classify(
                    {"tvg-country":"FR", "tvg-logo":"https://example.org/fashion.png"},
                    "Fashion TV", "New Channels", "FR",
                )[0],
                "Fashion TV",
            )
        self.assertEqual(discovery.discovery_eligibility({"tvg-country":"US","group-title":"Fashion"}, "Fashion TV")[0], "Fashion TV")
    def test_ineligible_international_discovery_candidates_are_rejected(self):
        attrs={"tvg-id":"Sports.us","tvg-country":"US","group-title":"International"}
        self.assertIsNone(discovery.discovery_eligibility(attrs,"World Sports")[0])
        unknown={"tvg-id":"unknown","group-title":"International","tvg-country":"ZZ"}
        self.assertIsNone(discovery.discovery_eligibility(unknown,"Ambiguous Movie")[0])
    def test_reorganization_uses_country_specific_genre_policy(self):
        self.assertEqual(reorg.classify({"tvg-id":"Channel24.bd"}, "Channel 24", "News", "BD")[0], "Bangladesh")
        self.assertEqual(reorg.classify({"tvg-id":"Faith.pk"}, "Faith TV", "Religious", "PK")[0], "Religious")
        self.assertEqual(reorg.classify({"tvg-id":"Pogo.in"}, "Pogo", "Kids", "IN")[0], "Kids")
        self.assertEqual(reorg.classify({"tvg-id":"StarSports.in"}, "Star Sports", "Sports", "IN")[0], "Sports")
        self.assertEqual(reorg.classify({"tvg-id":"Madani.in"}, "Madani TV", "Religious", "IN")[0], "Review")
        self.assertEqual(reorg.classify({"tvg-id":"Sports.us"}, "World Sports", "Sports", "US")[0], "Sports")
        self.assertEqual(reorg.classify({"tvg-id":"Cinema.us","tvg-content":"Movies"}, "Cinema World", "Movies", "US")[0], "__FOREIGN__")
        self.assertEqual(reorg.classify({"tvg-id":"Ambiguous"}, "Ambiguous Channel", "Entertainment", "ZZ")[0], "Review")
    def test_aruba_vip_tv_music_exception_is_limited_to_verified_identity(self):
        attrs = {
            "group-title": "Aruba",
            "tvg-country": "AW",
            "tvg-id": "custom.vip-tv-aw-music",
            "channel-id": "custom.vip-tv-aw-music",
            "tvg-content": "Music",
        }
        policy_attrs = dict(attrs, **{"group-title": "International"})
        self.assertEqual(discovery.policy(policy_attrs, "VIP TV", allow_legacy_group=True), ("International Music", None, "AW"))
        self.assertEqual(intl_validator.foreign_movie_music_error(attrs, "VIP TV", "AW"), "")
        wrong_identity = dict(policy_attrs, **{"tvg-id": "VIPTV.aw"})
        self.assertIsNone(discovery.policy(wrong_identity, "VIP TV", allow_legacy_group=True)[0])

    def test_bangladesh_channels_use_genre_groups_when_identifiable(self):
        examples = [
            ("Madani TV", "Religious", "MadaniTV.bd", "Religious"),
            ("Education TV", "Education", "EducationTV.bd", "Bangladesh"),
            ("Kids Bangla", "Kids", "KidsBangla.bd", "Kids"),
            ("Sports Bangla", "Sports", "SportsBangla.bd", "Sports"),
        ]
        for name, group, tvg_id, expected in examples:
            with self.subTest(name=name):
                self.assertEqual(self.classify(name, group, "BD", tvg_id)[0], expected)

    def test_kids_sports_documentary_and_wildlife_use_genre_groups_for_all_countries(self):
        examples = [
            ("Cartoon World", "Kids", "Kids"),
            ("Disney Junior", "Entertainment", "Kids"),
            ("World Sport", "Sports", "Sports"),
            ("Nature World", "Documentary", "Documentary & Wildlife"),
            ("Discovery Channel", "General", "Documentary & Wildlife"),
            ("National Geographic", "General", "Documentary & Wildlife"),
        ]
        for name, group, expected in examples:
            with self.subTest(name=name):
                self.assertEqual(self.classify(name, group, "US", name.replace(" ", "") + ".us")[0], expected)

    def test_religious_channels_are_grouped_by_genre_in_every_country(self):
        examples = [
            ("Gospel TV", "Religious", "US", "GospelTV.us"),
            ("Sunnah TV", "Religious", "SA", "SunnahTV.sa"),
            ("MTA International", "General", "GB", "MTAInternational.uk"),
            ("Hindu Bhakti Music", "Music", "IN", "BhaktiMusic.in"),
            ("Madani TV", "General", "IN", "MadaniTV.in"),
            ("Madani TV", "Religious", "BD", "MadaniTV.bd"),
        ]
        for name, group, country, tvg_id in examples:
            with self.subTest(name=name, country=country):
                self.assertEqual(self.classify(name, group, country, tvg_id)[0], "Religious")

    def test_radio_and_series_or_general_entertainment_channels_are_rejected(self):
        examples = [
            ("Radio Bonita 106.7", "Music", "US", "RadioBonita.us"),
            ("Radio Chisinau", "Music", "MD", "RadioChisinau.md"),
            ("Wavez FM", "Music", "US", "WavezFM.us"),
            ("X 102.7 FM", "Music", "US", "X1027FM.us"),
            ("Melody FM", "Music", "JO", "MelodyFM.jo"),
            ("Tropicalia 93.9 FM", "Music", "ZZ", "Tropicalia939FM.zz"),
            ("La Que Buena Atlanta", "Music", "US", "LaQueBuenaAtlanta.us"),
            ("Pequeradio", "Music", "ES", "Pequeradio.es"),
            ("Dega TV", "Music", "US", "DegaTV.us"),
            ("AXN Latin America South", "Movies", "US", "AXNLatinAmerica.us"),
            ("VIP TV (720p)", "Music", "ZZ", "VIPTV.zz"),
            ("Video Tour Channel", "Music", "ZZ", "VideoTourChannel.zz"),
            ("Vos y TV", "Music", "NI", "VosYTV.ni"),
            ("New Channel (480p)", "Music", "CA", "NewChannel.ca"),
            ("YleX", "Music", "FI", "YleX.fi"),
            ("MNM", "Music", "BE", "MNM.be"),
            ("Kronehit", "Music", "AT", "Kronehit.at"),
            ("Zo'r TV", "Music", "UZ", "ZorTV.uz"),
            ("Star Trek: Deep Space Nine", "Movies", "US", "StarTrekDeepSpaceNine.us"),
            ("The Twilight Zone", "Movies", "US", "TheTwilightZone.us"),
            ("USA Network", "Movies", "US", "USANetwork.us"),
            ("RTSH Shqip", "Movies", "AL", "RTSHShqip.al"),
            ("Paramount Network", "Movies", "US", "ParamountNetwork.us"),
        ]
        for name, group, country, tvg_id in examples:
            with self.subTest(name=name):
                self.assertIsNone(self.classify(name, group, country, tvg_id)[0])

    def test_foreign_religious_channel_is_promoted_to_religious_group(self):
        source = '#EXTINF:-1 tvg-id="custom.hope-channel-proyecto-ja-cr-music" tvg-content="Music" group-title="Costa Rica" tvg-name="Hope Channel PROYECTO JA",Hope Channel PROYECTO JA'
        attrs = reorg.attrs(source)
        self.assertEqual(reorg.classify(attrs, "Hope Channel PROYECTO JA", "Costa Rica", "CR"), ("Review", None, None))

    def test_radio_brands_remain_rejected_and_religious_names_use_religious_group(self):
        for name in ("Hitradio O3", "Bel RTL", "Couleur 3", "Joe FM", "Fame95 FM"):
            with self.subTest(name=name):
                self.assertIsNone(self.classify(name, "Music", "BE", name.replace(" ", "") + ".be")[0])
        for name, code, ident in (("Hope Channel PROYECTO JA", "US", "HopeChannel.us"), ("Canal Cine Dios", "CO", "CanalCineDios.co")):
            attrs = {"group-title": "International", "tvg-country": code, "tvg-id": ident}
            self.assertIsNone(discovery.discovery_eligibility(attrs, name, allow_legacy_group=True)[0])

    def test_country_groups_are_used_for_non_genre_channels_only(self):
        self.assertEqual(self.classify("Entertainment World", "General", "BD", "EntertainmentWorld.bd")[0], "Bangladesh")
        self.assertEqual(self.classify("Entertainment World", "General", "IN", "EntertainmentWorld.in")[0], "Indian Entertainment")
        self.assertEqual(self.classify("Entertainment World", "General", "PK", "EntertainmentWorld.pk")[0], "Pakistani")
        for country, name, group, tvg_id, expected in (
            ("BD", "World News", "News", "WorldNews.bd", "Bangladesh"),
            ("IN", "Aaj Tak", "News", "AajTak.in", "Review"),
            ("PK", "ARY QTV", "Religious", "ARYQTV.pk", "Religious"),
            ("PK", "Pakistan Sports", "Sports", "PakistanSports.pk", "Sports"),
        ):
            with self.subTest(country=country, name=name):
                self.assertEqual(reorg.classify({"group-title": group, "tvg-country": country, "tvg-id": tvg_id}, name, group, country)[0], expected)

    def test_backup_queue_policy_uses_worldwide_movies_music_only_rules(self):
        allowed = [
            ("Cinema Bangla", "Movies", "BD", "Cinema.bd"),
            ("Pakistan Music", "Music", "PK", "Music.pk"),
            ("India Cinema", "Movies", "IN", "Cinema.in"),
            ("World Music", "Music", "US", "Music.us"),
        ]
        rejected = [
            ("Bangla News", "News", "BD", "News.bd"),
            ("Pakistan Religious", "Religious", "PK", "Faith.pk"),
            ("Pogo", "Kids", "IN", "Pogo.in"),
            ("World Sports", "Sports", "US", "Sports.us"),
        ]
        for name, genre, country, ident in allowed:
            attrs = {"group-title": "New Backups", "tvg-country": country, "tvg-id": ident, "tvg-content": genre}
            self.assertIsNotNone(discovery.queue_policy(attrs, name)[0])
        for name, genre, country, ident in rejected:
            attrs = {"group-title": "New Backups", "tvg-country": country, "tvg-id": ident, "tvg-content": genre}
            self.assertIsNone(discovery.queue_policy(attrs, name)[0])

    def test_five_channel_country_threshold_is_retained(self):
        self.assertEqual(discovery.COUNTRY_THRESHOLD, 5)
        self.assertNotIn("AT", discovery.qualified_country_groups({"AT": {"a", "b", "c", "d"}}))
        self.assertIn("AT", discovery.qualified_country_groups({"AT": {"a", "b", "c", "d", "e"}}))
        # Every country except Bangladesh and India, including Pakistan, needs
        # five unique primary identities before its dedicated group is used.
        self.assertEqual(discovery.primary_target("International Movies", "AT", {"AT"}), "Austria")
        self.assertEqual(discovery.primary_target("International Music", "AT", {"AT"}), "Austria")
        self.assertEqual(discovery.primary_target("International Movies", "AT", set()), "International")
        self.assertEqual(discovery.primary_target("International Music", "DE", set()), "International")
        self.assertEqual(discovery.primary_target("International Movies", "BD", set()), "Bangladesh")
        self.assertNotIn("PK", discovery.qualified_country_groups({"PK": {"a", "b", "c", "d"}}))
        self.assertIn("PK", discovery.qualified_country_groups({"PK": {"a", "b", "c", "d", "e"}}))
        self.assertEqual(discovery.primary_target("Pakistani", "PK", set()), "International")
        self.assertEqual(discovery.primary_target("Pakistani", "PK", {"PK"}), "Pakistani")
        self.assertEqual(discovery.primary_target("International Movies", "IN", set()), "Indian Movies")
        self.assertEqual(discovery.primary_target("International Music", "IN", set()), "Indian Music")

    def test_existing_international_rows_are_revalidated_and_promoted_at_five(self):
        music = {
            "group-title": "International",
            "tvg-content": "Music",
            "tvg-country": "MK",
            "tvg-id": "MacedonianMusic.mk",
        }
        target, reason, genre = discovery.existing_international_target(
            music, "Macedonian Music TV", set()
        )
        self.assertEqual((target, reason, genre), ("International", None, "Music"))

        pakistan = {
            "group-title": "International",
            "tvg-country": "PK",
            "tvg-id": "HumTV.pk",
        }
        target, reason, genre = discovery.existing_international_target(
            pakistan, "Hum TV", set()
        )
        self.assertIsNone(target)
        self.assertIn("Movies or Music", reason)
        self.assertEqual(genre, "")

        target, reason, genre = discovery.existing_international_target(
            pakistan, "Hum TV", {"PK"}
        )
        self.assertIsNone(target)
        self.assertIn("Movies or Music", reason)
        self.assertEqual(genre, "")

        target, reason, genre = discovery.existing_international_target(
            music, "Macedonian Music TV", {"MK"}
        )
        self.assertEqual((target, reason, genre), ("North Macedonia", None, "Music"))

        radio = dict(music, **{"tvg-country": "AT", "tvg-id": "Kronehit.at"})
        target, reason, _ = discovery.existing_international_target(
            radio, "Kronehit", set()
        )
        self.assertIsNone(target)
        self.assertIn("test/VOD/non-TV name", reason)

    def test_qualified_country_never_promotes_manual_review_candidates(self):
        blocks = [
            [
                f'#EXTINF:-1 tvg-id="Channel{i}.mk" tvg-country="MK" group-title="New Channels",Channel {i}',
                f"https://example.org/channel{i}.m3u8",
            ]
            for i in range(5)
        ]
        before = [block[0] for block in blocks]
        migrations = discovery.promote_qualified_country_candidates(blocks, {"MK"})
        self.assertEqual(migrations, [])
        self.assertEqual([block[0] for block in blocks], before)
        self.assertTrue(all('group-title="New Channels"' in block[0] for block in blocks))

    def test_duplicate_queue_urls_are_removed_but_primary_entries_are_preserved(self):
        url_a = "https://example.org/epic-music.m3u8"
        url_b = "https://example.org/oli-tv.m3u8"
        url_c = "https://example.org/new-music.m3u8"
        blocks = [
            ['#EXTINF:-1 tvg-name="Epic Music Digital" group-title="Indian Music",Epic Music Digital', url_a],
            ['#EXTINF:-1 tvg-name="Epic Music" group-title="New Backups",Epic Music', url_a],
            ['#EXTINF:-1 tvg-name="Oli TV" group-title="Indian Entertainment",Oli TV', url_b],
            ['#EXTINF:-1 tvg-name="Oli TV" group-title="New Channels",Oli TV', url_b],
            ['#EXTINF:-1 tvg-name="New Music" group-title="New Channels",New Music', url_c],
            ['#EXTINF:-1 tvg-name="Duplicate New Music" group-title="New Backups",Duplicate New Music', url_c],
        ]
        kept, removed = discovery.remove_duplicate_queue_urls(blocks)
        self.assertEqual(len(removed), 3)
        self.assertEqual(len(kept), 3)
        self.assertEqual(kept[0][0], blocks[0][0])
        self.assertEqual(kept[1][0], blocks[2][0])
        self.assertEqual(kept[2][0], blocks[4][0])
        self.assertEqual({name for name, _, _ in removed},
                         {"Epic Music", "Oli TV", "Duplicate New Music"})

    def test_known_non_tv_discovery_rows_are_removed_only_from_country_groups(self):
        self.assertEqual(
            discovery.known_non_tv_discovery_reason("YleX (720p)", "Finland"),
            "known radio station; not a linear TV channel",
        )
        self.assertEqual(
            discovery.known_non_tv_discovery_reason("Zo'r TV (576p)", "Uzbekistan"),
            "general entertainment channel; not a dedicated Movies/Music channel",
        )
        self.assertIsNone(discovery.known_non_tv_discovery_reason("YleX (720p)", "New Channels"))
        self.assertIsNone(discovery.known_non_tv_discovery_reason("YleX (720p)", "Backup"))

    def test_review_candidate_without_authentic_logo_remains_in_queue(self):
        block = [
            '#EXTINF:-1 tvg-id="Colors.us" tvg-country="US" group-title="New Backups" tvg-content="Movies",Colors',
            "https://example.org/colors.m3u8",
        ]
        rejected = []
        with tempfile.TemporaryDirectory() as tmp, patch.object(discovery, "LOGOS", Path(tmp) / "logos"):
            kept, repaired, removed = discovery.localize_discovery_queue_logos(
                [block], {block[1]}, rejected
            )
        self.assertEqual(kept, [block])
        self.assertEqual(repaired, 0)
        self.assertEqual(removed, 0)
        self.assertEqual(rejected, [])

    def test_tokenized_urls_are_rejected_without_playback_testing(self):
        self.assertFalse(discovery.safe_url("https://example.org/live.m3u8?token=abc"))
        self.assertFalse(discovery.safe_url("https://example.org/live.m3u8?play_token=abc"))
        self.assertFalse(discovery.safe_url("https://example.org/live.m3u8?access_token=abc"))
        self.assertTrue(discovery.safe_url("https://example.org/channel/index.m3u8"))

    def test_country_threshold_counts_unique_normalized_channel_names_not_stream_ids(self):
        names = [
            discovery.primary_identity({"tvg-id": "A-HD.mk"}, "A Movie HD"),
            discovery.primary_identity({"tvg-id": "A-SD.mk"}, "A Movie SD"),
            discovery.primary_identity({"tvg-id": "B.mk"}, "B Movie"),
            discovery.primary_identity({"tvg-id": "C.mk"}, "C Movie"),
            discovery.primary_identity({"tvg-id": "D.mk"}, "D Movie"),
        ]
        self.assertEqual(len(set(names)), 4)
        self.assertNotIn("MK", discovery.qualified_country_groups({"MK": set(names)}))
        names.append(discovery.primary_identity({"tvg-id": "E.mk"}, "E Movie"))
        self.assertIn("MK", discovery.qualified_country_groups({"MK": set(names)}))

    def test_metadata_only_validator_allows_legacy_category_until_reorganization(self):
        import json
        baseline = intl_validator.group_order_policy.load_order()
        registry = baseline + ["International Movies"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            logos = root / "logos"
            logos.mkdir()
            playlist = root / "International-Playlist.m3u"
            playlist.write_text(
                "#EXTM3U\n"
                + "\n".join(intl_validator.expected_attribution())
                + "\n#PLAYLIST-STUDIO-CATEGORIES:"
                + json.dumps(registry)
                + '\n#EXTINF:-1 tvg-name="Legacy row" group-title="Review",Legacy row'
                + "\nhttps://example.test/legacy.m3u8"
                + '\n#EXTINF:-1 tvg-name="Old category row" group-title="International Movies",Old category row'
                + "\nhttps://example.test/old-category.m3u8\n",
                encoding="utf-8",
            )
            with patch.object(intl_validator, "PLAYLIST", playlist), patch.object(intl_validator, "LOGOS", logos):
                intl_validator.main(["--metadata-only"])
                with self.assertRaisesRegex(SystemExit, "Forbidden legacy/catch-all group remains"):
                    intl_validator.main([])

    def test_category_registry_preserves_permanent_order_and_appends_new_groups(self):
        baseline = discovery.group_order_policy.load_order()
        registry = discovery.category_registry(["Belarus", "International", "Albania", "Sports", "News"])
        self.assertEqual(registry[:len(baseline)], baseline)
        self.assertEqual(registry[len(baseline):], ["Albania", "Belarus", "News"])


    def test_foreign_primary_country_groups_require_explicit_movie_music_content(self):
        valid_movie = {
            "group-title": "United States", "tvg-country": "US",
            "tvg-id": "CinemaWorld.us", "tvg-content": "Movies",
        }
        valid_music = {
            "group-title": "United Kingdom", "tvg-country": "GB",
            "tvg-id": "WorldMusic.uk", "tvg-content": "Music",
        }
        self.assertEqual(
            intl_validator.foreign_movie_music_error(valid_movie, "Cinema World", "US"), ""
        )
        self.assertEqual(
            intl_validator.foreign_movie_music_error(valid_music, "World Music", "GB"), ""
        )

    def test_new_country_group_is_not_mistaken_for_source_feed_category(self):
        attrs = {
            "group-title": "Chile", "tvg-country": "CL",
            "tvg-id": "LaGranja.cl", "tvg-content": "Movies",
        }
        self.assertEqual(
            intl_validator.new_discovery_policy_result(attrs, "La Granja TV"),
            ("International Movies", None, "CL"),
        )

    def test_foreign_non_movie_music_genre_groups_are_rejected(self):
        examples = [
            ("Documentary & Wildlife", "US", "4K Travel", "custom.4k.travel"),
            ("Kids", "PL", "4 Fun Kids", "4FunKids.pl"),
            ("Sports", "TR", "A Spor", "ASpor.tr"),
            ("Religious", "SA", "Sunnah TV", "SunnahTV.sa"),
            ("News", "GB", "BBC News", "BBCNews.uk"),
        ]
        for group, country, name, tvg_id in examples:
            attrs = {"group-title": group, "tvg-country": country, "tvg-id": tvg_id}
            self.assertEqual(intl_validator.genre_group_policy_error(attrs, name, group), "")

    def test_bangladesh_indian_and_pakistani_genre_exceptions_are_preserved(self):
        examples = [
            ("Bangladesh", "BD", "Madani TV", "MadaniTV.bd"),
            ("Bangladesh", "BD", "Discovery Bangla", "DiscoveryBangla.bd"),
            ("Kids", "IN", "Pogo", "Pogo.in"),
            ("Sports", "IN", "DD Sports", "DDSports.in"),
            ("Pakistani", "PK", "ARY Qtv", "ARYQTV.pk"),
            ("Pakistani", "PK", "Cartoon Pakistan", "CartoonPakistan.pk"),
            ("Pakistani", "PK", "Pakistan Sports", "PakistanSports.pk"),
        ]
        for group, country, name, tvg_id in examples:
            with self.subTest(group=group, country=country, name=name):
                attrs = {
                    "group-title": group,
                    "tvg-country": country,
                    "tvg-id": tvg_id,
                }
                self.assertEqual(
                    intl_validator.genre_group_policy_error(attrs, name, group), ""
                )

    def test_indian_religious_genre_group_is_rejected(self):
        attrs = {"group-title": "Religious", "tvg-country": "IN", "tvg-id": "PeaceTV.in"}
        self.assertNotEqual(intl_validator.genre_group_policy_error(attrs, "Peace TV", "Religious"), "")

    def test_international_validator_requires_movie_music_for_every_country(self):
        missing = {"group-title": "Pakistani", "tvg-country": "PK", "tvg-id": "HumTV.pk"}
        conflicting = {"group-title": "United States", "tvg-country": "US", "tvg-id": "CinemaWorld.us", "tvg-content": "Music"}
        non_movie_music = {"group-title": "United Kingdom", "tvg-country": "GB", "tvg-id": "WorldNews.uk", "tvg-content": "Movies"}
        self.assertEqual(intl_validator.foreign_movie_music_error(missing, "Hum TV", "PK"), "")
        self.assertNotEqual(intl_validator.foreign_movie_music_error(conflicting, "Cinema World", "US"), "")
        self.assertNotEqual(intl_validator.foreign_movie_music_error(non_movie_music, "World News", "GB"), "")
        self.assertEqual(reorg.classify({"tvg-country": "PK"}, "Pakistan News", "International", "PK")[0], "Pakistani")


class LegacyInternationalRepairPolicyTests(unittest.TestCase):
    def test_legacy_repair_keeps_indian_kids_and_sports_but_not_foreign_genres(self):
        def info(name, country, group="International"):
            return (
                f'#EXTINF:-1 tvg-name="{name}" tvg-country="{country}" '
                f'group-title="{group}",{name}'
            )

        self.assertEqual(
            legacy_repair.classify_primary_group(info("Cartoon Network", "IN"), "International"),
            "Kids",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("DD Sports", "IN"), "International"),
            "Sports",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("Cartoon Network", "US"), "International"),
            "",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("World Sport", "US"), "International"),
            "",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("Cinema World", "US"), "International"),
            "International Movies",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("World Music", "US"), "International"),
            "International Music",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("Channel 24", "BD"), "International"),
            "Bangladesh",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("Hum TV", "PK"), "International"),
            "Pakistani",
        )
        self.assertEqual(
            legacy_repair.classify_primary_group(info("Adult Channel Alpha", "US", "Adult"), "Adult"),
            "Adult",
        )



class CountrySpecificDiscoveryTests(unittest.TestCase):
    def setUp(self):
        # Validator fixtures in this class test discovery policy, not parity
        # against the live repository playlists.
        self._master_fixture_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._master_fixture_dir.cleanup)
        self._master_fixture = Path(self._master_fixture_dir.name) / "IPTV-Playlist.m3u"
        self._master_fixture.write_text("#EXTM3U\\n", encoding="utf-8")
        self._master_playlist_patch = patch.object(
            intl_validator, "MASTER_PLAYLIST", self._master_fixture
        )
        self._master_playlist_patch.start()
        self.addCleanup(self._master_playlist_patch.stop)
    def eligible(self, name, genre, country, tvg_id):
        attrs = {"group-title": genre, "tvg-country": country, "tvg-id": tvg_id}
        return discovery.discovery_eligibility(attrs, name)

    def test_all_countries_require_movies_or_music_and_reject_adult(self):
        cases = [
            ("Cinema BD", "Movies", "BD", "Cinema.bd", "International Movies"),
            ("Pakistan Music", "Music", "PK", "Music.pk", "International Music"),
            ("Indian Movies", "Movies", "IN", "Movies.in", "International Movies"),
            ("World Music", "Music", "US", "Music.us", "International Music"),
        ]
        for name, genre, country, ident, expected in cases:
            target, reason, verified = self.eligible(name, genre, country, ident)
            self.assertEqual((target, reason, verified), (expected, None, country))
        self.assertEqual(
            self.eligible("Adult Channel", "Adult", "US", "AdultChannel.us"),
            (None, "Adult channels are outside the Movies/Music-only discovery policy", "US"),
        )

    def test_radio_only_services_are_rejected_from_movie_music_discovery(self):
        target, reason, code = self.eligible("Dismar Radio TV", "Music", "PY", "DismarRadioTV.py@SD")
        self.assertIsNone(target)
        self.assertIn("non-TV", reason)
        self.assertEqual(code, "PY")
    def test_permanently_banned_identity_is_rejected_before_kids_genre_shortcut(self):
        attrs={"tvg-id":"UniqueTV.in@SD","tvg-country":"IN","group-title":"Kids"}
        target,reason,code=discovery.discovery_eligibility(attrs,"Unique TV")
        self.assertIsNone(target)
        self.assertEqual(code,"IN")
        self.assertEqual(reason,"permanently banned channel")
        self.assertEqual(intl_validator.genre_group_policy_error(attrs,"Unique TV","Review"),"")  # Existing Review quarantine is not an import.

    def test_indian_prohibited_and_foreign_non_movie_music_genres_are_rejected(self):
        cases = [
            ("Aaj Tak", "News", "IN", "AajTak.in"),
            ("Madani TV", "Religious", "IN", "MadaniTV.in"),
            ("Knowledge TV", "Knowledge", "IN", "Knowledge.in"),
            ("Business TV", "Business", "IN", "Business.in"),
            ("Farming TV", "Farming", "IN", "Farming.in"),
            ("World Sports", "Sports", "US", "WorldSports.us"),
        ]
        for name, genre, country, ident in cases:
            target, reason, _ = self.eligible(name, genre, country, ident)
            self.assertIsNone(target)
            self.assertTrue(reason)

        fashion_target, fashion_reason, fashion_country = self.eligible("Fashion TV", "Fashion", "FR", "FashionTV.fr")
        self.assertEqual(fashion_target, "Fashion TV")
        self.assertIsNone(fashion_reason)
        self.assertEqual(fashion_country, "FR")

    def test_unknown_country_is_not_promoted(self):
        target, reason, code = self.eligible("Cinema Channel", "Movies", "ZZ", "Cinema.zz")
        self.assertIsNone(target)
        self.assertTrue(reason)
        self.assertEqual(code, "ZZ")

    def test_new_adult_entries_are_rejected_from_international_discovery(self):
        for name, genre, country, ident in (
            ("Adult Channel", "Adult", "US", "AdultChannel.us"),
            ("Penthouse", "Adult", "FR", "Penthouse.fr"),
            ("XXX Network", "XXX", "IN", "XXXNetwork.in"),
        ):
            target, reason, verified = self.eligible(name, genre, country, ident)
            self.assertEqual((target is None, "Adult channels are outside" in reason, verified), (True, True, country))


    def test_raw_repository_logo_url_is_resolved_to_a_local_asset(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            old_logos = reorg.LOGOS
            reorg.LOGOS = Path(tmp) / "logos"
            reorg.LOGOS.mkdir()
            try:
                asset = reorg.LOGOS / "fashion-tv.svg"
                asset.write_text("<svg/>", encoding="utf-8")
                self.assertEqual(reorg.local_logo_path(reorg.RAW_BASE + "fashion-tv.svg"), asset)
            finally:
                reorg.LOGOS = old_logos

    def test_adult_swim_is_not_misclassified_as_adult_content(self):
        target, reason, _ = self.eligible("Adult Swim", "Entertainment", "US", "AdultSwim.us")
        self.assertIsNone(target)
        self.assertTrue(reason)


    def test_baseline_validator_rejects_new_channels_identity_already_in_review_by_tvg_id(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            existing = '#EXTINF:-1 tvg-id="shared.movie.us" tvg-name="Existing Review Movie" tvg-country="US" group-title="Review",Existing Review Movie\nhttps://example.org/review.m3u8\n'
            candidate = '#EXTINF:-1 tvg-id="shared.movie.us" tvg-name="Source Alias Movie" tvg-country="US" tvg-content="Movies" group-title="International",Source Alias Movie\nhttps://example.org/new.m3u8\n'
            baseline.write_text(header + existing, encoding="utf-8")
            playlist.write_text(header + existing + candidate, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(SystemExit, "identity already exists"):
                    intl_validator.main(["--baseline", str(baseline)])

    def test_baseline_validator_rejects_movie_alternate_for_review_only_identity_in_new_backups(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            existing = '#EXTINF:-1 tvg-id="review.movie.us" tvg-name="Review Movie" tvg-country="US" group-title="Review",Review Movie\nhttps://example.org/review.m3u8\n'
            alternate = '#EXTINF:-1 tvg-id="review.movie.us" tvg-name="Review Movie" tvg-country="US" tvg-content="Movies" group-title="Backup",Review Movie\nhttps://example.org/alternate.m3u8\n'
            baseline.write_text(header + existing, encoding="utf-8")
            playlist.write_text(header + existing + alternate, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(SystemExit, "New Backup stream has no represented permanent primary identity"):
                    intl_validator.main(["--baseline", str(baseline)])

    def test_baseline_validator_blocks_legacy_new_channels_duplicate_of_review_identity(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                 "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            review = '#EXTINF:-1 tvg-id="same.movie.us" tvg-name="Same Movie" tvg-country="US" group-title="Review",Same Movie\nhttps://example.org/review.m3u8\n'
            queued = '#EXTINF:-1 tvg-id="same.movie.us" tvg-name="Same Movie" tvg-country="US" tvg-content="Movies" group-title="International",Same Movie\nhttps://example.org/queued.m3u8\n'
            baseline.write_text(header + review, encoding="utf-8")
            playlist.write_text(header + queued + review, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(SystemExit, "New primary identity already exists elsewhere"):
                    intl_validator.main(["--baseline", str(baseline)])

    def test_baseline_validator_rejects_existing_new_backup_represented_only_by_review(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                 "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            review = '#EXTINF:-1 tvg-id="review.music.us" tvg-name="Review Music" tvg-country="US" group-title="Review",Review Music\nhttps://example.org/review.m3u8\n'
            queued = '#EXTINF:-1 tvg-id="review.music.us" tvg-name="Review Music" tvg-country="US" tvg-content="Music" group-title="Backup",Review Music\nhttps://example.org/alternate.m3u8\n'
            content = header + review + queued
            baseline.write_text(header + review, encoding="utf-8")
            playlist.write_text(header + review + queued, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(SystemExit, "New Backup stream has no represented permanent primary identity"):
                    intl_validator.main(["--baseline", str(baseline)])

    def test_baseline_validator_accepts_new_backup_for_permanent_movie_primary(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            primary = '#EXTINF:-1 tvg-id="us.movie.primary" tvg-name="US Movie Primary" tvg-country="US" tvg-content="Movies" group-title="United States",US Movie Primary\nhttps://example.org/primary.m3u8\n'
            alternate = '#EXTINF:-1 tvg-id="us.movie.primary" tvg-name="US Movie Primary" tvg-country="US" tvg-content="Movies" group-title="Backup",US Movie Primary\nhttps://example.org/alternate.m3u8\n'
            baseline.write_text(header + primary, encoding="utf-8")
            playlist.write_text(header + primary + alternate, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                intl_validator.main(["--baseline", str(baseline)])

    def test_baseline_validator_rejects_unrepresented_new_backup(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            registry = intl_validator.group_order_policy.load_order()
            header = "\n".join(["#EXTM3U", *intl_validator.expected_attribution(),
                                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry)]) + "\n"
            candidate = '#EXTINF:-1 tvg-id="orphan.movie.us" tvg-name="Orphan Movie" tvg-country="US" tvg-content="Movies" group-title="Backup",Orphan Movie\nhttps://example.org/orphan.m3u8\n'
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + candidate, encoding="utf-8")
            with patch.object(intl_validator, "PLAYLIST", playlist):
                with self.assertRaisesRegex(SystemExit, "New Backup stream has no represented permanent primary identity"):
                    intl_validator.main(["--baseline", str(baseline)])

if __name__ == "__main__":
    unittest.main()
