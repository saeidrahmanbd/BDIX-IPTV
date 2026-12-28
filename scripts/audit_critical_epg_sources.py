#!/usr/bin/env python3
"""Emit non-blocking alerts for the two EPG integrations under active repair.

This reads the already-published source audit. It never changes the XMLTV guide,
mappings, playlists, or source configuration. Private M3U4U details remain hidden.
"""
from pathlib import Path
import os
import sys

WATCHED = (
    ("RTV official daily schedule (Bangladesh)", "RTV official schedule"),
    ("M3U4U XMLTV (private Actions secret)", "M3U4U private XMLTV source"),
)


def parse_source_status(report_text):
    """Return status and safe note for each monitored source row."""
    found = {}
    for line in (report_text or "").splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 6:
            continue
        label = cells[1]
        if label not in {item[0] for item in WATCHED}:
            continue
        note = cells[5]
        if label == "M3U4U XMLTV (private Actions secret)":
            # Do not propagate any endpoint, redirect, or error-body detail.
            note = "private endpoint status is recorded without URL or credentials"
        found[label] = {"status": cells[0], "note": note}
    return found


def audit_report(report_path):
    path = Path(report_path)
    if not path.is_file():
        return [
            ("EPG source audit report is missing; source health could not be checked.",)
        ]
    found = parse_source_status(path.read_text(encoding="utf-8", errors="replace"))
    warnings = []
    for label, display in WATCHED:
        item = found.get(label)
        if item is None:
            warnings.append((f"{display}: no status row found in the EPG source audit.",))
        elif item["status"] != "OK":
            note = item["note"] if label != "M3U4U XMLTV (private Actions secret)" else (
                "private source returned a non-OK status; inspect the sanitized HTTP status in the audit"
            )
            warnings.append((f"{display}: {item['status']} — {note}",))
    return warnings


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    report_path = argv[0] if argv else "reports/epg-source-audit.md"
    warnings = audit_report(report_path)
    lines = ["## Critical EPG source health", ""]
    if warnings:
        for (message,) in warnings:
            safe = message.replace("\n", " ").replace("\r", " ")
            print(f"::warning title=EPG source health::{safe}")
            lines.append(f"- WARNING: {safe}")
    else:
        lines.append("- RTV official schedule and M3U4U private XMLTV source both report OK.")
        print("Critical EPG source monitor: both integrations report OK.")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
