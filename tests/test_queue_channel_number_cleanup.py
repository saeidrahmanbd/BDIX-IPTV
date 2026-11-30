import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from strip_queue_channel_numbers import normalize


class QueueNumberCleanupTests(unittest.TestCase):
    def test_only_queue_numbers_are_removed_and_urls_and_primary_numbers_are_immutable(self):
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-name="Active" tvg-chno="17" group-title="Bangladesh",Active\n'
            'https://example.test/active.m3u8\n'
            '#EXTINF:-1 tvg-name="Alt" tvg-chno="901" group-title="Backup",Alt\n'
            'https://example.test/alt.m3u8\n'
            '#EXTINF:-1 tvg-name="Review item" tvg-chno="902" group-title="Review",Review item\n'
            'https://example.test/review.m3u8\n'
            '#EXTINF:-1 tvg-name="Candidate" tvg-chno="903" group-title="New Channels",Candidate\n'
            'https://example.test/candidate.m3u8\n'
        )
        result, changed = normalize(source)
        self.assertEqual(changed, 3)
        self.assertIn('tvg-chno="17" group-title="Bangladesh"', result)
        self.assertNotIn('tvg-chno="901"', result)
        self.assertNotIn('tvg-chno="902"', result)
        self.assertNotIn('tvg-chno="903"', result)
        self.assertEqual(
            [line for line in source.splitlines() if line.startswith(("http://", "https://"))],
            [line for line in result.splitlines() if line.startswith(("http://", "https://"))],
        )
        self.assertLess(result.index('tvg-name="Active"'), result.index('tvg-name="Alt"'))
        self.assertLess(result.index('tvg-name="Alt"'), result.index('tvg-name="Review item"'))

    def test_is_idempotent(self):
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-name="Alt" tvg-chno="901" group-title="Backup",Alt\n'
            'https://example.test/alt.m3u8\n'
        )
        once, changed = normalize(source)
        twice, changed_again = normalize(once)
        self.assertEqual(changed, 1)
        self.assertEqual(changed_again, 0)
        self.assertEqual(twice, once)


if __name__ == "__main__":
    unittest.main()
