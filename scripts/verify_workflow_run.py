#!/usr/bin/env python3
"""Verify that a workflow_run event actually completed its required work.

A green workflow conclusion is not sufficient: guarded workflows may finish green
while their writer/probe job was skipped. Consumers call this helper before doing
downstream work. A non-publishing upstream run is a safe no-op (verified=false).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def set_output(name: str, value: str) -> None:
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"{name}={value}\n")


def load_jobs(event: dict) -> tuple[dict, list[dict]]:
    run = event.get("workflow_run") or {}
    jobs_url = run.get("jobs_url")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not jobs_url or not token:
        raise RuntimeError("workflow_run.jobs_url and GITHUB_TOKEN are required")
    request = urllib.request.Request(
        jobs_url + ("&" if "?" in jobs_url else "?") + "per_page=100",
        headers={"Accept": "application/vnd.github+json",
                 "Authorization": f"Bearer {token}",
                 "X-GitHub-Api-Version": "2022-11-28"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return run, payload.get("jobs", [])


def verify(event: dict, required_job: str, required_steps: list[str]) -> tuple[bool, str]:
    run = event.get("workflow_run")
    if not run:
        return True, "not a workflow_run event"
    if run.get("conclusion") != "success":
        return False, f"upstream workflow conclusion is {run.get('conclusion')!r}"
    _, jobs = load_jobs(event)
    job = next((item for item in jobs if item.get("name") == required_job), None)
    if job is None:
        return False, f"required upstream job {required_job!r} was not found"
    if job.get("conclusion") != "success":
        return False, f"required upstream job {required_job!r} concluded {job.get('conclusion')!r}"
    steps = {item.get("name", ""): item.get("conclusion") for item in job.get("steps", [])}
    if not steps:
        return False, f"required upstream job {required_job!r} has no step evidence"
    for expected in required_steps:
        matches = [(name, result) for name, result in steps.items() if expected.casefold() in name.casefold()]
        if not matches or not any(result == "success" for _, result in matches):
            return False, f"required work step {expected!r} did not complete successfully"
    successful_work = [
        name for name, result in steps.items()
        if result == "success" and name not in {"Set up job", "Complete job"}
        and not name.startswith("Post ")
    ]
    if not successful_work:
        return False, f"required upstream job {required_job!r} has no successful work steps"
    return True, f"verified upstream job {required_job!r}: {', '.join(successful_work[:5])}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", required=True)
    parser.add_argument("--step", action="append", default=[])
    args = parser.parse_args()
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        print("GITHUB_EVENT_PATH is required", file=sys.stderr)
        return 2
    try:
        with open(event_path, encoding="utf-8") as handle:
            event = json.load(handle)
        ok, message = verify(event, args.job, args.step)
    except (OSError, ValueError, RuntimeError, urllib.error.URLError) as exc:
        ok, message = False, f"verification could not be completed: {exc}"
    set_output("verified", "true" if ok else "false")
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
