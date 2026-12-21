#!/usr/bin/env python3
"""Final verdict for one New Channel Discovery run.

A discovery run is a success only if the daily guard allowed the writer, the
writer job succeeded, and the probe, final validation and publication steps all
executed. A skipped writer is a failure, never a green no-op.
"""
from __future__ import annotations

import os
import sys


def outcome(guard_result: str, should_run: str, writer_result: str,
            probe_completed: str, final_completed: str, publication_completed: str) -> tuple[bool, str]:
    if guard_result != "success":
        return False, f"daily guard did not succeed (result={guard_result or 'missing'})"
    if should_run != "true":
        return False, ("discovery writer was skipped by the daily guard; this run did not write, "
                       "probe or publish anything. Duplicate triggers must not report success.")
    if writer_result != "success":
        return False, f"discovery writer job did not succeed (result={writer_result or 'missing'})"
    missing = [name for name, value in (
        ("probe", probe_completed),
        ("final validation", final_completed),
        ("publication", publication_completed),
    ) if value != "true"]
    if missing:
        return False, "required step(s) did not execute: " + ", ".join(missing)
    return True, "discovery writer, probe, final validation and publication all executed"


def main() -> int:
    ok, message = outcome(
        os.environ.get("GUARD_RESULT", ""),
        os.environ.get("SHOULD_RUN", ""),
        os.environ.get("WRITER_RESULT", ""),
        os.environ.get("PROBE_COMPLETED", ""),
        os.environ.get("FINAL_COMPLETED", ""),
        os.environ.get("PUBLICATION_COMPLETED", ""),
    )
    print(("PASS: " if ok else "FAIL: ") + message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
