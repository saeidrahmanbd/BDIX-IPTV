"""Regression tests for active IPTV ordering and contiguous channel numbering."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from renumber_active_channels import attrs, parse_records, stream_url, REVIEW_GROUPS, normalize_playlist_text, fill_missing_primary_numbers_preserving_order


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

    def test_numeric_leading_names_sort_before_alphabetic_names(self):
        sample = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="one" tvg-name="One Paschima" group-title="Indian Music",One Paschima\n'
            'https://stream.example/one.m3u8\n'
            '#EXTINF:-1 tvg-id="seven" tvg-name="7S Music" group-title="Indian Music",7S Music\n'
            'https://stream.example/seven.m3u8\n'
            '#EXTINF:-1 tvg-id="eight" tvg-name="8XM" group-title="Pakistani",8XM\n'
            'https://stream.example/eight.m3u8\n'
            '#EXTINF:-1 tvg-id="alpha" tvg-name="A Plus" group-title="Pakistani",A Plus\n'
            'https://stream.example/alpha.m3u8\n'
        )
        updated, _ = normalize_playlist_text(sample)
        self.assertLess(updated.index(",7S Music"), updated.index(",One Paschima"))
        self.assertLess(updated.index(",8XM"), updated.index(",A Plus"))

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

    def test_blank_primary_numbers_are_filled_without_changing_existing_numbers_or_urls(self):
        sample = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="a.bd" tvg-name="A" tvg-chno="8" group-title="Bangladesh",A\n'
            'https://stream.example/a.m3u8\n'
            '#EXTINF:-1 tvg-id="b.in" tvg-name="B" group-title="Indian Movies",B\n'
            'https://stream.example/b.m3u8\n'
            '#EXTINF:-1 tvg-id="q.bd" tvg-name="Queue" group-title="Backup",Queue\n'
            'https://stream.example/q.m3u8\n'
            '#EXTINF:-1 tvg-id="r.bd" tvg-name="Review" group-title="Review",Review\n'
            'https://stream.example/r.m3u8\n'
        )
        updated, assigned = fill_missing_primary_numbers_preserving_order(sample)
        self.assertEqual(assigned, 1)
        _, records = parse_records(updated)
        by_name = {attrs(record[0]).get("tvg-name"): attrs(record[0]) for record in records}
        self.assertEqual(by_name["A"]["tvg-chno"], "8")
        self.assertEqual(by_name["B"]["tvg-chno"], "9")
        self.assertNotIn("tvg-chno", by_name["Queue"])
        self.assertNotIn("tvg-chno", by_name["Review"])
        self.assertEqual(
            [line for line in sample.splitlines() if line.startswith("http")],
            [line for line in updated.splitlines() if line.startswith("http")],
        )

    def test_fill_missing_numbers_preserves_legacy_numbered_backup_rows(self):
        sample = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="a.bd" tvg-name="A" tvg-chno="8" group-title="Bangladesh",A\n'
            'https://stream.example/a.m3u8\n'
            '#EXTINF:-1 tvg-id="backup.bd" tvg-name="Legacy Backup" tvg-chno="1120" group-title="Backup",Legacy Backup\n'
            'https://stream.example/backup.m3u8\n'
            '#EXTINF:-1 tvg-id="queue.bd" tvg-name="Unnumbered Queue" group-title="New Backups",Unnumbered Queue\n'
            'https://stream.example/queue.m3u8\n'
            '#EXTINF:-1 tvg-id="b.bd" tvg-name="B" group-title="Indian Movies",B\n'
            'https://stream.example/b.m3u8\n'
        )
        updated, assigned = fill_missing_primary_numbers_preserving_order(sample)
        self.assertEqual(assigned, 1)
        _, records = parse_records(updated)
        by_name = {attrs(record[0]).get("tvg-name"): attrs(record[0]) for record in records}
        self.assertEqual(by_name["Legacy Backup"]["tvg-chno"], "1120")
        self.assertNotIn("tvg-chno", by_name["Unnumbered Queue"])
        self.assertEqual(by_name["B"]["tvg-chno"], "9")

    def test_current_playlist_keeps_unique_owner_numbers_without_rewriting_metadata(self):
        current = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        _, records = parse_records(current)
        active = [
            record for record in records
            if attrs(record[0]).get("group-title", "").strip() not in REVIEW_GROUPS
        ]
        raw_numbers = [attrs(record[0]).get("tvg-chno", "").strip() for record in active]
        self.assertGreater(len(active), 0)
        self.assertTrue(all(number.isdigit() and int(number) > 0 for number in raw_numbers))
        numbers = [int(number) for number in raw_numbers]
        self.assertEqual(len(numbers), len(set(numbers)))
        queues = [record for record in records if attrs(record[0]).get("group-title", "").strip() in REVIEW_GROUPS]
        # Three historical Backup rows still have owner-assigned numbers. Do not
        # silently strip or rewrite them; every other queue row must be unnumbered.
        allowed = {
            (
                "BTV National",
                "https://drk6xq0vhn.gpcdn.net/hls/btv_ctg_720/index.m3u8",
                "1082",
            ),
            (
                "Sananda TV",
                "http://live-stream.amarbanglatv.in:8080/hls/sanandatv/index.m3u8",
                "1120",
            ),
            (
                "Sananda TV",
                "http://115.187.41.216:8080/sanandatv.ts",
                "90",
            ),
        }
        observed = set()
        for record in queues:
            metadata = attrs(record[0])
            number = metadata.get("tvg-chno", "").strip()
            if number:
                self.assertEqual(metadata.get("group-title"), "Backup")
                observed.add((
                    metadata.get("tvg-name", ""),
                    stream_url(record),
                    number,
                ))
        self.assertEqual(observed, allowed)
        # Existing owner-assigned numbers need not be globally contiguous; only
        # blank primary numbers are appended, while all existing numbers remain fixed.

    def test_operation_is_idempotent(self):
        updated, _ = normalize_playlist_text(self.sample)
        again, count = normalize_playlist_text(updated)
        self.assertEqual(again, updated)
        self.assertEqual(count, 3)


if __name__ == "__main__":
    unittest.main()
