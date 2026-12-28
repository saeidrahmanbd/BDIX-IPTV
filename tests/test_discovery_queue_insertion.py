"""Regression tests for append-only IPTV discovery queue placement.

Group labels must match the permanent Playlist Studio registry exactly.
"""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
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
    def test_bangladesh_religious_genre_requires_positive_islamic_identity(self):
        attrs = {"tvg-country": "BD", "tvg-genre": "Religious"}
        result, reason = discovery.evaluate("Bangladesh", attrs, "Islamic Bangla Channel", "https://example.org/live.m3u8")
        self.assertIsNotNone(result, reason)
        result, reason = discovery.evaluate("Bangladesh", attrs, "Christian Faith Channel", "https://example.org/live.m3u8")
        self.assertIsNone(result)
        self.assertIn("non-Islamic", reason)

    def test_india_and_pakistan_reject_news(self):
        for country, code in (("India", "IN"), ("Pakistan", "PK")):
            with self.subTest(country=country):
                result, reason = discovery.evaluate(country, {"tvg-country": code, "tvg-genre": "News"}, f"{country} News", "https://example.org/live.m3u8")
                self.assertIsNone(result)
                self.assertIn("news", reason.lower())

    def test_india_and_pakistan_accept_only_the_three_allowed_genres(self):
        cases = (("India", "IN", "Movies"), ("India", "IN", "Music"), ("India", "IN", "Entertainment"), ("Pakistan", "PK", "Movies"), ("Pakistan", "PK", "Music"), ("Pakistan", "PK", "Entertainment"))
        for country, code, genre in cases:
            with self.subTest(country=country, genre=genre):
                result, reason = discovery.evaluate(country, {"tvg-country": code, "tvg-genre": genre}, f"{genre} Channel", "https://example.org/live.m3u8")
                self.assertIsNotNone(result, reason)

    def test_other_country_is_not_eligible_from_south_asia_feed(self):
        result, reason = discovery.evaluate("South Asia", {"tvg-country": "LK", "tvg-genre": "Movies"}, "Sri Lanka Cinema", "https://example.org/live.m3u8")
        self.assertIsNone(result)
        self.assertIn("country", reason.lower())

