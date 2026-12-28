"""Final suite check: committed playlists are byte-identical to their pre-run digests.

Digests are captured when playlist_guard is imported, during test collection,
before any test body runs. This module sorts last, so its assertions also
cover writes made by the rest of the suite.
"""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import playlist_guard  # noqa: E402


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CommittedPlaylistIntegrityTests(unittest.TestCase):
    def test_guard_is_installed_and_snapshot_was_taken(self):
        self.assertTrue(playlist_guard.INSTALLED)
        self.assertEqual(set(playlist_guard.SNAPSHOT), set(playlist_guard.PROTECTED_NAMES))

    def test_committed_playlists_are_byte_identical_to_pre_run_digests(self):
        for name, expected in playlist_guard.SNAPSHOT.items():
            with self.subTest(playlist=name):
                self.assertEqual(sha256(playlist_guard.REPO_ROOT / name), expected)

    def test_write_to_committed_playlist_is_refused_immediately(self):
        target = playlist_guard.REPO_ROOT / "International-Playlist.m3u"
        before = sha256(target)
        with self.assertRaises(PermissionError):
            open(target, "a", encoding="utf-8")
        with self.assertRaises(PermissionError):
            target.write_text("corrupt", encoding="utf-8")
        self.assertEqual(sha256(target), before)

    def test_temporary_writes_are_still_allowed(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "International-Playlist.m3u")
            path.write_text("#EXTM3U\n", encoding="utf-8")
            self.assertEqual(path.read_text(encoding="utf-8"), "#EXTM3U\n")


if __name__ == "__main__":
    unittest.main()
