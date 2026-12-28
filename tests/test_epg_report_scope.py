import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import hashlib
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_report_freshness

class EPGReportScopeTests(unittest.TestCase):
    def test_validator_tracks_primary_playlist_only(self):
        self.assertEqual(validate_report_freshness.PLAYLIST_NAMES, ("IPTV-Playlist.m3u",))

    def test_epg_reports_require_only_primary_playlist_fingerprint(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "IPTV-Playlist.m3u"
            playlist.write_text("#EXTM3U\n", encoding="utf-8")
            digest = hashlib.sha256(playlist.read_bytes()).hexdigest()
            reports = root / "reports"
            reports.mkdir()
            timestamp = "2026-12-10T07:00:00+00:00"
            fingerprint = f"- IPTV-Playlist.m3u SHA-256: **{digest}**\n"
            report = f"Generated: **{timestamp}**\n" + fingerprint
            for name in ("epg-coverage.md", "epg-playlist-audit.md", "epg-unmapped-audit.md", "iptv-playlist-epg-priority.md"):
                (reports / name).write_text(report, encoding="utf-8")
            (reports / "epg-publish-freshness.md").write_text(f"Checked: **{timestamp}**\nStatus: **PASS**\n", encoding="utf-8")
            now = datetime(2026, 12, 10, 7, 1, tzinfo=timezone.utc)
            self.assertEqual(validate_report_freshness.check_reports(root, now=now, mode="epg"), [])

if __name__ == "__main__":
    unittest.main()
