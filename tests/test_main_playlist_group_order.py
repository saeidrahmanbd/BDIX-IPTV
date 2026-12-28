"""Static regression tests for the owner-defined IPTV category contract."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import ast
import json
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International", "Documentaries",
    "Kids", "Religious", "Backup", "New Channels", "New Backups", "Review",
]


def assigned_list(path, variable):
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    return next(
        ast.literal_eval(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == variable for target in node.targets)
    )


class MainPlaylistGroupOrderTests(unittest.TestCase):
    def test_contract_matches_audit_protection_and_renumbering(self):
        contract = json.loads((ROOT / "config" / "iptv-group-order.json").read_text(encoding="utf-8"))
        self.assertEqual(contract["playlist"], "IPTV-Playlist.m3u")
        self.assertEqual(contract["groups"], EXPECTED)
        for path in ("scripts/audit_playlist.py", "scripts/protect_main_playlist.py", "scripts/renumber_active_channels.py"):
            self.assertEqual(assigned_list(path, "CATEGORY_ORDER"), EXPECTED)

    def test_playlist_registry_and_actual_group_blocks_match_contract(self):
        text = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        registry_line = next(line for line in text.splitlines() if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:"))
        registry = json.loads(registry_line.split(":", 1)[1])
        groups = []
        for line in text.splitlines():
            if not line.startswith("#EXTINF:"):
                continue
            match = re.search(r'group-title="([^"]+)"', line)
            self.assertIsNotNone(match, "Every IPTV entry must have a group-title")
            group = match.group(1)
            if not groups or groups[-1] != group:
                self.assertNotIn(group, groups, f"Split group block: {group}")
                groups.append(group)
        self.assertEqual(registry, EXPECTED)
        self.assertIn("New Channels", registry)
        self.assertIn("New Backups", registry)
        expected_populated = [group for group in EXPECTED if group in set(groups)]
        self.assertEqual(groups, expected_populated)

    def test_maintenance_reconciles_latest_main_before_regression_tests(self):
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        reconcile = workflow.index("      - name: Reconcile latest main before maintenance regression tests")
        normalize = workflow.index("      - name: Normalize IPTV group blocks before maintenance regression tests")
        self.assertLess(reconcile, normalize)
        self.assertIn("git reset --hard FETCH_HEAD", workflow[reconcile:normalize])

    def test_maintenance_defers_international_validation_until_after_queue_migration(self):
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        normalize_step = workflow.index("      - name: Normalize IPTV group blocks before maintenance regression tests")
        tests_step = workflow.index("      - name: Run code-level maintenance and report-freshness tests")
        run_mutations = workflow.index("          run_mutations() {")
        migration = workflow.index("python scripts/reorganize_international_playlist.py --country-groups-only", run_mutations)
        final_validation = workflow.index("python scripts/international_group_order.py", migration)
        self.assertLess(normalize_step, tests_step)
        self.assertIn("python scripts/iptv_group_order.py --normalize", workflow[normalize_step:tests_step])
        self.assertNotIn("python scripts/international_group_order.py", workflow[normalize_step:run_mutations])
        self.assertLess(migration, final_validation)
    def test_discovery_publication_uses_the_canonical_master_contract(self):
        validator = (ROOT / "scripts" / "validate_discovery_run.py").read_text(encoding="utf-8")
        self.assertIn("import iptv_group_order as iptv_group_order", validator)
        self.assertIn("iptv_group_order.validate_text", validator)
        self.assertIn('if p.name == "IPTV-Playlist.m3u":', validator)

    def test_xtream_worker_uses_the_same_group_order(self):
        worker = (ROOT / "xtream-main" / "worker.js").read_text(encoding="utf-8")
        match = re.search(r"const CATEGORY_ORDER = (\[[^;]+\]);", worker)
        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), EXPECTED)

    def test_audit_blocks_registry_or_group_block_order_violations(self):
        source = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn('raise SystemExit("Permanent IPTV group registry violation:', source)
        self.assertIn('raise SystemExit("Permanent IPTV group block-order violation:', source)


if __name__ == "__main__":
    unittest.main()
