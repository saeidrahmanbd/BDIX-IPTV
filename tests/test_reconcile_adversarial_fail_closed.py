import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import reorganize_international_playlist as organizer  # noqa: E402

HEADER = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(organizer.group_order_policy.load_order()) + "\n"


def entry(name, group, url, extra=""):
    return f'#EXTINF:-1 tvg-id="{name}.xx" tvg-name="{name}" {extra}group-title="{group}",{name}\n{url}\n'


def five_belarus(group="International"):
    return "".join(
        entry(f"Belarus Music {i}", group, f"http://by.example/{i}.m3u8", 'tvg-country="BY" tvg-content="Music" ')
        for i in range(1, 6)
    )


class IsolatedPlaylistTestCase(unittest.TestCase):
    # Every test writes only inside a temp dir; the real repo playlist is never touched.
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.old_playlist = organizer.PLAYLIST
        self.old_master = organizer.MASTER_PLAYLIST
        organizer.PLAYLIST = self.dir / "International-Playlist.m3u"
        organizer.MASTER_PLAYLIST = self.dir / "IPTV-Playlist.m3u"
        organizer.MASTER_PLAYLIST.write_text("#EXTM3U\n", encoding="utf-8")

    def tearDown(self):
        organizer.PLAYLIST = self.old_playlist
        organizer.MASTER_PLAYLIST = self.old_master
        self.tmp.cleanup()


class BaselineFailClosedTests(IsolatedPlaylistTestCase):

    def write(self, name, text):
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_missing_baseline_refuses(self):
        with self.assertRaises(SystemExit):
            organizer.load_protection_baseline(str(self.dir / "absent.m3u"), "X")

    def test_empty_baseline_refuses(self):
        path = self.write("empty.m3u", "")
        with self.assertRaises(SystemExit):
            organizer.load_protection_baseline(str(path), "X")

    def test_invalid_baseline_without_extm3u_refuses(self):
        path = self.write("bad.m3u", "not a playlist\n" + entry("A", "International", "http://a/1"))
        with self.assertRaises(SystemExit):
            organizer.load_protection_baseline(str(path), "X")

    def test_baseline_without_entries_refuses_when_required(self):
        path = self.write("noentries.m3u", HEADER)
        with self.assertRaises(SystemExit):
            organizer.load_protection_baseline(str(path), "X")

    def test_baseline_that_is_the_active_playlist_refuses(self):
        organizer.PLAYLIST.write_text(HEADER + entry("A", "International", "http://a/1"), encoding="utf-8")
        with self.assertRaises(SystemExit):
            organizer.load_protection_baseline(str(organizer.PLAYLIST), "X")

    def test_country_groups_without_env_refuses(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop(organizer.RECONCILE_BASELINE_ENV, None)
            with self.assertRaises(SystemExit) as ctx:
                organizer.resolve_country_groups_protection()
        self.assertIn("No playlist was written", str(ctx.exception))

    def test_reconcile_without_baseline_text_refuses_and_writes_nothing(self):
        organizer.PLAYLIST.write_text(HEADER + five_belarus(), encoding="utf-8")
        before = organizer.PLAYLIST.read_bytes()
        with self.assertRaises(SystemExit):
            organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=None)
        self.assertEqual(organizer.PLAYLIST.read_bytes(), before)


class ProtectionPolicyTests(IsolatedPlaylistTestCase):
    def test_committed_primary_is_not_treated_as_backup_candidate(self):
        text = HEADER + entry("Albania Movie 1", "International", "http://al/1")
        self.assertEqual(organizer.existing_primary_stream_keys(text), {organizer.stream_url_key("http://al/1")})
        self.assertEqual(organizer.existing_backup_stream_keys(text), set())

    def test_committed_backup_is_listed_only_as_backup(self):
        text = HEADER + entry("Albania Movie 1", "Backup", "http://al/b")
        self.assertEqual(organizer.existing_backup_stream_keys(text), {organizer.stream_url_key("http://al/b")})
        self.assertEqual(organizer.existing_primary_stream_keys(text), set())

    def test_review_and_adult_are_excluded_from_primary_protection(self):
        text = HEADER + entry("R", "Review", "http://r/1") + entry("X", "Adult", "http://x/1")
        self.assertEqual(organizer.existing_primary_stream_keys(text), set())

    def test_repeated_country_reconciliation_is_stable(self):
        organizer.PLAYLIST.write_text(HEADER + five_belarus(), encoding="utf-8")
        baseline = organizer.PLAYLIST.read_text(encoding="utf-8")
        organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=baseline)
        first = organizer.PLAYLIST.read_text(encoding="utf-8")
        organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=first)
        second = organizer.PLAYLIST.read_text(encoding="utf-8")
        self.assertEqual(first, second)
        self.assertEqual(second.count('group-title="Belarus"'), 5)


if __name__ == "__main__":
    unittest.main()
