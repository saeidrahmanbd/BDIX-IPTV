import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from remove_exact_duplicate_backup_streams import cleanup


class ExactDuplicateBackupCleanupTests(unittest.TestCase):
    def test_removes_only_same_url_same_id_backup_copy(self):
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="dd.rajasthan" tvg-name="DD Rajasthan" group-title="Indian Entertainment",DD Rajasthan\n'
            'https://example.test/ddrajasthan.m3u8\n'
            '#EXTINF:-1 tvg-id="dd.rajasthan" tvg-name="DD Rajasthan" group-title="Backup",DD Rajasthan\n'
            'https://example.test/ddrajasthan.m3u8\n'
            '#EXTINF:-1 tvg-id="dd.rajasthan" tvg-name="DD Rajasthan" group-title="Backup",DD Rajasthan alternate\n'
            'https://backup.example.test/ddrajasthan.m3u8\n'
            '#EXTINF:-1 tvg-id="different.id" tvg-name="Different identity" group-title="Backup",Different identity\n'
            'https://example.test/ddrajasthan.m3u8\n'
        )
        result, removed = cleanup(source)
        self.assertEqual(removed, ["DD Rajasthan"])
        self.assertEqual(result.count("https://example.test/ddrajasthan.m3u8"), 2)
        self.assertIn('group-title="Backup",DD Rajasthan alternate', result)
        self.assertIn('tvg-id="different.id"', result)
        self.assertEqual(
            {line for line in source.splitlines() if line.startswith(("http://", "https://"))},
            {line for line in result.splitlines() if line.startswith(("http://", "https://"))},
        )

    def test_cleanup_is_idempotent(self):
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="same.id" tvg-name="Primary" group-title="Bangladesh",Primary\n'
            'https://example.test/same.m3u8\n'
            '#EXTINF:-1 tvg-id="same.id" tvg-name="Backup" group-title="Backup",Backup\n'
            'https://example.test/same.m3u8\n'
        )
        once, removed = cleanup(source)
        twice, removed_again = cleanup(once)
        self.assertEqual(removed, ["Backup"])
        self.assertEqual(removed_again, [])
        self.assertEqual(twice, once)


if __name__ == "__main__":
    unittest.main()
