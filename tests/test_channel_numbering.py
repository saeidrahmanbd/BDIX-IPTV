"""Regression tests for active IPTV ordering and contiguous channel numbering."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from renumber_active_channels import attrs, parse_records, REVIEW_GROUPS, normalize_playlist_text


class ActiveChannelNumberingTests(unittest.TestCase):
    def setUp(self):
        self.sample = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="b" tvg-name="Zeta" tvg-chno="99" group-title="Bangladesh",Zeta\n'
            'https://stream.example/zeta.m3u8\n'
            '#EXTINF:-1 tvg-id="a" tvg-name="Alpha" tvg-chno="12" group-title="Bangladesh",Alpha\n'
            'https://stream.example/alpha.m3u8\n'
            '#EXTINF:-1 tvg-id="q" tvg-name="Queue B" tvg-chno="700" group-title="Backup",Queue B\n'
            'https://stream.example/queue-b.m3u8\n'
            '#EXTINF:-1 tvg-id="n" tvg-name="New B" tvg-chno="701" group-title="New Channels",New B\n'
            'https://stream.example/new-b.m3u8\n'
            '#EXTINF:-1 tvg-id="nb" tvg-name="New Backup B" tvg-chno="702" group-title="New Backups",New Backup B\n'
            'https://stream.example/new-backup-b.m3u8\n'
            '#EXTINF:-1 tvg-id="r" tvg-name="Review Existing" tvg-chno="703" group-title="Review",Review Existing\n'
            'https://stream.example/review-existing.m3u8\n'
            '#EXTINF:-1 tvg-id="rm" tvg-name="Review Missing" group-title="Review",Review Missing\n'
            'https://stream.example/review-missing.m3u8\n'
            '#EXTINF:-1 tvg-id="m" tvg-name="Movie" group-title="Indian Movies",Movie\n'
            'https://stream.example/movie.m3u8\n'
        )

    def test_primary_groups_are_alphabetical_and_numbers_contiguous(self):
        updated, count = normalize_playlist_text(self.sample)
        self.assertEqual(count, 3)
        self.assertIn('tvg-name="Alpha" tvg-chno="1"', updated)
        self.assertIn('tvg-name="Zeta" tvg-chno="2"', updated)
        self.assertIn('tvg-name="Movie" tvg-chno="3"', updated)
        self.assertLess(updated.index(",Alpha"), updated.index(",Zeta"))
        self.assertLess(updated.index(",Zeta"), updated.index(",Movie"))

    def test_review_and_discovery_queues_are_unnumbered(self):
        updated, _ = normalize_playlist_text(self.sample)
        self.assertLess(updated.index(",Queue B"), updated.index(",New B"))
        self.assertLess(updated.index(",New B"), updated.index(",New Backup B"))
        self.assertNotIn('tvg-chno="700"', updated)
        self.assertNotIn('tvg-chno="701"', updated)
        self.assertNotIn('tvg-chno="702"', updated)
        self.assertNotIn('tvg-chno="703"', updated)
        review_missing = next(
            line for line in updated.splitlines()
            if line.startswith("#EXTINF:") and 'tvg-name="Review Missing"' in line
        )
        self.assertNotIn("tvg-chno=", review_missing)

    def test_stream_url_inventory_is_unchanged(self):
        updated, _ = normalize_playlist_text(self.sample)
        before = [line for line in self.sample.splitlines() if line.startswith("http")]
        after = [line for line in updated.splitlines() if line.startswith("http")]
        self.assertEqual(sorted(before), sorted(after))

    def test_current_playlist_keeps_owner_numbers_contiguous_without_rewriting_metadata(self):
        current = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        _, records = parse_records(current)
        active = [
            record for record in records
            if attrs(record[0]).get("group-title", "").strip() not in REVIEW_GROUPS
        ]
        numbers = [int(attrs(record[0]).get("tvg-chno", "0")) for record in active]
        self.assertEqual(numbers, list(range(1, len(active) + 1)))
        self.assertGreater(len(active), 0)
        # The production maintenance workflow is explicitly non-destructive:
        # this test must not re-sort owner-curated rows or rewrite unrelated metadata.

    def test_operation_is_idempotent(self):
        updated, _ = normalize_playlist_text(self.sample)
        again, count = normalize_playlist_text(updated)
        self.assertEqual(again, updated)
        self.assertEqual(count, 3)


if __name__ == "__main__":
    unittest.main()
