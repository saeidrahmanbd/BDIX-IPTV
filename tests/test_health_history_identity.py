"""Stale stream-health history must never reattach to, or classify, a live channel identity."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_health_history_identity as audit  # noqa: E402
import international_stream_health as health  # noqa: E402

HISTORY_FILE = "reports/international-stream-health-history.json"
CLASSIFIERS = [
    "scripts/discover_international_channels.py",
    "scripts/classify_international_backups.py",
    "scripts/reorganize_international_playlist.py",
    "scripts/country_verification.py",
    "scripts/international_group_order.py",
    "scripts/validate_international_playlist.py",
    "scripts/discover_bd_in_new_queues.py",
    "scripts/import_iptv_into_international.py",
]


def row(tvg_id, country, name, url):
    return (f'#EXTINF:-1 tvg-id="{tvg_id}" channel-id="{tvg_id}" tvg-country="{country}" '
            f'group-title="Indian Bangla" tvg-name="{name}",{name}\n{url}\n')


class StreamKeyIdentityTests(unittest.TestCase):
    URL = "http://example.test/hls/stream.m3u8"

    def test_identity_key_changes_when_tvg_id_changes(self):
        a = health.stream_key(row("AamarBangla.in", "IN", "Amar Bangla", self.URL).splitlines()[0], self.URL)
        b = health.stream_key(row("amarbangla.bd", "IN", "Amar Bangla", self.URL).splitlines()[0], self.URL)
        self.assertNotEqual(a, b)

    def test_identity_key_changes_when_country_changes(self):
        # The old Bangladesh identity must not share a record with the Indian one.
        india = health.stream_key(row("AamarBangla.in", "IN", "Amar Bangla", self.URL).splitlines()[0], self.URL)
        bangladesh = health.stream_key(row("AamarBangla.in", "BD", "Amar Bangla", self.URL).splitlines()[0], self.URL)
        self.assertNotEqual(india, bangladesh)


class HistoryIsNotAClassificationSourceTests(unittest.TestCase):
    def test_no_classifier_or_discovery_script_reads_the_health_history(self):
        for relative in CLASSIFIERS:
            path = ROOT / relative
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            self.assertNotIn("international-stream-health-history", text, relative)
            self.assertNotIn("stream-health-history", text, relative)

    def test_only_the_health_pipeline_reads_the_history(self):
        readers = set()
        for path in (ROOT / "scripts").glob("*.py"):
            if "international-stream-health-history" in path.read_text(encoding="utf-8", errors="replace"):
                readers.add(path.name)
        self.assertLessEqual(readers, {"international_stream_health.py", "stream_health.py", "audit_health_history_identity.py"})


class AuditTests(unittest.TestCase):
    def test_orphan_records_are_reported_and_live_records_are_not(self):
        live_url = "http://live.test/a.m3u8"
        orphan_url = "http://old.test/b.m3u8"
        playlist = row("AamarBangla.in", "IN", "Amar Bangla", live_url)
        live_key = health.stream_key(playlist.splitlines()[0], live_url)
        orphan_key = health.stream_key(row("amarbangla.bd", "BD", "Amar Bangla", orphan_url).splitlines()[0], orphan_url)
        history = {"entries": {
            live_key: {"tvg_id": "AamarBangla.in", "country": "IN", "name": "Amar Bangla", "removed": False},
            orphan_key: {"tvg_id": "amarbangla.bd", "country": "BD", "name": "Amar Bangla", "removed": False,
                         "last_checked_date": "2026-12-27", "last_status": "ok"},
        }}
        report = audit.audit(history, [playlist])
        self.assertEqual(report["live_rows"], 1)
        self.assertEqual(len(report["orphan_entries"]), 1)
        self.assertEqual(report["orphan_entries"][0]["tvg_id"], "amarbangla.bd")
        self.assertEqual(report["orphan_entries"][0]["country"], "BD")

    def test_conflicting_countries_for_one_live_identity_are_reported(self):
        playlist = (row("AamarBangla.in", "IN", "Amar Bangla", "http://a.test/1.m3u8")
                    + row("AamarBangla.in", "BD", "Amar Bangla", "http://a.test/2.m3u8"))
        report = audit.audit({"entries": {}}, [playlist])
        self.assertEqual(report["live_identity_country_conflicts"], ["aamarbangla.in"])

    def test_clean_identity_has_no_conflicts(self):
        playlist = row("AamarBangla.in", "IN", "Amar Bangla", "http://a.test/1.m3u8")
        report = audit.audit({"entries": {}}, [playlist])
        self.assertEqual(report["live_identity_country_conflicts"], [])

    def test_audit_never_writes_the_history(self):
        path = ROOT / HISTORY_FILE
        before = path.read_bytes()
        audit.audit(json.loads(before), [row("AamarBangla.in", "IN", "Amar Bangla", "http://a.test/1.m3u8")])
        self.assertEqual(path.read_bytes(), before)

    def test_repository_history_has_no_live_amar_bangla_bangladesh_identity(self):
        history = json.loads((ROOT / HISTORY_FILE).read_text(encoding="utf-8"))
        texts = [(ROOT / "International-Playlist.m3u").read_text(encoding="utf-8-sig")]
        report = audit.audit(history, texts)
        self.assertNotIn("amarbangla.bd", report["live_identity_country_conflicts"])
        for orphan in report["orphan_entries"]:
            if orphan["tvg_id"].casefold() == "amarbangla.bd":
                self.assertFalse(
                    any(
                        tvg_id.casefold() == "amarbangla.bd"
                        for tvg_id, _c, _n in (
                            (t, c, n) for _k, t, c, n in audit.live_rows(texts[0])
                        )
                    ),
                    "a live row carries the legacy amarbangla.bd identity",
                )


if __name__ == "__main__":
    unittest.main()
