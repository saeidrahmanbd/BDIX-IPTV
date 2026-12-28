import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import hashlib
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from external_epg_scheduler import (
    COVERAGE_REPORTS,
    FRESHNESS_REPORT,
    PLAYLIST,
    publication_is_fresh,
    recovery_dispatches_today,
)


class ExternalEPGSchedulerTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 13, 2, 0, tzinfo=timezone.utc)
        playlist = "#EXTM3U\n#EXTINF:-1 tvg-id=\"sample.bd\",Sample\nhttps://example.invalid/live.m3u8\n"
        fingerprint = hashlib.sha256(playlist.encode("utf-8")).hexdigest()
        stamp = (self.now - timedelta(minutes=10)).isoformat()
        self.files = {PLAYLIST: playlist}
        for path in COVERAGE_REPORTS:
            self.files[path] = (
                f"Generated: **{stamp}**\n"
                f"- IPTV-Playlist.m3u SHA-256: **{fingerprint}**\n"
            )
        self.files[FRESHNESS_REPORT] = f"Checked: **{stamp}**\nStatus: **PASS**\n"

    def fetch_text(self, path):
        return self.files[path]

    def fetch_json(self, path):
        self.assertEqual(path, "contents/epg/epg.xml?ref=main")
        return {"size": 1024}

    def test_current_iptv_only_publication_is_fresh(self):
        self.assertTrue(publication_is_fresh(self.fetch_text, self.fetch_json, self.now))

    def test_playlist_fingerprint_mismatch_requires_recovery(self):
        self.files["reports/epg-playlist-audit.md"] = self.files[
            "reports/epg-playlist-audit.md"
        ].replace("IPTV-Playlist.m3u SHA-256", "Wrong-Playlist.m3u SHA-256")
        self.assertFalse(publication_is_fresh(self.fetch_text, self.fetch_json, self.now))

    def test_stale_freshness_report_requires_recovery(self):
        old = (self.now - timedelta(hours=9)).isoformat()
        self.files[FRESHNESS_REPORT] = f"Checked: **{old}**\nStatus: **PASS**\n"
        self.assertFalse(publication_is_fresh(self.fetch_text, self.fetch_json, self.now))

    def test_failed_freshness_status_requires_recovery(self):
        self.files[FRESHNESS_REPORT] = self.files[FRESHNESS_REPORT].replace("PASS", "FAIL")
        self.assertFalse(publication_is_fresh(self.fetch_text, self.fetch_json, self.now))

    def test_watchdog_retry_budget_counts_only_bangladesh_date(self):
        runs = [
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery",
             "created_at": "2026-12-12T16:00:00Z"},
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery",
             "created_at": "2026-12-13T01:00:00Z"},
            {"event": "workflow_dispatch", "display_title": "Manual run",
             "created_at": "2026-12-13T01:10:00Z"},
        ]
        today = self.now.astimezone(ZoneInfo("Asia/Dhaka")).date()
        self.assertEqual(recovery_dispatches_today(runs, today), 1)


if __name__ == "__main__":
    unittest.main()
