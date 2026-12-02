import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import iptv_group_order as policy


class IPTVGroupOrderTests(unittest.TestCase):
    def test_current_playlist_matches_its_own_permanent_contract(self):
        self.assertEqual(len(policy.load_order()), 15)
        self.assertTrue(policy.validate_playlist())

    def test_rejects_reordered_or_renamed_permanent_groups(self):
        baseline = policy.load_order()
        changed = list(baseline)
        changed[6], changed[7] = changed[7], changed[6]
        with self.assertRaises(SystemExit):
            policy.validate_order(changed)

    def test_allows_empty_permanent_groups_without_changing_registry(self):
        baseline = policy.load_order()
        populated = [group for index, group in enumerate(baseline) if index not in {3, 8, 12}]
        self.assertTrue(policy.validate_order(populated))

    def test_rejects_reordered_populated_groups(self):
        baseline = policy.load_order()
        populated = [group for index, group in enumerate(baseline) if index not in {3, 8}]
        changed = list(populated)
        changed[2], changed[3] = changed[3], changed[2]
        with self.assertRaises(SystemExit):
            policy.validate_order(changed)

    def test_rejects_unapproved_new_group(self):
        with self.assertRaises(SystemExit):
            policy.validate_order(policy.load_order() + ["New Category"])

    def test_rejects_split_group_blocks(self):
        baseline = policy.load_order()
        text = (
            f'#PLAYLIST-STUDIO-CATEGORIES:{json.dumps(baseline)}\n'
            f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
            f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
            f'#EXTINF:-1 group-title="{baseline[0]}",C\nhttps://c.example/live\n'
        )
        with self.assertRaises(SystemExit):
            policy.extract_groups(text)

    def test_rejects_registry_title_or_order_change(self):
        baseline = policy.load_order()
        changed = list(baseline)
        changed[0], changed[1] = changed[1], changed[0]
        text = (
            f'#PLAYLIST-STUDIO-CATEGORIES:{json.dumps(changed)}\n'
            + "".join(
                f'#EXTINF:-1 group-title="{group}",{group}\nhttps://example.test/{i}\n'
                for i, group in enumerate(baseline)
            )
        )
        with self.assertRaises(SystemExit):
            policy.validate_text(text)


if __name__ == "__main__":
    unittest.main()
