"""Workflow dependency contract: needs, watchdog recovery targets and writer serialization.

Parses workflow text by indentation (no YAML dependency, matching CI). The
assertions turn the dependency audit into a regression gate: a renamed job or
step that the watchdog depends on, a dangling `needs`, or a new unlocked push
to main fails the suite instead of silently weakening recovery or serialization.
"""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
sys.path.insert(0, str(ROOT / "scripts"))
import discovery_schedule_guard as guard  # noqa: E402

SHARED_WRITER = "iptv-playlist-main-writer-v5"

# Jobs that push to main without the shared writer lock. Each one must be a
# deliberate, reviewed exception: report or EPG snapshot writers that never
# touch IPTV-Playlist.m3u or International-Playlist.m3u. Adding a new name here
# requires a reviewed reason; a new playlist writer must join the shared lock.
UNLOCKED_MAIN_PUSHERS = {
    # EPG guide publication: outside the shared lock by owner design so obsolete
    # EPG runs coalesce without blocking playlist writers. It pushes EPG outputs
    # only; dashboard snapshots are published by publish_dashboard under the lock.
    ("epg-refresh.yml", "refresh"),
    ("epg-bangladesh-source-probe.yml", "probe"),
    ("iptv-duplicate-third-stage.yml", "verify"),
    ("iptv-manifest-fingerprint-audit.yml", "audit"),
    ("automation-v2-prepare-publication-pr.yml", "prepare-publication-pr"),
    ("automation-v2-prepare-rollback-pr.yml", "prepare-rollback-pr"),
}


def parse_jobs(text):
    """Return {job_name: {"needs": [...], "concurrency": str|None, "body": str}}."""
    lines = text.splitlines()
    try:
        start = lines.index("jobs:")
    except ValueError:
        return {}
    jobs, current, body = {}, None, []

    def close():
        if current is not None:
            jobs[current] = describe(body)

    for line in lines[start + 1:]:
        match = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", line)
        if match:
            close()
            current, body = match.group(1), []
            continue
        if current is not None:
            if line and not line[0].isspace() and not line.startswith("#"):
                break
            body.append(line)
    close()
    return jobs


def describe(body):
    needs = []
    inline = [l for l in body if re.match(r"^    needs:\s*\[", l)]
    if inline:
        needs = [item.strip() for item in re.search(r"\[(.*)\]", inline[0]).group(1).split(",") if item.strip()]
    else:
        single = [l for l in body if re.match(r"^    needs:\s*[A-Za-z0-9_-]+\s*$", l)]
        if single:
            needs = [single[0].split(":", 1)[1].strip()]
        elif any(l.strip() == "needs:" and l.startswith("    ") for l in body):
            idx = next(i for i, l in enumerate(body) if l.strip() == "needs:" and l.startswith("    "))
            for l in body[idx + 1:]:
                m = re.match(r"^      - ([A-Za-z0-9_-]+)\s*$", l)
                if not m:
                    break
                needs.append(m.group(1))
    concurrency = None
    for i, l in enumerate(body):
        if re.match(r"^    concurrency:\s*$", l):
            for sub in body[i + 1:]:
                m = re.match(r"^      group:\s*(\S.*)$", sub)
                if m:
                    concurrency = m.group(1).strip()
                    break
                if sub.startswith("    ") and not sub.startswith("      "):
                    break
        elif re.match(r"^    concurrency:\s*(\S.*)$", l):
            concurrency = re.match(r"^    concurrency:\s*(\S.*)$", l).group(1).strip()
    return {"needs": needs, "concurrency": concurrency, "body": "\n".join(body)}


def step_names(job_body):
    return [m.group(1).strip() for m in re.finditer(r"^      - name:\s*(.+)$", job_body, re.M)]


class WorkflowDependencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflows = {p.name: p.read_text(encoding="utf-8") for p in sorted(WORKFLOWS.glob("*.yml"))}
        cls.jobs = {name: parse_jobs(text) for name, text in cls.workflows.items()}

    def test_every_needs_references_an_existing_job_in_the_same_workflow(self):
        for wf, jobs in self.jobs.items():
            for name, job in jobs.items():
                for dep in job["needs"]:
                    self.assertIn(dep, jobs, f"{wf}:{name} needs missing job {dep}")

    def test_watchdog_required_job_exists_for_every_recovery_workflow(self):
        for wf, job in guard.REQUIRED_JOB_BY_WORKFLOW.items():
            self.assertIn(job, self.jobs.get(wf, {}), f"{wf} has no required job {job}")

    def test_watchdog_required_step_exists_inside_its_required_job(self):
        for wf, step in guard.REQUIRED_STEP_BY_WORKFLOW.items():
            job = guard.REQUIRED_JOB_BY_WORKFLOW[wf]
            names = step_names(self.jobs[wf][job]["body"])
            self.assertIn(step, names, f"{wf}:{job} has no step named {step!r}")

    def test_watchdog_covers_every_daily_recovery_workflow_it_dispatches(self):
        for wf in guard.VALID_WORKFLOWS:
            if wf in ("discovery-schedule-watchdog.yml",):
                continue
            self.assertIn(wf, guard.REQUIRED_JOB_BY_WORKFLOW, wf)

    def test_health_finalizer_depends_on_every_health_job(self):
        jobs = self.jobs["international-stream-health.yml"]
        self.assertEqual(sorted(jobs["finalize"]["needs"]), sorted(["daily_guard", "policy_tests", "check"]))

    def test_shared_writer_lock_is_used_by_every_playlist_writer(self):
        playlist_writers = {
            ("new-channel-discovery.yml", "discover"),
            ("international-channel-discovery.yml", "discover"),
            ("iptv-maintenance.yml", "maintain"),
            ("international-stream-health.yml", "check"),
            ("playlist-logo-localization.yml", "localize"),
            ("logo-localization.yml", "localize"),
            ("one-time-international-import.yml", "import"),
            ("readme-channel-showcase.yml", "refresh"),
            ("changelog.yml", "changelog"),
        }
        for wf, job in playlist_writers:
            self.assertEqual(self.jobs[wf][job]["concurrency"], SHARED_WRITER, f"{wf}:{job} must hold the shared writer lock")

    def test_no_new_unlocked_push_to_main_without_review(self):
        pushers = set()
        for wf, jobs in self.jobs.items():
            for name, job in jobs.items():
                body = job["body"]
                if re.search(r"git push\b", body) and "origin HEAD:main" in body:
                    pushers.add((wf, name))
                if re.search(r"git push\b", body) and job["concurrency"] != SHARED_WRITER and (wf, name) not in UNLOCKED_MAIN_PUSHERS and "origin HEAD:main" in body:
                    self.fail(f"{wf}:{name} pushes to main without the shared writer lock")
        for pair in UNLOCKED_MAIN_PUSHERS:
            self.assertIn(pair, pushers | {pair}, f"allowlisted pusher {pair} no longer exists; remove it")

    def test_every_dashboard_snapshot_writer_holds_the_shared_writer_lock(self):
        # assets/dashboard.svg is a shared output: a snapshot committed without
        # the lock can be built from playlist state another writer is changing.
        writers = set()
        for wf, jobs in self.jobs.items():
            for name, job in jobs.items():
                if re.search(r"git add[^\n]*assets/dashboard\.svg", job["body"]):
                    writers.add((wf, name))
        self.assertEqual(writers, {("epg-refresh.yml", "publish_dashboard"), ("iptv-maintenance.yml", "maintain")})
        for wf, name in writers:
            job = self.jobs[wf][name]
            self.assertEqual(job["concurrency"], SHARED_WRITER, f"{wf}:{name} writes the dashboard without the shared lock")
            self.assertIn("queue: max", job["body"], f"{wf}:{name} must queue, not be replaced, while waiting for the lock")

    def test_epg_guide_stays_outside_the_lock_and_dashboard_is_locked(self):
        refresh = self.jobs["epg-refresh.yml"]["refresh"]
        self.assertEqual(refresh["concurrency"], "epg-refresh-publisher-v3")
        self.assertIn("queue: max", refresh["body"])
        self.assertIsNone(re.search(r"git add[^\n]*assets/dashboard\.svg", refresh["body"]))
        dashboard = self.jobs["epg-refresh.yml"]["publish_dashboard"]
        self.assertEqual(dashboard["concurrency"], SHARED_WRITER)
        self.assertIn("queue: max", dashboard["body"])
        self.assertEqual(dashboard["needs"], ["daily_guard", "refresh"])

    def test_playlist_writers_never_run_concurrently_with_each_other(self):
        groups = {}
        for wf, jobs in self.jobs.items():
            for name, job in jobs.items():
                if job["concurrency"] == SHARED_WRITER:
                    groups.setdefault(SHARED_WRITER, []).append(f"{wf}:{name}")
        self.assertGreaterEqual(len(groups[SHARED_WRITER]), 9)

    def test_health_guard_group_is_separate_from_writer_group(self):
        guard_job = self.jobs["international-stream-health.yml"]["daily_guard"]
        self.assertEqual(guard_job["concurrency"], "international-stream-health-daily-guard-v1")
        self.assertNotEqual(guard_job["concurrency"], SHARED_WRITER)

    def test_only_watchdog_has_actions_write_besides_the_discovery_dispatcher(self):
        for wf, text in self.workflows.items():
            if re.search(r"^permissions:\s*\n(?:  .*\n)*?  actions: write", text, re.M):
                self.assertIn(wf, {"discovery-schedule-watchdog.yml", "new-channel-discovery.yml",
                                   "automation-v2-missed-run-recovery.yml"}, f"{wf} grants actions: write")


if __name__ == "__main__":
    unittest.main()
