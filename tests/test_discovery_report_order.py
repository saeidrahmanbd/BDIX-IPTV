"""Regression tests for isolated IPTV discovery and report ordering."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "new-channel-discovery.yml"


class DiscoveryReportOrderTests(unittest.TestCase):
    def test_discovery_does_not_run_playlist_maintenance_or_rewrite_existing_rows(self):
        source = WORKFLOW.read_text(encoding="utf-8")

        def position(fragment):
            index = source.find(fragment)
            self.assertGreaterEqual(index, 0, f"missing workflow command: {fragment}")
            return index

        snapshot = position("cp IPTV-Playlist.m3u /tmp/IPTV-Playlist.before.m3u")
        policy_tests = position("python -m unittest discover -s tests -p 'test_channel_discovery_policy.py'")
        discovery = position("python scripts/run_bd_discovery_with_policy.py")
        probe = position("python scripts/validate_discovery_run.py probe ")
        group_reassembly = position("- name: Reassemble reclassified discovery rows into contiguous permanent group blocks")
        final_validation = position("python scripts/validate_discovery_run.py finalize ")
        commit = position("- name: Commit discovery queue additions only")

        self.assertLess(snapshot, policy_tests)
        self.assertLess(policy_tests, discovery)
        self.assertLess(discovery, probe)
        self.assertLess(probe, group_reassembly)
        self.assertLess(group_reassembly, final_validation)
        self.assertLess(final_validation, commit)
        protection_snapshot = position("python scripts/protect_main_playlist.py snapshot")
        protection_verify = position("python scripts/protect_main_playlist.py verify")
        self.assertLess(snapshot, protection_snapshot)
        self.assertLess(final_validation, protection_verify)
        self.assertLess(protection_verify, commit)

        # Discovery must never call whole-playlist repair/sort steps.
        for forbidden in (
            "python scripts/normalize_metadata.py",
            "python scripts/migrate_external_logos_fixed.py",
            "python scripts/final_playlist_hardening.py IPTV-Playlist.m3u",
            "python scripts/enforce_primary_backup_integrity.py",
            "python scripts/sort_playlists.py IPTV-Playlist.m3u",
            "python scripts/repair_logo_asset_technical_quality.py --fix",
        ):
            self.assertNotIn(forbidden, source)

        self.assertIn("Discover Bangladesh, India and Pakistan candidates into manual-review queues", source)
        self.assertIn("Commit discovery queue additions only", source)
        self.assertIn("git add IPTV-Playlist.m3u reports/iptv-channel-discovery.md", source)

    def test_discovery_push_retry_allows_explicit_marker_or_github_rerun(self):
        source = WORKFLOW.read_text(encoding="utf-8")
        # The writer no longer starts from pushes: a push ran the guard for every
        # change to these paths and produced guard-only runs. Manual retries use
        # workflow_dispatch (or the watchdog's dispatch), which the guard treats
        # as an explicit retry.
        self.assertNotIn("  push:", source)
        self.assertIn("  workflow_dispatch:", source)
        self.assertIn(
            "if: needs.daily_guard.outputs.should_run == 'true'",
            source,
        )
        international_workflow = (
            ROOT / ".github" / "workflows" / "international-channel-discovery.yml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "github.event_name != 'push' || contains(github.event.head_commit.message, '[manual-international-discovery]')",
            international_workflow,
        )
        # Ordinary pushes remain guard-only; only workflow-specific markers can
        # take the already-guarded manual retry path.
        guard_source = (ROOT / "scripts" / "discovery_schedule_guard.py").read_text(encoding="utf-8")
        self.assertIn('"new-channel-discovery.yml": "[manual-new-channel-discovery]"', guard_source)
        self.assertIn('"international-channel-discovery.yml": "[manual-international-discovery]"', guard_source)
        watchdog_source = (
            ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml"
        ).read_text(encoding="utf-8")
        self.assertIn("!contains(github.event.head_commit.message, '[manual-international-discovery]')", watchdog_source)

    def test_workflow_triggers_and_runs_the_relevant_discovery_regressions(self):
        source = WORKFLOW.read_text(encoding="utf-8")
        for pattern in (
            "test_channel_discovery_policy.py",
            "test_country_verification.py",
            "test_discovery_run_validation.py",
            "test_discovery_report_order.py",
            "test_report_freshness.py",
            "test_stream_url_identity.py",
        ):
            self.assertIn(pattern, source)

        # The shared daily guard is tested by the central Test Suite. Changing
        # its implementation/tests must not start production playlist writers.
        self.assertNotIn("  push:", source)

        self.assertIn(
            "if: always() && (needs.daily_guard.result != 'success' || needs.daily_guard.outputs.should_run == 'true')",
            source,
        )
        self.assertIn("python -m unittest discover -s tests -p 'test_discovery_report_order.py'", source)
        self.assertIn("python -m unittest discover -s tests -p 'test_report_freshness.py'", source)
        self.assertNotIn("python scripts/country_verification.py validate IPTV-Playlist.m3u", source)
        artifact_paths = source.split("      - name: Upload discovery report", 1)[1]
        self.assertIn("path: |", artifact_paths)
        self.assertIn("reports/iptv-channel-discovery.md", artifact_paths)
        self.assertIn("reports/discovery-owner-protection-debug.json", artifact_paths)


if __name__ == "__main__":
    unittest.main()
