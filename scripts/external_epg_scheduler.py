#!/usr/bin/env python3
"""Independent Render cron dispatcher for the IPTV-only XMLTV publication.

This service never edits playlists or EPG data. It checks the published guide's
freshness/fingerprint and dispatches the existing protected EPG workflow only
when publication is missing or stale and no EPG run is already active.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
BD_TZ = ZoneInfo("Asia/Dhaka")
WORKFLOW = "epg-refresh.yml"
MAX_AGE = timedelta(hours=8)
COVERAGE_REPORTS = (
    "reports/epg-coverage.md",
    "reports/epg-playlist-audit.md",
    "reports/epg-unmapped-audit.md",
)
FRESHNESS_REPORT = "reports/epg-publish-freshness.md"
PLAYLIST = "IPTV-Playlist.m3u"
GUIDE = "epg/epg.xml"
TIMESTAMP_RE = re.compile(
    r"(?im)^_?(?:Generated|Last generated|Checked):\\s*\\*\\*([^*]+)\\*\\*"
)
FINGERPRINT_RE = re.compile(
    r"(?im)^\\s*(?:-\\s*)?IPTV-Playlist\\.m3u SHA-256:\\s*\\*\\*([0-9a-f]{64})\\*\\*\\s*$"
)
ACTIVE_STATES = {"queued", "pending", "in_progress", "waiting"}
MAX_RECOVERY_DISPATCHES_PER_DAY = 2


def parse_timestamp(value: str) -> datetime | None:
    try:
        parsed = datetime.fromisoformat(str(value).strip().replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def fetch_api(token: str, path: str, method: str = "GET", payload=None):
    url = f"{API}/repos/{os.environ['GITHUB_REPOSITORY']}/{path.lstrip('/')}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = Request(
        url,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "bdix-iptv-independent-epg-scheduler",
            **({"Content-Type": "application/json"} if data is not None else {}),
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            body = response.read()
            return json.loads(body.decode("utf-8")) if body else None
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"GitHub API returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"GitHub API request failed: {exc}") from exc


def fetch_raw(path: str) -> str:
    repository = os.environ["GITHUB_REPOSITORY"]
    url = f"{RAW}/{repository}/main/{path}"
    request = Request(url, headers={"User-Agent": "bdix-iptv-independent-epg-scheduler"})
    try:
        with urlopen(request, timeout=45) as response:
            return response.read().decode("utf-8-sig")
    except (HTTPError, URLError, UnicodeError) as exc:
        raise RuntimeError(f"Could not read published file {path}: {exc}") from exc


def report_is_current(report: str, now: datetime, playlist_sha: str | None = None) -> bool:
    match = TIMESTAMP_RE.search(report or "")
    generated = parse_timestamp(match.group(1)) if match else None
    if generated is None or generated > now + timedelta(minutes=5):
        return False
    if now - generated > MAX_AGE:
        return False
    if playlist_sha is not None:
        fingerprint = FINGERPRINT_RE.search(report or "")
        if not fingerprint or fingerprint.group(1).lower() != playlist_sha.lower():
            return False
    return True


def publication_is_fresh(fetch_text=fetch_raw, fetch_json=None, now=None) -> bool:
    """Require a recent PASS report and matching IPTV-only fingerprints."""
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    now = now.astimezone(timezone.utc)
    try:
        playlist = fetch_text(PLAYLIST).encode("utf-8")
        playlist_sha = hashlib.sha256(playlist).hexdigest()
        for path in COVERAGE_REPORTS:
            report = fetch_text(path)
            if not report_is_current(report, now, playlist_sha):
                return False
        freshness = fetch_text(FRESHNESS_REPORT)
        if not report_is_current(freshness, now):
            return False
        if not re.search(r"(?im)^Status:\\s*\\*\\*PASS\\*\\*\\s*$", freshness):
            return False
        if fetch_json is not None:
            metadata = fetch_json("contents/epg/epg.xml?ref=main")
            if not isinstance(metadata, dict) or int(metadata.get("size") or 0) <= 0:
                return False
        return True
    except (OSError, RuntimeError, ValueError, TypeError):
        return False


def run_date(run: dict) -> object | None:
    created = parse_timestamp(run.get("created_at", ""))
    return created.astimezone(BD_TZ).date() if created else None


def recovery_dispatches_today(runs: list[dict], today) -> int:
    return sum(
        1 for run in runs
        if str(run.get("event") or "").lower() == "workflow_dispatch"
        and str(run.get("display_title") or "").strip().lower() == "watchdog recovery"
        and run_date(run) == today
    )


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repository = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if not token or not repository:
        raise RuntimeError("GITHUB_TOKEN and GITHUB_REPOSITORY are required.")

    now = datetime.now(BD_TZ)
    start_hour = int(os.environ.get("EPG_SCHEDULER_START_HOUR", "7"))
    end_hour = int(os.environ.get("EPG_SCHEDULER_END_HOUR", "11"))
    if not start_hour <= now.hour <= end_hour:
        print(f"Outside recovery window ({start_hour:02d}:00–{end_hour:02d}:59 Asia/Dhaka); no action.")
        return 0

    fetch_json = lambda path: fetch_api(token, path)
    if publication_is_fresh(fetch_json=fetch_json, now=now):
        print("Published IPTV-only XMLTV guide and freshness reports are current; no dispatch needed.")
        return 0

    path = f"actions/workflows/{quote(WORKFLOW)}/runs?branch=main&per_page=100"
    response = fetch_api(token, path)
    runs = response.get("workflow_runs", []) if isinstance(response, dict) else []
    todays_runs = [run for run in runs if run_date(run) == now.date()]

    active = [
        run for run in runs
        if str(run.get("status") or "").lower() in ACTIVE_STATES
        and str(run.get("head_branch") or "main") == "main"
    ]
    if active:
        newest = max(active, key=lambda item: item.get("created_at", ""))
        print(
            "An EPG workflow is already queued or running "
            f"(run {newest.get('run_number')}, status {newest.get('status')}); "
            "deferring to the existing writer."
        )
        return 0

    retries = recovery_dispatches_today(todays_runs, now.date())
    if retries >= MAX_RECOVERY_DISPATCHES_PER_DAY:
        print(
            f"Recovery circuit breaker reached ({retries}/{MAX_RECOVERY_DISPATCHES_PER_DAY}) "
            "for today's Bangladesh date; no additional dispatch."
        )
        return 0

    fetch_api(
        token,
        f"actions/workflows/{quote(WORKFLOW)}/dispatches",
        method="POST",
        payload={"ref": "main", "inputs": {"watchdog_recovery": "true"}},
    )
    print(
        "Dispatched protected IPTV EPG recovery workflow "
        f"({retries + 1}/{MAX_RECOVERY_DISPATCHES_PER_DAY}); "
        "no playlist or EPG file was modified by the scheduler."
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"::error::Independent EPG scheduler failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
