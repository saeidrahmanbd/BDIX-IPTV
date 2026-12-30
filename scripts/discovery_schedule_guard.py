#!/usr/bin/env python3
"""Idempotent daily guard and fallback dispatcher for production workflows.

Staggered 05:00–06:30 Asia/Dhaka schedules are the primary triggers. GitHub
schedule events can be delayed or dropped before a run is created, so the
watchdog dispatches a workflow only when its real writer/probe job has not
completed for the current Bangladesh calendar date. The per-workflow guard
prevents late schedule events from duplicating completed work. Explicit manual
dispatches and reruns remain available without overlapping active runs.
"""
from __future__ import annotations

import hashlib
import json
import re
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

BD_TZ = ZoneInfo("Asia/Dhaka")
API = "https://api.github.com"
DEFAULT_BRANCH = "main"
VALID_WORKFLOWS = {
    "iptv-maintenance.yml", "new-channel-discovery.yml",
    "international-channel-discovery.yml", "playlist-logo-localization.yml",
    "international-stream-health.yml", "epg-refresh.yml",
    "check-xtream.yml",
}
REQUIRED_JOB_BY_WORKFLOW = {
    "iptv-maintenance.yml": "maintain",
    "new-channel-discovery.yml": "discover",
    "international-channel-discovery.yml": "discover",
    "playlist-logo-localization.yml": "localize",
    "international-stream-health.yml": "check",
    "epg-refresh.yml": "refresh",
    "check-xtream.yml": "check",
}
REQUIRED_STEP_BY_WORKFLOW = {
    "iptv-maintenance.yml": "Run maintenance",
    "new-channel-discovery.yml": "Discover Bangladesh, India and Pakistan candidates into manual-review queues",
    "international-channel-discovery.yml": "Discover only Movies/Music channels and eligible backup streams",
    "playlist-logo-localization.yml": "Localize and commit logos",
    "international-stream-health.yml": "Probe all International streams and apply three-day policy",
    "epg-refresh.yml": "Regenerate, validate and publish XMLTV",
    "check-xtream.yml": "Check main IPTV Xtream gateway",
}
RECOVERY_AFTER_LOCAL = {
    "iptv-maintenance.yml": (6, 10),
    "new-channel-discovery.yml": (5, 20),
    "international-channel-discovery.yml": (5, 30),
    "playlist-logo-localization.yml": (5, 45),
    "international-stream-health.yml": (5, 55),
    "epg-refresh.yml": (6, 45),
    # Cron is 06:30; recovery waits until the playlist writers normally finish.
    "check-xtream.yml": (6, 45),
}
# Read-only probes that validate the published playlist must not run while a
# playlist writer is still queued or running, or they would check a half-updated
# snapshot. Deferral is safe: each writer completion wakes the watchdog again
# (workflow_run) and the external checkpoints keep firing.
DEFER_WHILE_WRITERS_ACTIVE = {
    "check-xtream.yml": (
        "iptv-maintenance.yml", "new-channel-discovery.yml",
        "international-channel-discovery.yml", "playlist-logo-localization.yml",
        "international-stream-health.yml", "epg-refresh.yml",
    ),
}
# Earliest Bangladesh-local creation time of an EPG run that counts as the
# daily publication. Keep in step with the cron in .github/workflows/epg-refresh.yml
# ('8 0 * * *' UTC == 06:08 Asia/Dhaka); tests assert the two agree.
EPG_DAILY_REFRESH_LOCAL = (6, 8)


def recovery_is_due(workflow_file: str, now: datetime | None = None) -> bool:
    if workflow_file not in RECOVERY_AFTER_LOCAL:
        raise ValueError(f"Unsupported recovery workflow: {workflow_file}")
    current = now or datetime.now(BD_TZ)
    current = current.replace(tzinfo=BD_TZ) if current.tzinfo is None else current.astimezone(BD_TZ)
    hour, minute = RECOVERY_AFTER_LOCAL[workflow_file]
    return (current.hour, current.minute) >= (hour, minute)



def parse_github_timestamp(value: str) -> datetime:
    """Parse an Actions API ISO timestamp and normalize it to aware UTC."""
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def bangladesh_date(value: str) -> date:
    """Return the Asia/Dhaka calendar date for a GitHub created_at timestamp."""
    return parse_github_timestamp(value).astimezone(BD_TZ).date()


def today_in_bangladesh(now: datetime | None = None) -> date:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    return now.astimezone(BD_TZ).date()


def is_manual_retry(
    event: str | None,
    run_attempt: Any = 1,
    workflow_file: str | None = None,
    commit_message: str = "",
) -> bool:
    """Recognize explicit dispatches, reruns, and a workflow-scoped push marker."""
    try:
        attempt = int(run_attempt or 1)
    except (TypeError, ValueError):
        attempt = 1
    if str(event or "").casefold() == "workflow_dispatch" or attempt > 1:
        return True
    markers = {
        "international-channel-discovery.yml": "[manual-international-discovery]",
        "new-channel-discovery.yml": "[manual-new-channel-discovery]",
        "playlist-logo-localization.yml": "[manual-logo-localization]",
        "epg-refresh.yml": "[manual-epg-refresh]",
        "international-stream-health.yml": "[manual-international-health]",
    }
    marker = markers.get(str(workflow_file or "").strip())
    return (
        str(event or "").casefold() == "push"
        and bool(marker)
        and marker in str(commit_message or "")
    )


def runs_for_date(runs: list[dict[str, Any]], target_date: date) -> list[dict[str, Any]]:
    """Include every event/status for the date; pending and failed runs count too."""
    return [
        run for run in runs
        if run.get("created_at") and bangladesh_date(run["created_at"]) == target_date
    ]


def is_production_run(run: dict[str, Any]) -> bool:
    """Ignore pull-request validation runs when deciding production daily ownership."""
    event = str(run.get("event") or "").casefold()
    return event not in {"pull_request", "pull_request_target", "merge_group"}


def is_active_production_run(
    run: dict[str, Any],
    client=None,
    workflow_file: str | None = None,
    refresh_jobs: bool = False,
) -> bool:
    """Treat a workflow_run callback as active only while its real required job is active."""
    if not is_production_run(run):
        return False
    event = str(run.get("event") or "").casefold()
    status = str(run.get("status") or "").casefold()
    if status not in {"queued", "pending", "in_progress", "waiting"}:
        return False

    # An explicitly requested manual dispatch reserves the serialized writer
    # slot as soon as GitHub queues it, even before its job rows are indexed.
    # Push/schedule/workflow_run wrappers must wait for the actual required job.
    if event == "workflow_dispatch" and status in {"queued", "pending"}:
        return True

    # Queued wrappers do not own the daily slot merely because GitHub created
    # them first. An earlier push may ultimately skip or fail its writer job.

    # A wrapper workflow can remain in_progress while its actual writer/probe
    # job is skipped (for example, a push event whose job-level condition is
    # false). Such a run must not suppress watchdog recovery. Inspect the
    # workflow's required job for every event type, not only workflow_run.
    if client is not None and hasattr(client, "workflow_run_jobs") and run.get("id") is not None:
        jobs = (
            client.workflow_run_jobs(int(run["id"]), refresh=True)
            if refresh_jobs else client.workflow_run_jobs(int(run["id"]))
        )
    else:
        jobs = run.get("jobs", [])
    jobs = jobs if isinstance(jobs, list) else []
    # During GitHub indexing, an in-progress run can briefly have no job rows.
    # Fail closed and reserve the writer slot until a fresh jobs snapshot exists.
    if not jobs and status in {"in_progress", "waiting"}:
        return True

    # The daily guard and preflight steps are not the daily obligation.
    # They may complete while the required writer is skipped or fails.
    # Workflow-level concurrency serializes wrappers; only the required job
    # being queued/active or having succeeded owns the daily slot.
    required_job = REQUIRED_JOB_BY_WORKFLOW.get(str(workflow_file or ""), "discover")
    if any(
        str(job.get("name") or "").casefold() == required_job.casefold()
        and str(job.get("status") or "").casefold()
        in {"queued", "pending", "waiting", "in_progress"}
        for job in jobs
    ):
        return True

    return successful_required_job(jobs, str(workflow_file or "new-channel-discovery.yml"))


def successful_required_job(jobs: list[dict[str, Any]], workflow_file: str) -> bool:
    """Require success of the workflow's real writer/probe step, not a guard-only no-op."""
    required_job = REQUIRED_JOB_BY_WORKFLOW.get(workflow_file, "discover")
    required_step = REQUIRED_STEP_BY_WORKFLOW.get(workflow_file)
    if not required_step:
        return False
    for job in jobs:
        if str(job.get("name") or "").casefold() != required_job.casefold():
            continue
        if str(job.get("status") or "").casefold() != "completed":
            continue
        if str(job.get("conclusion") or "").casefold() not in {"success", "neutral"}:
            return False
        steps = job.get("steps") or []
        return any(
            str(step.get("name") or "").casefold() == required_step.casefold()
            and str(step.get("conclusion") or "").casefold() in {"success", "neutral"}
            for step in steps
        )
    return False


def successful_discovery_job(jobs: list[dict[str, Any]]) -> bool:
    """Backward-compatible discovery-job predicate used by daily guards."""
    return successful_required_job(jobs, "new-channel-discovery.yml")


def run_blocks_retry(run: dict[str, Any], client=None, workflow_file: str = "new-channel-discovery.yml") -> bool:
    """Only an active run or a successful *discovery job* owns today's execution.

    A workflow can conclude successfully when its discover job was skipped by
    the daily guard. Such no-op runs must not suppress the watchdog or later
    recovery attempts; inspect the job-level conclusion before treating a
    completed workflow run as the daily owner.
    """
    if not is_production_run(run):
        return False
    status = str(run.get("status") or "").casefold()
    event = str(run.get("event") or "").casefold()
    conclusion = str(run.get("conclusion") or "").casefold()
    # A wrapper remains an owner only while its real writer/probe job is
    # queued/active, or after that required job has succeeded. Guard-only and
    # skipped callbacks never reserve the production slot.
    if is_active_production_run(run, client, workflow_file):
        return True
    if status != "completed" or conclusion not in {"success", "neutral"}:
        return False
    jobs = client.workflow_run_jobs(int(run["id"])) if client is not None else run.get("jobs", [])
    return successful_required_job(jobs if isinstance(jobs, list) else [], workflow_file)


def same_epg_input_revision(previous_run: dict[str, Any], current_run: dict[str, Any]) -> bool:
    """Fail closed unless both runs identify different main-branch input revisions.

    A later playlist/logo/discovery writer can legitimately require another EPG
    publication on the same Bangladesh date. Successful earlier EPG runs only
    suppress that follow-up when they were built from the same main revision.
    Missing SHAs remain conservative and preserve the old duplicate protection.
    """
    previous_sha = str(previous_run.get("head_sha") or "").strip()
    current_sha = str(current_run.get("head_sha") or "").strip()
    return not previous_sha or not current_sha or previous_sha == current_sha


def epg_publication_matches_inputs(root: str | Path = ".", target_date: date | None = None) -> bool:
    """Return true only when today's published guide matches the primary IPTV playlist."""
    root = Path(root)
    audit_path = root / "reports" / "epg-playlist-audit.md"
    freshness_path = root / "reports" / "epg-publish-freshness.md"
    guide_path = root / "epg" / "epg.xml"
    try:
        audit = audit_path.read_text(encoding="utf-8")
        freshness = freshness_path.read_text(encoding="utf-8")
        if not guide_path.is_file() or guide_path.stat().st_size <= 0:
            return False
        if "Status: **PASS**" not in freshness:
            return False
        generated = re.search(r"Generated: \*\*(.+?)\*\*", audit)
        checked = re.search(r"Checked: \*\*(.+?)\*\*", freshness)
        if not generated or not checked:
            return False
        if target_date is not None:
            if bangladesh_date(generated.group(1)) != target_date or bangladesh_date(checked.group(1)) != target_date:
                return False

        # EPG is intentionally scoped to IPTV-Playlist.m3u only. The
        # International playlist has a separate policy and must never make
        # an otherwise current XMLTV publication appear stale.
        filename = "IPTV-Playlist.m3u"
        pattern = re.escape(filename) + r" SHA-256: \*\*([0-9a-f]{64})\*\*"
        match = re.search(pattern, audit, re.I)
        source = root / filename
        if not match or not source.is_file():
            return False
        actual = hashlib.sha256(source.read_bytes()).hexdigest()
        if actual.casefold() != match.group(1).casefold():
            return False
    except (OSError, UnicodeError, ValueError):
        return False
    return True

def _report_bangladesh_date(text: str) -> date | None:
    match = re.search(r"Generated: \*\*(.+?)\*\*", text)
    if not match:
        return None
    value = match.group(1).strip().replace(" UTC", "+00:00")
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(BD_TZ).date()


def stream_url_inventory_sha256(playlist_text: str) -> str:
    """Hash sorted exact HTTP(S) stream URLs, excluding mutable M3U metadata."""
    stream_urls = sorted(
        line.strip() for line in playlist_text.splitlines()
        if line.strip().startswith(("http://", "https://"))
    )
    return hashlib.sha256("\n".join(stream_urls).encode("utf-8")).hexdigest()


def international_health_publication_matches_inputs(
    root: str | Path = ".", target_date: date | None = None
) -> bool:
    """Require today's health report to match the current stream URL inventory.

    New reports use the URL-only fingerprint so logo/metadata edits do not make
    a valid probe stale. Legacy reports retain strict full-file verification
    until the next successful health publication writes the inventory hash.
    """
    root = Path(root)
    report_path = root / "reports" / "international-stream-health.md"
    playlist_path = root / "International-Playlist.m3u"
    try:
        report = report_path.read_text(encoding="utf-8")
        if not playlist_path.is_file():
            return False
        generated_date = _report_bangladesh_date(report)
        checked = re.search(r"Bangladesh check date: \*\*(\d{4}-\d{2}-\d{2})\*\*", report)
        inventory = re.search(
            r"Stream URL inventory SHA-256: \*\*([0-9a-f]{64})\*\*",
            report, re.I,
        )
        legacy = re.search(
            r"International-Playlist\.m3u SHA-256: \*\*([0-9a-f]{64})\*\*",
            report, re.I,
        )
        if not generated_date or not checked or not (inventory or legacy):
            return False
        if target_date is not None and (
            generated_date != target_date or checked.group(1) != target_date.isoformat()
        ):
            return False
        playlist_text = playlist_path.read_text(encoding="utf-8-sig")
        if inventory:
            actual = stream_url_inventory_sha256(playlist_text)
            expected = inventory.group(1)
        else:
            actual = hashlib.sha256(playlist_path.read_bytes()).hexdigest()
            expected = legacy.group(1)
        return actual.casefold() == expected.casefold()
    except (OSError, UnicodeError, ValueError):
        return False

def maintenance_publication_matches_inputs(root: str | Path = ".", target_date: date | None = None, run_id: int | None = None) -> bool:
    """Require a fresh maintenance report and, for watchdog ownership, its exact run marker."""
    root = Path(root)
    report_path = root / "reports" / "maintenance-report.md"
    marker_path = root / "reports" / "maintenance-publication.json"
    playlist_path = root / "IPTV-Playlist.m3u"
    try:
        report = report_path.read_text(encoding="utf-8")
        if not playlist_path.is_file():
            return False
        generated_date = _report_bangladesh_date(report)
        fingerprint = re.search(r"Source playlist SHA-256: \*\*([0-9a-f]{64})\*\*", report, re.I)
        if not generated_date or not fingerprint:
            return False
        if target_date is not None and generated_date != target_date:
            return False
        actual = hashlib.sha256(playlist_path.read_bytes()).hexdigest()
        if actual.casefold() != fingerprint.group(1).casefold():
            return False
        if run_id is not None:
            marker = json.loads(marker_path.read_text(encoding="utf-8"))
            if int(marker.get("run_id", -1)) != int(run_id):
                return False
            if target_date is not None and marker.get("bangladesh_date") != target_date.isoformat():
                return False
            if str(marker.get("iptv_playlist_sha256", "")).casefold() != actual.casefold():
                return False
        return True
    except (OSError, UnicodeError, ValueError, TypeError):
        return False

def watchdog_run_blocks_retry(
    run: dict[str, Any],
    client=None,
    workflow_file: str = "new-channel-discovery.yml",
) -> bool:
    """Decide whether a completed run satisfies the watchdog's daily obligation.

    EPG's canonical daily refresh is scheduled for 06:08 Asia/Dhaka
    (``epg-refresh.yml`` cron ``7 0 * * *``), after the playlist writers.
    Active runs still block overlapping dispatches; successful EPG runs
    created at/after EPG_DAILY_REFRESH_LOCAL satisfy the daily obligation.
    The threshold must not be later than the workflow's own cron minute,
    otherwise an on-time scheduled refresh would be ignored and the watchdog
    would dispatch a redundant second publication.
    """
    status = str(run.get("status") or "").casefold()
    created_at = run.get("created_at")
    if status == "completed" and workflow_file == "international-stream-health.yml":
        if not created_at or not international_health_publication_matches_inputs(".", bangladesh_date(created_at)):
            print(
                f"International health run {run.get('id')} does not satisfy today's obligation: "
                "health report is stale or its playlist fingerprint does not match."
            )
            return False
    if status == "completed" and workflow_file == "iptv-maintenance.yml":
        if not created_at or not maintenance_publication_matches_inputs(".", bangladesh_date(created_at), int(run.get("id", -1))):
            print(
                f"Maintenance run {run.get('id')} does not satisfy today's obligation: "
                "maintenance report is stale or its playlist fingerprint does not match."
            )
            return False
    if workflow_file == "epg-refresh.yml":
        status = str(run.get("status") or "").casefold()
        if status == "completed":
            created_at = run.get("created_at")
            if not created_at:
                return False
            local_created = parse_github_timestamp(created_at).astimezone(BD_TZ)
            if (local_created.hour, local_created.minute) < EPG_DAILY_REFRESH_LOCAL:
                return False
            if not epg_publication_matches_inputs(".", bangladesh_date(created_at)):
                print(
                    f"EPG run {run.get('id')} does not satisfy today's publication obligation: "
                    "published guide/report is stale against one or both current playlists."
                )
                return False
    return run_blocks_retry(run, client, workflow_file)


def first_run_id(runs: list[dict[str, Any]], client=None, workflow_file: str = "new-channel-discovery.yml") -> int | None:
    """Return the earliest active or genuinely successful discovery run."""
    owner_check = watchdog_run_blocks_retry
    # For fingerprinted publications, the newest run is the best candidate to
    # own today's obligation: older same-day reports can become stale after later
    # playlist writers. Check newest-first to avoid an old success masking stale output.
    ordered = sorted(
        runs,
        key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
        reverse=workflow_file in {"epg-refresh.yml", "international-stream-health.yml", "iptv-maintenance.yml"},
    )
    # Stop at the first real owner. Completed no-op runs are skipped, but
    # successful writer runs and active runs short-circuit further job lookups.
    for run in ordered:
        if owner_check(run, client, workflow_file):
            return int(run["id"])
    return None


def should_current_run_execute(
    runs: list[dict[str, Any]],
    current_run_id: int | str,
    target_date: date,
    client=None,
    event: str | None = None,
    workflow_file: str = "new-channel-discovery.yml",
) -> bool:
    """Choose a daily owner from competing runs, excluding this run from self-checks.

    GitHub can expose stale job-level state for an in-flight run. The current
    run is therefore not qualified by its own writer-step status. Completed
    successful writer runs block duplicates; the earliest active run owns the
    slot. Manual dispatches may retry after completed runs but cannot overlap.
    """
    current_id = int(current_run_id)
    todays = runs_for_date(runs, target_date)
    current = next((run for run in todays if int(run.get("id") or -1) == current_id), None)
    if current is None or not is_production_run(current):
        return False

    others = [run for run in todays if int(run.get("id") or -1) != current_id]
    manual = str(event or "").casefold() == "workflow_dispatch"
    owner_check = (
        watchdog_run_blocks_retry
        if workflow_file in {"epg-refresh.yml", "international-stream-health.yml", "iptv-maintenance.yml"}
        else run_blocks_retry
    )
    active_others = [run for run in others if is_active_production_run(run, client, workflow_file)]
    if manual:
        # Logo localization has its own shared main-branch writer concurrency
        # queue. A stale/guard-only workflow_run can remain pending indefinitely;
        # it must not suppress an explicit owner-requested logo repair. The
        # writer queue still serializes the actual playlist mutation.
        if workflow_file == "playlist-logo-localization.yml":
            return True
        return not active_others

    # Scheduled owner runs must retain their daily slot even if an earlier
    # push/workflow_run/manual event already completed the work. Those events
    # are useful opportunistic refreshes, but they must not consume the scheduled
    # obligation. The shared writer concurrency group serializes any still-active
    # non-scheduled writer; only an earlier successful/active scheduled run owns
    # the scheduled slot. This prevents a green guard-only duplicate from
    # suppressing the actual daily scheduled job.
    if str(event or "").casefold() == "schedule" and workflow_file != "epg-refresh.yml":
        current_created = parse_github_timestamp(current["created_at"])
        prior_scheduled = sorted(
            (
                run for run in others
                if (
                    str(run.get("event") or "").casefold() == "schedule"
                    and parse_github_timestamp(run.get("created_at") or current["created_at"]) <= current_created
                ) or (
                    str(run.get("event") or "").casefold() == "workflow_dispatch"
                    and str(run.get("display_title") or "").strip().casefold() == "watchdog recovery"
                )
            ),
            key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
        )
        return not any(owner_check(run, client, workflow_file) for run in prior_scheduled)

    # EPG has a fixed 06:08 Asia/Dhaka daily refresh, after playlist maintenance.
    # Same-day runs are deduplicated by their input revision.
    if workflow_file == "epg-refresh.yml":
        scheduled_others = sorted(
            (
                run for run in others
                if str(run.get("event") or "").casefold() == "schedule"
                or (
                    str(run.get("event") or "").casefold() == "workflow_dispatch"
                    and str(run.get("display_title") or "").strip().casefold() == "watchdog recovery"
                )
            ),
            key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
        )
        if any(
            owner_check(run, client, workflow_file) and same_epg_input_revision(run, current)
            for run in scheduled_others
        ):
            return False

        current_created = parse_github_timestamp(current["created_at"])
        if str(event or "").casefold() == "schedule":
            earlier_active = [
                run for run in active_others
                if parse_github_timestamp(run["created_at"]) <= current_created
            ]
            return not earlier_active

        earlier_scheduled_active = [
            run for run in active_others
            if str(run.get("event") or "").casefold() == "schedule"
            and parse_github_timestamp(run["created_at"]) < current_created
        ]
        if earlier_scheduled_active:
            return False

    completed_others = sorted(
        (
            run for run in others
            if str(run.get("status") or "").casefold() == "completed"
        ),
        key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
    )
    if any(
        owner_check(run, client, workflow_file)
        and (
            workflow_file not in {
                "epg-refresh.yml", "playlist-logo-localization.yml",
                "international-stream-health.yml",
            }
            or same_epg_input_revision(run, current)
        )
        for run in completed_others
    ):
        return False
    if not active_others:
        return True

    owner = min(
        active_others + [current],
        key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
    )
    return int(owner["id"]) == current_id

class GitHubActions:
    def __init__(self, repository: str, token: str):
        if "/" not in repository:
            raise ValueError("GITHUB_REPOSITORY must be owner/repo")
        if not token:
            raise ValueError("GITHUB_TOKEN is unavailable")
        self.repository = repository
        self.token = token
        # Records only where the credential came from ("secret" or
        # "github-token"), never its value, so a refused dispatch is diagnosable.
        self.token_source = os.environ.get("WATCHDOG_TOKEN_SOURCE", "unknown")
        self._jobs_cache: dict[int, list[dict[str, Any]]] = {}
        self._workflow_runs_cache: dict[tuple[str, date], list[dict[str, Any]]] = {}

    def request(self, method: str, path: str, payload: dict[str, Any] | None = None) -> Any:
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        request = Request(
            f"{API}/repos/{self.repository}/{path.lstrip('/')}",
            data=body,
            method=method,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "BDIX-IPTV-Discovery-Schedule-Guard",
                **({"Content-Type": "application/json"} if body is not None else {}),
            },
        )
        # GitHub App installation limits and transient API/network failures can
        # briefly interrupt the daily guard. Retry them with bounded backoff
        # before allowing the caller's existing recovery/fail-open policy to act.
        max_attempts = 4
        for attempt in range(max_attempts):
            try:
                with urlopen(request, timeout=25) as response:
                    raw = response.read()
                    if not raw:
                        return None
                    return json.loads(raw.decode("utf-8"))
            except HTTPError as exc:
                detail = exc.read().decode("utf-8", errors="replace")[:1000]
                rate_limited = (
                    exc.code == 429
                    or (
                        exc.code == 403
                        and any(marker in detail.casefold() for marker in (
                            "rate limit", "secondary rate limit", "abuse detection"
                        ))
                    )
                )
                # Primary GitHub App installation exhaustion will reject every
                # subsequent request from this installation until reset. Do not
                # amplify it with exponential retries; the watchdog circuit-breaker
                # defers safely to the next scheduled checkpoint.
                installation_limit = "api rate limit exceeded for installation" in detail.casefold()
                retryable = (rate_limited and not installation_limit) or exc.code >= 500
                if retryable and attempt < max_attempts - 1:
                    retry_after = exc.headers.get("Retry-After") if exc.headers else None
                    try:
                        delay = min(15, max(1, int(retry_after))) if retry_after else min(8, 2 ** attempt)
                    except (TypeError, ValueError):
                        delay = min(8, 2 ** attempt)
                    print(
                        f"WARNING: GitHub API returned HTTP {exc.code}; "
                        f"retrying {method} {path} in {delay}s "
                        f"(attempt {attempt + 2}/{max_attempts})."
                    )
                    time.sleep(delay)
                    continue
                raise RuntimeError(
                    f"GitHub API {method} {path} failed: HTTP {exc.code}: {detail}"
                ) from exc
            except URLError as exc:
                if attempt < max_attempts - 1:
                    delay = min(8, 2 ** attempt)
                    print(
                        f"WARNING: GitHub API network error; retrying {method} {path} "
                        f"in {delay}s (attempt {attempt + 2}/{max_attempts})."
                    )
                    time.sleep(delay)
                    continue
                raise RuntimeError(f"GitHub API {method} {path} failed: {exc}") from exc

    def workflow_runs(
        self, workflow_file: str, target_date: date | None = None, *, refresh: bool = False
    ) -> list[dict[str, Any]]:
        """Fetch same-day history and independently include active runs.

        GitHub's workflow-runs collection can be crowded by many short-lived
        workflow_run callbacks. A long-running writer must still block a
        duplicate recovery dispatch even if it falls outside the history page
        returned for the day, so query in-progress runs separately first.
        """
        if workflow_file not in VALID_WORKFLOWS:
            raise ValueError(f"Unsupported discovery workflow: {workflow_file}")
        target = target_date or today_in_bangladesh()
        cache_key = (workflow_file, target)
        if refresh:
            self._workflow_runs_cache.pop(cache_key, None)
        if cache_key in self._workflow_runs_cache:
            return self._workflow_runs_cache[cache_key]

        local_start = datetime.combine(target, datetime.min.time(), tzinfo=BD_TZ)
        local_end = local_start + timedelta(days=1, seconds=-1)
        utc_start = local_start.astimezone(timezone.utc)
        utc_end = local_end.astimezone(timezone.utc)
        created = (
            f"{utc_start.strftime('%Y-%m-%dT%H:%M:%SZ')}.."
            f"{utc_end.strftime('%Y-%m-%dT%H:%M:%SZ')}"
        )
        path = f"actions/workflows/{quote(workflow_file)}/runs"
        # The exact same-day history query below includes queued, waiting,
        # in-progress, and completed runs. A separate status=in_progress query
        # is not authoritative: GitHub can report total_count > returned rows
        # during indexing transitions, causing safe recovery to fail even when
        # the full date-window history contains the active owner. Use one
        # complete, paginated source of truth for duplicate-sensitive decisions.
        all_runs: list[dict[str, Any]] = []
        # The REST endpoint supports up to 1,000 results per search. Use the
        # exact Bangladesh-day UTC window so yesterday's UTC runs do not crowd
        # out today's owner, then paginate the complete same-day history.
        max_pages = 10
        total_count = 0
        for page in range(1, max_pages + 1):
            result = self.request("GET", f"{path}?per_page=100&page={page}&created={quote(created)}")
            page_runs = result.get("workflow_runs", []) if isinstance(result, dict) else []
            all_runs.extend(page_runs)
            total_count = int(result.get("total_count", len(all_runs))) if isinstance(result, dict) else len(all_runs)
            if len(page_runs) < 100 or page * 100 >= total_count:
                break
        else:
            if total_count > max_pages * 100:
                raise RuntimeError(
                    f"Workflow history for {workflow_file} contains {total_count} "
                    "runs in one Bangladesh date, exceeding the 1,000-run safety "
                    "limit. Refusing to make a duplicate-sensitive owner decision "
                    "from incomplete history."
                )

        # Merge the independently queried active runs with the full history.
        # Prefer the active-status snapshot if the same run appears in both.
        by_id = {}
        for run in all_runs:
            run_id = run.get("id")
            if run_id is not None:
                by_id[int(run_id)] = run
        merged_runs = list(by_id.values())
        self._workflow_runs_cache[cache_key] = merged_runs
        return merged_runs

    def workflow_run_jobs(self, run_id: int, *, refresh: bool = False) -> list[dict[str, Any]]:
        """Return job outcomes, refreshing when a recovery decision needs current state."""
        key = int(run_id)
        if refresh:
            self._jobs_cache.pop(key, None)
        if key not in self._jobs_cache:
            result = self.request("GET", f"actions/runs/{key}/jobs?per_page=100")
            jobs = result.get("jobs", []) if isinstance(result, dict) else []
            self._jobs_cache[key] = jobs if isinstance(jobs, list) else []
        return self._jobs_cache[key]

    def dispatch(self, workflow_file: str) -> None:
        if workflow_file not in VALID_WORKFLOWS:
            raise ValueError(f"Unsupported discovery workflow: {workflow_file}")
        try:
            self.request(
                "POST",
                f"actions/workflows/{quote(workflow_file)}/dispatches",
                {
                    "ref": DEFAULT_BRANCH,
                    "inputs": {"watchdog_recovery": "true"},
                },
            )
        except RuntimeError as exc:
            if "HTTP 403" not in str(exc):
                raise
            # A refused dispatch means the credential cannot start Actions runs,
            # or the target does not accept workflow_dispatch. Say which
            # credential was used so the owner can fix the right secret or
            # setting. The token value is never included.
            raise RuntimeError(
                f"Dispatch of {workflow_file} was refused with HTTP 403 using the "
                f"{self.token_source} credential. Verify that this token can run "
                "workflows (Actions write), that the target workflow defines "
                "workflow_dispatch, and that repository Actions permissions allow "
                f"it. Original response: {exc}"
            ) from exc


def write_output(name: str, value: str) -> None:
    output_file = os.environ.get("GITHUB_OUTPUT")
    if output_file:
        with open(output_file, "a", encoding="utf-8") as stream:
            stream.write(f"{name}={value}\n")


def is_rate_limit_error(error: BaseException) -> bool:
    """Recognize GitHub App installation rate limits without masking other API failures."""
    message = str(error).casefold()
    return "api rate limit exceeded" in message or ("http 403" in message and "rate limit" in message)


def guard(workflow_file: str) -> int:
    repository = os.environ["GITHUB_REPOSITORY"]
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
    current_run_id = os.environ["GITHUB_RUN_ID"]
    client = GitHubActions(repository, token)

    # Query the current run directly instead of relying on the eventually
    # consistent workflow-runs collection. This also anchors the Bangladesh
    # date to when GitHub created the run, not when a queued job finally starts.
    try:
        current_run = client.request("GET", f"actions/runs/{current_run_id}")
    except RuntimeError as exc:
        if not is_rate_limit_error(exc):
            raise
        print(
            "WARNING: GitHub Actions API rate limit prevented the duplicate-run lookup. "
            "The workflow-level concurrency group serializes this writer, so this run is "
            "allowed to proceed instead of being incorrectly skipped."
        )
        write_output("should_run", "true")
        return 0
    if not isinstance(current_run, dict) or not current_run.get("created_at"):
        raise RuntimeError(f"Could not retrieve creation time for current run {current_run_id}.")
    expected_path = f".github/workflows/{workflow_file}"
    if current_run.get("path") and current_run["path"].split("@", 1)[0] != expected_path:
        raise RuntimeError(
            f"Current run {current_run_id} belongs to {current_run.get('path')}, "
            f"not {expected_path}."
        )
    target_date = bangladesh_date(current_run["created_at"])

    # Merge the directly fetched run into the collection so it is always
    # considered, even if the list endpoint has not indexed it yet.
    try:
        runs = client.workflow_runs(workflow_file, target_date)
    except RuntimeError as exc:
        if not is_rate_limit_error(exc):
            raise
        print(
            "WARNING: GitHub Actions API rate limit prevented the daily-run listing. "
            "The workflow-level concurrency group serializes this writer, so this run is "
            "allowed to proceed instead of being incorrectly skipped."
        )
        write_output("should_run", "true")
        return 0
    by_id = {int(run["id"]): run for run in runs if run.get("id") is not None}
    by_id[int(current_run_id)] = current_run
    todays = runs_for_date(list(by_id.values()), target_date)

    event = str(current_run.get("event") or "").casefold()
    head_commit = current_run.get("head_commit") or {}
    manual_retry = is_manual_retry(
        event,
        current_run.get("run_attempt", 1),
        workflow_file,
        str(head_commit.get("message") or ""),
    )
    execution_event = "workflow_dispatch" if manual_retry else event
    try:
        execute = should_current_run_execute(
            todays, current_run_id, target_date, client, event=execution_event,
            workflow_file=workflow_file,
        )
    except RuntimeError as exc:
        if not is_rate_limit_error(exc):
            raise
        print(
            "WARNING: GitHub Actions API rate limit prevented job-level owner verification. "
            "The serialized writer queue protects playlist mutations; allowing this run "
            "avoids a false workflow failure while the API limit recovers."
        )
        write_output("should_run", "true")
        return 0
    write_output("should_run", "true" if execute else "false")
    if execute and manual_retry:
        action = "dispatch" if event == "workflow_dispatch" else "rerun"
        print(
            f"Manual discovery {action} accepted: run {current_run_id} may refresh "
            f"{workflow_file} for Bangladesh date {target_date}; completed daily runs "
            f"do not block an explicit manual retry."
        )
    elif execute:
        print(
            f"Daily discovery owner confirmed: run {current_run_id} is the first "
            f"{workflow_file} run for Bangladesh date {target_date}."
        )
    else:
        if manual_retry:
            blockers = [
                run for run in todays
                if int(run.get("id") or -1) != int(current_run_id)
                and str(run.get("status") or "").casefold() != "completed"
            ]
            winner = min(
                blockers,
                key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
            )
            print(
                f"Skipping manual discovery run {current_run_id}: active run "
                f"{winner['id']} ({winner.get('event')}, {winner.get('status')}) "
                f"is already running {workflow_file} for Bangladesh date {target_date}."
            )
        else:
            print(
                f"Skipping duplicate daily discovery: an earlier active run or "
                f"successful required writer step already owns {workflow_file} "
                f"for Bangladesh date {target_date}."
            )
    return 0


def wait_for_epg_runs_to_settle(
    client,
    target_date: date,
    runs: list[dict[str, Any]],
    max_polls: int = 8,
    poll_interval: int = 10,
    sleep_fn=time.sleep,
) -> list[dict[str, Any]]:
    """Wait for same-day EPG runs to finish before deciding whether recovery is needed.

    A prior manual or scheduled EPG run may still be active at a watchdog
    checkpoint. Waiting lets the watchdog distinguish a real publication
    from a guard-only no-op.
    """
    def active_today(items):
        return [
            run for run in runs_for_date(items, target_date)
            if is_active_production_run(
                run, client, "epg-refresh.yml", refresh_jobs=True
            )
        ]

    active = active_today(runs)
    for poll in range(max_polls):
        if not active:
            return runs
        print(
            f"Waiting for {len(active)} same-day EPG run(s) to settle "
            f"before recovery decision ({poll + 1}/{max_polls})."
        )
        sleep_fn(poll_interval)
        # Force a fresh Actions API read on every poll. The ordinary daily
        # cache is intentionally retained for guards, but must never be reused
        # while waiting for a long-running publication owner to settle.
        runs = client.workflow_runs("epg-refresh.yml", target_date, refresh=True)
        active = active_today(runs)

    if active:
        print(
            f"EPG recovery deferred: {len(active)} same-day run(s) remain active "
            f"after {max_polls * poll_interval} seconds; the next watchdog checkpoint will re-check."
        )
    return runs


MAX_WATCHDOG_DISPATCHES_PER_DAY = 2


def watchdog_dispatch_count(
    runs: list[dict[str, Any]], current_revision: str | None = None
) -> int:
    """Count watchdog recovery dispatches for this revision's daily retry budget.

    A corrected main revision gets a fresh, bounded recovery budget so failed
    attempts against older code cannot permanently block validation of the fix.
    When the current revision is unknown, count all marked watchdog dispatches
    conservatively. Manual dispatches remain excluded by the run-name marker.
    """
    return sum(
        1
        for run in runs
        if str(run.get("event") or "").casefold() == "workflow_dispatch"
        and str(run.get("display_title") or "").strip().casefold() == "watchdog recovery"
        and (
            not current_revision
            or not str(run.get("head_sha") or "").strip()
            or str(run.get("head_sha") or "").strip() == current_revision
        )
    )


def active_blocking_writer(client, workflow_file: str, target_date: date) -> str | None:
    """Return the first writer workflow with a queued/running run today, if this workflow defers to writers."""
    for writer in DEFER_WHILE_WRITERS_ACTIVE.get(workflow_file, ()):
        for run in runs_for_date(client.workflow_runs(writer, target_date), target_date):
            if is_active_production_run(run, client, writer):
                return writer
    return None


def _recover_workflow(
    client, workflow_file: str, target_date: date, current_revision: str | None = None
) -> None:
    """Evaluate one workflow's daily obligation and dispatch it only if missing."""
    if not recovery_is_due(workflow_file):
        hour, minute = RECOVERY_AFTER_LOCAL[workflow_file]
        print(f"Recovery deferred for {workflow_file} until {hour:02d}:{minute:02d} Asia/Dhaka.")
        return
    runs = client.workflow_runs(workflow_file, target_date)
    if workflow_file == "epg-refresh.yml":
        runs = wait_for_epg_runs_to_settle(client, target_date, runs)
    todays = runs_for_date(runs, target_date)
    ordered_runs = sorted(
        todays,
        key=lambda run: (parse_github_timestamp(run["created_at"]), int(run["id"])),
    )
    owner = next(
        (
            run for run in ordered_runs
            if watchdog_run_blocks_retry(run, client, workflow_file)
        ),
        None,
    )
    if owner:
        print(
            f"No dispatch needed for {workflow_file}: an active/successful required "
            f"run already owns {target_date}; owner={owner['id']} "
            f"event={owner.get('event')} status={owner.get('status')} "
            f"conclusion={owner.get('conclusion')}."
        )
        return
    automatic_dispatches = watchdog_dispatch_count(todays, current_revision)
    if automatic_dispatches >= MAX_WATCHDOG_DISPATCHES_PER_DAY:
        print(
            f"Recovery circuit breaker OPEN for {workflow_file} on {target_date}: "
            f"{automatic_dispatches} automatic watchdog dispatches already ran "
            f"(daily limit {MAX_WATCHDOG_DISPATCHES_PER_DAY}). No further automatic "
            "dispatch will be sent for this workflow today; a new main revision "
            "does not reset the daily limit."
        )
        return
    busy_writer = active_blocking_writer(client, workflow_file, target_date)
    if busy_writer:
        print(
            f"Recovery for {workflow_file} deferred: {busy_writer} still has an active run for "
            f"{target_date}. The next writer completion or external checkpoint re-evaluates it."
        )
        return
    if todays:
        print(
            f"Retrying {workflow_file}: today's prior attempts all ended unsuccessfully "
            f"({len(todays)} run(s)); automatic recovery dispatch "
            f"{automatic_dispatches + 1}/{MAX_WATCHDOG_DISPATCHES_PER_DAY}."
        )
    print(
        f"No active or successful required job exists for {workflow_file} on Bangladesh date {target_date}; "
        f"dispatching recovery attempt {automatic_dispatches + 1}/{MAX_WATCHDOG_DISPATCHES_PER_DAY} "
        f"on {DEFAULT_BRANCH}."
    )
    client.dispatch(workflow_file)
    print(f"Dispatch accepted for {workflow_file}.")


def watchdog(workflow_files: list[str]) -> int:
    # Push-triggered watchdog runs must still recover workflows that were not
    # triggered by the pushed paths. Existing active/successful-job checks and
    # each target workflow's daily guard prevent duplicate writers.
    repository = os.environ["GITHUB_REPOSITORY"]
    token = os.environ.get("GH_TOKEN", "").strip()
    if not token:
        print(
            "WARNING: Watchdog recovery was not attempted because "
            "GITHUB_TOKEN is not available. Ensure the watchdog job grants Actions write permission "
            "with Actions write permission and access to this repository; "
            "the workflow will not fall back to the restricted GitHub App token."
        )
        return 0
    target_date = today_in_bangladesh()
    client = GitHubActions(repository, token)
    # For workflow_run/schedule events, GITHUB_SHA resolves to the current
    # default-branch revision. A fixed daily retry budget must not block a
    # corrected main revision after earlier attempts failed on older code.
    current_revision = os.environ.get("GITHUB_SHA") or None

    # Each workflow is evaluated independently. On 2026-11-19 an installation
    # rate-limit 403 raised out of the first workflow's lookup and aborted the
    # whole run, so EPG and discovery were never even checked. A failure for one
    # workflow is now recorded, the remaining workflows are still evaluated, and
    # the run then fails visibly instead of silently skipping recovery.
    failures: list[str] = []
    for workflow_file in workflow_files:
        try:
            _recover_workflow(client, workflow_file, target_date, current_revision)
        except RuntimeError as exc:
            detail = " ".join(str(exc).split())[:300]
            if is_rate_limit_error(exc):
                # Installation-wide limits affect every workflow query. Stop
                # immediately instead of issuing six more doomed requests or
                # dispatching without reliable duplicate-run evidence. The next
                # independent checkpoint will retry after GitHub resets the quota.
                print(
                    "WARNING: GitHub App installation API rate limit reached while "
                    f"checking {workflow_file}. Deferring remaining recovery checks "
                    "to the next watchdog checkpoint; no unverified dispatches were sent. "
                    f"Details: {detail}"
                )
                break
            failures.append(workflow_file)
            print(f"ERROR: Recovery check for {workflow_file} failed: {detail}")
    if failures:
        print(
            "ERROR: Watchdog could not complete recovery for: "
            f"{', '.join(failures)}. The remaining workflows were still evaluated."
        )
        return 1
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        raise SystemExit(
            "Usage: discovery_schedule_guard.py guard <workflow.yml> | "
            "watchdog <workflow1.yml> <workflow2.yml> [workflow3.yml ...]"
        )
    mode = argv[0]
    if mode == "guard" and len(argv) == 2:
        return guard(argv[1])
    if mode == "watchdog" and len(argv) >= 3:
        return watchdog(argv[1:])
    raise SystemExit("Invalid arguments")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
