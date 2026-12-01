import json
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import protect_main_playlist as guard


class MainPlaylistProtectionTests(unittest.TestCase):
    def write(self, path, rows, categories=None):
        categories = categories or guard.CATEGORY_ORDER
        text = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(categories) + "\n"
        for group, name, url, number, channel_id in rows:
            number_attr = f' tvg-chno="{number}"' if number else ""
            id_attr = f' tvg-id="{channel_id}" channel-id="{channel_id}"' if channel_id else ""
            text += f'#EXTINF:-1{number_attr}{id_attr} tvg-name="{name}" group-title="{group}",{name}\n{url}\n'
        path.write_text(text, encoding="utf-8")

    def run_guard(self, before, after):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before)
            guard.snapshot(playlist, state)
            self.write(playlist, after)
            guard.verify(playlist, state)

    def assert_guard_blocks(self, before, after, before_categories=None, after_categories=None):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before, before_categories)
            guard.snapshot(playlist, state)
            self.write(playlist, after, after_categories if after_categories is not None else before_categories)
            with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit):
                    guard.verify(playlist, state)

    def test_metadata_repairs_and_new_discovery_rows_are_allowed(self):
        self.run_guard(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "B", "https://b", "2", "b.in")],
            [("Bangladesh", "A Updated", "https://a", "1", "a.bd"),
             ("Indian Movies", "B Updated", "https://b", "2", "b.in"),
             ("New Channels", "New discovery", "https://new", "", "new.in"),
             ("New Backups", "Alternate discovery", "https://alternate", "", "alternate.in")],
        )

    def test_reserved_manual_queue_registry_additions_are_allowed(self):
        before_categories = [group for group in guard.CATEGORY_ORDER
                             if group not in {"New Channels", "New Backups"}]
        after_categories = list(guard.CATEGORY_ORDER)
        before_rows = [("Bangladesh", "A", "https://a", "1", "a.bd")]
        after_rows = before_rows + [
            ("New Channels", "New discovery", "https://new", "", "new.in"),
            ("New Backups", "Alternate discovery", "https://alternate", "", "alternate.in"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before_rows, before_categories)
            guard.snapshot(playlist, state)
            self.write(playlist, after_rows, after_categories)
            guard.verify(playlist, state)

    def test_exact_owner_approved_backup_promotions_can_move_into_primary_group_block(self):
        before = [
            ("Backup", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD"),
            ("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
            ("Sports", "B", "https://b.example/live.m3u8", "2", "b.in"),
        ]
        after = [
            ("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
            ("Indian Entertainment", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD"),
            ("Sports", "B", "https://b.example/live.m3u8", "2", "b.in"),
        ]
        self.run_guard(before, after)

    def test_owner_approved_backup_migrations_require_exact_url_and_target_group(self):
        cases = [
            ("Dhoom Music Bangla", "https://cdn.devm3u.top/server5/dhoom.m3u8", "Indian Music"),
            ("B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "Indian Entertainment"),
            ("Islamic TV", "https://drk6xq0vhn.gpcdn.net/hls/islamic_tv.m3u8", "Bangladesh"),
            ("Manoranjan TV", "https://fta.ektv.in/live/23/master.m3u8", "Indian Entertainment"),
            ("Only Music", "https://livestream.unlimitedcdn.com/onlymusic/index.m3u8", "Indian Music"),
            ("Rajdhani TV", "https://drk6xq0vhn.gpcdn.net/hls/rajdhani_tv.m3u8", "Bangladesh"),
            ("SA TV", "https://nkafmbewiff.gpcdn.net/tile_3/master.m3u8", "Bangladesh"),
            ("Star Sports Select 1", "http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/7.m3u8", "Sports"),
            # Preserve the previously approved exact Star Sports Select 1 endpoint too.
            ("Star Sports Select 1", "http://103.135.253.32:8080/STAR-SPORTS-SELECT-1/index.m3u8", "Sports"),
        ]
        for name, url, target in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="Backup",{name}'
            with self.subTest(name=name, url=url):
                self.assertEqual(guard.authorized_backup_migration_target(info, url), target)
                self.assertIsNone(guard.authorized_backup_migration_target(info, url + "?changed=1"))

    def test_owner_approved_dhoom_backup_promotion_is_allowed(self):
        self.run_guard(
            [
                ("Indian Music", "Existing Music", "https://existing.example/music.m3u8", "78", "existing.in"),
                ("Backup", "Dhoom Music Bangla", "https://cdn.devm3u.top/server5/dhoom.m3u8", "79", "custom.bdix.dhoom-music-bangla"),
                ("Backup", "Dhoom Music Bangla", "http://103.175.73.12:8080/live/378/378_0.m3u8", "79", "custom.bdix.dhoom-music-bangla"),
            ],
            [
                ("Indian Music", "Existing Music", "https://existing.example/music.m3u8", "78", "existing.in"),
                ("Indian Music", "Dhoom Music Bangla", "https://cdn.devm3u.top/server5/dhoom.m3u8", "79", "custom.bdix.dhoom-music-bangla"),
                ("Backup", "Dhoom Music Bangla", "http://103.175.73.12:8080/live/378/378_0.m3u8", "79", "custom.bdix.dhoom-music-bangla"),
            ],
        )

    def test_owner_approved_backup_to_review_migrations_are_exact(self):
        cases = [
            ("Channel 16 Israel", "https://ch16israel-cdn.encoders.immergo.tv/2/streamPlaylist.m3u8"),
            ("Kronehit", "http://bitcdn-kronehit.bitmovin.com/v2/hls/chunklist_b3128000.m3u8"),
        ]
        for name, url in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="Review",{name}'
            with self.subTest(name=name):
                self.assertEqual(
                    guard.authorized_backup_to_review_migration_target(info, url, "Backup"),
                    "Review",
                )
                self.assertIsNone(
                    guard.authorized_backup_to_review_migration_target(info, url + "?changed=1", "Backup")
                )

    def test_owner_approved_backup_to_review_migrations_allow_quarantine_number_removal(self):
        self.run_guard(
            [
                ("Bangladesh", "Existing", "https://existing.example/live.m3u8", "1", "existing.bd"),
                ("Backup", "Channel 16 Israel", "https://ch16israel-cdn.encoders.immergo.tv/2/streamPlaylist.m3u8", "16", "Channel16.il"),
                ("Backup", "Kronehit", "http://bitcdn-kronehit.bitmovin.com/v2/hls/chunklist_b3128000.m3u8", "463", "custom.kronehit"),
            ],
            [
                ("Bangladesh", "Existing", "https://existing.example/live.m3u8", "1", "existing.bd"),
                ("Review", "Channel 16 Israel", "https://ch16israel-cdn.encoders.immergo.tv/2/streamPlaylist.m3u8", "", "Channel16.il"),
                ("Review", "Kronehit", "http://bitcdn-kronehit.bitmovin.com/v2/hls/chunklist_b3128000.m3u8", "", "custom.kronehit"),
            ],
        )

    def test_unapproved_backup_to_review_migration_is_blocked(self):
        self.assert_guard_blocks(
            [("Backup", "Unapproved Channel", "https://unapproved.example/live.m3u8", "5", "unapproved.tv")],
            [("Review", "Unapproved Channel", "https://unapproved.example/live.m3u8", "", "unapproved.tv")],
        )

    def test_owner_approved_backup_migration_cannot_use_the_wrong_target_group(self):
        self.assert_guard_blocks(
            [("Backup", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD")],
            [("Indian Music", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD")],
        )

    def test_unapproved_existing_group_change_is_blocked(self):
        self.assert_guard_blocks(
            [("International", "A", "https://a", "1", "a.us")],
            [("Indian Movies", "A", "https://a", "1", "a.us")],
        )



    def test_canonical_group_sorting_is_blocked_during_routine_maintenance(self):
        self.assert_guard_blocks(
            [("Indian Movies", "B", "https://b", "2", "b.in"),
             ("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "B", "https://b", "2", "b.in")],
        )

    def test_primary_renumbering_is_blocked_during_routine_maintenance(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "12", "a.bd"),
             ("Bangladesh", "B", "https://b", "23", "b.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
        )

    def test_numbered_backup_is_normalized_to_unnumbered_queue(self):
        self.run_guard(
            [("Backup", "A alternate", "https://a", "501", "a.bd"),
             ("Bangladesh", "B", "https://b", "", "b.bd")],
            [("Backup", "A alternate metadata fixed", "https://a", "", "a.bd"),
             ("Bangladesh", "B metadata fixed", "https://b", "", "b.bd")],
        )



    def test_credential_bearing_primary_and_backup_routes_can_move_to_review(self):
        self.run_guard(
            [
                ("Bangladesh", "A", "https://provider.example/live/account/password/1.ts", "12", "a.bd"),
                ("Backup", "B", "https://cdn.example/live.m3u8?hdnts=signature", "", "b.in"),
                ("Sports", "C", "https://direct.example/sports.m3u8", "17", "c.in"),
            ],
            [
                ("Sports", "C", "https://direct.example/sports.m3u8", "17", "c.in"),
                ("Review", "A", "https://provider.example/live/account/password/1.ts", "", "a.bd"),
                ("Review", "B", "https://cdn.example/live.m3u8?hdnts=signature", "", "b.in"),
            ],
        )

    def test_unrelated_primary_move_to_review_remains_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://direct.example/a.m3u8", "12", "a.bd")],
            [("Review", "A", "https://direct.example/a.m3u8", "", "a.bd")],
        )

    def test_owner_curated_existing_group_and_number_are_immutable(self):
        before = [
            ("Backup", "A alternate", "https://a", "501", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ]
        self.assert_guard_blocks(before, [
            ("Bangladesh", "A alternate", "https://a", "1", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ])
        self.assert_guard_blocks(before, [
            ("Backup", "A alternate", "https://a", "502", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ])

    def test_non_primary_rows_must_be_unnumbered(self):
        self.assert_guard_blocks(
            [("Backup", "A alternate", "https://a", "", "a.bd")],
            [("Backup", "A alternate", "https://a", "1", "a.bd")],
        )


    def test_primary_number_gap_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "7", "b.bd")],
        )

    def test_category_registry_must_be_canonical(self):
        rows = [("Bangladesh", "A", "https://a", "1", "a.bd")]
        self.assert_guard_blocks(rows, rows, guard.CATEGORY_ORDER, list(reversed(guard.CATEGORY_ORDER)))

    def test_new_rows_outside_discovery_queues_are_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "Unreviewed discovery", "https://new", "2", "new.in")],
        )

    def test_exact_duplicate_backup_row_removal_is_allowed_when_primary_retains_same_url_and_id(self):
        self.run_guard(
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan"),
             ("Backup", "DD Rajasthan", "https://same", "", "dd.rajasthan")],
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan")],
        )

    def test_distinct_backup_alternative_removal_is_still_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "DD Rajasthan", "https://primary", "1", "dd.rajasthan"),
             ("Backup", "DD Rajasthan alternate", "https://alternate", "", "dd.rajasthan")],
            [("Bangladesh", "DD Rajasthan", "https://primary", "1", "dd.rajasthan")],
        )

    def test_same_url_backup_with_different_identity_is_not_authorized_for_removal(self):
        self.assert_guard_blocks(
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan"),
             ("Backup", "Different identity", "https://same", "", "different.id")],
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan")],
        )

    def test_existing_deletion_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
            [("Bangladesh", "B", "https://b", "1", "b.bd")],
        )

    def test_existing_url_replacement_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://replacement", "1", "a.bd")],
        )

    def test_duplicate_new_discovery_url_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("New Channels", "Discovery A", "https://new", "", "new.in"),
             ("New Backups", "Discovery B", "https://new", "", "new.in")],
        )

    def test_duplicate_url_occurrence_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://same", "1", "a.bd")],
            [("Bangladesh", "A", "https://same", "1", "a.bd"),
             ("New Backups", "Duplicate URL", "https://same", "", "a.bd")],
        )




    def test_existing_blank_primary_number_is_immutable(self):
        self.assert_guard_blocks(
            [("Bangladesh", "Missing number", "https://missing", "", "missing.bd"),
             ("Bangladesh", "Already numbered", "https://numbered", "17", "numbered.bd")],
            [("Bangladesh", "Missing number", "https://missing", "1", "missing.bd"),
             ("Bangladesh", "Already numbered", "https://numbered", "17", "numbered.bd")],
        )


    def test_quality_suffixes_are_distinct_feed_identities(self):
        before = [
            ("Indian Movies", "Sony Max HD", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@SD"),
        ]
        # Metadata-only repairs must pass without conflating HD and SD IDs.
        self.run_guard(before, [
            ("Indian Movies", "Sony Max HD", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@SD"),
        ])

    def test_same_exact_feed_id_with_conflicting_names_is_blocked(self):
        before = [
            ("Indian Movies", "Sony Max", "https://sony.example/hd", "154", "SonyMax.in@HD"),
        ]
        self.assert_guard_blocks(before, [
            ("Indian Movies", "Sony Max", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@HD"),
        ])


if __name__ == "__main__":
    unittest.main()
