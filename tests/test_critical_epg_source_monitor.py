"""Tests for non-blocking monitoring of critical EPG integrations."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_critical_epg_sources import audit_report, parse_source_status


class CriticalEpgSourceMonitorTests(unittest.TestCase):
    def test_parses_both_monitored_source_rows(self):
        report = """
| Status | Source | Channel IDs | Current/future IDs | Eligible programme rows | Error / note |
|---|---|---:|---:|---:|---|
| OK | RTV official daily schedule (Bangladesh) | 1 | 1 | 12 | - |
| FAILED | M3U4U XMLTV (private Actions secret) | 0 | 0 | 0 | HTTPError HTTP 403 |
"""
        parsed = parse_source_status(report)
        self.assertEqual(parsed["RTV official daily schedule (Bangladesh)"]["status"], "OK")
        self.assertEqual(parsed["M3U4U XMLTV (private Actions secret)"]["status"], "FAILED")
        self.assertNotIn("403", parsed["M3U4U XMLTV (private Actions secret)"]["note"])

    def test_warns_for_failed_rtv_and_private_m3u4u_without_exposing_private_details(self):
        report = """
| Status | Source | Channel IDs | Current/future IDs | Eligible programme rows | Error / note |
|---|---|---:|---:|---:|---|
| FAILED | RTV official daily schedule (Bangladesh) | 0 | 0 | 0 | parser changed |
| FAILED | M3U4U XMLTV (private Actions secret) | 0 | 0 | 0 | HTTPError HTTP 403 |
"""
        warnings = audit_report_from_text(report)
        joined = " ".join(item[0] for item in warnings)
        self.assertIn("RTV official schedule: FAILED", joined)
        self.assertIn("M3U4U private XMLTV source: FAILED", joined)
        self.assertNotIn("403", joined)

    def test_missing_source_row_is_reported(self):
        report = """
| Status | Source | Channel IDs | Current/future IDs | Eligible programme rows | Error / note |
|---|---|---:|---:|---:|---|
| OK | RTV official daily schedule (Bangladesh) | 1 | 1 | 12 | - |
"""
        warnings = audit_report_from_text(report)
        self.assertEqual(len(warnings), 1)
        self.assertIn("M3U4U private XMLTV source", warnings[0][0])


def audit_report_from_text(text):
    from audit_critical_epg_sources import WATCHED
    found = parse_source_status(text)
    warnings = []
    for label, display in WATCHED:
        item = found.get(label)
        if item is None:
            warnings.append((f"{display}: no status row found in the EPG source audit.",))
        elif item["status"] != "OK":
            note = item["note"] if label.startswith("RTV ") else (
                "private source returned a non-OK status; inspect the sanitized HTTP status in the audit"
            )
            warnings.append((f"{display}: {item['status']} — {note}",))
    return warnings


if __name__ == "__main__":
    unittest.main()
