import json
import sys
import tempfile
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

    def test_rejects_missing_permanent_group(self):
        baseline = policy.load_order()
        with self.assertRaises(SystemExit):
            policy.validate_order(baseline[:-1])

    def test_rejects_unapproved_new_group(self):
        with self.assertRaises(SystemExit):
            policy.validate_order(policy.load_order() + ["New Category"])

    def test_rejects_split_group_blocks(self):
        baseline = policy.load_order()
        text = (
            f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
            f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
            f'#EXTINF:-1 group-title="{baseline[0]}",C\nhttps://c.example/live\n'
        )
        with self.assertRaises(SystemExit):
            policy.extract_groups(text)


if __name__ == "__main__":
    unittest.main()
