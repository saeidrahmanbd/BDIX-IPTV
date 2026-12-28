import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import reorganize_international_playlist as reorg
import validate_international_playlist as validator

class CurrentInternationalReorganizationTests(unittest.TestCase):
    def test_full_reorganization_refuses_missing_baseline_without_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "International-Playlist.m3u"
            target.write_text("#EXTM3U\\n#PLAYLIST-STUDIO-NAME:International\\n", encoding="utf-8")
            before = target.read_bytes()
            with patch.object(reorg, "PLAYLIST", target):
                with patch.dict(os.environ, {}, clear=False):
                    os.environ.pop(reorg.RECONCILE_BASELINE_ENV, None)
                    os.environ.pop(reorg.DISCOVERY_BASELINE_ENV, None)
                    os.environ.pop(reorg.DISCOVERY_INPUT_ENV, None)
                    with self.assertRaisesRegex(SystemExit, "immutable pre-run baseline"):
                        reorg.main()
            self.assertEqual(target.read_bytes(), before)

    def test_country_reconciliation_refuses_missing_baseline_without_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "International-Playlist.m3u"
            target.write_text("#EXTM3U\\n", encoding="utf-8")
            before = target.read_bytes()
            with self.assertRaisesRegex(SystemExit, "immutable International playlist baseline"):
                reorg.reconcile_country_groups_only(target)
            self.assertEqual(target.read_bytes(), before)
    def _published_international_baseline(self):
        # Existing duplicate URLs are legacy rows and must be compared with
        # the published baseline, not accidentally treated as newly introduced.
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        baseline = Path(directory.name) / "International-Playlist.pre-test.m3u"
        baseline.write_bytes((ROOT / "International-Playlist.m3u").read_bytes())
        return baseline

    def _run_validator_without_master_parity(self, args):
        # These tests assert metadata-only/threshold behavior. Master parity is
        # covered by dedicated tests and should not mask the assertion here.
        with tempfile.TemporaryDirectory() as temp:
            master = Path(temp) / "IPTV-Playlist.m3u"
            master.write_text("#EXTM3U\\n", encoding="utf-8")
            with patch.object(validator, "MASTER_PLAYLIST", master):
                validator.main(args)

    def _preserve_published_attribution_for_threshold_test(self):
        # Threshold tests must reach the threshold branch even just after midnight,
        # when the published playlist still carries the previous Bangladesh date.
        lines = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8-sig").splitlines()
        return lines[1:8]

    def test_metadata_only_skips_structural_country_group_threshold(self):
        # IPTV maintenance must not reorganize or enforce International country groups.
        baseline = self._published_international_baseline()
        with patch.object(validator, "expected_attribution", return_value=self._preserve_published_attribution_for_threshold_test()):
            with patch.object(validator.discovery, "country_group_threshold_issues", return_value=["synthetic threshold issue"]):
                # Exercise the real published Master/International relationship:
                # metadata-only mode must accept legitimate cross-playlist grouping.
                # The baseline also exempts six known legacy duplicate URLs.
                validator.main(["--metadata-only", "--baseline", str(baseline)])

    def test_full_validation_still_enforces_country_group_threshold(self):
        baseline = self._published_international_baseline()
        with patch.object(validator, "expected_attribution", return_value=self._preserve_published_attribution_for_threshold_test()):
            # Keep legacy duplicate URLs grandfathered while this test targets
            # only the country-group threshold branch.
            allowed = set(validator.FORBIDDEN) - {"new channels", "new backups", "new backup"}
            with patch.object(validator, "FORBIDDEN", allowed):
                with patch.object(validator.discovery, "country_group_threshold_issues", return_value=["synthetic threshold issue"]):
                    with self.assertRaisesRegex(SystemExit, "Country-group threshold policy failed"):
                        self._run_validator_without_master_parity([
                            "--baseline", str(baseline),
                            "--threshold-baseline", str(baseline),
                        ])
    def test_duplicate_url_baseline_allows_only_preexisting_duplicate_occurrences(self):
        repeated = "https://example.org/legacy-duplicate.m3u8"
        newly_repeated = "https://example.org/new-duplicate.m3u8"
        with tempfile.TemporaryDirectory() as directory:
            baseline = Path(directory) / "baseline.m3u"
            baseline.write_text(
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-id="legacy-a" group-title="Review",Legacy A\n'
                + repeated + "\n"
                + '#EXTINF:-1 tvg-id="legacy-b" group-title="Review",Legacy B\n'
                + repeated + "\n",
                encoding="utf-8",
            )
            counts = validator.stream_url_counts_from_m3u(baseline)
        self.assertEqual(counts[validator.normalized_stream_url(repeated)], 2)
        self.assertEqual(
            validator.newly_introduced_duplicate_urls(
                [validator.normalized_stream_url(repeated)] * 2,
                counts,
            ),
            [],
        )
        introduced = validator.newly_introduced_duplicate_urls(
            [validator.normalized_stream_url(repeated)] * 2
            + [validator.normalized_stream_url(newly_repeated)] * 2,
            counts,
        )
        self.assertEqual(
            introduced,
            [validator.normalized_stream_url(newly_repeated)],
        )

    def test_discovery_merge_preserves_existing_international_blocks_byte_for_byte(self):
        import json

        registry = reorg.group_order_policy.merge_order({"International", "Backup"})
        header = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-NAME:International",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False),
        ]
        old_a = [
            '#EXTINF:-1 tvg-id="old-a" tvg-name="Old A" group-title="International",Old A',
            "https://example.org/old-a.m3u8",
        ]
        old_b = [
            '#EXTINF:-1 tvg-id="old-b" tvg-name="Old B" group-title="Backup",Old B',
            "https://example.org/old-b.m3u8",
        ]
        baseline = "\n".join(header + old_a + old_b) + "\n"
        organized = "\n".join(header + [
            '#EXTINF:-1 tvg-id="old-b" tvg-name="Old B HD" group-title="Backup",Old B HD',
            "https://example.org/old-b.m3u8",
            '#EXTINF:-1 tvg-id="new-c" tvg-name="New Cinema" tvg-country="BR" tvg-content="Movies" group-title="International",New Cinema',
            "https://example.org/new-cinema.m3u8",
            '#EXTINF:-1 tvg-id="old-a" tvg-name="Old A HD" group-title="International",Old A HD',
            "https://example.org/old-a.m3u8",
        ]) + "\n"
        merged = reorg.merge_new_rows_preserving_baseline(baseline, organized)
        self.assertIn("\n".join(old_a), merged)
        self.assertIn("\n".join(old_b), merged)
        self.assertLess(merged.index("https://example.org/old-a.m3u8"),
                        merged.index("https://example.org/old-b.m3u8"))
        self.assertIn("https://example.org/new-cinema.m3u8", merged)
        self.assertNotIn("Old A HD", merged)
        self.assertNotIn("Old B HD", merged)

    def test_indian_travelxp_backup_is_not_promoted_to_primary_entertainment(self):
        attrs = {"tvg-id": "custom.bdix.travelxp", "tvg-country": "IN", "group-title": "Backup"}
        target, kind, reason = reorg.classify(attrs, "Travelxp", "Backup", "IN", promote_backup=True)
        self.assertEqual(target, "Review")
        self.assertIsNone(reason)

    def test_country_group_cli_returns_zero_when_rows_are_reassigned(self):
        import json
        import subprocess

        registry = reorg.group_order_policy.merge_order({"International", "Paraguay"})
        lines = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False),
        ]
        for index in range(1, 5):
            name = f"Paraguay Movie {index}"
            lines.extend([
                f'#EXTINF:-1 tvg-id="paraguay{index}.py" tvg-name="{name}" tvg-country="PY" tvg-content="Movies" group-title="International",{name}',
                f"https://example.org/paraguay-{index}.m3u8",
            ])
        lines.extend([
            '#EXTINF:-1 tvg-id="paraguay5.py" tvg-name="Paraguay Movie 5" tvg-country="PY" tvg-content="Movies" group-title="Paraguay",Paraguay Movie 5',
            "https://example.org/paraguay-5.m3u8",
        ])
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "International-Playlist.m3u").write_text("\n".join(lines) + "\n", encoding="utf-8")
            baseline = Path(directory) / "baseline.m3u"
            baseline.write_text("\n".join(lines) + "\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "reorganize_international_playlist.py"), "--country-groups-only"],
                cwd=directory, capture_output=True, text=True,
                env={**os.environ, "INTERNATIONAL_RECONCILE_BASELINE": str(baseline)},
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('"rows_reassigned": 4', result.stdout)

    def test_country_group_threshold_reconciliation_preserves_discovery_and_protected_queues(self):
        import json
        import re
        import discover_international_channels as discovery

        registry = reorg.group_order_policy.merge_order({
            "International", "Paraguay", "Review", "Backup"
        })
        lines = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False),
        ]
        for index in range(1, 5):
            name = f"Paraguay Movie {index}"
            lines.extend([
                f'#EXTINF:-1 tvg-id="paraguay{index}.py" tvg-name="{name}" tvg-country="PY" tvg-content="Movies" group-title="International",{name}',
                f"https://example.org/paraguay-{index}.m3u8",
            ])
        lines.extend([
            '#EXTINF:-1 tvg-id="paraguay5.py" tvg-name="Paraguay Movie 5" tvg-country="PY" tvg-content="Movies" group-title="Paraguay",Paraguay Movie 5',
            "https://example.org/paraguay-5.m3u8",
            '#EXTINF:-1 tvg-id="queue.py" tvg-name="Queue Candidate" tvg-country="PY" group-title="New Channels",Queue Candidate',
            "https://example.org/queue.m3u8",
            '#EXTINF:-1 tvg-id="newbackup.py" tvg-name="Queue Backup" tvg-country="PY" group-title="New Backups",Queue Backup',
            "https://example.org/newbackup.m3u8",
            '#EXTINF:-1 tvg-id="backup.py" tvg-name="Protected Backup" tvg-country="PY" group-title="Backup",Protected Backup',
            "https://example.org/backup.m3u8",
            '#EXTINF:-1 tvg-id="review.py" tvg-name="Protected Review" tvg-country="PY" group-title="Review",Protected Review',
            "https://example.org/review.m3u8",
        ])
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "International-Playlist.m3u"
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
            before = target.read_text(encoding="utf-8")
            changed = reorg.reconcile_country_groups_only(target, baseline_text=before)
            after = target.read_text(encoding="utf-8")
            preamble, blocks = reorg.parse_playlist(after)

            self.assertEqual(changed, 6)
            groups_by_id = {
                reorg.attrs(block[0]).get("tvg-id"): reorg.attrs(block[0]).get("group-title")
                for block in blocks
            }
            for index in range(1, 6):
                self.assertEqual(groups_by_id[f"paraguay{index}.py"], "Paraguay")
            self.assertEqual(groups_by_id["queue.py"], "Review")
            self.assertEqual(groups_by_id["newbackup.py"], "Review")
            self.assertEqual(groups_by_id["backup.py"], "Backup")
            self.assertEqual(groups_by_id["review.py"], "Review")

            def without_group(line):
                return re.sub(r'\s+group-title="[^"]*"', "", line)
            before_by_id = {
                reorg.attrs(block[0]).get("tvg-id"): block[0]
                for block in reorg.parse_playlist(before)[1]
            }
            after_by_id = {reorg.attrs(block[0]).get("tvg-id"): block[0] for block in blocks}
            for channel_id in before_by_id:
                if channel_id in {f"paraguay{i}.py" for i in range(1, 5)} | {"queue.py", "newbackup.py"}:
                    self.assertEqual(without_group(before_by_id[channel_id]), without_group(after_by_id[channel_id]))
                else:
                    self.assertEqual(before_by_id[channel_id], after_by_id[channel_id])
            self.assertEqual(
                {reorg.url_of(block) for block in reorg.parse_playlist(before)[1]},
                {reorg.url_of(block) for block in blocks},
            )
            self.assertEqual(discovery.country_group_threshold_issues(blocks), [])
            self.assertTrue(reorg.group_order_policy.validate_playlist(target))

    def test_current_published_playlist_legacy_discovery_queues_are_quarantined(self):
        source = ROOT / "International-Playlist.m3u"
        self.assertTrue(source.is_file())
        original = source.read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "International-Playlist.m3u"
            target.write_bytes(original)
            baseline = Path(directory) / "baseline.m3u"
            baseline.write_bytes(original)
            previous_cwd = Path.cwd()
            try:
                os.chdir(target.parent)
                with patch.object(reorg, "PLAYLIST", target):
                    with patch.dict(os.environ, {reorg.RECONCILE_BASELINE_ENV: str(baseline)}):
                        reorg.main()
            finally:
                os.chdir(previous_cwd)
            # Legacy discovery queues are migrated to Review without losing rows or URLs.
            migrated = target.read_text(encoding="utf-8")
            self.assertNotIn('group-title="New Channels"', migrated)
            self.assertNotIn('group-title="New Backups"', migrated)
            self.assertNotIn('group-title="New Backup"', migrated)
            self.assertIn('group-title="Review"', migrated)
            from international_group_order import validate_playlist
            self.assertTrue(validate_playlist(target))

if __name__ == "__main__":
    unittest.main()
