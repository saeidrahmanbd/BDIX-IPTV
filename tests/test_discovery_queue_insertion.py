"""Regression tests for append-only IPTV discovery queue placement.

Group labels must match the permanent Playlist Studio registry exactly.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import discover_bd_in_new_queues as discovery


REGISTRY = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International",
    "Documentaries", "Kids", "Religious", "Backup", "New Channels",
    "New Backups", "Review",
]


def row(name, group, url):
    return [f'#EXTINF:-1 tvg-name="{name}" group-title="{group}",{name}', url]


def groups(lines):
    result = []
    for line in lines:
        if line.startswith("#EXTINF:"):
            group = discovery.attrs(line).get("group-title", "").strip()
            if not result or result[-1] != group:
                result.append(group)
    return result


class DiscoveryQueueInsertionTests(unittest.TestCase):
    def test_new_queues_are_inserted_before_review_without_splitting_it(self):
        original = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(REGISTRY),
            *row("Bangla One", "Bangladesh", "https://example.org/bd.m3u8"),
            *row("Backup One", "Backup", "https://example.org/backup.m3u8"),
            *row("Review One", "Review", "https://example.org/review.m3u8"),
            *row("Review Two", "Review", "https://example.org/review2.m3u8"),
        ]
        with_channels = discovery.insert_queue_rows(
            original, "New Channels",
            row("New Candidate", "New Channels", "https://example.org/new.m3u8"),
            REGISTRY,
        )
        final = discovery.insert_queue_rows(
            with_channels, "New Backups",
            row("New Alternate", "New Backups", "https://example.org/alternate.m3u8"),
            REGISTRY,
        )
        self.assertEqual(groups(final), ["Bangladesh", "Backup", "New Channels", "New Backups", "Review"])
        self.assertEqual(
            [line for line in final if "Review One" in line or "Review Two" in line],
            [line for line in original if "Review One" in line or "Review Two" in line],
        )
        self.assertEqual(final[-4:], original[-4:])

    def test_existing_queue_group_is_extended_in_place(self):
        original = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(REGISTRY),
            *row("Existing Candidate", "New Channels", "https://example.org/old.m3u8"),
            *row("Review One", "Review", "https://example.org/review.m3u8"),
        ]
        addition = row("Another Candidate", "New Channels", "https://example.org/new.m3u8")
        final = discovery.insert_queue_rows(original, "New Channels", addition, REGISTRY)
        self.assertEqual(groups(final), ["New Channels", "Review"])
        self.assertEqual(final[-6:], original[-4:-2] + addition + original[-2:])

    def test_existing_split_review_group_fails_closed(self):
        original = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(REGISTRY),
            *row("Review One", "Review", "https://example.org/review.m3u8"),
            *row("Backup One", "Backup", "https://example.org/backup.m3u8"),
            *row("Review Two", "Review", "https://example.org/review2.m3u8"),
        ]
        with self.assertRaisesRegex(SystemExit, "before discovery"):
            discovery.insert_queue_rows(
                original, "New Channels",
                row("New Candidate", "New Channels", "https://example.org/new.m3u8"),
                REGISTRY,
            )

    def test_case_variant_existing_review_rows_fail_closed(self):
        original = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(REGISTRY),
            *row("Review One", "Review", "https://example.org/review.m3u8"),
            *row("Review Variant", "review", "https://example.org/review-variant.m3u8"),
            *row("Review Two", "Review", "https://example.org/review2.m3u8"),
        ]
        with self.assertRaisesRegex(SystemExit, "unregistered group .review."):
            discovery.insert_queue_rows(
                original, "New Channels",
                row("New Candidate", "New Channels", "https://example.org/new.m3u8"),
                REGISTRY,
            )

    def test_case_variant_new_queue_label_is_rejected(self):
        original = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(REGISTRY),
            *row("Review One", "Review", "https://example.org/review.m3u8"),
        ]
        with self.assertRaisesRegex(SystemExit, "targets 'new channels'"):
            discovery.insert_queue_rows(
                original, "New Channels",
                row("New Candidate", "new channels", "https://example.org/new.m3u8"),
                REGISTRY,
            )
