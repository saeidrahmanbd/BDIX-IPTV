import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import international_group_order as policy


class InternationalGroupOrderTests(unittest.TestCase):
    def test_permanent_order_is_independent_and_existing_groups_are_prefix(self):
        baseline = policy.load_order()
        self.assertEqual(len(baseline), 60)
        merged = policy.merge_order(set(baseline) | {"New Country"})
        self.assertEqual(merged[:len(baseline)], baseline)
        self.assertEqual(merged[-1], "New Country")

    def test_rejects_reordered_or_renamed_permanent_groups(self):
        baseline = policy.load_order()
        changed = list(baseline)
        changed[0], changed[1] = changed[1], changed[0]
        with self.assertRaises(SystemExit):
            policy.validate_order(changed, [])

    def test_rejects_missing_permanent_group(self):
        baseline = policy.load_order()
        with self.assertRaises(SystemExit):
            policy.validate_order(baseline[1:], [])

    def test_accepts_existing_registry_with_appended_new_groups(self):
        baseline = policy.load_order()
        registry = baseline + ["Newly Approved Country"]
        present = [baseline[0], baseline[3], "Newly Approved Country"]
        self.assertTrue(policy.validate_order(registry, present))


if __name__ == "__main__":
    unittest.main()
