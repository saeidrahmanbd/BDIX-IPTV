import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_discovery_run import NEWS_RE, append_section, classify_response, consolidate_international_country_groups, ensure_local_logo, final_mode, insert_review_hold_blocks, now, parse_playlist, probe_mode
from discover_bd_in_new_queues import parse as parse_bd_playlist


def canonical_iptv_header():
    import iptv_group_order
    return "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(iptv_group_order.load_order()) + "\n"


class DiscoveryRunValidationTests(unittest.TestCase):
    def test_owner_curated_rows_survive_discovery_queue_reconciliation(self):
        from validate_discovery_run import baseline_entries_preserved

        before = [
            {"group": "Bangladesh", "extinf": 'A', "url": "https://x/a", "block": ("A", "https://x/a")},
            {"group": "New Channels", "extinf": 'B', "url": "https://x/b", "block": ("B", "https://x/b")},
            {"group": "New Backups", "extinf": 'C', "url": "https://x/c", "block": ("C", "https://x/c")},
            {"group": "Backup", "extinf": 'D', "url": "https://x/d", "block": ("D", "https://x/d")},
            {"group": "Review", "extinf": 'E', "url": "https://x/e", "block": ("E", "https://x/e")},
        ]
        # Existing intake rows can be reclassified/reordered; curated rows cannot.
        current = [before[0], before[2], before[1], before[3], before[4]]
        self.assertTrue(baseline_entries_preserved(before, current))

    def test_reclassified_intake_queue_row_does_not_become_protected(self):
        from validate_discovery_run import baseline_entries_preserved

        before = [
            {"group": "Bangladesh", "extinf": "A", "url": "https://x/a", "block": ("A", "https://x/a")},
            {"group": "New Backups", "extinf": "B", "url": "https://x/b", "block": ("B", "https://x/b")},
            {"group": "Backup", "extinf": "C", "url": "https://x/c", "block": ("C", "https://x/c")},
            {"group": "Review", "extinf": "D", "url": "https://x/d", "block": ("D", "https://x/d")},
        ]
        current = [
            before[0],
            {"group": "Review", "extinf": "B with hold metadata", "url": "https://x/b", "block": ("B with hold metadata", "https://x/b")},
            before[2],
            before[3],
        ]
        self.assertTrue(baseline_entries_preserved(before, current))

    def test_duplicate_url_in_mutable_queue_does_not_hide_protected_row(self):
        from validate_discovery_run import baseline_entries_preserved
        protected = {
            "extinf": '#EXTINF:-1 tvg-name="Curated" group-title="Bangladesh",Curated',
            "url": "https://example.org/shared.m3u8",
            "block": ('#EXTINF:-1 tvg-name="Curated" group-title="Bangladesh",Curated',
                      "https://example.org/shared.m3u8"),
            "group": "Bangladesh",
        }
        queued = {
            "extinf": '#EXTINF:-1 tvg-name="Queued" group-title="New Backups",Queued',
            "url": "https://example.org/shared.m3u8",
            "block": ('#EXTINF:-1 tvg-name="Queued" group-title="New Backups",Queued',
                      "https://example.org/shared.m3u8"),
            "group": "New Backups",
        }
        reclassified = dict(queued)
        reclassified["extinf"] = reclassified["extinf"].replace("New Backups", "Review")
        reclassified["group"] = "Review"
        reclassified["block"] = (reclassified["extinf"], reclassified["url"])
        self.assertTrue(baseline_entries_preserved([protected, queued], [reclassified, protected]))

    def test_owner_curated_row_mutation_still_blocks_discovery(self):
        from validate_discovery_run import baseline_entries_preserved

        before = [
            {"group": "Bangladesh", "extinf": 'A', "url": "https://x/a", "block": ("A", "https://x/a")},
            {"group": "Backup", "extinf": 'B', "url": "https://x/b", "block": ("B", "https://x/b")},
            {"group": "Review", "extinf": 'C', "url": "https://x/c", "block": ("C", "https://x/c")},
        ]
        current = [
            before[0],
            {"group": "Backup", "extinf": 'B changed', "url": "https://x/b", "block": ("B changed", "https://x/b")},
            before[2],
        ]
        self.assertFalse(baseline_entries_preserved(before, current))

    def test_fashion_tv_is_permitted_for_every_verified_country(self):
        import discover_international_channels as discovery

        for country in ("RU", "IN", "FR"):
            with self.subTest(country=country):
                target, reason, code = discovery.discovery_eligibility(
                    {"tvg-id": f"fashiontv.{country.lower()}", "tvg-country": country, "group-title": "Fashion"},
                    "Fashion TV",
                )
                self.assertEqual(target, "Fashion TV")
                self.assertIsNone(reason)
                self.assertEqual(code, country)

    def test_international_group_layout_preserves_protected_backup_order_and_sorts_mutable_groups(self):
        from validate_discovery_run import international_group_layout_issues
        import discover_international_channels as discovery

        rows = [
            # Backup is owner-curated: preserve its original relative order.
            {"group": "Backup", "name": "Channel 10", "url": "https://example.org/stream-c"},
            {"group": "Backup", "name": "Channel 2", "url": "https://example.org/stream-b"},
            {"group": "Backup", "name": "Channel 2", "url": "https://example.org/stream-a"},
            {"group": "Brazil", "name": "Channel 10", "url": "https://example.org/beta"},
            {"group": "Brazil", "name": "Channel 2", "url": "https://example.org/alpha"},
            {"group": "Brazil", "name": "Channel 2", "url": "https://example.org/alpha-2"},
        ]
        expected = rows[:3] + sorted(
            rows[3:],
            key=lambda row: (
                discovery.natural_key(row["name"]),
                row["url"].casefold(),
            ),
        )
        self.assertEqual(international_group_layout_issues(expected), [])

    def test_international_group_layout_uses_publisher_url_tiebreaker_not_identity_key(self):
        from validate_discovery_run import international_group_layout_issues

        # The publisher sorts URL text case-insensitively. The identity helper
        # intentionally preserves case-sensitive paths, so using it here
        # falsely rejects this correctly ordered pair.
        rows = [
            {"group": "International", "name": "Same Channel", "url": "https://example.org/a"},
            {"group": "International", "name": "Same Channel", "url": "https://example.org/B"},
        ]
        self.assertEqual(international_group_layout_issues(rows), [])

    def test_international_review_group_order_is_preserved(self):
        from validate_discovery_run import international_group_layout_issues

        rows = [
            {"group": "Review", "name": "Zeta", "url": "https://example.org/zeta"},
            {"group": "Review", "name": "Alpha", "url": "https://example.org/alpha"},
            {"group": "International", "name": "Alpha", "url": "https://example.org/alpha"},
        ]
        self.assertEqual(international_group_layout_issues(rows), [])

    def test_discovery_report_timestamps_use_bangladesh_offset(self):
        self.assertTrue(now().endswith("+06:00"))

    def test_iptv_probe_reclassification_keeps_discovery_queues_contiguous(self):
        from validate_discovery_run import consolidate_iptv_queue_blocks

        lines = [
            "#EXTM3U",
            '#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","New Channels","New Backups","Review"]',
            '#EXTINF:-1 tvg-name="Primary" group-title="Bangladesh",Primary',
            "https://example.org/primary.m3u8",
            '#EXTINF:-1 tvg-name="New A" group-title="New Channels",New A',
            "https://example.org/new-a.m3u8",
            '#EXTINF:-1 tvg-name="Backup A" group-title="New Backups",Backup A',
            "https://example.org/backup-a.m3u8",
            '#EXTINF:-1 tvg-name="New B" group-title="New Channels",New B',
            "https://example.org/new-b.m3u8",
            '#EXTINF:-1 tvg-name="Review" group-title="Review",Review',
            "https://example.org/review.m3u8",
        ]
        updated = consolidate_iptv_queue_blocks(lines)
        groups = [
            __import__("re").search(r'group-title="([^"]+)"', line).group(1)
            for line in updated if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Bangladesh", "New Channels", "New Channels", "New Backups", "Review"])
        self.assertLess(updated.index("https://example.org/new-a.m3u8"),
                        updated.index("https://example.org/new-b.m3u8"))
        self.assertLess(updated.index("https://example.org/new-b.m3u8"),
                        updated.index("https://example.org/backup-a.m3u8"))
        self.assertEqual(updated[2:4], lines[2:4])
        self.assertEqual(updated[-2:], lines[-2:])

    def test_international_probe_queue_reclassification_keeps_review_and_backup_contiguous(self):
        from validate_discovery_run import consolidate_international_queue_blocks

        registry = ["Primary", "Review", "Backup", "Adult"]
        prefix = (
            "#EXTM3U\n"
            + "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
        )
        primary = (
            '#EXTINF:-1 tvg-name="Primary" group-title="Primary",Primary\n'
            "https://example.org/primary.m3u8\n"
        )
        old_review = (
            '#EXTINF:-1 tvg-name="Old Review" group-title="Review",Old Review\n'
            "https://example.org/old-review.m3u8\n"
        )
        old_backup = (
            '#EXTINF:-1 tvg-name="Old Backup" group-title="Backup",Old Backup\n'
            "https://example.org/old-backup.m3u8\n"
        )
        adult = (
            '#EXTINF:-1 tvg-name="Adult" group-title="Adult",Adult\n'
            "https://example.org/adult.m3u8\n"
        )
        new_review = (
            '#EXTINF:-1 tvg-name="New Review" group-title="Review",New Review\n'
            "https://example.org/new-review.m3u8\n"
        )
        new_backup = (
            '#EXTINF:-1 tvg-name="New Backup" group-title="Backup",New Backup\n'
            "https://example.org/new-backup.m3u8\n"
        )
        baseline_text = prefix + primary + old_review + old_backup + adult
        baseline_entries = parse_playlist(baseline_text)[1]
        interleaved = prefix + primary + new_review + old_review + new_backup + old_backup + adult

        updated = consolidate_international_queue_blocks(interleaved.splitlines(), baseline_entries)
        output = "\n".join(updated) + "\n"
        groups = [
            __import__("re").search(r'group-title="([^"]+)"', line).group(1)
            for line in updated if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Primary", "Review", "Review", "Backup", "Backup", "Adult"])
        self.assertLess(output.index("old-review.m3u8"), output.index("new-review.m3u8"))
        self.assertLess(output.index("old-backup.m3u8"), output.index("new-backup.m3u8"))
        for original in (primary, old_review, old_backup, adult):
            self.assertIn(original, output)

    def test_international_review_reclassification_with_duplicate_baseline_url_stays_contiguous(self):
        from validate_discovery_run import consolidate_international_queue_blocks
        import re

        registry = ["Primary", "Other", "Review", "Backup", "Adult"]
        prefix = (
            "#EXTM3U\n"
            + "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
        )
        duplicate_url = "https://example.org/legacy-duplicate.m3u8"
        primary = (
            '#EXTINF:-1 tvg-name="Primary" group-title="Primary",Primary\n'
            "https://example.org/primary.m3u8\n"
        )
        other = (
            '#EXTINF:-1 tvg-name="Other" group-title="Other",Other\n'
            "https://example.org/other.m3u8\n"
        )
        old_review_a = (
            '#EXTINF:-1 tvg-name="Old Review A" group-title="Review",Old Review A\n'
            + duplicate_url + "\n"
        )
        old_review_b = (
            '#EXTINF:-1 tvg-name="Old Review B" group-title="Review",Old Review B\n'
            + duplicate_url + "\n"
        )
        old_backup = (
            '#EXTINF:-1 tvg-name="Old Backup" group-title="Backup",Old Backup\n'
            "https://example.org/old-backup.m3u8\n"
        )
        adult = (
            '#EXTINF:-1 tvg-name="Adult" group-title="Adult",Adult\n'
            "https://example.org/adult.m3u8\n"
        )
        # The row was originally in a primary group and was reclassified after
        # probing. Its URL happens to duplicate a legacy Review URL.
        new_review = (
            '#EXTINF:-1 tvg-name="New Review" group-title="Review",New Review\n'
            + duplicate_url + "\n"
        )
        baseline = prefix + primary + other + old_review_a + old_review_b + old_backup + adult
        baseline_entries = parse_playlist(baseline)[1]
        interleaved = prefix + primary + new_review + other + old_review_a + old_review_b + old_backup + adult

        updated = consolidate_international_queue_blocks(
            interleaved.splitlines(), baseline_entries
        )
        output = "\n".join(updated) + "\n"
        groups = [
            re.search(r'group-title="([^"]+)"', line).group(1)
            for line in updated if line.startswith("#EXTINF:")
        ]
        self.assertEqual(
            groups,
            ["Primary", "Other", "Review", "Review", "Review", "Backup", "Adult"],
        )
        self.assertLess(output.index("Old Review A"), output.index("New Review"))
        self.assertLess(output.index("Old Review B"), output.index("New Review"))
        self.assertIn(new_review.strip(), output)
        self.assertIn(old_review_a.strip(), output)
        self.assertIn(old_review_b.strip(), output)

    def test_review_holds_join_existing_group_instead_of_creating_a_split_block(self):
        import json

        lines = [
            "#EXTM3U",
            '#PLAYLIST-STUDIO-CATEGORIES:["New Channels","New Backups","Review","Later"]',
            '#EXTINF:-1 tvg-name="Existing Review" group-title="Review",Existing Review',
            "https://example.org/existing-review.m3u8",
            '#EXTINF:-1 tvg-name="Later Group" group-title="Later",Later Group',
            "https://example.org/later.m3u8",
        ]
        hold = [
            '#EXTINF:-1 tvg-name="New Hold" group-title="Review",New Hold',
            "https://example.org/new-hold.m3u8",
        ]
        updated = insert_review_hold_blocks(lines, [hold])
        groups = [
            __import__("re").search(r'group-title="([^"]+)"', line).group(1)
            for line in updated if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Review", "Review", "Later"])
        self.assertEqual(sum('group-title="Review"' in line for line in updated), 2)
        self.assertLess(updated.index("https://example.org/existing-review.m3u8"),
                        updated.index("https://example.org/new-hold.m3u8"))
        self.assertLess(updated.index("https://example.org/new-hold.m3u8"),
                        updated.index("https://example.org/later.m3u8"))

    def test_review_holds_create_group_at_registry_position_when_absent(self):
        lines = [
            "#EXTM3U",
            '#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]',
            '#EXTINF:-1 tvg-name="Backup" group-title="Backup",Backup',
            "https://example.org/backup.m3u8",
        ]
        hold = [
            '#EXTINF:-1 tvg-name="Hold" group-title="Review",Hold',
            "https://example.org/hold.m3u8",
        ]
        updated = insert_review_hold_blocks(lines, [hold])
        groups = [
            __import__("re").search(r'group-title="([^"]+)"', line).group(1)
            for line in updated if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Review", "Backup"])

    def test_international_verified_candidate_is_retained_without_local_logo(self):
        import os
        import tempfile
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            report = root / "report.md"
            prefix = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]\n'
            candidate = (
                '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" '
                'tvg-country="US" tvg-content="Music" group-title="International",World Music\n'
                'https://example.org/world-music.m3u8\n'
            )
            playlist.write_text(prefix + candidate, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                with patch("validate_discovery_run.probe_url", return_value=("verified", "HLS playlist response")):
                    probe_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)

            current = playlist.read_text(encoding="utf-8")
            result = report.read_text(encoding="utf-8")
            self.assertIn("https://example.org/world-music.m3u8", current)
            self.assertIn('group-title="International"', current)
            self.assertNotIn("tvg-logo=", current)
            self.assertIn("- Probed entries retained without authentic local logos (no placeholder used): 1", result)
            self.assertNotIn("- Probed entries excluded without authentic local logos: 1", result)

    def test_final_validation_allows_international_candidate_without_logo(self):
        import os
        import tempfile

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            report = root / "report.md"
            prefix = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]\n'
            candidate = (
                '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" '
                'tvg-country="US" tvg-content="Music" group-title="International",World Music\n'
                'https://example.org/world-music.m3u8\n'
            )
            playlist.write_text(prefix + candidate, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous

            result = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", result)
            self.assertIn("- Discovery entries missing a logo (left blank rather than using a placeholder): 1", result)

    def test_ensure_local_logo_converts_verified_repo_raw_url_to_relative_path(self):
        import os
        import tempfile
        from validate_discovery_run import RAW_BASE
        with tempfile.TemporaryDirectory() as directory:
            old_cwd = Path.cwd()
            os.chdir(directory)
            try:
                Path("logos").mkdir()
                (Path("logos") / "sample.png").write_bytes(b"authentic-local-logo")
                extinf = f'#EXTINF:-1 tvg-name="Sample" tvg-logo="{RAW_BASE}sample.png" group-title="New Channels",Sample'
                entry = {"name": "Sample", "logo": RAW_BASE + "sample.png", "extinf": extinf}
                updated, localized, unavailable = ensure_local_logo(entry)
                self.assertIn('tvg-logo="logos/sample.png"', updated)
                self.assertTrue(localized)
                self.assertFalse(unavailable)
            finally:
                os.chdir(old_cwd)

    def test_iptv_duplicate_new_primary_identity_is_classified_as_new_backup_never_review(self):
        import os
        import tempfile
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "before.m3u"
            report = root / "report.md"
            prefix = canonical_iptv_header()
            rows = (
                '#EXTINF:-1 tvg-id="ChannelOne.bd" tvg-name="CNA Originals" tvg-country="BD" group-title="New Channels",CNA Originals\n'
                'https://one.example/cna.m3u8\n'
                '#EXTINF:-1 tvg-id="ChannelTwo.bd" tvg-name="CNA Originals" tvg-country="BD" group-title="New Channels",CNA Originals\n'
                'https://two.example/cna.m3u8\n'
            )
            playlist.write_text(prefix + rows, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                with patch("validate_discovery_run.probe_url", return_value=("verified", "HLS playlist response")):
                    probe_mode(str(playlist), str(report), str(baseline), "iptv")
            finally:
                os.chdir(old_cwd)

            current = playlist.read_text(encoding="utf-8")
            groups = [
                __import__("re").search(r'group-title="([^"]+)"', line).group(1)
                for line in current.splitlines() if line.startswith("#EXTINF:")
            ]
            self.assertEqual(groups, ["New Channels", "New Backups"])
            self.assertNotIn('group-title="Review"', current)
            self.assertIn(
                "Alternate streams classified as New Backups (primary queued this run): 1",
                report.read_text(encoding="utf-8"),
            )

    def test_iptv_new_backup_requires_an_already_represented_channel(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            old_cwd = Path.cwd()
            os.chdir(directory)
            try:
                playlist = Path("IPTV-Playlist.m3u")
                baseline = Path("before.m3u")
                report = Path("report.md")
                prefix = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["New Channels","New Backups","Backup","Review"]\n'
                backup = (
                    '#EXTINF:-1 tvg-id="Orphan.in" tvg-name="Orphan" tvg-country="IN" group-title="New Backups",Orphan\n'
                    "https://example.org/orphan.m3u8\n"
                )
                playlist.write_text(prefix + backup, encoding="utf-8")
                baseline.write_text(prefix, encoding="utf-8")
                report.write_text("# Report\n", encoding="utf-8")
                previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
                os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
                try:
                    final_mode(str(playlist), str(report), str(baseline), "iptv")
                finally:
                    if previous is None:
                        os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                    else:
                        os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
                self.assertIn("- Validation status: FAIL", report.read_text(encoding="utf-8"))
                self.assertIn("New Backups row has no already-represented channel identity: Orphan", report.read_text(encoding="utf-8"))
            finally:
                os.chdir(old_cwd)

    def test_international_review_quarantine_does_not_block_a_new_verified_primary(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            old_cwd = Path.cwd()
            os.chdir(directory)
            try:
                playlist = Path("International-Playlist.m3u")
                baseline = Path("before.m3u")
                report = Path("report.md")
                prefix = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]\n'
                review = (
                    '#EXTINF:-1 tvg-id="AMCEurope.uk@Romania" tvg-name="AMC Europe Romania" '
                    'tvg-country="RO" tvg-content="Movies" group-title="Review",AMC Europe Romania\n'
                    'https://unverified.example/amc-europe-romania.m3u8\n'
                )
                primary = (
                    '#EXTINF:-1 tvg-id="AMCEurope.uk@Romania" tvg-name="AMC Europe Romania" '
                    'tvg-country="RO" tvg-content="Movies" group-title="International",AMC Europe Romania\n'
                    'https://verified.example/amc-europe-romania.m3u8\n'
                )
                playlist.write_text(prefix + primary + review, encoding="utf-8")
                baseline.write_text(prefix + review, encoding="utf-8")
                report.write_text("# Report\n", encoding="utf-8")
                previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
                os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
                try:
                    final_mode(str(playlist), str(report), str(baseline), "international")
                finally:
                    if previous is None:
                        os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                    else:
                        os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
                self.assertIn("- Validation status: PASS", report.read_text(encoding="utf-8"))
                self.assertNotIn("already represented elsewhere", report.read_text(encoding="utf-8"))
            finally:
                os.chdir(old_cwd)

    def test_news_filter_does_not_misclassify_ndtv_good_times(self):
        self.assertFalse(NEWS_RE.search("NDTV Good Times"))
        self.assertTrue(NEWS_RE.search("NDTV 24x7"))

    def test_hls_manifest_is_verified(self):
        status, _ = classify_response(200, {"Content-Type": "application/vnd.apple.mpegurl"}, b"#EXTM3U\n#EXT-X-VERSION:3\n", "https://example.test/live.m3u8")
        self.assertEqual(status, "verified")

    def test_dash_manifest_is_verified(self):
        status, _ = classify_response(200, {"Content-Type": "application/dash+xml"}, b"<MPD></MPD>", "https://example.test/live.mpd")
        self.assertEqual(status, "verified")

    def test_not_found_is_dead(self):
        self.assertEqual(classify_response(404, {}, b"", "https://example.test/dead.m3u8")[0], "dead")

    def test_access_denied_is_unknown_not_dead(self):
        self.assertEqual(classify_response(403, {}, b"", "https://example.test/live.m3u8")[0], "unknown")

    def test_html_error_page_is_not_a_live_stream(self):
        self.assertEqual(classify_response(200, {"Content-Type": "text/html"}, b"<html>error</html>", "https://example.test/live.m3u8")[0], "dead")

    def test_final_validation_keeps_stream_verification_section(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.md"
            report.write_text("# Report\n\n## Stream verification\n\n- Verified streams: 2\n", encoding="utf-8")
            append_section(report, "Final validation", "- Validation status: PASS")
            content = report.read_text(encoding="utf-8")
            self.assertIn("## Stream verification", content)
            self.assertIn("Verified streams: 2", content)
            self.assertIn("## Final validation", content)

    def test_final_validation_ignores_unchanged_legacy_country_threshold_issue(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "logos").mkdir()
            playlist = root / "International-Playlist.m3u"
            baseline = root / "before.m3u"
            report = root / "report.md"
            content = (
                "#EXTM3U\n"
                '#PLAYLIST-STUDIO-CATEGORIES:["Italy","International","Review","Backup"]\n'
                '#EXTINF:-1 tvg-id="ItalianOne.it" tvg-name="Italian One" tvg-country="IT" group-title="Italy",Italian One\n'
                "https://example.org/italy-one.m3u8\n"
                '#EXTINF:-1 tvg-id="ItalianTwo.it" tvg-name="Italian Two" tvg-country="IT" group-title="International",Italian Two\n'
                "https://example.org/italy-two.m3u8\n"
                '#EXTINF:-1 tvg-name="Backup One" group-title="Backup",Backup One\n'
                "https://example.org/backup-one.m3u8\n"
            )
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text(content, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            self.assertIn("- Validation status: PASS", report.read_text(encoding="utf-8"))

    def test_final_validation_exempts_master_international_rows_but_blocks_unmatched_rows(self):
        import os
        import tempfile

        master = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="ClaroMusicaTV.co@SD" channel-id="ClaroMusicaTV.co@SD" tvg-name="Claro Musica TV" tvg-country="CO" group-title="International",Claro Musica TV\n'
            "https://master.example/claro.m3u8\n"
            '#EXTINF:-1 tvg-id="SupermusicaTV.co@SD" channel-id="SupermusicaTV.co@SD" tvg-name="Supermusica TV" tvg-country="CO" group-title="International",Supermusica TV\n'
            "https://master.example/supermusica.m3u8\n"
        )
        international = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["Colombia","International","Review","Backup"]\n'
            + "".join(
                f'#EXTINF:-1 tvg-id="colombia.music{i}.co" tvg-name="Colombia Music {i}" tvg-country="CO" tvg-content="Music" group-title="Colombia",Colombia Music {i}\n'
                f"https://colombia.example/music-{i}.m3u8\n"
                for i in range(1, 6)
            )
            + '#EXTINF:-1 tvg-id="ClaroMusicaTV.co@SD" channel-id="ClaroMusicaTV.co@SD" tvg-name="Claro Musica TV" tvg-country="CO" tvg-content="Music" group-title="International",Claro Musica TV\n'
            + "https://master.example/claro.m3u8\n"
            + '#EXTINF:-1 tvg-id="SupermusicaTV.co@SD" channel-id="SupermusicaTV.co@SD" tvg-name="Supermusica TV" tvg-country="CO" tvg-content="Music" group-title="International",Supermusica TV\n'
            + "https://master.example/supermusica.m3u8\n"
        )

        def run(root, current, baseline):
            playlist = root / "International-Playlist.m3u"
            before = root / "before.m3u"
            master_path = root / "IPTV-Playlist.m3u"
            report = root / "report.md"
            playlist.write_text(current, encoding="utf-8")
            before.write_text(baseline, encoding="utf-8")
            master_path.write_text(master, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                final_mode(str(playlist), str(report), str(before), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            return report.read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            passed = run(root, international, international)
            self.assertIn("- Validation status: PASS", passed)
            self.assertNotIn("Claro Musica TV", passed)
            self.assertNotIn("Supermusica TV", passed)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            additional = (
                '#EXTINF:-1 tvg-id="NewColombiaMusic.co" tvg-name="New Colombia Music" tvg-country="CO" tvg-content="Music" group-title="International",New Colombia Music\n'
                "https://new.example/colombia-music.m3u8\n"
            )
            failed = run(root, international + additional, international)
            self.assertIn("- Validation status: FAIL", failed)
            self.assertIn("New Colombia Music", failed)
            self.assertNotIn("Claro Musica TV, Supermusica TV", failed)

    def test_country_group_is_promoted_when_five_primary_identities_exist_after_probe(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "International-Playlist.m3u"
            rows = [
                f'#EXTINF:-1 tvg-id="MK{i}.mk" tvg-country="MK" group-title="North Macedonia",MK {i}\nhttps://example.org/mk{i}.m3u8'
                for i in range(4)
            ]
            rows.append('#EXTINF:-1 tvg-id="MK5.mk" tvg-country="MK" group-title="International",MK 5\nhttps://example.org/mk5.m3u8')
            playlist.write_text("#EXTM3U\n" + "\n".join(rows) + "\n", encoding="utf-8")
            moved = consolidate_international_country_groups(playlist)
            content = playlist.read_text(encoding="utf-8")
            self.assertEqual(len(moved), 1)
            self.assertEqual(content.count('group-title="North Macedonia"'), 5)
            self.assertNotIn('group-title="New Channels"', content)

    def test_country_group_below_five_is_consolidated_into_international_after_probe(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "International-Playlist.m3u"
            rows = [
                f'#EXTINF:-1 tvg-id="MK{i}.mk" tvg-country="MK" group-title="North Macedonia",MK {i}\nhttps://example.org/under{i}.m3u8'
                for i in range(4)
            ]
            playlist.write_text("#EXTM3U\n" + "\n".join(rows) + "\n", encoding="utf-8")
            moved = consolidate_international_country_groups(playlist)
            content = playlist.read_text(encoding="utf-8")
            self.assertEqual(len(moved), 4)
            self.assertNotIn('group-title="North Macedonia"', content)
            self.assertEqual(content.count('group-title="International"'), 4)

    def test_attribution_block_stays_after_extm3u_when_country_groups_are_reconciled(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "International-Playlist.m3u"
            from datetime import datetime
            from zoneinfo import ZoneInfo
            attribution = [
                "#=================================",
                "# Playlist Name: International-Playlist",
                "# Developed by: SAEID RAHMAN",
                "# Facebook: https://www.facebook.com/saeid.rahman.sr",
                "# Email: saeidrahman.mkt@gmail.com",
                f"# Last Updated: {datetime.now(ZoneInfo('Asia/Dhaka')).strftime('%d-%m-%Y')} (BD Time)",
                "#=================================",
            ]
            rows = [
                f'#EXTINF:-1 tvg-id="MK{i}.mk" tvg-country="MK" group-title="North Macedonia",MK {i}\nhttps://example.org/attr{i}.m3u8'
                for i in range(4)
            ]
            rows.append('#EXTINF:-1 tvg-id="MK5.mk" tvg-country="MK" group-title="International",MK 5\nhttps://example.org/attr5.m3u8')
            playlist.write_text("#EXTM3U\n" + "\n".join(attribution) + "\n#PLAYLIST-STUDIO-CATEGORIES:[]\n" + "\n".join(rows) + "\n", encoding="utf-8")
            consolidate_international_country_groups(playlist)
            lines = playlist.read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[1:1 + len(attribution)], attribution)
            self.assertTrue(lines[1 + len(attribution)].startswith("#PLAYLIST-STUDIO-CATEGORIES:"))

    def test_final_validation_accepts_empty_new_backup_group_when_registry_order_is_correct(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            (root / "logos").mkdir()
            (root / "logos" / "world-music.svg").write_text("<svg/>", encoding="utf-8")
            content = (
                '#EXTM3U\n'
                '#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","International","Review","Backup"]\n'
                '#EXTINF:-1 tvg-name="Bangladesh One" group-title="Bangladesh",Bangladesh One\n'
                'https://example.org/bangladesh.m3u8\n'
                '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" tvg-country="US" tvg-logo="logos/world-music.svg" tvg-content="Music" group-title="International",World Music\n'
                'https://example.org/world-music.m3u8\n'
                '#EXTINF:-1 tvg-name="Backup One" group-title="Backup",Backup One\n'
                'https://example.org/backup.m3u8\n'
            )
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text(content, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            self.assertIn("- Validation status: PASS", report.read_text(encoding="utf-8"))
            self.assertIn("- International permanent group order ordering: passed", report.read_text(encoding="utf-8"))

    def test_final_validation_accepts_pakistani_movie_candidates_with_explicit_genre_tags(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "logos").mkdir()
            for name in ("atv", "bstv"):
                (root / "logos" / f"{name}.svg").write_text("<svg/>", encoding="utf-8")
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Pakistani", "Review", "Backup"]
            rows = [
                '#EXTINF:-1 tvg-id="ATV.pk" tvg-name="ATV (Pakistan)" tvg-country="PK" tvg-content="Movies" tvg-logo="logos/atv.svg" group-title="Pakistani",ATV (Pakistan)\nhttps://example.org/atv.m3u8',
                '#EXTINF:-1 tvg-id="BSTV.pk" tvg-name="BSTV (Pakistan)" tvg-country="PK" tvg-content="Movies" tvg-logo="logos/bstv.svg" group-title="Pakistani",BSTV (Pakistan)\nhttps://example.org/bstv.m3u8',
                *[
                    f'#EXTINF:-1 tvg-id="PK{i}.pk" tvg-name="Pakistani Primary {i}" tvg-country="PK" group-title="Pakistani",Pakistani Primary {i}\nhttps://example.org/pk{i}.m3u8'
                    for i in range(1, 6)
                ],
            ]
            content = (
                "#EXTM3U\n"
                "#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry) + "\n"
                + "\n".join(rows) + "\n"
            )
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text(content, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", final_report)
            self.assertIn("- Geography/content policy issues: 0", final_report)

    def test_empty_logo_attribute_is_removed_when_no_authentic_asset_exists(self):
        extinf = '#EXTINF:-1 tvg-name="Definitely Missing Channel" tvg-logo="",Definitely Missing Channel'
        entry = {"extinf": extinf, "logo": "", "name": "Definitely Missing Channel"}
        updated, localized, cleared = ensure_local_logo(entry)
        self.assertNotIn('tvg-logo=""', updated)
        self.assertTrue(cleared)

    def test_candidate_without_logo_is_marked_unavailable_but_not_rewritten(self):
        extinf = '#EXTINF:-1 tvg-name="No Authentic Asset Candidate",No Authentic Asset Candidate'
        entry = {"extinf": extinf, "logo": "", "name": "No Authentic Asset Candidate"}
        updated, localized, unavailable = ensure_local_logo(entry)
        self.assertEqual(updated, extinf)
        self.assertFalse(localized)
        self.assertTrue(unavailable)

    def test_iptv_discovery_excludes_inconclusive_new_candidate(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            existing = (
                '#EXTINF:-1 tvg-id="Old.us" tvg-country="US" group-title="New Channels" tvg-name="Old Queue Row",Old Queue Row\n'
                'https://example.org/old-queue.m3u8\n'
            )
            fresh = (
                '#EXTINF:-1 tvg-id="Fresh.in" x-discovery-source-country="BD" group-title="New Channels" tvg-name="Fresh Candidate",Fresh Candidate\n'
                'https://example.org/fresh-candidate.m3u8\n'
            )
            playlist.write_text("#EXTM3U\n" + existing + fresh, encoding="utf-8")
            baseline.write_text("#EXTM3U\n" + existing, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", side_effect=lambda url: ("verified", "HLS playlist response") if "old-queue" in url else ("unknown", "HTTP 403")) as probe:
                with patch.object(
                    validation,
                    "ensure_local_logo",
                    side_effect=lambda entry: (entry["extinf"], False, True),
                ) as logo_repair:
                    validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")
            output = playlist.read_text(encoding="utf-8")
            self.assertNotIn("Fresh Candidate", output)
            self.assertIn('tvg-name="Old Queue Row"', output)
            self.assertEqual(probe.call_count, 1)
            logo_repair.assert_not_called()
            self.assertIn("inconclusive candidates excluded from discovery queues: 1", report.read_text(encoding="utf-8").casefold())

    def test_final_iptv_validation_ignores_country_logo_and_preexisting_playlist_duplicates(self):
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Bangladesh", "New Channels", "New Backups", "Backup", "Review"]
            duplicate_existing = (
                '#EXTINF:-1 tvg-name="Old duplicate A" group-title="Bangladesh",Old duplicate A\n'
                'https://example.org/old-duplicate.m3u8\n'
                '#EXTINF:-1 tvg-name="Old duplicate B" group-title="Bangladesh",Old duplicate B\n'
                'https://example.org/old-duplicate.m3u8\n'
            )
            fresh = (
                '#EXTINF:-1 tvg-id="Fresh.in" tvg-country="IN" group-title="New Channels" tvg-name="Fresh Candidate",Fresh Candidate\n'
                'https://example.org/fresh-candidate.m3u8\n'
            )
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry) + "\n"
            playlist.write_text(prefix + duplicate_existing + fresh, encoding="utf-8")
            baseline.write_text(prefix + duplicate_existing, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "iptv")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", final_report)
            self.assertIn("missing an authentic local logo: 1", final_report)
            self.assertIn("New duplicate stream URL occurrences: 0", final_report)

    def test_final_iptv_validation_preserves_preexisting_prohibited_legacy_queue_rows(self):
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Bangladesh", "New Channels", "New Backups", "Backup", "Review"]
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry) + "\n"
            legacy = (
                '#EXTINF:-1 tvg-id="SonyYay.in@SD" tvg-name="Sony Yay!" group-title="New Backups",Sony Yay!\n'
                "https://example.org/sony-yay.m3u8\n"
            )
            playlist.write_text(prefix + legacy, encoding="utf-8")
            baseline.write_text(prefix + legacy, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "iptv")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", final_report)
            self.assertIn("- New manual-review candidates retained: 0", final_report)
            self.assertIn("Sony Yay!", playlist.read_text(encoding="utf-8"))

    def test_final_iptv_validation_blocks_foreign_country_queue_rows(self):
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Bangladesh", "New Channels", "New Backups", "Backup", "Review"]
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry) + "\n"
            foreign = (
                '#EXTINF:-1 tvg-id="BTLTV.nl@SD" x-discovery-source-country="BD" '
                'group-title="New Channels" tvg-name="BTL TV",BTL TV\n'
                "https://example.org/btl.m3u8\n"
            )
            playlist.write_text(prefix + foreign, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "iptv")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: FAIL", final_report)
            self.assertIn("Out-of-scope queue row: BTL TV", final_report)
            self.assertIn("explicit country NL is outside Bangladesh/India", final_report)

    def test_legacy_inconclusive_new_channel_queue_row_is_preserved_without_reprobe(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            prefix = "#EXTM3U\n"
            legacy = (
                '#EXTINF:-1 tvg-id="Legacy.bd" tvg-country="BD" group-title="New Channels",Legacy TV\n'
                "https://example.org/legacy-queue.m3u8\n"
            )
            playlist.write_text(prefix + legacy, encoding="utf-8")
            baseline.write_text(prefix + legacy, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", return_value=("unknown", "HTTP 403")) as probe:
                validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")
            self.assertIn("Legacy TV", playlist.read_text(encoding="utf-8"))
            probe.assert_not_called()
            self.assertNotIn("playback was not verified", report.read_text(encoding="utf-8").casefold())

    def test_iptv_inconclusive_orphan_backup_is_excluded_never_review_and_owner_rows_are_unchanged(self):
        import json
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = [
                "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
                "Indian Entertainment", "Pakistani", "Sports", "International",
                "Documentaries", "Kids", "Religious", "Backup", "New Channels",
                "New Backups", "Review",
            ]
            prefix = (
                "#EXTM3U\n"
                "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
            )
            owner_bangladesh = (
                '#EXTINF:-1 tvg-id="Owner.bd" tvg-name="Owner Bangladesh" '
                'group-title="Bangladesh",Owner Bangladesh\n'
                "https://example.org/owner-bangladesh.m3u8\n"
            )
            owner_backup = (
                '#EXTINF:-1 tvg-id="OwnerBackup.bd" tvg-name="Owner Backup" '
                'group-title="Backup",Owner Backup\n'
                "https://example.org/owner-backup.m3u8\n"
            )
            owner_queue = (
                '#EXTINF:-1 tvg-id="OldQueue.bd" tvg-name="Old Queue Row" '
                'group-title="New Channels",Old Queue Row\n'
                "https://example.org/old-queue.m3u8\n"
            )
            existing_review = (
                '#EXTINF:-1 tvg-id="OwnerReview.bd" group-title="Review" '
                'tvg-name="Owner Review",Owner Review\n'
                "https://example.org/owner-review.m3u8\n"
            )
            new_backup = (
                '#EXTINF:-1 tvg-id="Travelxp.in@4KHDR" tvg-country="IN" '
                'group-title="New Backups" tvg-name="Travelxp",Travelxp\n'
                "https://example.org/travelxp.m3u8\n"
            )
            baseline_text = prefix + owner_bangladesh + owner_backup + owner_queue + existing_review
            playlist.write_text(
                prefix + owner_bangladesh + owner_backup + owner_queue + new_backup + existing_review,
                encoding="utf-8",
            )
            baseline.write_text(baseline_text, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", side_effect=lambda url: ("verified", "HLS playlist response") if "old-queue" in url else ("unknown", "HTTP 403")):
                with patch.object(
                    validation,
                    "ensure_local_logo",
                    side_effect=lambda entry: (entry["extinf"], False, True),
                ):
                    validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")

            output = playlist.read_text(encoding="utf-8")
            _, before_entries, _ = validation.parse_playlist(baseline_text)
            _, after_entries, _ = validation.parse_playlist(output)
            self.assertTrue(validation.baseline_entries_preserved(before_entries, after_entries))
            # The orphan New Backups row has no primary identity, so it is excluded.
            # Nothing new is written to Review, and owner rows are unchanged.
            self.assertEqual(
                [entry["group"] for entry in after_entries],
                ["Bangladesh", "Backup", "New Channels", "Review"],
            )
            self.assertNotIn("Travelxp", output)
            self.assertNotIn("unverified-backup-stream", output)
            self.assertIn('tvg-name="Old Queue Row"', output)
            self.assertIn('tvg-name="Owner Backup"', output)
            self.assertIn("Owner Review", output)
            validation.iptv_group_order.validate_text(output)
            self.assertIn("Excluded Travelxp from New Backups — playback was not verified (HTTP 403).", report.read_text(encoding="utf-8"))

    def test_insert_review_holds_uses_permanent_registry_rank_when_review_is_empty(self):
        import json
        import validate_discovery_run as validation

        registry = [
            "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
            "Indian Entertainment", "Pakistani", "Sports", "International",
            "Documentaries", "Kids", "Religious", "Backup", "New Channels",
            "New Backups", "Review",
        ]
        prefix = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry),
        ]
        base_rows = [
            '#EXTINF:-1 tvg-name="Bangladesh One" group-title="Bangladesh",Bangladesh One',
            "https://example.org/bd.m3u8",
            '#EXTINF:-1 tvg-name="Backup One" group-title="Backup",Backup One',
            "https://example.org/backup.m3u8",
            '#EXTINF:-1 tvg-name="Queue One" group-title="New Channels",Queue One',
            "https://example.org/queue.m3u8",
            '#EXTINF:-1 tvg-name="Queue Backup" group-title="New Backups",Queue Backup',
            "https://example.org/queue-backup.m3u8",
        ]
        hold = [
            '#EXTINF:-1 tvg-name="Held Backup" x-discovery-hold-reason="unverified-backup-stream" group-title="Review",Held Backup',
            "https://example.org/held-backup.m3u8",
        ]
        output = validation.insert_review_hold_blocks(prefix + base_rows, [hold])
        validation.iptv_group_order.validate_text("\n".join(output) + "\n")
        groups = [
            validation.attrs(line).get("group-title", "")
            for line in output if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Bangladesh", "Backup", "New Channels", "New Backups", "Review"])

    def test_final_iptv_validation_allows_each_explicit_discovery_review_hold(self):
        import os
        import tempfile
        import validate_discovery_run as validation

        registry = ["Bangladesh", "New Channels", "New Backups", "Backup", "Review"]
        for index, hold_reason in enumerate((
            "unverified-backup-stream",
            "unverified-special-primary",
            "unrepresented-new-channel-alternate",
        )):
            with self.subTest(hold_reason=hold_reason), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                playlist = root / "IPTV-Playlist.m3u"
                baseline = root / "baseline.m3u"
                report = root / "report.md"
                content = (
                    "#EXTM3U\\n"
                    "#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry) + "\\n"
                    f'#EXTINF:-1 tvg-id="Held{index}.bd" tvg-country="BD" x-discovery-hold-reason="{hold_reason}" group-title="Review" tvg-name="Held {index}",Held {index}\\n'
                    f"https://example.org/held-{index}.m3u8\\n"
                )
                playlist.write_text(content, encoding="utf-8")
                baseline.write_text("#EXTM3U\\n", encoding="utf-8")
                report.write_text("# Report\\n", encoding="utf-8")
                previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
                os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
                try:
                    validation.final_mode(str(playlist), str(report), str(baseline), "iptv")
                finally:
                    if previous is None:
                        os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                    else:
                        os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
                final_report = report.read_text(encoding="utf-8")
                self.assertIn("- Validation status: PASS", final_report)
                self.assertIn("New candidates outside New Channels/New Backups or approved Review holds: 0", final_report)

    def test_parser_skips_vlc_and_kodi_directives_before_media_url(self):
        text = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-name="Example",Example\n'
            '#EXTVLCOPT:http-user-agent=Mozilla/5.0\n'
            '#KODIPROP:inputstream.adaptive.manifest_type=hls\n'
            'https://cdn.example.test/Path/CaseSensitive.m3u8\n'
        )
        _, entries, malformed = parse_playlist(text)
        self.assertEqual(malformed, [])
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["url"], "https://cdn.example.test/Path/CaseSensitive.m3u8")
        self.assertEqual(entries[0]["end"], 4)

    def test_bd_discovery_parser_skips_vlc_directive_before_media_url(self):
        text = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="Demo.bd" tvg-name="Demo",Demo\n'
            '#EXTVLCOPT:http-user-agent=Mozilla/5.0\n'
            'https://cdn.example.test/Demo/live.m3u8\n'
        )
        entries = parse_bd_playlist(text)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0][2], "https://cdn.example.test/Demo/live.m3u8")

    def test_parser_detects_malformed_extinf_pair(self):
        _, entries, malformed = parse_playlist('#EXTM3U\n#EXTINF:-1 group-title="New Channels",Example\n')
        self.assertEqual(entries, [])
        self.assertEqual(len(malformed), 1)
    def test_duplicate_stream_ids_for_one_channel_do_not_reach_five_channel_threshold(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "International-Playlist.m3u"
            rows = [
                '#EXTINF:-1 tvg-id="MK1.mk" tvg-country="MK" group-title="North Macedonia",Movie One\nhttps://example.org/one.m3u8',
                '#EXTINF:-1 tvg-id="MK2.mk" tvg-country="MK" group-title="North Macedonia",Movie Two\nhttps://example.org/two.m3u8',
                '#EXTINF:-1 tvg-id="MK3.mk" tvg-country="MK" group-title="North Macedonia",Movie Three\nhttps://example.org/three.m3u8',
                '#EXTINF:-1 tvg-id="MK4HD.mk" tvg-country="MK" group-title="North Macedonia",Movie Four HD\nhttps://example.org/four-hd.m3u8',
                '#EXTINF:-1 tvg-id="MK4SD.mk" tvg-country="MK" group-title="International",Movie Four SD\nhttps://example.org/four-sd.m3u8',
            ]
            playlist.write_text("#EXTM3U\n" + "\n".join(rows) + "\n", encoding="utf-8")
            moved = consolidate_international_country_groups(playlist)
            content = playlist.read_text(encoding="utf-8")
            self.assertEqual(len(moved), 4)
            self.assertNotIn('group-title="North Macedonia"', content)
            self.assertEqual(content.count('group-title="International"'), 5)

    def test_five_unique_channels_left_in_international_fail_threshold_gate(self):
        import discover_international_channels as discovery
        rows = [
            [f'#EXTINF:-1 tvg-id="MK{i}.mk" tvg-country="MK" tvg-content="Movies" group-title="International",Movie {i}', f"https://example.org/movie{i}.m3u8"]
            for i in range(1, 6)
        ]
        self.assertTrue(discovery.country_group_threshold_issues(rows))
        for row in rows:
            row[0] = row[0].replace('group-title="International"', 'group-title="North Macedonia"')
        self.assertFalse(discovery.country_group_threshold_issues(rows))



    def test_raw_repository_logo_url_resolves_to_local_asset(self):
        import tempfile
        import validate_discovery_run as validation
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory:
            logos = Path(directory) / "logos"
            logos.mkdir()
            asset = logos / "test-logo.png"
            asset.write_bytes(b"authentic local logo")
            with patch.object(validation, "LOGOS", logos):
                path = validation.local_logo_path(validation.RAW_BASE + "test-logo.png")
            self.assertEqual(path, asset)
            self.assertTrue(path.is_file())

    def test_international_probe_keeps_verified_candidates_in_permanent_groups_and_backup(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            prefix = (
                "#EXTM3U\n"
                '#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]\n'
            )
            primary = (
                '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" tvg-country="US" tvg-content="Music" group-title="International",World Music\n'
                'https://example.org/world-music-primary.m3u8\n'
            )
            rows = (
                '#EXTINF:-1 tvg-id="WorldMovie.us" tvg-name="World Movie" tvg-country="US" tvg-content="Movies" tvg-logo="logos/world-movie.svg" group-title="International",World Movie\n'
                'https://example.org/world-movie.m3u8\n'
                '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" tvg-country="US" tvg-content="Music" tvg-logo="logos/world-music.svg" group-title="Backup",World Music\n'
                'https://example.org/world-music.m3u8\n'
            )
            playlist.write_text(prefix + primary + rows, encoding="utf-8")
            baseline.write_text(prefix + primary, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", side_effect=[
                ("verified", "Media bytes received"),
                ("verified", "Media bytes received"),
            ]), patch.object(
                validation, "ensure_local_logo",
                side_effect=lambda entry: (entry["extinf"], False, False),
            ), patch.object(
                validation, "promote_verified_candidates",
                side_effect=AssertionError("automatic promotion must not run"),
            ):
                validation.probe_mode(str(playlist), str(report), str(baseline), "international")
            output = playlist.read_text(encoding="utf-8")
            self.assertIn('group-title="International"', output)
            self.assertIn('group-title="Backup"', output)
            self.assertNotIn('group-title="New Channels"', output)
            self.assertNotIn('group-title="New Backups"', output)
            result = report.read_text(encoding="utf-8")
            self.assertIn("Verified live media responses: 2", result)

    def test_international_probe_keeps_verified_candidate_without_local_logo(self):
        import os
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            prefix = (
                "#EXTM3U\n"
                '#PLAYLIST-STUDIO-CATEGORIES:["International","Review","Backup"]\n'
            )
            row = (
                '#EXTINF:-1 tvg-id="NoLogoMovie.us" tvg-name="No Logo Movie" tvg-country="US" tvg-content="Movies" group-title="International",No Logo Movie\n'
                'https://example.org/no-logo-movie.m3u8\n'
            )
            playlist.write_text(prefix + row, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", return_value=("verified", "Media bytes received")), patch.object(
                validation, "ensure_local_logo",
                side_effect=lambda entry: (entry["extinf"], False, True),
            ):
                validation.probe_mode(str(playlist), str(report), str(baseline), "international")
            output = playlist.read_text(encoding="utf-8")
            self.assertIn("No Logo Movie", output)
            self.assertIn('group-title="International"', output)
            self.assertNotIn("tvg-logo=", output)
            self.assertIn("Kept No Logo Movie in International without tvg-logo", report.read_text(encoding="utf-8"))
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            self.assertIn("- Validation status: PASS", report.read_text(encoding="utf-8"))

    def test_legacy_promotion_helper_is_disabled(self):
        import validate_discovery_run as validation

        row = (
            '#EXTINF:-1 tvg-id="PK1.pk" tvg-name="Pakistan Primary 1" tvg-country="PK" '
            'tvg-content="Movies" group-title="New Channels",Pakistan Primary 1\n'
            'https://example.org/pk1.m3u8'
        )
        _, entries, malformed = parse_playlist(row)
        self.assertFalse(malformed)
        updates = {}
        decisions = validation.promote_verified_candidates(
            entries, {entries[0]["start"]}, set(), updates
        )
        self.assertEqual(decisions, [])
        self.assertEqual(updates, {})

    def test_legacy_promotion_helper_does_not_change_missing_country_candidate(self):
        import validate_discovery_run as validation

        row = (
            '#EXTINF:-1 tvg-id="MysteryCinema" tvg-name="Mystery Cinema" '
            'tvg-logo="logos/mystery-cinema.svg" tvg-content="Movies" '
            'group-title="New Channels",Mystery Cinema\nhttps://example.org/mystery.m3u8'
        )
        _, entries, malformed = parse_playlist(row)
        self.assertFalse(malformed)
        updates = {}
        decisions = validation.promote_verified_candidates(
            entries, {entries[0]["start"]}, set(), updates
        )
        self.assertEqual(decisions, [])
        self.assertEqual(updates, {})

    def test_legacy_promotion_helper_does_not_change_candidate_without_local_logo(self):
        import validate_discovery_run as validation

        row = (
            '#EXTINF:-1 tvg-id="MCMPop.fr" tvg-name="MCM Pop" tvg-country="FR" '
            'group-title="New Channels",MCM Pop\nhttps://example.org/mcm-pop.m3u8'
        )
        _, entries, malformed = parse_playlist(row)
        self.assertFalse(malformed)
        updates = {}
        decisions = validation.promote_verified_candidates(
            entries, {entries[0]["start"]}, set(), updates
        )
        self.assertEqual(decisions, [])
        self.assertEqual(updates, {})

    def test_definitively_dead_candidate_is_not_reported_as_promoted_to_review(self):
        import validate_discovery_run as validation
        row = (
            '#EXTINF:-1 tvg-id="DeadMovie.us" tvg-name="Dead Movie" tvg-country="US" '
            'group-title="New Channels",Dead Movie\nhttps://example.org/dead.m3u8'
        )
        _, entries, malformed = parse_playlist(row)
        self.assertFalse(malformed)
        decisions = validation.promote_verified_candidates(
            entries, set(), set(), {}, {entries[0]["start"]}
        )
        self.assertEqual(decisions, [])

    def test_inconclusive_new_international_candidate_is_quarantined_in_review(self):
        import os
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            content = (
                '#EXTM3U\n'
                '#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","Review","Backup"]\n'
                '#EXTINF:-1 tvg-id="NetworkOneBD.bd" tvg-name="Bangladesh Network One" tvg-country="BD" tvg-content="Movies" group-title="New Channels",Bangladesh Network One\n'
                'https://example.org/bd-test.m3u8\n'
            )
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text('#EXTM3U\n', encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", return_value=("unknown", "HTTP 403")), \
                 patch.object(validation, "ensure_local_logo", side_effect=lambda entry: (entry["extinf"], False, True)):
                validation.probe_mode(str(playlist), str(report), str(baseline), "international")
            output = playlist.read_text(encoding="utf-8")
            self.assertIn("Bangladesh Network One", output)
            self.assertIn('group-title="Review"', output)
            self.assertIn("https://example.org/bd-test.m3u8", output)
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            self.assertIn("- Validation status: PASS", report.read_text(encoding="utf-8"))


    def test_final_validation_does_not_promote_orphan_backup_when_only_review_identity_exists(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["International", "Review", "Backup"]
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
            existing = (
                '#EXTINF:-1 tvg-id="stargold.in" tvg-name="Star Gold" tvg-country="IN" tvg-content="Movies" group-title="Review",Star Gold\n'
                "https://example.org/star-gold-old.m3u8\n"
            )
            backup = (
                '#EXTINF:-1 tvg-id="stargold.in" tvg-name="Star Gold" tvg-country="IN" tvg-content="Movies" group-title="Backup",Star Gold\n'
                "https://example.org/star-gold-new.m3u8\n"
            )
            baseline.write_text(prefix + existing, encoding="utf-8")
            playlist.write_text(prefix + existing + backup, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: FAIL", final_report)
            self.assertIn("New Backup row has no represented primary identity: Star Gold", final_report)
            self.assertIn('group-title="Backup"', playlist.read_text(encoding="utf-8"))
            self.assertNotIn('group-title="New Channels"', playlist.read_text(encoding="utf-8"))

    def test_final_validation_rejects_new_backup_without_existing_channel(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["International", "Review", "Backup"]
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
            backup = (
                '#EXTINF:-1 tvg-id="stargold.in" tvg-name="Star Gold" tvg-country="IN" tvg-content="Movies" group-title="Backup",Star Gold\n'
                "https://example.org/star-gold-new.m3u8\n"
            )
            baseline.write_text(prefix, encoding="utf-8")
            playlist.write_text(prefix + backup, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: FAIL", final_report)
            self.assertIn("New Backup row has no represented primary identity: Star Gold", final_report)
            self.assertIn('group-title="Backup"', playlist.read_text(encoding="utf-8"))

    def test_final_validation_accepts_eligible_new_candidates_in_permanent_groups(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "logos").mkdir()
            for i in range(1, 6):
                (root / "logos" / f"albania-movie-{i}.svg").write_text("<svg/>", encoding="utf-8")
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Albania", "Review", "Backup"]
            rows = []
            for i in range(1, 6):
                rows.append(
                    f'#EXTINF:-1 tvg-id="Movie{i}.al" tvg-name="Albania Movie {i}" tvg-country="AL" '
                    f'tvg-logo="logos/albania-movie-{i}.svg" tvg-content="Movies" group-title="Albania",Albania Movie {i}\n'
                    f'https://example.org/albania-movie-{i}.m3u8'
                )
            content = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n" + "\n".join(rows) + "\n"
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text("#EXTM3U\n", encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", final_report)
            self.assertIn("- International permanent group order ordering: passed", final_report)
            self.assertIn("New permanent-group entries in this run: 5", final_report)


    def test_final_validation_accepts_verified_primary_and_alternate_in_permanent_group_and_backup(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "logos").mkdir()
            (root / "logos" / "world-music.svg").write_text("<svg/>", encoding="utf-8")
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["International", "Review", "Backup"]
            prefix = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n"
            primary = '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" tvg-country="US" tvg-content="Music" tvg-logo="logos/world-music.svg" group-title="International",World Music\nhttps://example.org/world-music.m3u8\n'
            alternate = '#EXTINF:-1 tvg-id="WorldMusic.us" tvg-name="World Music" tvg-country="US" tvg-content="Music" tvg-logo="logos/world-music.svg" group-title="Backup",World Music\nhttps://backup.example.org/world-music.m3u8\n'
            playlist.write_text(prefix + primary + alternate, encoding="utf-8")
            baseline.write_text(prefix, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            old_cwd = Path.cwd()
            os.chdir(root)
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                os.chdir(old_cwd)
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            final_report = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", final_report)
            self.assertIn("New permanent-group entries in this run: 1", final_report)
            self.assertIn("New Backup entries in this run: 1", final_report)
    def test_international_final_validation_accepts_foreign_fashion_tv(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Fashion TV", "Review", "Backup"]
            row = ('#EXTINF:-1 tvg-id="FashionTV.fr" tvg-name="Fashion TV" tvg-country="FR" group-title="Fashion TV",Fashion TV\nhttps://example.org/fashion-tv.m3u8\n')
            playlist.write_text("#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n" + row, encoding="utf-8")
            baseline.write_text("#EXTM3U\n", encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None: os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else: os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            report_text = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", report_text)
            self.assertIn("New permanent-group entries in this run: 1", report_text)

    def test_international_final_validation_rejects_new_adult_candidate(self):
        import json
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = ["Adult", "Review", "Backup"]
            row = (
                '#EXTINF:-1 tvg-id="adult.us" tvg-name="Adult Channel" tvg-country="US" '
                'tvg-content="Adult" group-title="Adult",Adult Channel\n'
                'https://example.org/adult.m3u8\n'
            )
            playlist.write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n" + row,
                encoding="utf-8",
            )
            baseline.write_text("#EXTM3U\n", encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous
            report_text = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: FAIL", report_text)
            self.assertIn("Movies/Music", report_text)

    def test_international_probe_keeps_fashion_tv_and_stably_reorders_review_holds(self):
        from validate_discovery_run import stable_group_order

        registry = ["Fashion TV", "Review", "Backup"]
        lines = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(registry),
            '#EXTINF:-1 group-title="New Backups" tvg-name="Fashion TV",Fashion TV',
            "https://example.org/fashion-backup.m3u8",
            '#EXTINF:-1 group-title="Fashion TV" tvg-name="FashionTV Europe",FashionTV Europe',
            "https://example.org/fashion-europe.m3u8",
            '#EXTINF:-1 group-title="Review" tvg-name="Existing Review",Existing Review',
            "https://example.org/review.m3u8",
        ]
        ordered = stable_group_order(lines)
        groups = [
            line.split('group-title="', 1)[1].split('"', 1)[0]
            for line in ordered if line.startswith("#EXTINF:")
        ]
        self.assertEqual(groups, ["Fashion TV", "Review", "New Backups"])
        self.assertLess(
            next(i for i, line in enumerate(ordered) if 'tvg-name="FashionTV Europe"' in line),
            next(i for i, line in enumerate(ordered) if 'tvg-name="Existing Review"' in line),
        )

    def test_logo_lookup_restores_only_one_exact_local_match(self):
        import os
        import tempfile
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            old_cwd = Path.cwd()
            os.chdir(directory)
            try:
                logos = Path("logos")
                (logos / "one").mkdir(parents=True)
                (logos / "one" / "fashion-tv.svg").write_text("<svg/>", encoding="utf-8")
                self.assertEqual(validation.find_logo("Fashion TV"), "logos/one/fashion-tv.svg")
                (logos / "two").mkdir()
                (logos / "two" / "fashion-tv.png").write_bytes(b"duplicate exact-name asset")
                self.assertIsNone(validation.find_logo("Fashion TV"))
            finally:
                os.chdir(old_cwd)

    def test_international_final_validation_uses_its_permanent_group_order_contract(self):
        import json
        import os
        import tempfile
        import international_group_order
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            registry = international_group_order.load_order()
            row = (
                '#EXTINF:-1 tvg-id="BDTV.bd" tvg-name="Bangladesh Channel" '
                'tvg-country="BD" tvg-content="Movies" group-title="Bangladesh",Bangladesh Channel\n'
                'https://example.org/bangladesh-channel.m3u8\n'
            )
            playlist.write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry) + "\n" + row,
                encoding="utf-8",
            )
            baseline.write_text("#EXTM3U\n", encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            previous = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME")
            os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = "success"
            try:
                validation.final_mode(str(playlist), str(report), str(baseline), "international")
            finally:
                if previous is None:
                    os.environ.pop("OFFICIAL_VALIDATOR_OUTCOME", None)
                else:
                    os.environ["OFFICIAL_VALIDATOR_OUTCOME"] = previous

            report_text = report.read_text(encoding="utf-8")
            self.assertIn("- Validation status: PASS", report_text)
            self.assertNotIn("Category registry must end Review/New Channels/New Backups/Backup", report_text)


    def test_existing_block_guard_accepts_new_rows_and_permanent_group_reordering(self):
        from validate_discovery_run import baseline_entries_preserved
        old = [
            {"extinf": '#EXTINF:-1 tvg-id="A" group-title="Movies",A', "url": "https://a.example/live.m3u8"},
            {"extinf": '#EXTINF:-1 tvg-id="B" group-title="Music",B', "url": "https://b.example/live.m3u8"},
        ]
        current = [old[0], {"extinf": '#EXTINF:-1 tvg-id="C" group-title="New Channels",C', "url": "https://c.example/live.m3u8"}, old[1]]
        self.assertTrue(baseline_entries_preserved(old, current))

    def test_existing_block_guard_rejects_changed_missing_or_reordered_rows(self):
        from validate_discovery_run import baseline_entries_preserved
        old = [
            {"extinf": '#EXTINF:-1 tvg-id="A" group-title="Movies",A', "url": "https://a.example/live.m3u8"},
            {"extinf": '#EXTINF:-1 tvg-id="B" group-title="Music",B', "url": "https://b.example/live.m3u8"},
        ]
        changed = [dict(old[0], extinf=old[0]["extinf"].replace("Movies", "Review")), old[1]]
        self.assertFalse(baseline_entries_preserved(old, changed))
        self.assertFalse(baseline_entries_preserved(old, list(reversed(old))))
        self.assertFalse(baseline_entries_preserved(old, [old[0]]))


    def test_international_layout_validator_rejects_split_groups_and_non_az_order(self):
        from validate_discovery_run import international_group_layout_issues
        split = [
            {"group": "Nepal", "name": "Alpha", "url": "https://a.example/live"},
            {"group": "Canada", "name": "Beta", "url": "https://b.example/live"},
            {"group": "Nepal", "name": "Zulu", "url": "https://z.example/live"},
        ]
        issues = international_group_layout_issues(split)
        self.assertTrue(any("split across playlist rows: Nepal" in issue for issue in issues))
        unsorted = [
            {"group": "Nepal", "name": "Zulu", "url": "https://z.example/live"},
            {"group": "Nepal", "name": "Alpha", "url": "https://a.example/live"},
        ]
        self.assertTrue(any("not sorted A-Z: Nepal" in issue for issue in international_group_layout_issues(unsorted)))

    def test_baseline_entries_preserved_rejects_reordered_existing_rows(self):
        from validate_discovery_run import baseline_entries_preserved
        before = [
            {"block": ('#EXTINF:-1 tvg-name="Alpha"', "https://example.org/alpha.m3u8"), "extinf": "", "url": ""},
            {"block": ('#EXTINF:-1 tvg-name="Beta"', "https://example.org/beta.m3u8"), "extinf": "", "url": ""},
        ]
        after = list(reversed(before))
        self.assertFalse(baseline_entries_preserved(before, after))
        self.assertTrue(baseline_entries_preserved(before, before))
    def test_international_layout_validator_uses_publication_natural_sort(self):
        from validate_discovery_run import international_group_layout_issues
        naturally_sorted = [
            {"group": "Nepal", "name": "Channel 2", "url": "https://example.org/2"},
            {"group": "Nepal", "name": "Channel 10", "url": "https://example.org/10"},
        ]
        self.assertEqual(international_group_layout_issues(naturally_sorted), [])

    def test_international_layout_validator_ignores_legacy_order_but_checks_new_rows(self):
        from validate_discovery_run import international_group_layout_issues
        legacy = [
            {"group": "Germany", "name": "Zulu Legacy", "url": "https://example.org/germany-z"},
            {"group": "Germany", "name": "Alpha Legacy", "url": "https://example.org/germany-a"},
            {"group": "Indian Entertainment", "name": "Zulu Legacy", "url": "https://example.org/india-z"},
            {"group": "Indian Entertainment", "name": "Alpha Legacy", "url": "https://example.org/india-a"},
        ]
        additions = [
            {"group": "New Channels", "name": "Alpha New", "url": "https://example.org/new-a"},
            {"group": "New Channels", "name": "Zulu New", "url": "https://example.org/new-z"},
        ]
        self.assertEqual(international_group_layout_issues(legacy + additions, legacy), [])
        unsorted_additions = [additions[1], additions[0]]
        issues = international_group_layout_issues(legacy + unsorted_additions, legacy)
        self.assertTrue(any("not sorted A-Z: New Channels" in issue for issue in issues))

    def test_discovery_scripts_do_not_rewrite_existing_queue_rows(self):
        root = Path(__file__).resolve().parents[1]
        iptv = (root / "scripts" / "discover_bd_in_new_queues.py").read_text(encoding="utf-8")
        international = (root / "scripts" / "discover_international_channels.py").read_text(encoding="utf-8")
        workflow = (root / ".github" / "workflows" / "international-channel-discovery.yml").read_text(encoding="utf-8")
        maintenance = (root / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        iptv_workflow = (root / ".github" / "workflows" / "new-channel-discovery.yml").read_text(encoding="utf-8")
        international_workflow = (root / ".github" / "workflows" / "international-channel-discovery.yml").read_text(encoding="utf-8")
        health_workflow = (root / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")
        cleanup_script = (root / "scripts" / "cleanup_discovery_queues.py").read_text(encoding="utf-8")
        cleanup_command = "python scripts/cleanup_discovery_queues.py IPTV-Playlist.m3u"
        self.assertIn("purge_forbidden_existing_queue_rows", cleanup_script)
        self.assertIn(cleanup_command, iptv_workflow)
        self.assertLess(
            iptv_workflow.index(cleanup_command),
            iptv_workflow.index("- name: Snapshot playlist before discovery"),
            "Prohibited legacy queue cleanup must finish before the protected baseline is captured.",
        )
        self.assertIn("original, purged_existing = purge_forbidden_existing_queue_rows(original)", iptv)
        self.assertIn("only prohibited discovery-queue rows", iptv)
        self.assertNotIn("original, moved_to_channels, moved_to_backups", iptv)
        self.assertIn("New Channels", international)
        self.assertIn("New Backups", international)
        self.assertNotIn("directly into their permanent country/category group", international)
        self.assertNotIn("normalized.sort(", international)
        self.assertNotIn("consolidate_group_blocks(normalized,registry)", international)
        self.assertIn("original relative order", international)
        self.assertIn("reorganize_international_playlist.py", workflow)
        self.assertLess(workflow.index("python scripts/discover_international_channels.py"), workflow.index("python scripts/reorganize_international_playlist.py"))
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", maintenance)
        self.assertNotIn("github.event_name == 'push' && github.actor != 'github-actions[bot]'", maintenance)
        self.assertIn("python -c 'import hashlib,json,os", maintenance)
        # Maintenance now accepts merge pushes only when the Bangladesh-date daily guard passes.
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", maintenance)
        self.assertNotIn("github.event_name != 'push'", maintenance)
        # New Channel Discovery has no push trigger; the writer is scheduled or manual.
        self.assertNotIn("  push:", iptv_workflow)
        self.assertIn("github.event_name != 'push'", international_workflow)
        self.assertIn("github.event_name != 'push'", health_workflow)
        # Health deliberately accepts successful writer-completion callbacks;
        # the daily guard and revision fingerprint prevent duplicate probes.
        self.assertIn("workflow_run:", health_workflow)
        self.assertIn("types: [completed]", health_workflow)
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", health_workflow)
        normalized_health_workflow = " ".join(health_workflow.split())
        self.assertIn("if: >- needs.daily_guard.outputs.should_run == 'true' &&", normalized_health_workflow)
        self.assertIn("Check whether this queued health revision is current", health_workflow)

    def test_backup_identity_matches_quality_and_region_variants(self):
        from discover_bd_in_new_queues import channel_identity_keys

        # FGN has the same canonical ID with and without the @SD rendition suffix.
        primary_fgn = {"tvg-id": "FGNChannel.in", "channel-id": "FGNChannel.in"}
        backup_fgn = {"tvg-id": "FGNChannel.in@SD"}
        self.assertTrue(channel_identity_keys(primary_fgn, "FGN Channel") &
                        channel_identity_keys(backup_fgn, "FGN Channel (360p)"))

        # Minimax Pakistan is an alternate regional feed of the curated Minimax identity.
        primary_minimax = {"tvg-id": "custom.minimax", "channel-id": "custom.minimax"}
        backup_minimax = {"tvg-id": "Minimax.pk@SD"}
        self.assertTrue(channel_identity_keys(primary_minimax, "Minimax") &
                        channel_identity_keys(backup_minimax, "Minimax (Pakistan) (360p)"))

    def test_orphan_new_backup_moves_to_new_channels_and_backup_only_does_not_represent(self):
        from discover_bd_in_new_queues import channel_identity_keys, normalize_existing_queue_roles

        movies_now = channel_identity_keys({"tvg-id": "MoviesNow.in"}, "Movies Now HD")
        movies_now_plus = channel_identity_keys({"tvg-id": "MoviesNowPlus.in"}, "Movies Now + (1080p)")
        self.assertFalse(movies_now & movies_now_plus, "A meaningful plus suffix must distinguish Movies Now+ from Movies Now.")

        fixture = "\n".join([
            "#EXTM3U",
            '#EXTINF:-1 tvg-id="BackupOnly.in" tvg-name="Backup Only" group-title="Backup",Backup Only',
            "https://example.org/backup-only-primary.m3u8",
            '#EXTINF:-1 tvg-id="MoviesNow.in" tvg-name="Movies Now HD" group-title="New Channels",Movies Now HD',
            "https://example.org/movies-now.m3u8",
            '#EXTINF:-1 tvg-id="MoviesNowPlus.in" tvg-name="Movies Now + (1080p)" group-title="New Backups",Movies Now + (1080p)',
            "https://example.org/movies-now-plus.m3u8",
            '#EXTINF:-1 tvg-id="BackupOnly.in" tvg-name="Backup Only (720p)" group-title="New Backups",Backup Only (720p)',
            "https://example.org/backup-only-alt.m3u8",
        ]) + "\n"
        normalized, moved_to_channels, moved_to_backups, removed = normalize_existing_queue_roles(fixture)
        self.assertIn("Movies Now + (1080p)", moved_to_channels)
        self.assertIn("Backup Only (720p)", moved_to_channels)
        self.assertEqual(moved_to_backups, [])
        self.assertEqual(removed, [])
        self.assertEqual(normalized.count('group-title="New Channels"'), 3)
        self.assertEqual(normalized.count('group-title="New Backups"'), 0)

    def test_current_iptv_new_backups_all_match_a_represented_primary(self):
        from discover_bd_in_new_queues import (
            channel_identity_keys,
            normalize_existing_queue_roles,
            purge_forbidden_existing_queue_rows,
        )

        playlist = (Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u").read_text(encoding="utf-8-sig")
        # Mirror the production discovery writer's preflight and role-normalization
        # sequence before asserting that the resulting New Backups queue is represented.
        playlist, _purged = purge_forbidden_existing_queue_rows(playlist)
        playlist, _to_channels, _to_backups, _duplicates = normalize_existing_queue_roles(playlist)
        rows = parse_bd_playlist(playlist)
        queue_groups = {"new channels", "new backup", "new backups"}
        excluded_primary_groups = queue_groups | {"backup", "review", "not playing", "adult", "test"}
        represented = [
            channel_identity_keys(attrs, name)
            for attrs, name, _url in rows
            if (attrs.get("group-title") or "").strip().casefold() not in excluded_primary_groups
        ]
        # A same-run alternate is valid in New Backups when its matching
        # first-time identity is still awaiting manual playback in New Channels.
        # It is not a permanent primary yet, so include that queue only as the
        # explicit same-run counterpart; Backup and Review never represent it.
        queued_new_channels = [
            channel_identity_keys(attrs, name)
            for attrs, name, _url in rows
            if (attrs.get("group-title") or "").strip().casefold() == "new channels"
        ]
        new_backups = [
            (attrs, name) for attrs, name, _url in rows
            if (attrs.get("group-title") or "").strip().casefold() == "new backups"
        ]
        for attrs, name in new_backups:
            keys = channel_identity_keys(attrs, name)
            represented_primary = any(keys & primary for primary in represented)
            same_run_primary = any(keys & queued for queued in queued_new_channels)
            self.assertTrue(represented_primary or same_run_primary,
                            msg=f"New Backups row lacks a represented primary or same-run New Channels identity: {name}")

    def test_international_probe_quarantines_inconclusive_new_candidate_in_review(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","International Movies","Review","Backup"]\n'
            row = (
                '#EXTINF:-1 tvg-id="NewMovie.us" tvg-name="New Movie" tvg-country="US" '
                'tvg-content="Movies" group-title="International Movies",New Movie\n'
                'https://example.org/new-movie.m3u8\n'
            )
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + row, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", return_value=("unknown", "HTTP 403")):
                validation.probe_mode(str(playlist), str(report), str(baseline), "international")
            output = playlist.read_text(encoding="utf-8")
            self.assertIn("New Movie", output)
            self.assertIn('group-title="Review"', output)
            self.assertIn("quarantined in Review", report.read_text(encoding="utf-8"))


    def test_dead_new_primary_promotes_verified_alternate_from_new_backups(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = canonical_iptv_header()
            primary = (
                '#EXTINF:-1 tvg-id="Example.in" tvg-name="Example TV" tvg-country="IN" '
                'group-title="New Channels",Example TV\nhttps://example.org/dead.m3u8\n'
            )
            alternate = (
                '#EXTINF:-1 tvg-id="Example.in" tvg-name="Example TV HD" tvg-country="IN" '
                'group-title="New Backups",Example TV HD\nhttps://example.org/live.m3u8\n'
            )
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + primary + alternate, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")

            def probe(url):
                return ("dead", "HTTP 404") if url.endswith("dead.m3u8") else ("verified", "HLS playlist response")

            with patch.object(validation, "probe_url", side_effect=probe):
                validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")

            output = playlist.read_text(encoding="utf-8")
            self.assertIn('group-title="New Channels",Example TV HD', output)
            self.assertNotIn('group-title="New Backups",Example TV HD', output)
            with patch.dict("os.environ", {"OFFICIAL_VALIDATOR_OUTCOME": "success"}):
                validation.final_mode(str(playlist), str(report), str(baseline), "iptv")
            self.assertIn("Validation status: PASS", report.read_text(encoding="utf-8"))


    def test_iptv_probe_reports_verified_primary_and_backup_counts_after_reclassification(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = canonical_iptv_header()
            existing = (
                '#EXTINF:-1 tvg-id="Existing.bd" tvg-name="Existing TV" tvg-country="BD" '
                'group-title="Bangladesh",Existing TV\nhttps://example.org/existing.m3u8\n'
            )
            primary = (
                '#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh TV" tvg-country="BD" '
                'group-title="New Channels",Fresh TV\nhttps://example.org/fresh.m3u8\n'
            )
            alternate = (
                '#EXTINF:-1 tvg-id="Existing.bd" tvg-name="Existing TV Alternate" tvg-country="BD" '
                'group-title="New Backups",Existing TV Alternate\nhttps://example.org/existing-alt.m3u8\n'
            )
            baseline.write_text(header + existing, encoding="utf-8")
            playlist.write_text(header + existing + primary + alternate, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")

            with patch.object(validation, "probe_url", return_value=("verified", "HLS playlist response")):
                validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")

            result = report.read_text(encoding="utf-8")
            self.assertIn("Verified live media responses: 2", result)
            self.assertIn("Verified first-time identities retained in New Channels: 1", result)
            self.assertIn("Verified alternate streams retained in New Backups: 1", result)


    def test_duplicate_new_candidate_alternate_is_classified_as_new_backup_never_review(self):
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = canonical_iptv_header()
            primary = (
                '#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh TV" tvg-country="BD" '
                'group-title="New Channels",Fresh TV\nhttps://example.org/fresh.m3u8\n'
            )
            alternate = (
                '#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh TV" tvg-country="BD" '
                'group-title="New Channels",Fresh TV\nhttps://example.org/fresh-alt.m3u8\n'
            )
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + primary + alternate, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")

            with patch.object(validation, "probe_url", return_value=("verified", "HLS playlist response")):
                validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")

            output = playlist.read_text(encoding="utf-8")
            self.assertIn('group-title="New Channels",Fresh TV', output)
            self.assertIn('group-title="New Backups",Fresh TV', output)
            self.assertNotIn('group-title="Review"', output)
            self.assertIn("Alternate streams classified as New Backups (primary queued this run): 1",
                          report.read_text(encoding="utf-8"))

    def test_unverified_country_identity_in_manual_new_channels_queue_is_warning_not_blocker(self):
        import os
        import tempfile
        from unittest.mock import patch
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = canonical_iptv_header()
            candidate = (
                '#EXTINF:-1 tvg-id="colorsbangla" tvg-name="Colors Bangla" tvg-country="IN" '
                'group-title="New Channels",Colors Bangla\n'
                'https://example.org/colors-bangla.m3u8\n'
            )
            baseline.write_text(header, encoding="utf-8")
            playlist.write_text(header + candidate, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")

            with patch.dict(os.environ, {
                "OFFICIAL_VALIDATOR_OUTCOME": "success",
                "PROTECTED_GUARD_OUTCOME": "success",
            }):
                validation.final_mode(str(playlist), str(report), str(baseline), "iptv")

            result = report.read_text(encoding="utf-8")
            self.assertIn("Validation status: PASS", result)
            self.assertIn("country metadata requiring manual review: 1", result)
            self.assertIn("New Channels", result)

if __name__ == "__main__":
    unittest.main()


class DiscoveryBaselineNewlineRegressionTests(unittest.TestCase):
    """Regression: the writer's pre-insertion baseline must not corrupt the last protected URL."""

    def test_baseline_text_ends_with_real_newline_not_literal_backslash_n(self):
        from discover_bd_in_new_queues import discovery_baseline_text
        text = discovery_baseline_text("#EXTM3U\n#EXTINF:-1 group-title=\"Review\",A\nhttps://x/a.m3u8\n")
        self.assertTrue(text.endswith("https://x/a.m3u8\n"))
        self.assertNotIn("\\n", text)

    def test_unchanged_playlist_with_protected_last_row_passes_probe_baseline_check(self):
        from discover_bd_in_new_queues import discovery_baseline_text
        from validate_discovery_run import baseline_entries_preserved
        original = ("#EXTM3U\n"
                    "#EXTINF:-1 tvg-id=\"a\" group-title=\"Sports\",A\nhttps://x/a.m3u8\n"
                    "#EXTINF:-1 tvg-id=\"r\" group-title=\"Review\",R\nhttp://149.71.34.166:8000/play/r/index.m3u8\n")
        _, before, _ = parse_playlist(discovery_baseline_text(original))
        _, current, _ = parse_playlist(original)
        self.assertTrue(baseline_entries_preserved(before, current))

    def test_literal_backslash_n_baseline_is_detected_as_modified_row(self):
        # Documents the failure mode: the old writer produced this baseline.
        from validate_discovery_run import baseline_entries_preserved
        original = ("#EXTM3U\n#EXTINF:-1 group-title=\"Review\",R\n"
                    "http://149.71.34.166:8000/play/r/index.m3u8\n")
        corrupted = original.rstrip() + "\\n"
        _, before, _ = parse_playlist(corrupted)
        _, current, _ = parse_playlist(original)
        self.assertFalse(baseline_entries_preserved(before, current))


class InternationalBackupPolicyRegressionTests(unittest.TestCase):
    def test_represented_backup_alternate_does_not_reapply_primary_genre_inference(self):
        import tempfile
        from unittest.mock import patch
        import international_group_order
        import validate_discovery_run as validation

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "baseline.m3u"
            report = root / "report.md"
            header = (
                "#EXTM3U\\n#PLAYLIST-STUDIO-CATEGORIES:"
                + json.dumps(international_group_order.load_order()) + "\\n"
            )
            primary = (
                '#EXTINF:-1 tvg-id="AMCEurope.pl" tvg-country="PL" '
                'tvg-name="AMC Europe Poland" group-title="International",AMC Europe Poland\\n'
                'https://example.org/amc-primary.m3u8\\n'
            )
            alternate = (
                '#EXTINF:-1 tvg-id="AMCEurope.pl" tvg-country="PL" '
                'tvg-name="AMC Europe Poland Alternate" group-title="Backup",AMC Europe Poland Alternate\\n'
                'https://example.org/amc-backup.m3u8\\n'
            )
            baseline.write_text(header + primary, encoding="utf-8")
            playlist.write_text(header + primary + alternate, encoding="utf-8")
            report.write_text("# Report\\n", encoding="utf-8")

            original = validation.discovery.discovery_eligibility

            def reject_alternate_inference(attrs, name, **kwargs):
                if name == "AMC Europe Poland Alternate":
                    raise AssertionError("Backup alternate was independently genre-classified")
                return original(attrs, name, **kwargs)

            with patch.object(
                validation.discovery,
                "discovery_eligibility",
                side_effect=reject_alternate_inference,
            ), patch.dict("os.environ", {
                "OFFICIAL_VALIDATOR_OUTCOME": "success",
                "PROTECTED_GUARD_OUTCOME": "success",
            }):
                validation.final_mode(str(playlist), str(report), str(baseline), "international")

            self.assertIn("Validation status: PASS", report.read_text(encoding="utf-8"))
