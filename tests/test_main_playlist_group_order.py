"""Static regression tests for the owner-defined IPTV category contract."""
import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International",
    "Documentaries", "Kids", "Religious", "Backup", "New Channels",
    "New Backups", "Review",
]


class MainPlaylistGroupOrderTests(unittest.TestCase):
    def test_audit_registry_matches_exact_owner_contract(self):
        tree = ast.parse((ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8"))
        value = next(
            ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "CATEGORY_ORDER" for target in node.targets)
        )
        self.assertEqual(value, EXPECTED)

    def test_audit_blocks_registry_or_group_block_order_violations(self):
        source = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn('raise SystemExit("Permanent IPTV group registry violation:', source)
        self.assertIn('raise SystemExit("Permanent IPTV group block-order violation:', source)


if __name__ == "__main__":
    unittest.main()
