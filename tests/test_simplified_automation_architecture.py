import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SimplifiedAutomationArchitectureTests(unittest.TestCase):
    def test_v2_candidate_bundle_has_no_automatic_trigger(self):
        workflow = (ROOT / ".github" / "workflows" / "automation-v2-candidate-bundle.yml").read_text(encoding="utf-8")
        trigger_block = workflow.split("permissions:", 1)[0]
        self.assertNotIn("\n  push:", trigger_block)
        self.assertNotIn("\n  schedule:", trigger_block)
        self.assertNotIn("\n  workflow_run:", trigger_block)
        self.assertIn("workflow_dispatch:", trigger_block)

    def test_isolated_logo_fallback_is_manual_only(self):
        workflow = (ROOT / ".github" / "workflows" / "logo-localization.yml").read_text(encoding="utf-8")
        trigger_block = workflow.split("permissions:", 1)[0]
        self.assertNotIn("\n  push:", trigger_block)
        self.assertNotIn("\n  schedule:", trigger_block)
        self.assertIn("workflow_dispatch:", trigger_block)

    def test_owner_curated_playlist_has_no_legacy_structural_tools(self):
        for name in (
            "reconcile_playlist_consistency.py",
            "final_playlist_hardening.py",
            "sort_playlists.py",
            "playlist_policy_repair.py",
        ):
            self.assertFalse((ROOT / "scripts" / name).exists())
            self.assertNotIn(name, (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8"))

    def test_owner_curated_playlist_has_no_structural_primary_backup_repair(self):
        self.assertFalse((ROOT / "scripts" / "enforce_primary_backup_integrity.py").exists())
        self.assertFalse((ROOT / "tests" / "test_primary_backup_integrity.py").exists())
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertNotIn("enforce_primary_backup_integrity.py", workflow)
        self.assertNotIn("test_primary_backup_integrity.py", workflow)

    def test_owner_curated_playlist_has_no_automatic_regrouping_utility(self):
        self.assertFalse((ROOT / "scripts" / "reclassify_main_playlist_groups.py").exists())
        self.assertFalse((ROOT / "tests" / "test_main_playlist_grouping.py").exists())
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertNotIn("reclassify_main_playlist_groups.py", workflow)
        self.assertNotIn("test_main_playlist_grouping.py", workflow)

    def test_no_runtime_owner_migration_authorization_remains(self):
        helper = (ROOT / "scripts" / "maintenance_helpers.py").read_text(encoding="utf-8")
        gate = (ROOT / "scripts" / "pre_publish_gate.py").read_text(encoding="utf-8")
        logo = (ROOT / ".github" / "workflows" / "playlist-logo-localization.yml").read_text(encoding="utf-8")
        for source in (helper, gate, logo):
            self.assertNotIn("OWNER_MIGRATION_AUTHORIZED", source)
            self.assertNotIn("OWNER_MIGRATION_APPROVALS", source)
            self.assertNotIn("owner-requested-iptv-migration.json", source)
        self.assertNotIn("authorized_backup_migration_target", gate)
        self.assertIn("No automatic migration, promotion, regrouping or renumbering", gate)

    def test_owner_curated_playlist_contract_is_documented(self):
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertIn("IPTV-Playlist.m3u is owner-curated", workflow)
        self.assertIn("no structural IPTV mutation, queue", workflow)
        self.assertNotIn("renumber_active_channels.py IPTV-Playlist.m3u", workflow)
        self.assertNotIn("migrate_owner_requested_main_queues.py", workflow)


if __name__ == "__main__":
    unittest.main()
