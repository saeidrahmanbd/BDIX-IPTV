import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_dashboard as dashboard
from generate_dashboard import (parse, playlist_counts, url_inventory_sha, epg_report_fingerprints_match, epg_audit_headers_ok, prepublish_status, metric, read, timestamp)
from stream_health import stream_url_inventory_sha256


class DashboardFreshnessTests(unittest.TestCase):
    def test_inventory_hash_matches_stream_health_generator(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="A.bd" group-title="Bangladesh",A\n'
            "https://example.invalid/a.m3u8\n"
            '#EXTINF:-1 tvg-id="B.in" group-title="Backup",B\n'
            "http://example.invalid/b.m3u8\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.m3u"
            path.write_text(playlist, encoding="utf-8")
            self.assertEqual(url_inventory_sha(playlist), stream_url_inventory_sha256(path))

    def test_playlist_count_excludes_review_queues_from_active_ids(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="A.bd" group-title="Bangladesh",A\n'
            "https://example.invalid/a.m3u8\n"
            '#EXTINF:-1 tvg-id="A.bd" group-title="Backup",A Backup\n'
            "https://example.invalid/a-backup.m3u8\n"
            '#EXTINF:-1 tvg-id="Q.bd" group-title="New Channels",Queue\n'
            "https://example.invalid/queue.m3u8\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.m3u"
            path.write_text(playlist, encoding="utf-8")
            rows = parse(path)
            self.assertEqual(len(rows), 3)
            self.assertEqual(playlist_counts(path), (3, 1))


    def test_prepublish_status_parses_pass_and_block_reports(self):
        self.assertEqual(prepublish_status("Generated: **2026-11-02T00:00:00Z**\nStatus: **PASS**\n"), "PASS")
        self.assertEqual(prepublish_status("Status: **BLOCK**"), "BLOCK")
        self.assertEqual(prepublish_status("Status: PASS"), "UNKNOWN")
    def test_dashboard_report_reader_handles_existing_and_missing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.md"
            path.write_text("Generated: **2026-11-02T00:00:00Z**\nStatus: **PASS**\n", encoding="utf-8")
            self.assertIn("Status: **PASS**", read(path))
            self.assertIn("2026-11-02T00:00:00Z", timestamp(path))
            missing = Path(directory) / "missing.md"
            self.assertEqual(read(missing), "")
            self.assertEqual(timestamp(missing), "not available")

    def test_dashboard_main_uses_report_reader_and_current_gate_parser(self):
        import inspect
        source = inspect.getsource(dashboard.main)
        self.assertIn("a=read(AUDIT)", source)
        self.assertIn("gate_status=prepublish_status(gate)", source)
        self.assertNotIn("gm.group", source)
    def test_logo_exception_metric_accepts_current_audit_label(self):
        report = "- Logo exceptions requiring repair: **7**\n"
        self.assertEqual(metric(report, "Logo exceptions"), 7)
        self.assertEqual(metric(report, "Duplicate stream URLs"), 0)
    def test_epg_report_uses_only_master_playlist_fingerprint(self):
        with tempfile.TemporaryDirectory() as directory:
            iptv = Path(directory) / "IPTV-Playlist.m3u"
            international = Path(directory) / "International-Playlist.m3u"
            iptv.write_text("#EXTM3U\nA\n", encoding="utf-8")
            international.write_text("#EXTM3U\nC\n", encoding="utf-8")
            paths = [("IPTV-Playlist.m3u", iptv)]
            digest = hashlib.sha256(iptv.read_bytes()).hexdigest()
            report = f"- IPTV-Playlist.m3u SHA-256: **{digest}**"
            self.assertTrue(epg_report_fingerprints_match(report, paths))
            international.write_text("#EXTM3U\nchanged\n", encoding="utf-8")
            self.assertTrue(epg_report_fingerprints_match(report, paths))
            iptv.write_text("#EXTM3U\nchanged\n", encoding="utf-8")
            self.assertFalse(epg_report_fingerprints_match(report, paths))

    def test_epg_audit_requires_only_master_header_ok(self):
        report = (
            "| IPTV-Playlist.m3u | 10 | 5 | OK |\n"
            "| International-Playlist.m3u | 20 | 12 | MISMATCH |\n"
        )
        self.assertTrue(epg_audit_headers_ok(report))
        self.assertFalse(epg_audit_headers_ok(report.replace(
            "IPTV-Playlist.m3u | 10 | 5 | OK",
            "IPTV-Playlist.m3u | 10 | 5 | MISMATCH",
        )))


if __name__ == "__main__":
    unittest.main()
