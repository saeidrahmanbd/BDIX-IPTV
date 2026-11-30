import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pre_publish_gate as gate


def info(name, group):
    return f'#EXTINF:-1 tvg-name="{name}" group-title="{group}",{name}'


class PrePublishGateProtectedQueuePromotionTests(unittest.TestCase):
    def test_backup_row_that_remains_in_backup_is_not_a_promotion(self):
        # A metadata change can make review_state omit a row; its actual
        # group remains authoritative for detecting a promotion.
        self.assertFalse(gate.is_protected_queue_promotion(info("Channel", "Backup")))

    def test_review_row_that_remains_in_review_is_not_a_promotion(self):
        self.assertFalse(gate.is_protected_queue_promotion(info("Channel", "Review")))

    def test_discovery_row_that_remains_in_new_channels_is_not_a_promotion(self):
        self.assertFalse(gate.is_protected_queue_promotion(info("Channel", "New Channels")))

    def test_real_move_to_primary_group_is_a_promotion(self):
        self.assertTrue(gate.is_protected_queue_promotion(info("Channel", "Bangladesh")))

    def test_move_to_unrecognized_non_queue_group_is_still_a_promotion(self):
        self.assertTrue(gate.is_protected_queue_promotion(info("Channel", "Unclassified")))


if __name__ == "__main__":
    unittest.main()
