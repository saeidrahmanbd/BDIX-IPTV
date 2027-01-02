import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import re
import sqlite3
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "automation" / "reliability" / "workflow_registry.json"
SCHEMA_PATH = ROOT / "automation" / "reliability" / "schema.sql"
WORKFLOWS = ROOT / ".github" / "workflows"

EXPECTED = {
    "iptv_new_channel_discovery": ("new-channel-discovery.yml", "05:08", "8 23 * * *", "discover"),
    "international_channel_discovery": ("international-channel-discovery.yml", "05:18", "18 23 * * *", "discover"),
    "playlist_logo_localization": ("playlist-logo-localization.yml", "05:28", "28 23 * * *", "localize"),
    "international_stream_health": ("international-stream-health.yml", "05:39", "39 23 * * *", "check"),
    "iptv_playlist_maintenance": ("iptv-maintenance.yml", "05:48", "48 23 * * *", "maintain"),
    "epg_refresh": ("epg-refresh.yml", "06:08", "8 0 * * *", "refresh"),
}


class ReliabilityFoundationTests(unittest.TestCase):
    def test_registry_has_six_unique_stable_workflow_ids(self):
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["timezone"], "Asia/Dhaka")
        workflows = data["workflows"]
        self.assertEqual(len(workflows), 6)
        ids = [item["id"] for item in workflows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), set(EXPECTED))

    def test_registry_matches_live_workflow_schedules_and_job_ids(self):
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        for item in data["workflows"]:
            filename, local_time, cron, job_id = EXPECTED[item["id"]]
            self.assertEqual(item["workflow_file"], filename)
            self.assertEqual(item["expected_local_time"], local_time)
            self.assertEqual(item["expected_utc_cron"], cron)
            self.assertEqual(item["required_job_id"], job_id)
            source = (WORKFLOWS / filename).read_text(encoding="utf-8")
            self.assertIn(f"cron: '{cron}'", source)
            self.assertRegex(source, rf"(?m)^  {re.escape(job_id)}:")

    def test_worker_registry_matches_canonical_registry_in_production_and_preview(self):
        canonical = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        config_path = ROOT / "automation" / "reliability" / "worker" / "wrangler.toml"
        config = tomllib.loads(config_path.read_text(encoding="utf-8"))
        production = json.loads(config["vars"]["REGISTRY_JSON"])
        preview = json.loads(config["previews"]["vars"]["REGISTRY_JSON"])
        self.assertEqual(production, canonical)
        self.assertEqual(preview, canonical)

    def test_removed_repository_snapshot_is_not_regenerated(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("<!-- REPOSITORY_STATS:START -->", readme)
        self.assertNotIn("<!-- REPOSITORY_STATS:END -->", readme)
        self.assertNotIn("Live Repository Snapshot", readme)
        self.assertNotIn("Master Playlist EPG & quality snapshot", readme)
        workflow = (WORKFLOWS / "readme-channel-showcase.yml").read_text(encoding="utf-8")
        self.assertNotIn("update_readme_stats.py", workflow)

    def test_every_registered_workflow_coalesces_duplicates_and_queues_distinct_writers(self):
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        for item in data["workflows"]:
            source = (WORKFLOWS / item["workflow_file"]).read_text(encoding="utf-8")
            with self.subTest(workflow=item["id"]):
                top_level = source.split("\njobs:", 1)[0]
                writer_jobs = source.split("\njobs:", 1)[1]
                if item["id"] == "iptv_playlist_maintenance":
                    # Maintenance keeps its writer lock on the mutating job only;
                    # read-only dashboard recovery must not occupy the shared queue.
                    self.assertNotIn("concurrency:", top_level)
                    maintain_parts = writer_jobs.split("\n  maintain:\n", 1)
                    self.assertEqual(len(maintain_parts), 2)
                    maintain_body = maintain_parts[1].split("\n  dashboard_recovery:", 1)[0]
                    self.assertIn("group: iptv-playlist-main-writer-v5", maintain_body)
                    self.assertIn("cancel-in-progress: false", maintain_body)
                    self.assertIn("queue: max", maintain_body)
                    if "\n  dashboard_recovery:" in writer_jobs:
                        recovery_body = writer_jobs.split("\n  dashboard_recovery:", 1)[1]
                        self.assertNotIn("iptv-playlist-main-writer-v5", recovery_body)
                    continue
                if item["id"] == "iptv_new_channel_discovery":
                    # Guard and writer queue separately (never a coalescing
                    # workflow-level group that drops pending manual retries).
                    self.assertNotIn("concurrency:", top_level)
                    guard_body = writer_jobs.split("\n  discover:", 1)[0]
                    self.assertIn("group: iptv-new-channel-discovery-guard-v1", guard_body)
                    self.assertIn("queue: max", guard_body)
                    self.assertIn("group: iptv-playlist-main-writer-v5", writer_jobs)
                    self.assertIn("cancel-in-progress: false", writer_jobs)
                    self.assertIn("queue: max", writer_jobs)
                    continue
                if item["id"] == "epg_refresh":
                    # Guard and XMLTV publisher queue independently. The publisher
                    # must not hold the shared playlist-writer lock; dashboard
                    # snapshots remain serialized by their dedicated writer job.
                    self.assertNotIn("concurrency:", top_level)
                    guard_body = writer_jobs.split("\n  refresh:", 1)[0]
                    self.assertIn("group: epg-refresh-daily-guard-v1", guard_body)
                    self.assertIn("queue: max", guard_body)
                    refresh_body = writer_jobs.split("\n  refresh:", 1)[1].split("\n  publish_dashboard:", 1)[0]
                    self.assertIn("group: epg-refresh-publisher-v3", refresh_body)
                    self.assertIn("cancel-in-progress: false", refresh_body)
                    self.assertIn("queue: max", refresh_body)
                    self.assertNotIn("group: iptv-playlist-main-writer-v5", refresh_body)
                    self.assertIn("validate_report_freshness.py --mode epg", refresh_body)
                    self.assertIn("group: iptv-playlist-main-writer-v5", writer_jobs.split("\n  publish_dashboard:", 1)[1])
                    continue
                self.assertIn("concurrency:", top_level)
                self.assertIn("cancel-in-progress: false", top_level)
                if item["id"] in {"playlist_logo_localization", "iptv_playlist_maintenance"}:
                    # These workflows receive no-op workflow_run callbacks as well as real push events.
                    # Queue all events so callbacks cannot replace a pending production push.
                    pass
                elif item["id"] == "international_stream_health":
                    # Health probes are expensive and must preserve each requested run;
                    # their own queue is separate from the shared playlist-writer queue.
                    self.assertIn("queue: max", top_level)
                else:
                    # Other workflows intentionally coalesce to one newest pending run.
                    self.assertNotIn("queue: max", top_level)
                # Playlist-changing writers serialize on one shared lock.
                self.assertIn("group: iptv-playlist-main-writer-v5", writer_jobs)
                self.assertIn("cancel-in-progress: false", writer_jobs)
                self.assertIn("queue: max", writer_jobs)

    def test_auxiliary_writer_callbacks_are_coalesced_before_the_shared_queue(self):
        for filename in (
            "changelog.yml",
            "logo-localization.yml",
            "one-time-international-import.yml",
        ):
            source = (WORKFLOWS / filename).read_text(encoding="utf-8")
            with self.subTest(workflow=filename):
                top_level, jobs = source.split("\njobs:", 1)
                self.assertIn("concurrency:", top_level)
                self.assertIn("cancel-in-progress: false", top_level)
                self.assertNotIn("queue: max", top_level)
                self.assertIn("group: iptv-playlist-main-writer-v5", jobs)
                self.assertIn("queue: max", jobs)

        xtream = (WORKFLOWS / "check-xtream.yml").read_text(encoding="utf-8")
        self.assertNotIn("queue: max", xtream.split("\njobs:", 1)[0])

    def test_registry_does_not_authorize_playlist_policy_changes(self):
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        for item in data["workflows"]:
            self.assertEqual(item["completion_contract"], "bdix-automation-completion-v1")
        docs = (ROOT / "docs" / "automation-reliability" / "architecture.md").read_text(encoding="utf-8")
        self.assertIn("IPTV-Playlist.m3u", docs)
        self.assertIn("missed day resets", docs)

    def test_d1_schema_applies_and_enforces_unique_daily_obligations(self):
        connection = sqlite3.connect(":memory:")
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        connection.execute(
            """INSERT INTO reliability_executions
            (execution_key, workflow_id, business_date, registry_version, expected_at_utc,
             state, created_at_utc, updated_at_utc)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            ("key-1", "iptv_new_channel_discovery", "2026-11-16", "v1",
             "2026-11-15T23:00:00Z", "EXPECTED", "2026-11-15T23:00:00Z", "2026-11-15T23:00:00Z"),
        )
        with self.assertRaises(sqlite3.IntegrityError):
            connection.execute(
                """INSERT INTO reliability_executions
                (execution_key, workflow_id, business_date, registry_version, expected_at_utc,
                 state, created_at_utc, updated_at_utc)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                ("key-2", "iptv_new_channel_discovery", "2026-11-16", "v1",
                 "2026-11-15T23:00:00Z", "EXPECTED", "2026-11-15T23:00:00Z", "2026-11-15T23:00:00Z"),
            )
        connection.close()


if __name__ == "__main__":
    unittest.main()
