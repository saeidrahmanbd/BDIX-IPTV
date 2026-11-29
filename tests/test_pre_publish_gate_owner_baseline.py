import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import pre_publish_gate as gate

class PrePublishGateOwnerBaselineTests(unittest.TestCase):
    def row(self, name, url, group="Indian Entertainment", channel_id="shared.in"):
        return ("#EXTINF:-1", {"tvg-name": name, "tvg-id": channel_id, "group-title": group}, url)

    def test_preexisting_duplicate_primary_identity_is_warning_not_new_blocker(self):
        baseline = [self.row("Channel A", "https://a.example/live"), self.row("Channel B", "https://b.example/live")]
        current = [self.row("Channel A HD", "https://a.example/live"), self.row("Channel B", "https://b.example/live")]
        new, preserved, duplicates = gate.primary_identity_conflict_delta(current, baseline)
        self.assertEqual(new, {})
        self.assertIn("shared.in", preserved)
        self.assertIn("shared.in", duplicates)

    def test_new_duplicate_primary_identity_is_blocked(self):
        baseline = [self.row("Channel A", "https://a.example/live", channel_id="a.in")]
        current = baseline + [self.row("Channel B", "https://b.example/live", channel_id="a.in")]
        new, preserved, duplicates = gate.primary_identity_conflict_delta(current, baseline)
        self.assertIn("a.in", new)
        self.assertEqual(preserved, {})
        self.assertIn("a.in", duplicates)

    def test_review_and_backup_rows_do_not_create_primary_identity_conflicts(self):
        baseline = [self.row("Channel A", "https://a.example/live", group="Review", channel_id="a.in")]
        current = baseline + [self.row("Channel B", "https://b.example/live", group="Backup", channel_id="a.in")]
        new, preserved, duplicates = gate.primary_identity_conflict_delta(current, baseline)
        self.assertEqual((new, preserved, duplicates), ({}, {}, {}))

if __name__ == "__main__":
    unittest.main()
