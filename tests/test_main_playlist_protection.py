import json
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import protect_main_playlist as guard
import pre_publish_gate as publish_gate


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


    def protected_row(self, group, name, url, channel_id):
        info = (
            f'#EXTINF:-1 tvg-id="{channel_id}" channel-id="{channel_id}" '
            f'tvg-name="{name}" group-title="{group}",{name}'
        )
        return (info, publish_gate.attrs(info), url)

    def test_authorized_backup_identity_repair_is_not_misreported_as_promotion(self):
        url = "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8"
        before = [self.protected_row("Backup", "BHI Channel", url, "custom.bhichannelbackup")]
        after = [self.protected_row("Backup", "BHI Channel", url, "BHI.Channel.in")]
        reclassified, promoted, removed = publish_gate.protected_queue_changes(before, after)
        self.assertEqual(reclassified, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_real_backup_to_primary_promotion_remains_blocked(self):
        url = "https://example.test/alternate.m3u8"
        before = [self.protected_row("Backup", "Channel A", url, "channel.a")]
        after = [self.protected_row("Sports", "Channel A", url, "channel.a")]
        _, promoted, removed = publish_gate.protected_queue_changes(before, after)
        self.assertEqual(len(promoted), 1)
        self.assertEqual(removed, [])

    def test_backup_to_review_quarantine_move_is_allowed(self):
        url = "https://example.test/review.m3u8"
        before = [self.protected_row("Backup", "Channel A", url, "channel.a")]
        after = [self.protected_row("Review", "Channel A", url, "channel.a")]
        reclassified, promoted, removed = publish_gate.protected_queue_changes(before, after)
        self.assertEqual(reclassified, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_exact_authorized_duplicate_backup_removal_is_not_reported_as_promotion(self):
        url = "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8"
        before = [self.protected_row("Backup", "DD Himachal Pradesh", url, "DDHimachalPradesh.in@SD")]
        after = [self.protected_row("Bangladesh", "DD Himachal Pradesh", url, "DDHimachalPradesh.in@SD")]
        _, promoted, removed = publish_gate.protected_queue_changes(before, after)
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_exact_authorized_backup_deletion_is_allowed_but_unauthorized_deletion_blocks(self):
        url = "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8"
        allowed = [self.protected_row("Backup", "BHI Channel", url, "BHI.Channel.in")]
        _, promoted, removed = publish_gate.protected_queue_changes(allowed, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

        unauthorized = [self.protected_row("Backup", "Unapproved feed", "https://example.test/feed.m3u8", "custom.unapproved")]
        _, promoted, removed = publish_gate.protected_queue_changes(unauthorized, [])
        self.assertEqual(promoted, [])
        self.assertEqual(len(removed), 1)



if __name__ == "__main__":
    unittest.main()
