"""Permanent filesystem safety for organizer tests.

Two mechanisms, both process-wide:

1. An audit hook refuses any write-intent open/rename/replace/remove/truncate
   that resolves to a committed production playlist. The attempt fails
   immediately with PermissionError; nothing is written.
2. SHA-256 digests of the committed playlists are captured at import time,
   which happens during test collection, before any test body runs.
   test_zz_committed_playlist_integrity compares them after the suite.

Destructive organizer tests must subclass IsolatedPlaylistTestCase, which
points the organizer at a temporary directory for the whole test.
"""
import hashlib
import os
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PROTECTED_NAMES = ("International-Playlist.m3u", "IPTV-Playlist.m3u")
PROTECTED_PATHS = frozenset(os.path.realpath(REPO_ROOT / name) for name in PROTECTED_NAMES)
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND


class ProtectedPlaylistWrite(PermissionError):
    pass


def _resolve(value, dir_fd=None):
    if isinstance(value, bytes):
        value = os.fsdecode(value)
    if isinstance(value, (str, os.PathLike)):
        text = os.fspath(value)
        if dir_fd is not None and not os.path.isabs(text):
            # Relative to a directory fd (e.g. shutil.rmtree): resolve the fd's
            # real directory instead of the process working directory.
            base = os.readlink(f"/proc/self/fd/{dir_fd}")
            text = os.path.join(base, text)
        return os.path.realpath(text)
    return None


def is_protected(path, dir_fd=None):
    resolved = _resolve(path, dir_fd)
    return resolved in PROTECTED_PATHS if resolved else False


def _write_intent(mode, flags):
    if isinstance(mode, str) and any(ch in mode for ch in "wax+"):
        return True
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def _audit(event, args):
    if event == "open" and len(args) >= 3:
        path, mode, flags = args[0], args[1], args[2]
        if _write_intent(mode, flags) and is_protected(path):
            raise ProtectedPlaylistWrite(f"refused write to protected production playlist: {path!r}")
    elif event in ("os.rename", "os.replace") and args:
        if any(is_protected(arg) for arg in args[:2]):
            raise ProtectedPlaylistWrite(f"refused {event} involving a protected production playlist")
    elif event in ("os.remove", "os.unlink") and args:
        dir_fd = args[1] if len(args) > 1 else None
        if is_protected(args[0], dir_fd if isinstance(dir_fd, int) else None):
            raise ProtectedPlaylistWrite(f"refused {event} of a protected production playlist")
    elif event == "os.truncate" and args:
        if is_protected(args[0]):
            raise ProtectedPlaylistWrite(f"refused {event} of a protected production playlist")


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _install():
    if not getattr(sys, "_bdix_playlist_guard_installed", False):
        sys.addaudithook(_audit)
        sys._bdix_playlist_guard_installed = True


_install()
INSTALLED = True
SNAPSHOT = {name: _sha256(REPO_ROOT / name) for name in PROTECTED_NAMES if (REPO_ROOT / name).is_file()}


class IsolatedPlaylistTestCase(unittest.TestCase):
    """Runs each test with the organizer pointed at a private temp directory."""

    def setUp(self):
        import reorganize_international_playlist as organizer

        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self._old = (organizer.PLAYLIST, organizer.MASTER_PLAYLIST)
        organizer.PLAYLIST = self.dir / "International-Playlist.m3u"
        organizer.MASTER_PLAYLIST = self.dir / "IPTV-Playlist.m3u"
        self.assertFalse(is_protected(organizer.PLAYLIST))
        self.assertFalse(is_protected(organizer.MASTER_PLAYLIST))
        organizer.MASTER_PLAYLIST.write_text("#EXTM3U\n", encoding="utf-8")

    def tearDown(self):
        import reorganize_international_playlist as organizer

        organizer.PLAYLIST, organizer.MASTER_PLAYLIST = self._old
        self.tmp.cleanup()
