import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pre_publish_gate as gate
from restore_protected_review import (
    AUTHORIZED_BACKUP_MIGRATIONS,
    AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS,
)


def info(name, group):
    return f'#EXTINF:-1 tvg-name="{name}" group-title="{group}",{name}'


class PrePublishGateAuthorizedQueueMigrationTests(unittest.TestCase):
    def test_exact_review_to_primary_migration_is_allowed(self):
        url, source_group, target_group = AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS["tvoneuk"]
        self.assertEqual(
            gate.authorized_protected_queue_promotion(
                info("TV One UK", target_group), url, source_group
            ),
            True,
        )

    def test_review_to_primary_wrong_url_is_blocked(self):
        _, source_group, target_group = AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS["tvoneuk"]
        self.assertFalse(
            gate.authorized_protected_queue_promotion(
                info("TV One UK", target_group), "https://wrong.example/live.m3u8", source_group
            )
        )

    def test_exact_backup_to_primary_migration_is_allowed(self):
        url, target_group = AUTHORIZED_BACKUP_MIGRATIONS["7xpunjabi"]
        self.assertTrue(
            gate.authorized_protected_queue_promotion(
                info("7X Punjabi", target_group), url, "Backup"
            )
        )

    def test_backup_migration_with_wrong_source_queue_is_blocked(self):
        url, target_group = AUTHORIZED_BACKUP_MIGRATIONS["7xpunjabi"]
        self.assertFalse(
            gate.authorized_protected_queue_promotion(
                info("7X Punjabi", target_group), url, "Review"
            )
        )

    def test_unapproved_backup_to_primary_migration_is_blocked(self):
        self.assertFalse(
            gate.authorized_protected_queue_promotion(
                info("Unlisted Channel", "Bangladesh"),
                "https://unlisted.example/live.m3u8",
                "Backup",
            )
        )

    def test_discovery_queue_promotion_is_never_allowlisted(self):
        self.assertFalse(
            gate.authorized_protected_queue_promotion(
                info("Unlisted Channel", "Bangladesh"),
                "https://unlisted.example/live.m3u8",
                "New Channels",
            )
        )

    def test_row_still_in_backup_is_not_reported_as_a_promotion(self):
        # A metadata repair may change whether a protected row matches an
        # authorized-removal predicate. Its actual group is still Backup.
        url, _ = AUTHORIZED_BACKUP_MIGRATIONS["7xpunjabi"]
        self.assertFalse(
            gate.is_unapproved_protected_queue_promotion(
                info("7X Punjabi", "Backup"), url, "Backup"
            )
        )

    def test_unapproved_move_to_primary_is_still_blocked(self):
        self.assertTrue(
            gate.is_unapproved_protected_queue_promotion(
                info("Unlisted Channel", "Bangladesh"),
                "https://unlisted.example/live.m3u8",
                "Backup",
            )
        )


if __name__ == "__main__":
    unittest.main()
