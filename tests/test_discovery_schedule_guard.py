"""Tests for daily discovery scheduling and duplicate-run protection."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
from datetime import date, datetime
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import discovery_schedule_guard as guard


class DiscoveryScheduleGuardTests(unittest.TestCase):
    def setUp(self):
        self.today = date(2026, 11, 7)

    def test_epg_publication_requires_current_iptv_fingerprint_only(self):
        import hashlib
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir()
            (root / "epg").mkdir()
            iptv = b"#EXTM3U\\niptv"
            (root / "IPTV-Playlist.m3u").write_bytes(iptv)
            (root / "epg" / "epg.xml").write_text("<tv><channel id='x'/></tv>", encoding="utf-8")
            report = "\\n".join([
                "Generated: **2026-11-29T07:40:27+00:00**",
                f"IPTV-Playlist.m3u SHA-256: **{hashlib.sha256(iptv).hexdigest()}**",
            ])
            (root / "reports" / "epg-playlist-audit.md").write_text(report, encoding="utf-8")
            (root / "reports" / "epg-publish-freshness.md").write_text(
                "Checked: **2026-11-29T07:40:27+00:00**\\nStatus: **PASS**", encoding="utf-8"
            )

            # International playlist is neither required nor part of EPG freshness.
            self.assertTrue(guard.epg_publication_matches_inputs(root, date(2026, 11, 29)))
            (root / "International-Playlist.m3u").write_bytes(b"#EXTM3U\\nchanged")
            self.assertTrue(guard.epg_publication_matches_inputs(root, date(2026, 11, 29)))

            # The primary IPTV playlist remains strictly fingerprint-protected.
            (root / "IPTV-Playlist.m3u").write_bytes(iptv + b"\\nchanged")
            self.assertFalse(guard.epg_publication_matches_inputs(root, date(2026, 11, 29)))

    def test_successful_but_stale_epg_run_does_not_satisfy_watchdog(self):
        run = {
            "id": 901, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-29T00:15:00Z",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "success",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "success"}]}],
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=False):
            self.assertFalse(guard.watchdog_run_blocks_retry(run, workflow_file="epg-refresh.yml"))

    def test_successful_but_stale_international_health_run_does_not_satisfy_watchdog(self):
        run = {
            "id": 902, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-29T00:15:00Z",
            "jobs": [{"name": "check", "status": "completed", "conclusion": "success",
                      "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["international-stream-health.yml"], "conclusion": "success"}]}],
        }
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=False):
            self.assertFalse(guard.watchdog_run_blocks_retry(run, workflow_file="international-stream-health.yml"))
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=True):
            self.assertTrue(guard.watchdog_run_blocks_retry(run, workflow_file="international-stream-health.yml"))

    def test_maintenance_publication_requires_exact_run_marker(self):
        import hashlib, json, tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir()
            playlist = b"#EXTM3U\\nowner-curated"
            (root / "IPTV-Playlist.m3u").write_bytes(playlist)
            digest = hashlib.sha256(playlist).hexdigest()
            (root / "reports" / "maintenance-report.md").write_text(f"Generated: **2026-11-29T07:40:27+06:00**\\nSource playlist SHA-256: **{digest}**", encoding="utf-8")
            marker = {"run_id": 904, "bangladesh_date": "2026-11-29", "iptv_playlist_sha256": digest}
            (root / "reports" / "maintenance-publication.json").write_text(json.dumps(marker), encoding="utf-8")
            self.assertTrue(guard.maintenance_publication_matches_inputs(root, date(2026, 11, 29), 904))
            self.assertFalse(guard.maintenance_publication_matches_inputs(root, date(2026, 11, 29), 903))

    def test_international_health_fingerprint_ignores_metadata_but_detects_url_changes(self):
        import hashlib
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir()
            url = "https://example.test/live/channel.m3u8"
            playlist = f'#EXTM3U\n#EXTINF:-1 tvg-logo="logos/old.png",Channel\n{url}\n'
            (root / "International-Playlist.m3u").write_text(playlist, encoding="utf-8")
            digest = guard.stream_url_inventory_sha256(playlist)
            report = "\n".join([
                "Generated: **2026-11-29T00:15:00+00:00**",
                "Bangladesh check date: **2026-11-29**",
                f"International-Playlist.m3u SHA-256: **{hashlib.sha256(playlist.encode()).hexdigest()}**",
                f"Stream URL inventory SHA-256: **{digest}**",
            ])
            (root / "reports" / "international-stream-health.md").write_text(report, encoding="utf-8")
            target = date(2026, 11, 29)
            self.assertTrue(guard.international_health_publication_matches_inputs(root, target))
            metadata_changed = playlist.replace("logos/old.png", "logos/new.png")
            (root / "International-Playlist.m3u").write_text(metadata_changed, encoding="utf-8")
            self.assertTrue(guard.international_health_publication_matches_inputs(root, target))
            url_changed = metadata_changed.replace(url, "https://example.test/live/replacement.m3u8")
            (root / "International-Playlist.m3u").write_text(url_changed, encoding="utf-8")
            self.assertFalse(guard.international_health_publication_matches_inputs(root, target))

    def test_legacy_international_health_report_keeps_full_file_validation(self):
        import hashlib
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir()
            playlist = '#EXTM3U\n#EXTINF:-1,Channel\nhttps://example.test/live/channel.m3u8\n'
            (root / "International-Playlist.m3u").write_text(playlist, encoding="utf-8")
            digest = hashlib.sha256(playlist.encode()).hexdigest()
            report = (
                "Generated: **2026-11-29T00:15:00+00:00**\n"
                "Bangladesh check date: **2026-11-29**\n"
                f"International-Playlist.m3u SHA-256: **{digest}**\n"
            )
            (root / "reports" / "international-stream-health.md").write_text(report, encoding="utf-8")
            self.assertTrue(guard.international_health_publication_matches_inputs(root, date(2026, 11, 29)))
            (root / "International-Playlist.m3u").write_text(playlist.replace("Channel", "Renamed"), encoding="utf-8")
            self.assertFalse(guard.international_health_publication_matches_inputs(root, date(2026, 11, 29)))

    def test_successful_but_stale_maintenance_run_does_not_satisfy_watchdog(self):
        run = {
            "id": 903, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-29T00:15:00Z",
            "jobs": [{"name": "maintain", "status": "completed", "conclusion": "success",
                      "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["iptv-maintenance.yml"], "conclusion": "success"}]}],
        }
        with patch.object(guard, "maintenance_publication_matches_inputs", return_value=False):
            self.assertFalse(guard.watchdog_run_blocks_retry(run, workflow_file="iptv-maintenance.yml"))
        with patch.object(guard, "maintenance_publication_matches_inputs", return_value=True):
            self.assertTrue(guard.watchdog_run_blocks_retry(run, workflow_file="iptv-maintenance.yml"))

    def test_epg_publication_requires_same_bangladesh_date_and_pass_status(self):
        import hashlib
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir(); (root / "epg").mkdir()
            iptv = b"#EXTM3U"
            (root / "IPTV-Playlist.m3u").write_bytes(iptv)
            (root / "epg" / "epg.xml").write_text("<tv/>", encoding="utf-8")
            digest = hashlib.sha256(iptv).hexdigest()
            (root / "reports" / "epg-playlist-audit.md").write_text(
                f"Generated: **2026-11-28T07:40:27+00:00**\\nIPTV-Playlist.m3u SHA-256: **{digest}**",
                encoding="utf-8"
            )
            (root / "reports" / "epg-publish-freshness.md").write_text(
                "Checked: **2026-11-29T07:40:27+00:00**\\nStatus: **FAIL**", encoding="utf-8"
            )
            # International playlist is deliberately absent: only date/PASS and IPTV matter.
            self.assertFalse(guard.epg_publication_matches_inputs(root, date(2026, 11, 29)))
    def test_workflow_run_listing_uses_exact_bangladesh_date_utc_window(self):
        client = guard.GitHubActions("owner/repo", "token")
        calls = []

        def fake_request(method, path, payload=None):
            calls.append((method, path))
            return {"total_count": 0, "workflow_runs": []}

        client.request = fake_request
        client.workflow_runs("new-channel-discovery.yml", self.today)
        self.assertEqual(len(calls), 1)
        self.assertNotIn("status=in_progress", calls[0][1])
        self.assertIn(
            "created=2026-11-06T18%3A00%3A00Z..2026-11-07T17%3A59%3A59Z",
            calls[0][1],
        )

    def test_workflow_run_listing_is_cached_and_paginates_all_same_day_runs(self):
        client = guard.GitHubActions("owner/repo", "token")
        calls = []

        def fake_request(method, path, payload=None):
            calls.append(path)
            import re
            page = int(re.search(r"[?&]page=(\d+)", path).group(1))
            count = min(100, 350 - (page - 1) * 100)
            runs = [{"id": (page - 1) * 100 + i, "status": "completed"} for i in range(count)]
            if page == 1:
                runs[0].update({"status": "in_progress", "event": "workflow_run"})
            return {"total_count": 350, "workflow_runs": runs}

        client.request = fake_request
        first = client.workflow_runs("new-channel-discovery.yml", self.today)
        second = client.workflow_runs("new-channel-discovery.yml", self.today)
        self.assertEqual(len(first), 350)
        self.assertTrue(any(run["id"] == 0 and run["status"] == "in_progress" for run in first))
        self.assertEqual(first, second)
        self.assertEqual(len(calls), 4)

    def test_workflow_run_listing_fails_closed_above_one_thousand_runs(self):
        client = guard.GitHubActions("owner/repo", "token")
        calls = []

        def fake_request(method, path, payload=None):
            calls.append(path)
            return {
                "total_count": 1001,
                "workflow_runs": [{"id": len(calls)} for _ in range(100)],
            }

        client.request = fake_request
        with self.assertRaisesRegex(RuntimeError, "exceeding the 1,000-run safety limit"):
            client.workflow_runs("new-channel-discovery.yml", self.today)
        self.assertEqual(len(calls), 10)

    def test_active_run_is_not_lost_when_history_page_contains_only_completed_runs(self):
        client = guard.GitHubActions("owner/repo", "token")

        def fake_request(method, path, payload=None):
            return {
                "total_count": 100,
                "workflow_runs": [
                    {
                        "id": 47776560855 if i == 0 else i,
                        "status": "in_progress" if i == 0 else "completed",
                        "event": "workflow_run",
                        "created_at": "2026-12-07T08:01:00Z",
                    }
                    for i in range(100)
                ],
            }

        client.request = fake_request
        runs = client.workflow_runs("epg-refresh.yml", date(2026, 12, 7))
        active = next(run for run in runs if run["id"] == 47776560855)
        client.workflow_run_jobs = lambda run_id: [{
            "name": "refresh",
            "status": "in_progress",
            "conclusion": None,
        }]
        self.assertTrue(guard.is_active_production_run(active, client, "epg-refresh.yml"))
        self.assertTrue(guard.run_blocks_retry(active, client=client, workflow_file="epg-refresh.yml"))

    def test_in_progress_push_with_skipped_required_job_does_not_block_watchdog(self):
        client = guard.GitHubActions("owner/repo", "token")
        push_run = {
            "id": 47791211292,
            "event": "push",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-12-07T09:33:00Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "completed", "conclusion": "success"},
            {"name": "maintain", "status": "completed", "conclusion": "skipped"},
            {"name": "dashboard_recovery", "status": "completed", "conclusion": "skipped"},
        ]
        self.assertFalse(guard.is_active_production_run(
            push_run, client, "iptv-maintenance.yml"
        ))
        self.assertFalse(guard.run_blocks_retry(
            push_run, client=client, workflow_file="iptv-maintenance.yml"
        ))

    def test_in_progress_direct_run_with_only_preflight_job_does_not_own_slot(self):
        client = guard.GitHubActions("owner/repo", "token")
        cases = [
            ("schedule", "international-channel-discovery.yml", "policy_tests"),
            ("workflow_dispatch", "epg-refresh.yml", "daily_guard"),
            ("push", "iptv-maintenance.yml", "daily_guard"),
        ]
        for event, workflow_file, active_job in cases:
            with self.subTest(event=event, workflow_file=workflow_file):
                run = {
                    "id": 47791211300,
                    "event": event,
                    "status": "in_progress",
                    "conclusion": None,
                    "created_at": "2026-12-19T04:50:00Z",
                }
                client.workflow_run_jobs = lambda run_id, name=active_job: [
                    {"name": name, "status": "in_progress", "conclusion": None},
                ]
                self.assertFalse(guard.is_active_production_run(run, client, workflow_file))
                self.assertFalse(guard.run_blocks_retry(
                    run, client=client, workflow_file=workflow_file
                ))

    def test_in_progress_push_blocks_only_while_required_writer_job_is_active(self):
        client = guard.GitHubActions("owner/repo", "token")
        push_run = {
            "id": 47791211293,
            "event": "push",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-12-07T09:33:00Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "completed", "conclusion": "success"},
            {"name": "maintain", "status": "in_progress", "conclusion": None},
        ]
        self.assertTrue(guard.is_active_production_run(
            push_run, client, "iptv-maintenance.yml"
        ))
        self.assertTrue(guard.run_blocks_retry(
            push_run, client=client, workflow_file="iptv-maintenance.yml"
        ))

    def test_active_workflow_run_callback_with_only_guard_job_does_not_block_recovery(self):
        client = guard.GitHubActions("owner/repo", "token")
        callback = {
            "id": 47790007915,
            "event": "workflow_run",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-12-07T09:26:43Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "in_progress", "conclusion": None},
            {"name": "check", "status": "skipped", "conclusion": "skipped"},
        ]
        self.assertFalse(guard.is_active_production_run(callback, client, "international-stream-health.yml"))
        self.assertFalse(guard.run_blocks_retry(
            callback, client=client, workflow_file="international-stream-health.yml"
        ))

    def test_active_workflow_run_callback_blocks_when_real_required_job_is_queued(self):
        client = guard.GitHubActions("owner/repo", "token")
        callback = {
            "id": 47790007916,
            "event": "workflow_run",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-12-07T09:26:43Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "completed", "conclusion": "success"},
            {"name": "discover", "status": "queued", "conclusion": None},
        ]
        self.assertTrue(guard.is_active_production_run(callback, client, "new-channel-discovery.yml"))
        self.assertTrue(guard.run_blocks_retry(
            callback, client=client, workflow_file="new-channel-discovery.yml"
        ))

    def test_completed_guard_only_workflow_callback_does_not_own_daily_slot(self):
        client = guard.GitHubActions("owner/repo", "token")
        callback = {
            "id": 47790007917,
            "event": "workflow_run",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-12-07T09:26:43Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "completed", "conclusion": "success"},
            {"name": "check", "status": "completed", "conclusion": "skipped", "steps": []},
        ]
        self.assertFalse(guard.run_blocks_retry(
            callback, client=client, workflow_file="international-stream-health.yml"
        ))

    def test_installation_rate_limit_is_recognized(self):
        self.assertTrue(guard.is_rate_limit_error(RuntimeError(
            "GitHub API GET actions/runs/1 failed: HTTP 403: API rate limit exceeded for installation"
        )))
        self.assertFalse(guard.is_rate_limit_error(RuntimeError(
            "GitHub API GET actions/runs/1 failed: HTTP 404: Not Found"
        )))

    def test_guard_allows_serialized_writer_when_github_api_is_rate_limited(self):
        import os
        import tempfile
        from unittest.mock import patch

        class RateLimitedClient:
            def __init__(self, repository, token):
                pass

            def request(self, method, path, payload=None):
                raise RuntimeError(
                    "GitHub API GET actions/runs/1 failed: HTTP 403: API rate limit exceeded for installation"
                )

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output.txt"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GH_TOKEN": "test-token",
                "GITHUB_RUN_ID": "1",
                "GITHUB_OUTPUT": str(output),
            }
            with patch.dict(os.environ, env, clear=False), patch.object(
                guard, "GitHubActions", RateLimitedClient
            ):
                self.assertEqual(guard.guard("new-channel-discovery.yml"), 0)
            self.assertIn("should_run=true", output.read_text(encoding="utf-8"))

    def test_guard_allows_serialized_writer_when_job_lookup_is_rate_limited(self):
        import os
        import tempfile
        from unittest.mock import patch

        current = {
            "id": 1,
            "path": ".github/workflows/new-channel-discovery.yml",
            "event": "push",
            "status": "in_progress",
            "created_at": "2026-11-07T01:00:00Z",
            "head_commit": {"message": "test"},
        }
        previous = {
            "id": 2,
            "event": "push",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T00:00:00Z",
        }

        class RateLimitedJobsClient:
            def __init__(self, repository, token):
                pass

            def request(self, method, path, payload=None):
                return current

            def workflow_runs(self, workflow_file, target_date):
                return [previous, current]

            def workflow_run_jobs(self, run_id):
                raise RuntimeError(
                    "GitHub API GET actions/runs/2/jobs failed: HTTP 403: "
                    "API rate limit exceeded for installation"
                )

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output.txt"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GH_TOKEN": "test-token",
                "GITHUB_RUN_ID": "1",
                "GITHUB_OUTPUT": str(output),
            }
            with patch.dict(os.environ, env, clear=False), patch.object(
                guard, "GitHubActions", RateLimitedJobsClient
            ):
                self.assertEqual(guard.guard("new-channel-discovery.yml"), 0)
            self.assertIn("should_run=true", output.read_text(encoding="utf-8"))

    def test_bangladesh_day_boundary_is_applied_to_utc_timestamps(self):
        self.assertEqual(
            guard.bangladesh_date("2026-11-06T18:00:00Z"),
            date(2026, 11, 7),
        )
        self.assertEqual(
            guard.bangladesh_date("2026-11-07T17:59:59Z"),
            date(2026, 11, 7),
        )
        self.assertEqual(
            guard.bangladesh_date("2026-11-07T18:00:00Z"),
            date(2026, 11, 8),
        )

    def test_github_rerun_attempt_is_treated_as_manual_retry(self):
        self.assertTrue(guard.is_manual_retry("workflow_dispatch", 1))
        self.assertTrue(guard.is_manual_retry("push", 2))
        self.assertTrue(guard.is_manual_retry("schedule", "3"))
        self.assertFalse(guard.is_manual_retry("push", 1))
        self.assertFalse(guard.is_manual_retry("schedule", None))
        self.assertTrue(guard.is_manual_retry("push", 1, "international-stream-health.yml", "[manual-international-health] Correct NDTV Good Times classification"))
        self.assertTrue(guard.is_manual_retry(
            "push", 1, "international-channel-discovery.yml",
            "Manual International maintenance [manual-international-discovery]",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "new-channel-discovery.yml",
            "Manual International maintenance [manual-international-discovery]",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "international-channel-discovery.yml",
            "Routine maintenance commit",
        ))
        self.assertTrue(guard.is_manual_retry(
            "push", 1, "new-channel-discovery.yml",
            "Verify fixed IPTV discovery [manual-new-channel-discovery]",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "international-channel-discovery.yml",
            "Verify fixed IPTV discovery [manual-new-channel-discovery]",
        ))
        self.assertTrue(guard.is_manual_retry(
            "push", 1, "playlist-logo-localization.yml",
            "[manual-logo-localization] Run post-merge logo audit",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "playlist-logo-localization.yml",
            "Routine logo maintenance commit",
        ))

        self.assertTrue(guard.is_manual_retry(
            "push", 1, "epg-refresh.yml",
            "Refresh published XMLTV [manual-epg-refresh]",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "epg-refresh.yml",
            "Routine EPG maintenance commit",
        ))
        self.assertFalse(guard.is_manual_retry(
            "push", 1, "playlist-logo-localization.yml",
            "Refresh published XMLTV [manual-epg-refresh]",
        ))

    def test_any_existing_run_prevents_watchdog_redispatch(self):
        runs = [
            {
                "id": 10,
                "event": "workflow_dispatch",
                "status": "completed",
                "conclusion": "success",
                "created_at": "2026-11-07T01:20:00Z",
            },
            {
                "id": 11,
                "event": "schedule",
                "status": "queued",
                "conclusion": None,
                "created_at": "2026-11-06T18:30:00Z",
                "jobs": [{"name": "discover", "status": "queued", "conclusion": None}],
            },
            {
                "id": 12,
                "event": "push",
                "status": "completed",
                "conclusion": "failure",
                "created_at": "2026-11-06T17:50:00Z",
            },
        ]
        todays = guard.runs_for_date(runs, self.today)
        self.assertEqual({run["id"] for run in todays}, {10, 11})
        self.assertEqual(guard.first_run_id(todays), 11)

    def test_guard_allows_serialized_writer_when_job_lookup_is_rate_limited(self):
        import os
        import tempfile
        from unittest.mock import patch

        current = {
            "id": 1,
            "path": ".github/workflows/new-channel-discovery.yml",
            "event": "push",
            "status": "in_progress",
            "created_at": "2026-11-07T01:00:00Z",
            "head_commit": {"message": "test"},
        }
        previous = {
            "id": 2,
            "event": "push",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T00:00:00Z",
        }

        class RateLimitedJobsClient:
            def __init__(self, repository, token):
                pass

            def request(self, method, path, payload=None):
                return current

            def workflow_runs(self, workflow_file, target_date):
                return [previous, current]

            def workflow_run_jobs(self, run_id):
                raise RuntimeError(
                    "GitHub API GET actions/runs/2/jobs failed: HTTP 403: "
                    "API rate limit exceeded for installation"
                )

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output.txt"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GH_TOKEN": "test-token",
                "GITHUB_RUN_ID": "1",
                "GITHUB_OUTPUT": str(output),
            }
            with patch.dict(os.environ, env, clear=False), patch.object(
                guard, "GitHubActions", RateLimitedJobsClient
            ):
                self.assertEqual(guard.guard("new-channel-discovery.yml"), 0)
            self.assertIn("should_run=true", output.read_text(encoding="utf-8"))

    def test_only_the_first_active_run_of_the_bangladesh_day_executes(self):
        runs = [
            {"id": 20, "status": "in_progress", "created_at": "2026-11-07T01:10:00Z",
             "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}]},
            {"id": 21, "status": "in_progress", "created_at": "2026-11-07T01:05:00Z",
             "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}]},
            {"id": 22, "status": "in_progress", "created_at": "2026-11-06T17:59:59Z"},
        ]
        self.assertTrue(guard.should_current_run_execute(runs, 21, self.today))
        self.assertFalse(guard.should_current_run_execute(runs, 20, self.today))
        self.assertFalse(guard.should_current_run_execute(runs, 22, self.today))

    def test_pull_request_validation_run_does_not_reserve_production_slot(self):
        pr_run = {
            "id": 29,
            "event": "pull_request",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
        }
        production_run = {
            "id": 30,
            "event": "workflow_dispatch",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z",
            "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}],
        }
        self.assertFalse(guard.is_production_run(pr_run))
        self.assertFalse(guard.run_blocks_retry(pr_run))
        self.assertFalse(guard.should_current_run_execute([pr_run], 29, self.today, event="pull_request"))
        self.assertTrue(guard.run_blocks_retry(production_run))
        runs = [pr_run, {
            "id": 31, "event": "workflow_dispatch", "status": "in_progress",
            "created_at": "2026-11-07T01:20:00Z",
        }]
        self.assertTrue(guard.should_current_run_execute(
            runs, 31, self.today, event="workflow_dispatch"
        ))

    def test_in_progress_workflow_callback_stays_owner_after_required_job_succeeds(self):
        workflow_file = "new-channel-discovery.yml"
        required_step = guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file]
        client = guard.GitHubActions("owner/repo", "token")
        callback = {
            "id": 47790007919,
            "event": "workflow_run",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-12-07T09:26:43Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {
                "name": "discover",
                "status": "completed",
                "conclusion": "success",
                "steps": [{"name": required_step, "conclusion": "success"}],
            }
        ]
        self.assertTrue(guard.is_active_production_run(callback, client, workflow_file))
        self.assertTrue(guard.run_blocks_retry(
            callback, client=client, workflow_file=workflow_file
        ))

    def test_queued_workflow_run_callback_with_real_required_job_blocks_duplicate_dispatch(self):
        client = guard.GitHubActions("owner/repo", "token")
        queued_callback = {
            "id": 47790007918,
            "event": "workflow_run",
            "status": "pending",
            "conclusion": None,
            "created_at": "2026-12-07T09:26:43Z",
        }
        client.workflow_run_jobs = lambda run_id: [
            {"name": "daily_guard", "status": "completed", "conclusion": "success"},
            {"name": "discover", "status": "queued", "conclusion": None},
        ]
        self.assertTrue(guard.is_active_production_run(
            queued_callback, client, "new-channel-discovery.yml"
        ))
        self.assertTrue(guard.run_blocks_retry(
            queued_callback, client=client, workflow_file="new-channel-discovery.yml"
        ))

    def test_queued_workflow_run_callback_does_not_reserve_daily_discovery_slot(self):
        queued_callback = {
            "id": 30,
            "event": "workflow_run",
            "status": "pending",
            "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
        }
        self.assertFalse(guard.run_blocks_retry(queued_callback))
        self.assertIsNone(guard.first_run_id([queued_callback]))

    def test_pending_manual_dispatch_reserves_daily_slot_and_prevents_duplicate(self):
        pending_dispatch = {
            "id": 32,
            "event": "workflow_dispatch",
            "status": "pending",
            "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
        }
        current = {
            "id": 33,
            "event": "workflow_dispatch",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z",
        }
        self.assertTrue(guard.is_active_production_run(pending_dispatch))
        self.assertTrue(guard.run_blocks_retry(pending_dispatch))
        self.assertFalse(guard.should_current_run_execute(
            [pending_dispatch, current], 33, self.today, event="workflow_dispatch"
        ))

    def test_late_schedule_does_not_repeat_successful_watchdog_recovery(self):
        workflow_file = "new-channel-discovery.yml"
        watchdog = {
            "id": 40,
            "event": "workflow_dispatch",
            "display_title": "Watchdog recovery",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:50:00Z",
            "jobs": [{
                "name": "discover",
                "status": "completed",
                "conclusion": "success",
                "steps": [{
                    "name": guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file],
                    "conclusion": "success",
                }],
            }],
        }
        scheduled = {
            "id": 41,
            "event": "schedule",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T02:05:00Z",
        }
        self.assertFalse(guard.should_current_run_execute(
            [watchdog, scheduled], 41, self.today, event="schedule", workflow_file=workflow_file
        ))

    def test_late_schedule_is_not_suppressed_by_owner_manual_dispatch(self):
        workflow_file = "new-channel-discovery.yml"
        manual = {
            "id": 42,
            "event": "workflow_dispatch",
            "display_title": "IPTV New Channel Discovery",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:50:00Z",
            "jobs": [{
                "name": "discover",
                "status": "completed",
                "conclusion": "success",
                "steps": [{
                    "name": guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file],
                    "conclusion": "success",
                }],
            }],
        }
        scheduled = {
            "id": 43,
            "event": "schedule",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T02:05:00Z",
        }
        self.assertTrue(guard.should_current_run_execute(
            [manual, scheduled], 43, self.today, event="schedule", workflow_file=workflow_file
        ))

    def test_late_epg_schedule_does_not_repeat_same_revision_watchdog_recovery(self):
        workflow_file = "epg-refresh.yml"
        watchdog = {
            "id": 44,
            "event": "workflow_dispatch",
            "display_title": "Watchdog recovery",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T02:10:00Z",
            "head_sha": "same-revision",
            "jobs": [{
                "name": "refresh",
                "status": "completed",
                "conclusion": "success",
                "steps": [{
                    "name": guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file],
                    "conclusion": "success",
                }],
            }],
        }
        scheduled = {
            "id": 45,
            "event": "schedule",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T02:15:00Z",
            "head_sha": "same-revision",
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                [watchdog, scheduled], 45, self.today, event="schedule", workflow_file=workflow_file
            ))

    def test_no_run_for_date_fails_closed(self):
        self.assertIsNone(guard.first_run_id([]))
        self.assertFalse(guard.should_current_run_execute([], 40, self.today))

    def test_failed_or_cancelled_attempts_do_not_block_a_retry(self):
        runs = [
            {
                "id": 50, "status": "completed", "conclusion": "failure",
                "created_at": "2026-11-07T00:55:00Z",
            },
            {
                "id": 51, "status": "completed", "conclusion": "cancelled",
                "created_at": "2026-11-07T01:00:00Z",
            },
            {
                "id": 52, "status": "in_progress", "conclusion": None,
                "created_at": "2026-11-07T01:10:00Z",
                "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}],
            },
        ]
        self.assertEqual(guard.first_run_id(runs), 52)
        self.assertTrue(guard.should_current_run_execute(runs, 52, self.today))
        self.assertFalse(guard.run_blocks_retry(runs[0]))
        self.assertFalse(guard.run_blocks_retry(runs[1]))
        self.assertTrue(guard.run_blocks_retry(runs[2]))

    def test_current_run_date_is_anchored_to_created_at_not_queue_start_time(self):
        run = {"id": 70, "created_at": "2026-11-07T17:59:00Z"}
        self.assertEqual(guard.bangladesh_date(run["created_at"]), date(2026, 11, 7))

    def test_directly_fetched_current_run_wins_over_eventually_consistent_list(self):
        listed = [{
            "id": 80, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T01:05:00Z",
        }]
        current = {
            "id": 79, "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}],
        }
        merged = {run["id"]: run for run in listed}
        merged[current["id"]] = current
        todays = guard.runs_for_date(list(merged.values()), self.today)
        self.assertEqual(guard.first_run_id(todays), 79)

    def test_watchdog_dispatch_count_uses_marker_not_actor(self):
        # Manual owner retries must not exhaust the watchdog's separate retry budget.
        runs = [
            {"event": "workflow_dispatch", "actor": {"login": "saeidrahmanbd"}, "display_title": "Refresh IPTV EPG"},
            {"event": "workflow_dispatch", "actor": {"login": "saeidrahmanbd"}, "display_title": "Watchdog recovery"},
            {"event": "schedule", "actor": {"login": "github-actions[bot]"}, "display_title": "Watchdog recovery"},
            {"event": "workflow_dispatch", "actor": {"login": "github-actions[bot]"}, "display_title": "Watchdog recovery"},
        ]
        self.assertEqual(guard.watchdog_dispatch_count(runs), 2)

    def test_every_watchdog_dispatch_target_declares_the_marker(self):
        for filename in guard.VALID_WORKFLOWS:
            source = (ROOT / ".github" / "workflows" / filename).read_text(encoding="utf-8")
            self.assertIn("watchdog_recovery:", source, filename)
            self.assertIn("github.event.inputs.watchdog_recovery == 'true'", source, filename)

    def test_watchdog_required_step_matches_real_iptv_discovery_step(self):
        import re
        workflow = (ROOT / ".github" / "workflows" / "new-channel-discovery.yml").read_text(encoding="utf-8")
        match = re.search(r"(?m)^      - name: (Discover Bangladesh, India and Pakistan candidates into manual-review queues)$", workflow)
        self.assertIsNotNone(match)
        self.assertEqual(guard.REQUIRED_STEP_BY_WORKFLOW["new-channel-discovery.yml"], match.group(1))

    def test_international_health_writer_cannot_bypass_daily_guard_on_push(self):
        workflow = (ROOT / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")
        check_section = workflow.split("  check:", 1)[1].split("    steps:", 1)[0]
        normalized_check = " ".join(check_section.split())
        self.assertIn("if: >- needs.daily_guard.outputs.should_run == 'true' &&", normalized_check)
        self.assertIn("github.event_name != 'push'", normalized_check)
        self.assertNotIn("|| github.event_name == 'push'", check_section)

    def test_watchdog_push_triggers_on_discovery_workflow_changes(self):
        workflow = (ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml").read_text(encoding="utf-8")
        self.assertIn(".github/workflows/new-channel-discovery.yml", workflow)
        self.assertIn(".github/workflows/international-channel-discovery.yml", workflow)

    def test_watchdog_dispatch_budget_is_bounded_per_main_revision(self):
        runs = [
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery", "head_sha": "old-revision"},
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery", "head_sha": "old-revision"},
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery", "head_sha": "current-revision"},
            {"event": "workflow_dispatch", "display_title": "Refresh IPTV EPG", "head_sha": "current-revision"},
        ]
        self.assertEqual(guard.watchdog_dispatch_count(runs), 3)
        self.assertEqual(guard.watchdog_dispatch_count(runs, "old-revision"), 2)
        self.assertEqual(guard.watchdog_dispatch_count(runs, "current-revision"), 1)
        self.assertEqual(guard.watchdog_dispatch_count(runs, "new-fixed-revision"), 0)

    def test_watchdog_dispatch_with_unknown_revision_counts_fail_closed(self):
        runs = [
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery"},
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery", "head_sha": "old-revision"},
        ]
        self.assertEqual(guard.watchdog_dispatch_count(runs, "new-revision"), 1)

    def test_watchdog_dispatch_limit_is_two_per_day(self):
        self.assertEqual(guard.MAX_WATCHDOG_DISPATCHES_PER_DAY, 2)
        runs = [
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery"},
            {"event": "workflow_dispatch", "display_title": "Watchdog recovery"},
        ]
        self.assertGreaterEqual(
            guard.watchdog_dispatch_count(runs), guard.MAX_WATCHDOG_DISPATCHES_PER_DAY
        )

    def test_watchdog_can_retry_when_all_daily_attempts_failed(self):
        runs = [
            {
                "id": 60, "status": "completed", "conclusion": "failure",
                "created_at": "2026-11-07T01:00:00Z",
            },
            {
                "id": 61, "status": "completed", "conclusion": "timed_out",
                "created_at": "2026-11-07T01:20:00Z",
            },
        ]
        self.assertIsNone(guard.first_run_id(guard.runs_for_date(runs, self.today)))


    def test_completed_success_with_skipped_discover_job_does_not_block_a_retry(self):
        no_op_run = {
            "id": 90,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "skipped"},
            ],
        }
        self.assertFalse(guard.run_blocks_retry(no_op_run))
        self.assertIsNone(guard.first_run_id([no_op_run]))

    def test_completed_success_with_successful_discover_job_owns_the_day(self):
        successful_run = {
            "id": 91,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "success", "steps": [{
                    "name": "Discover Bangladesh, India and Pakistan candidates into manual-review queues",
                    "conclusion": "success",
                }]},
            ],
        }
        later_no_op = {
            "id": 92,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:10:00Z",
            "jobs": [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "skipped"},
            ],
        }
        self.assertTrue(guard.run_blocks_retry(successful_run))
        self.assertEqual(guard.first_run_id([later_no_op, successful_run]), 91)


    def test_international_discovery_uses_actual_successful_discovery_step(self):
        successful_run = {
            "id": 170,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-18T04:00:00Z",
            "jobs": [{
                "name": "discover",
                "status": "completed",
                "conclusion": "success",
                "steps": [{
                    "name": "Discover only Movies/Music channels and eligible backup streams",
                    "conclusion": "success",
                }],
            }],
        }
        skipped_run = {
            "id": 171,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-18T04:10:00Z",
            "jobs": [{
                "name": "discover",
                "status": "completed",
                "conclusion": "skipped",
                "steps": [],
            }],
        }
        self.assertTrue(guard.run_blocks_retry(
            successful_run, workflow_file="international-channel-discovery.yml"
        ))
        self.assertFalse(guard.run_blocks_retry(
            skipped_run, workflow_file="international-channel-discovery.yml"
        ))

    def test_stream_health_only_blocks_retry_when_check_job_succeeds(self):
        successful_health = {
            "id": 94, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T02:45:00Z",
            "jobs": [
                {
                    "name": "check", "status": "completed", "conclusion": "success",
                    "steps": [{
                        "name": "Probe all International streams and apply three-day policy",
                        "conclusion": "success",
                    }],
                },
            ],
        }
        skipped_health = {
            "id": 95, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [
                {"name": "check", "status": "completed", "conclusion": "skipped"},
            ],
        }
        self.assertTrue(guard.run_blocks_retry(successful_health, workflow_file="international-stream-health.yml"))
        self.assertFalse(guard.run_blocks_retry(skipped_health, workflow_file="international-stream-health.yml"))
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=True):
            self.assertEqual(
                guard.first_run_id(
                    [skipped_health, successful_health],
                    workflow_file="international-stream-health.yml",
                ),
                94,
            )

    def test_active_stream_health_run_prevents_duplicate_watchdog_dispatch(self):
        active_health = {
            "id": 96, "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{"name": "check", "status": "in_progress", "conclusion": None}],
        }
        self.assertTrue(
            guard.run_blocks_retry(
                active_health, workflow_file="international-stream-health.yml"
            )
        )

    def test_completed_success_without_discover_job_does_not_own_the_day(self):
        guard_only_run = {
            "id": 93,
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [{"name": "daily_guard", "status": "completed", "conclusion": "success"}],
        }
        self.assertFalse(guard.run_blocks_retry(guard_only_run))

    def test_manual_dispatch_can_refresh_after_successful_daily_discovery(self):
        successful_daily_run = {
            "id": 100,
            "event": "schedule",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "success", "steps": [{
                    "name": "Discover Bangladesh, India and Pakistan candidates into manual-review queues",
                    "conclusion": "success",
                }]},
            ],
        }
        manual_run = {
            "id": 101,
            "event": "workflow_dispatch",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T12:00:00Z",
        }
        runs = [successful_daily_run, manual_run]

        self.assertFalse(
            guard.should_current_run_execute(runs, 101, self.today, event="schedule")
        )
        self.assertTrue(
            guard.should_current_run_execute(
                runs, 101, self.today, event="workflow_dispatch"
            )
        )

    def test_manual_logo_localization_retry_ignores_stale_active_guard_run(self):
        stale_run = {
            "id": 109,
            "event": "workflow_run",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T00:50:00Z",
        }
        manual_run = {
            "id": 111,
            "event": "push",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z",
        }
        self.assertTrue(
            guard.should_current_run_execute(
                [stale_run, manual_run], 111, self.today,
                event="workflow_dispatch",
                workflow_file="playlist-logo-localization.yml",
            )
        )

    def test_manual_dispatch_does_not_overlap_an_active_discovery_run(self):
        active_run = {
            "id": 110,
            "event": "schedule",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [{"name": "discover", "status": "in_progress", "conclusion": None}],
        }
        manual_run = {
            "id": 111,
            "event": "workflow_dispatch",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z",
        }
        self.assertFalse(
            guard.should_current_run_execute(
                [active_run, manual_run], 111, self.today, event="workflow_dispatch"
            )
        )

    def test_later_scheduled_run_takes_priority_over_successful_manual_discovery(self):
        successful_manual_run = {
            "id": 120,
            "event": "workflow_dispatch",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T01:00:00Z",
            "jobs": [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {
                    "name": "discover", "status": "completed", "conclusion": "success",
                    "steps": [{
                        "name": "Discover Bangladesh, India and Pakistan candidates into manual-review queues",
                        "conclusion": "success",
                    }],
                },
            ],
        }
        scheduled_run = {
            "id": 121,
            "event": "schedule",
            "status": "in_progress",
            "conclusion": None,
            "created_at": "2026-11-07T01:20:00Z",
        }
        self.assertTrue(
            guard.should_current_run_execute(
                [successful_manual_run, scheduled_run], 121, self.today, event="schedule"
            )
        )

    def test_stale_successful_health_does_not_suppress_daily_schedule(self):
        previous = {
            "id": 910, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{"name": "check", "status": "completed", "conclusion": "success",
                      "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["international-stream-health.yml"], "conclusion": "success"}]}],
        }
        current = {
            "id": 911, "event": "schedule", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:15:00Z",
        }
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=False):
            self.assertTrue(guard.should_current_run_execute(
                [previous, current], 911, self.today, event="schedule",
                workflow_file="international-stream-health.yml",
            ))

    def test_stale_successful_maintenance_does_not_suppress_daily_schedule(self):
        previous = {
            "id": 912, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{"name": "maintain", "status": "completed", "conclusion": "success",
                      "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["iptv-maintenance.yml"], "conclusion": "success"}]}],
        }
        current = {
            "id": 913, "event": "schedule", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:15:00Z",
        }
        with patch.object(guard, "maintenance_publication_matches_inputs", return_value=False):
            self.assertTrue(guard.should_current_run_execute(
                [previous, current], 913, self.today, event="schedule",
                workflow_file="iptv-maintenance.yml",
            ))

    def test_successful_health_check_is_the_daily_winner_for_health_workflow(self):
        runs = [{
            "id": 130,
            "event": "schedule",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-11-07T02:45:00Z",
            "jobs": [{
                "name": "check", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Probe all International streams and apply three-day policy",
                    "conclusion": "success",
                }],
            }],
        }]
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=True):
            self.assertEqual(
                guard.first_run_id(runs, workflow_file="international-stream-health.yml"),
                130,
            )
        self.assertIsNone(
            guard.first_run_id(runs, workflow_file="new-channel-discovery.yml")
        )

    def test_logo_localization_retries_after_a_new_playlist_writer_revision(self):
        previous = {
            "id": 150, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:25:00Z", "head_sha": "before-playlist-update",
            "jobs": [{
                "name": "localize", "status": "completed", "conclusion": "success",
                "steps": [{"name": "Localize and commit logos", "conclusion": "success"}],
            }],
        }
        current = {
            "id": 151, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z", "head_sha": "after-playlist-update",
        }
        self.assertTrue(guard.should_current_run_execute(
            [previous, current], 151, self.today, event="workflow_run",
            workflow_file="playlist-logo-localization.yml",
        ))

    def test_logo_localization_same_revision_still_suppresses_duplicate(self):
        previous = {
            "id": 152, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:25:00Z", "head_sha": "same-main-sha",
            "jobs": [{
                "name": "localize", "status": "completed", "conclusion": "success",
                "steps": [{"name": "Localize and commit logos", "conclusion": "success"}],
            }],
        }
        current = {
            "id": 153, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:10:00Z", "head_sha": "same-main-sha",
        }
        self.assertFalse(guard.should_current_run_execute(
            [previous, current], 153, self.today, event="workflow_run",
            workflow_file="playlist-logo-localization.yml",
        ))

    def test_epg_watchdog_ignores_queued_workflow_run_callbacks_without_jobs(self):
        queued = {
            "id": 179, "event": "workflow_run", "status": "pending", "conclusion": None,
            "created_at": "2026-11-07T00:20:00Z",
        }

        class FakeClient:
            def __init__(self):
                self.calls = 0

            def workflow_runs(self, workflow_file, target_date=None):
                self.calls += 1
                return [queued]

        client = FakeClient()
        settled = guard.wait_for_epg_runs_to_settle(
            client, self.today, [queued], max_polls=2, poll_interval=0,
            sleep_fn=lambda _seconds: self.fail("queued callback must not delay recovery"),
        )
        self.assertEqual(client.calls, 0)
        self.assertEqual(settled, [queued])

    def test_epg_watchdog_waits_for_active_guard_only_run_then_recovers(self):
        active = {
            "id": 180, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:20:00Z",
        }
        completed_skip = {
            "id": 180, "event": "workflow_run", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:20:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "skipped",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "skipped",
                }],
            }],
        }

        class FakeClient:
            def __init__(self):
                self.calls = 0

            def workflow_runs(self, workflow_file, target_date=None, *, refresh=False):
                self.calls += 1
                self.assert_epg_workflow = workflow_file == "epg-refresh.yml"
                if not refresh:
                    raise AssertionError("EPG settle poll must force a fresh run inventory")
                return [completed_skip] if self.calls == 1 else [completed_skip]

        client = FakeClient()
        settled = guard.wait_for_epg_runs_to_settle(
            client, self.today, [active], max_polls=2, poll_interval=0,
            sleep_fn=lambda _seconds: None,
        )
        self.assertEqual(client.calls, 1)
        self.assertFalse(guard.watchdog_run_blocks_retry(
            settled[0], workflow_file="epg-refresh.yml"
        ))

    def test_epg_watchdog_keeps_active_run_blocking_after_wait_limit(self):
        active = {
            "id": 181, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:20:00Z",
            "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}],
        }

        class FakeClient:
            def workflow_runs(self, workflow_file, target_date=None, *, refresh=False):
                if not refresh:
                    raise AssertionError("EPG settle poll must force a fresh run inventory")
                return [active]

        settled = guard.wait_for_epg_runs_to_settle(
            FakeClient(), self.today, [active], max_polls=2, poll_interval=0,
            sleep_fn=lambda _seconds: None,
        )
        self.assertEqual(settled[0]["status"], "in_progress")
        self.assertTrue(guard.watchdog_run_blocks_retry(
            settled[0], workflow_file="epg-refresh.yml"
        ))

    def test_epg_first_run_checks_newest_publication_before_stale_history(self):
        def successful(run_id, created_at):
            return {
                "id": run_id, "event": "schedule", "status": "completed",
                "conclusion": "success", "created_at": created_at,
                "jobs": [{
                    "name": "refresh", "status": "completed", "conclusion": "success",
                    "steps": [{
                        "name": "Regenerate, validate and publish XMLTV",
                        "conclusion": "success",
                    }],
                }],
            }

        older_stale = successful(158, "2026-11-07T00:15:00Z")
        newest_current = successful(159, "2026-11-07T01:15:00Z")
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True) as freshness:
            self.assertEqual(
                guard.first_run_id(
                    [older_stale, newest_current],
                    workflow_file="epg-refresh.yml",
                ),
                159,
            )
        freshness.assert_called_once()

    def test_epg_watchdog_ignores_successful_pre_schedule_refresh(self):
        midnight_push = {
            "id": 170, "event": "push", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:06:00Z",  # 06:06 Dhaka, before the 06:08 cron
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        self.assertFalse(guard.watchdog_run_blocks_retry(
            midnight_push, workflow_file="epg-refresh.yml"
        ))

    def test_epg_watchdog_accepts_successful_refresh_after_0610(self):
        scheduled = {
            "id": 171, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:10:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertTrue(guard.watchdog_run_blocks_retry(
                scheduled, workflow_file="epg-refresh.yml"
            ))

    def test_epg_watchdog_accepts_post_schedule_manual_recovery(self):
        recovery = {
            "id": 172, "event": "workflow_dispatch", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertTrue(guard.watchdog_run_blocks_retry(
                recovery, workflow_file="epg-refresh.yml"
            ))

    def test_active_epg_run_still_blocks_watchdog_dispatch(self):
        active = {
            "id": 173, "event": "push", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:09:00Z",
            "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}],
        }
        self.assertTrue(guard.watchdog_run_blocks_retry(
            active, workflow_file="epg-refresh.yml"
        ))

    def test_watchdog_recovery_uses_workflow_specific_local_grace_time(self):
        maintenance_before = datetime(2026, 11, 7, 6, 9, tzinfo=guard.BD_TZ)
        maintenance_after = datetime(2026, 11, 7, 6, 10, tzinfo=guard.BD_TZ)
        epg_before = datetime(2026, 11, 7, 6, 44, tzinfo=guard.BD_TZ)
        epg_after = datetime(2026, 11, 7, 6, 45, tzinfo=guard.BD_TZ)
        self.assertFalse(guard.recovery_is_due("iptv-maintenance.yml", maintenance_before))
        self.assertTrue(guard.recovery_is_due("iptv-maintenance.yml", maintenance_after))
        self.assertFalse(guard.recovery_is_due("new-channel-discovery.yml", datetime(2026, 11, 7, 5, 19, tzinfo=guard.BD_TZ)))
        self.assertTrue(guard.recovery_is_due("new-channel-discovery.yml", datetime(2026, 11, 7, 5, 20, tzinfo=guard.BD_TZ)))
        self.assertFalse(guard.recovery_is_due("epg-refresh.yml", maintenance_after))
        self.assertFalse(guard.recovery_is_due("epg-refresh.yml", epg_before))
        self.assertTrue(guard.recovery_is_due("epg-refresh.yml", epg_after))


    def test_guard_only_success_does_not_count_as_completed_work(self):
        skipped_health = {
            "id": 140, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T02:45:00Z",
            "jobs": [{
                "name": "check", "status": "completed", "conclusion": "success",
                "steps": [
                    {"name": "Check whether this queued health revision is current", "conclusion": "success"},
                    {"name": "Probe all International streams and apply three-day policy", "conclusion": "skipped"},
                ],
            }],
        }
        skipped_epg = {
            "id": 141, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [
                    {"name": "Skip superseded queued EPG refresh", "conclusion": "success"},
                    {"name": "Regenerate, validate and publish XMLTV", "conclusion": "skipped"},
                ],
            }],
        }
        self.assertFalse(guard.run_blocks_retry(skipped_health, workflow_file="international-stream-health.yml"))
        self.assertFalse(guard.run_blocks_retry(skipped_epg, workflow_file="epg-refresh.yml"))

    def test_current_run_owns_day_when_no_other_run_has_completed_work(self):
        current = {"id": 150, "event": "workflow_run", "status": "in_progress",
                   "conclusion": None, "created_at": "2026-11-07T00:00:00Z"}
        self.assertTrue(guard.should_current_run_execute(
            [current], 150, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_current_run_is_not_rejected_by_its_own_stale_skipped_job_state(self):
        current = {
            "id": 151, "event": "workflow_run", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:00:00Z",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "skipped",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "skipped"}]}],
        }
        self.assertTrue(guard.should_current_run_execute(
            [current], 151, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_earlier_active_run_owns_daily_slot(self):
        earlier = {"id": 152, "status": "in_progress", "conclusion": None,
                   "created_at": "2026-11-06T23:59:00Z",
                   "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}]}
        current = {"id": 153, "status": "in_progress", "conclusion": None,
                   "created_at": "2026-11-07T00:00:00Z",
                   "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}]}
        self.assertFalse(guard.should_current_run_execute(
            [earlier, current], 153, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))
        self.assertTrue(guard.should_current_run_execute(
            [earlier, current], 152, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_later_active_run_does_not_displace_earlier_current_run(self):
        current = {"id": 154, "status": "in_progress", "conclusion": None,
                   "created_at": "2026-11-07T00:00:00Z",
                   "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}]}
        later = {"id": 155, "status": "in_progress", "conclusion": None,
                 "created_at": "2026-11-07T03:01:00Z",
                 "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}]}
        self.assertTrue(guard.should_current_run_execute(
            [current, later], 154, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))
        self.assertFalse(guard.should_current_run_execute(
            [current, later], 155, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_scheduled_epg_run_takes_priority_over_earlier_successful_push(self):
        earlier_push = {
            "id": 158, "event": "push", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:09:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        scheduled_run = {
            "id": 159, "event": "schedule", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:00:00Z",
        }
        self.assertTrue(guard.should_current_run_execute(
            [earlier_push, scheduled_run], 159, self.today,
            event="schedule", workflow_file="epg-refresh.yml",
        ))

    def test_health_guard_allows_new_checker_revision_after_same_day_success(self):
        runs = [
            {
                "id": 490, "event": "workflow_dispatch", "status": "completed",
                "conclusion": "success", "created_at": "2026-11-23T00:01:02Z",
                "head_sha": "eb64e9780cbc250e1f750873c3ee8f63ca2d3c88",
                "jobs": [{
                    "name": "check", "status": "completed", "conclusion": "success",
                    "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["international-stream-health.yml"],
                               "conclusion": "success"}],
                }],
            },
            {
                "id": 499, "event": "push", "status": "in_progress",
                "conclusion": None, "created_at": "2026-11-23T08:05:06Z",
                "head_sha": "db3e7daf790a30bbdaf169ceb9fb9ed0c1c94844",
            },
        ]
        self.assertTrue(guard.should_current_run_execute(
            runs, 499, date(2026, 11, 23),
            workflow_file="international-stream-health.yml", event="push",
        ))

    def test_health_guard_still_suppresses_same_revision_duplicate(self):
        sha = "db3e7daf790a30bbdaf169ceb9fb9ed0c1c94844"
        runs = [
            {
                "id": 499, "event": "push", "status": "completed",
                "conclusion": "success", "created_at": "2026-11-23T08:05:06Z",
                "head_sha": sha,
                "jobs": [{
                    "name": "check", "status": "completed", "conclusion": "success",
                    "steps": [{"name": guard.REQUIRED_STEP_BY_WORKFLOW["international-stream-health.yml"],
                               "conclusion": "success"}],
                }],
            },
            {
                "id": 500, "event": "push", "status": "in_progress",
                "conclusion": None, "created_at": "2026-11-23T08:10:06Z",
                "head_sha": sha,
            },
        ]
        with patch.object(guard, "international_health_publication_matches_inputs", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                runs, 500, date(2026, 11, 23),
                workflow_file="international-stream-health.yml", event="push",
            ))

    def test_epg_guard_ignores_completed_pre_schedule_push_for_post_schedule_workflow_run(self):
        early_push = {
            "id": 158, "event": "push", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-06T18:09:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        current_workflow_run = {
            "id": 159, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{"name": "refresh", "status": "in_progress", "conclusion": None}],
        }
        runs = [early_push, current_workflow_run]
        self.assertTrue(guard.should_current_run_execute(
            runs, 159, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))
        self.assertEqual(
            guard.first_run_id(runs, workflow_file="epg-refresh.yml"),
            159,
        )

    def test_successful_post_schedule_workflow_run_blocks_later_epg_automatic_event(self):
        completed_refresh = {
            "id": 162, "event": "workflow_run", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        later_run = {
            "id": 163, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                [completed_refresh, later_run], 163, self.today,
                event="workflow_run", workflow_file="epg-refresh.yml",
            ))

    def test_successful_scheduled_epg_run_blocks_later_automatic_events(self):
        scheduled_run = {
            "id": 160, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        later_push = {
            "id": 161, "event": "push", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z",
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True), patch.object(guard, "run_blocks_retry", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                [scheduled_run, later_push], 161, self.today,
                event="push", workflow_file="epg-refresh.yml",
            ))

    def test_prior_successful_epg_writer_blocks_later_workflow_run(self):
        previous = {
            "id": 156, "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "success",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "success"}]}],
        }
        current = {"id": 157, "status": "in_progress", "conclusion": None,
                   "created_at": "2026-11-07T00:20:00Z"}
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                [previous, current], 157, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
            ))


    def test_epg_refresh_retries_after_a_new_playlist_writer_revision(self):
        previous = {
            "id": 164, "event": "workflow_run", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z", "head_sha": "old-main-sha",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "success",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "success"}]}],
        }
        current = {
            "id": 165, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z", "head_sha": "new-playlist-writer-sha",
        }
        self.assertTrue(guard.should_current_run_execute(
            [previous, current], 165, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_epg_refresh_still_suppresses_duplicate_for_same_main_revision(self):
        previous = {
            "id": 166, "event": "workflow_run", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:15:00Z", "head_sha": "same-main-sha",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "success",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "success"}]}],
        }
        current = {
            "id": 167, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z", "head_sha": "same-main-sha",
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertFalse(guard.should_current_run_execute(
                [previous, current], 167, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
            ))

    def test_successful_scheduled_epg_does_not_block_newer_writer_revision(self):
        scheduled = {
            "id": 168, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:00:00Z", "head_sha": "scheduled-input-sha",
            "jobs": [{"name": "refresh", "status": "completed", "conclusion": "success",
                      "steps": [{"name": "Regenerate, validate and publish XMLTV", "conclusion": "success"}]}],
        }
        current = {
            "id": 169, "event": "workflow_run", "status": "in_progress", "conclusion": None,
            "created_at": "2026-11-07T01:00:00Z", "head_sha": "new-writer-input-sha",
        }
        self.assertTrue(guard.should_current_run_execute(
            [scheduled, current], 169, self.today, event="workflow_run", workflow_file="epg-refresh.yml"
        ))

    def test_iptv_discovery_required_step_matches_production_workflow(self):
        expected = "Discover Bangladesh, India and Pakistan candidates into manual-review queues"
        self.assertEqual(guard.REQUIRED_STEP_BY_WORKFLOW["new-channel-discovery.yml"], expected)
        successful_run = {
            "id": 777,
            "event": "workflow_dispatch",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-12-02T04:30:00Z",
            "jobs": [{
                "name": "discover",
                "status": "completed",
                "conclusion": "success",
                "steps": [{"name": expected, "conclusion": "success"}],
            }],
        }
        self.assertTrue(guard.successful_required_job(
            successful_run["jobs"], "new-channel-discovery.yml"
        ))
        self.assertTrue(guard.run_blocks_retry(successful_run, workflow_file="new-channel-discovery.yml"))

    def test_scheduled_playlist_jobs_take_priority_over_opportunistic_successes(self):
        # A successful push/workflow_run may be useful, but it must not consume
        # the scheduled daily obligation for any playlist owner workflow.
        for workflow_file in (
            "iptv-maintenance.yml",
            "new-channel-discovery.yml",
            "international-channel-discovery.yml",
            "playlist-logo-localization.yml",
            "international-stream-health.yml",
        ):
            with self.subTest(workflow_file=workflow_file):
                job_name = guard.REQUIRED_JOB_BY_WORKFLOW[workflow_file]
                step_name = guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file]
                earlier_push = {
                    "id": 901,
                    "event": "push",
                    "status": "completed",
                    "conclusion": "success",
                    "created_at": "2026-11-07T00:09:00Z",
                    "jobs": [{
                        "name": job_name,
                        "status": "completed",
                        "conclusion": "success",
                        "steps": [{"name": step_name, "conclusion": "success"}],
                    }],
                }
                scheduled_run = {
                    "id": 902,
                    "event": "schedule",
                    "status": "in_progress",
                    "conclusion": None,
                    "created_at": "2026-11-07T00:00:00Z",
                }
                self.assertTrue(guard.should_current_run_execute(
                    [earlier_push, scheduled_run], 902, self.today,
                    event="schedule", workflow_file=workflow_file,
                ))

    def test_prior_successful_scheduled_playlist_run_blocks_duplicate_schedule(self):
        for workflow_file in (
            "iptv-maintenance.yml",
            "new-channel-discovery.yml",
            "international-channel-discovery.yml",
            "playlist-logo-localization.yml",
            "international-stream-health.yml",
        ):
            with self.subTest(workflow_file=workflow_file):
                job_name = guard.REQUIRED_JOB_BY_WORKFLOW[workflow_file]
                step_name = guard.REQUIRED_STEP_BY_WORKFLOW[workflow_file]
                successful_scheduled = {
                    "id": 903,
                    "event": "schedule",
                    "status": "completed",
                    "conclusion": "success",
                    "created_at": "2026-11-07T00:00:00Z",
                    "jobs": [{
                        "name": job_name,
                        "status": "completed",
                        "conclusion": "success",
                        "steps": [{"name": step_name, "conclusion": "success"}],
                    }],
                }
                duplicate_scheduled = {
                    "id": 904,
                    "event": "schedule",
                    "status": "in_progress",
                    "conclusion": None,
                    "created_at": "2026-11-07T00:05:00Z",
                }
                if workflow_file == "iptv-maintenance.yml":
                    with patch.object(guard, "maintenance_publication_matches_inputs", return_value=True):
                        self.assertFalse(guard.should_current_run_execute(
                            [successful_scheduled, duplicate_scheduled], 904, self.today,
                            event="schedule", workflow_file=workflow_file,
                        ))
                elif workflow_file == "international-stream-health.yml":
                    with patch.object(guard, "international_health_publication_matches_inputs", return_value=True):
                        self.assertFalse(guard.should_current_run_execute(
                            [successful_scheduled, duplicate_scheduled], 904, self.today,
                            event="schedule", workflow_file=workflow_file,
                        ))
                else:
                    self.assertFalse(guard.should_current_run_execute(
                        [successful_scheduled, duplicate_scheduled], 904, self.today,
                        event="schedule", workflow_file=workflow_file,
                    ))

    def test_github_api_rate_limit_is_retried_before_success(self):
        import io
        from email.message import Message
        from urllib.error import HTTPError
        from unittest.mock import patch

        headers = Message()
        headers["Retry-After"] = "2"
        limited = HTTPError(
            "https://api.github.com/repos/owner/repo/actions/runs/1",
            403, "Forbidden", headers,
            io.BytesIO(b'{"message":"You have exceeded a secondary rate limit"}'),
        )
        class SuccessfulResponse:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self):
                return b'{"ok": true}'

        client = guard.GitHubActions("owner/repo", "token")
        with patch.object(guard, "urlopen", side_effect=[limited, SuccessfulResponse()]) as mocked:
            with patch.object(guard.time, "sleep") as sleeper:
                result = client.request("GET", "actions/runs/1")
        self.assertEqual(result, {"ok": True})
        self.assertEqual(mocked.call_count, 2)
        sleeper.assert_called_once_with(2)

    def test_primary_installation_rate_limit_is_not_retried(self):
        import io
        from urllib.error import HTTPError
        from unittest.mock import patch

        limited = HTTPError(
            "https://api.github.com/repos/owner/repo/actions/runs/1",
            403, "Forbidden", None,
            io.BytesIO(b'{"message":"API rate limit exceeded for installation"}'),
        )
        client = guard.GitHubActions("owner/repo", "token")
        with patch.object(guard, "urlopen", side_effect=limited) as mocked:
            with self.assertRaisesRegex(RuntimeError, "API rate limit exceeded for installation"):
                client.request("GET", "actions/runs/1")
        self.assertEqual(mocked.call_count, 1)

    def test_github_api_non_retryable_403_fails_without_retry(self):
        import io
        from email.message import Message
        from urllib.error import HTTPError
        from unittest.mock import patch

        forbidden = HTTPError(
            "https://api.github.com/repos/owner/repo/actions/runs/1",
            403, "Forbidden", Message(), io.BytesIO(b'{"message":"Resource not accessible"}'),
        )
        client = guard.GitHubActions("owner/repo", "token")
        with patch.object(guard, "urlopen", side_effect=forbidden) as mocked:
            with self.assertRaisesRegex(RuntimeError, "HTTP 403"):
                client.request("GET", "actions/runs/1")
        self.assertEqual(mocked.call_count, 1)

    def test_push_triggered_watchdog_still_recovers_missing_workflows(self):
        import os
        from unittest.mock import patch

        dispatched = []

        class FakeClient:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                return []

            def dispatch(self, workflow_file):
                dispatched.append(workflow_file)

        workflow_files = [
            "iptv-maintenance.yml",
            "new-channel-discovery.yml",
            "international-channel-discovery.yml",
            "playlist-logo-localization.yml",
            "international-stream-health.yml",
            "epg-refresh.yml",
        ]
        with patch.dict(os.environ, {
            "GITHUB_EVENT_NAME": "push",
            "GITHUB_REPOSITORY": "owner/repo",
            "GH_TOKEN": "test-token",
        }), patch.object(guard, "GitHubActions", FakeClient), \
             patch.object(guard, "today_in_bangladesh", return_value=self.today), \
             patch.object(guard, "recovery_is_due", return_value=True):
            self.assertEqual(guard.watchdog(workflow_files), 0)

        self.assertEqual(dispatched, workflow_files)

    def test_watchdog_scheduled_recovery_is_independent_of_completion_callbacks(self):
        source = (ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml").read_text(encoding="utf-8")
        self.assertIn("discovery-schedule-watchdog-${{ github.event_name == 'schedule' && 'scheduled'", source)
        self.assertIn("github.event_name == 'workflow_dispatch' && 'manual'", source)
        self.assertNotIn("workflow_run:", source)
        self.assertIn("      cancel-in-progress: false", source)
        self.assertNotIn("      queue: max", source)

    # --- Recovery-resilience repairs (2026-11-22) -------------------------

    ALL_WATCHDOG_WORKFLOWS = [
        "iptv-maintenance.yml",
        "new-channel-discovery.yml",
        "international-channel-discovery.yml",
        "playlist-logo-localization.yml",
        "international-stream-health.yml",
        "epg-refresh.yml",
    ]

    def _run_watchdog(self, client_class):
        import os
        from unittest.mock import patch

        with patch.dict(os.environ, {
            "GITHUB_REPOSITORY": "owner/repo",
            "GH_TOKEN": "test-token",
        }), patch.object(guard, "GitHubActions", client_class), \
             patch.object(guard, "today_in_bangladesh", return_value=self.today), \
             patch.object(guard, "recovery_is_due", return_value=True):
            return guard.watchdog(self.ALL_WATCHDOG_WORKFLOWS)

    def test_installation_rate_limit_stops_watchdog_without_fanning_out_requests(self):
        checked = []
        dispatched = []

        class RateLimitedClient:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                checked.append(workflow_file)
                if workflow_file == "iptv-maintenance.yml":
                    raise RuntimeError(
                        "GitHub API GET actions/workflows/iptv-maintenance.yml/runs "
                        "failed: HTTP 403: API rate limit exceeded for installation"
                    )
                return []

            def dispatch(self, workflow_file):
                dispatched.append(workflow_file)

        result = self._run_watchdog(RateLimitedClient)

        self.assertEqual(checked, ["iptv-maintenance.yml"])
        self.assertEqual(dispatched, [])
        # A rate-limit deferral is not a workflow failure; the next scheduled
        # checkpoint retries safely when the shared installation quota resets.
        self.assertEqual(result, 0)

    def test_failed_dispatch_for_one_workflow_does_not_block_other_dispatches(self):
        dispatched = []

        class DispatchFailsOnce:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                return []

            def dispatch(self, workflow_file):
                if workflow_file == "new-channel-discovery.yml":
                    raise RuntimeError(
                        "GitHub API POST actions/workflows/new-channel-discovery.yml/"
                        "dispatches failed: HTTP 403: Resource not accessible by integration"
                    )
                dispatched.append(workflow_file)

        result = self._run_watchdog(DispatchFailsOnce)

        expected = [w for w in self.ALL_WATCHDOG_WORKFLOWS if w != "new-channel-discovery.yml"]
        self.assertEqual(dispatched, expected)
        self.assertEqual(result, 1)

    def test_unexpected_programming_errors_are_not_swallowed(self):
        class BrokenClient:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                raise KeyError("bug")

            def dispatch(self, workflow_file):
                raise AssertionError("must not dispatch")

        with self.assertRaises(KeyError):
            self._run_watchdog(BrokenClient)

    def test_watchdog_still_skips_workflows_with_a_successful_required_job(self):
        dispatched = []
        today_epg = {
            "id": 900, "event": "workflow_dispatch", "status": "completed",
            "conclusion": "success", "created_at": "2026-11-07T02:00:00Z",
            "actor": {"login": "github-actions[bot]"},
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }

        class MostlyDone:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                return [today_epg] if workflow_file == "epg-refresh.yml" else []

            def workflow_run_jobs(self, run_id):
                return today_epg["jobs"]

            def dispatch(self, workflow_file):
                dispatched.append(workflow_file)

        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertEqual(self._run_watchdog(MostlyDone), 0)
        self.assertNotIn("epg-refresh.yml", dispatched)
        self.assertEqual(len(dispatched), 5)

    def test_epg_watchdog_accepts_on_time_scheduled_refresh_at_the_cron_minute(self):
        # epg-refresh.yml is scheduled for 06:08 Dhaka (00:07 UTC). An on-time
        # run must satisfy the daily obligation, otherwise the 06:45
        # checkpoint would dispatch a redundant second publication.
        on_time = {
            "id": 173, "event": "schedule", "status": "completed", "conclusion": "success",
            "created_at": "2026-11-07T00:08:00Z",
            "jobs": [{
                "name": "refresh", "status": "completed", "conclusion": "success",
                "steps": [{
                    "name": "Regenerate, validate and publish XMLTV",
                    "conclusion": "success",
                }],
            }],
        }
        with patch.object(guard, "epg_publication_matches_inputs", return_value=True):
            self.assertTrue(guard.watchdog_run_blocks_retry(
                on_time, workflow_file="epg-refresh.yml"
            ))

    def test_epg_daily_refresh_threshold_matches_the_workflow_cron(self):
        import re

        source = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        match = re.search(r"-\s*cron:\s*['\"](\d+)\s+(\d+)\s+\*\s+\*\s+\*['\"]", source)
        self.assertIsNotNone(match, "epg-refresh.yml must keep a daily cron")
        minute_utc, hour_utc = int(match.group(1)), int(match.group(2))
        total = (hour_utc * 60 + minute_utc + 6 * 60) % (24 * 60)  # Asia/Dhaka = UTC+6
        self.assertEqual(guard.EPG_DAILY_REFRESH_LOCAL, (total // 60, total % 60))

    # --- Xtream health-check recovery ------------------------------------

    XTREAM_SUCCESS_JOBS = [{
        "name": "check", "status": "completed", "conclusion": "success",
        "steps": [{"name": "Check main IPTV Xtream gateway", "conclusion": "success"}],
    }]

    def _xtream_run(self, run_id, status="completed", conclusion="success", actor="github-actions[bot]",
                    event="workflow_dispatch", created="2026-11-07T02:00:00Z",
                    display_title="Daily Xtream Health Check"):
        return {
            "id": run_id, "event": event, "status": status, "conclusion": conclusion,
            "created_at": created, "actor": {"login": actor}, "display_title": display_title,
        }

    def _watch_with(self, runs_by_workflow, jobs_by_run=None):
        dispatched = []

        class Client:
            def __init__(self, repository, token):
                pass

            def workflow_runs(self, workflow_file, target_date):
                return list(runs_by_workflow.get(workflow_file, []))

            def workflow_run_jobs(self, run_id):
                return (jobs_by_run or {}).get(int(run_id), [])

            def dispatch(self, workflow_file):
                dispatched.append(workflow_file)

        import os
        from unittest.mock import patch

        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo", "GH_TOKEN": "t"}), \
             patch.object(guard, "GitHubActions", Client), \
             patch.object(guard, "today_in_bangladesh", return_value=self.today), \
             patch.object(guard, "recovery_is_due", return_value=True):
            result = guard.watchdog(["check-xtream.yml"])
        return result, dispatched

    def test_xtream_is_a_supported_recovery_workflow_with_real_job_checks(self):
        self.assertIn("check-xtream.yml", guard.VALID_WORKFLOWS)
        self.assertEqual(guard.REQUIRED_JOB_BY_WORKFLOW["check-xtream.yml"], "check")
        self.assertEqual(guard.REQUIRED_STEP_BY_WORKFLOW["check-xtream.yml"], "Check main IPTV Xtream gateway")
        # Recovery waits until after the 06:30 cron and the playlist writers.
        self.assertEqual(guard.RECOVERY_AFTER_LOCAL["check-xtream.yml"], (6, 45))
        self.assertFalse(guard.recovery_is_due(
            "check-xtream.yml", datetime(2026, 11, 7, 6, 44, tzinfo=guard.BD_TZ)))
        self.assertTrue(guard.recovery_is_due(
            "check-xtream.yml", datetime(2026, 11, 7, 6, 45, tzinfo=guard.BD_TZ)))

    def test_xtream_missing_today_is_dispatched_once(self):
        result, dispatched = self._watch_with({})
        self.assertEqual(result, 0)
        self.assertEqual(dispatched, ["check-xtream.yml"])

    def test_xtream_success_with_real_check_step_suppresses_dispatch(self):
        done = self._xtream_run(700)
        result, dispatched = self._watch_with(
            {"check-xtream.yml": [done]}, {700: self.XTREAM_SUCCESS_JOBS})
        self.assertEqual((result, dispatched), (0, []))

    def test_xtream_guard_only_noop_run_does_not_count_as_success(self):
        # A run whose "check" job was skipped by its daily guard must not hide a missing probe.
        noop = self._xtream_run(701)
        skipped_jobs = [{"name": "daily_guard", "status": "completed", "conclusion": "success", "steps": []},
                        {"name": "check", "status": "completed", "conclusion": "skipped", "steps": []}]
        result, dispatched = self._watch_with({"check-xtream.yml": [noop]}, {701: skipped_jobs})
        self.assertEqual(dispatched, ["check-xtream.yml"])

    def test_xtream_active_run_blocks_duplicate_dispatch(self):
        running = self._xtream_run(702, status="in_progress", conclusion=None)
        result, dispatched = self._watch_with(
            {"check-xtream.yml": [running]},
            {702: [{"name": "check", "status": "in_progress", "conclusion": None}]},
        )
        self.assertEqual((result, dispatched), (0, []))

    def test_xtream_recovery_defers_while_any_playlist_writer_is_active(self):
        for writer in guard.DEFER_WHILE_WRITERS_ACTIVE["check-xtream.yml"]:
            with self.subTest(writer=writer):
                busy = {"id": 800, "event": "workflow_dispatch", "status": "queued", "conclusion": None,
                        "created_at": "2026-11-07T02:00:00Z"}
                result, dispatched = self._watch_with({writer: [busy]})
                self.assertEqual((result, dispatched), (0, []))

    def test_xtream_ignores_completed_writers_and_other_days_when_deferring(self):
        finished = {"id": 801, "event": "schedule", "status": "completed", "conclusion": "success",
                    "created_at": "2026-11-07T02:00:00Z"}
        yesterday_busy = {"id": 802, "event": "schedule", "status": "in_progress", "conclusion": None,
                          "created_at": "2026-11-05T02:00:00Z"}
        result, dispatched = self._watch_with({
            "iptv-maintenance.yml": [finished], "epg-refresh.yml": [yesterday_busy]})
        self.assertEqual(dispatched, ["check-xtream.yml"])

    def test_xtream_failed_attempts_respect_the_daily_dispatch_limit(self):
        failures = [
            self._xtream_run(710 + i, conclusion="failure", display_title="Watchdog recovery")
            for i in range(guard.MAX_WATCHDOG_DISPATCHES_PER_DAY)
        ]
        result, dispatched = self._watch_with({"check-xtream.yml": failures})
        self.assertEqual((result, dispatched), (0, []))
        one_failure = failures[:1]
        result, dispatched = self._watch_with({"check-xtream.yml": one_failure})
        self.assertEqual(dispatched, ["check-xtream.yml"])

    def test_deferral_does_not_apply_to_the_playlist_writers(self):
        self.assertNotIn("iptv-maintenance.yml", guard.DEFER_WHILE_WRITERS_ACTIVE)
        self.assertNotIn("epg-refresh.yml", guard.DEFER_WHILE_WRITERS_ACTIVE)

    def test_watchdog_workflow_runs_and_wakes_for_xtream(self):
        source = (ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml").read_text(encoding="utf-8")
        self.assertIn("check-xtream.yml", source.split("python scripts/discovery_schedule_guard.py watchdog", 1)[1])
        xtream = (ROOT / ".github" / "workflows" / "check-xtream.yml").read_text(encoding="utf-8")
        self.assertRegex(xtream, r"(?m)^  workflow_dispatch:")
        self.assertRegex(xtream, r"(?m)^name: Daily Xtream Health Check$")

    def test_watchdog_uses_schedule_and_manual_recovery_without_workflow_run_fanout(self):
        import re

        source = (ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml").read_text(encoding="utf-8")
        self.assertRegex(source, r"(?m)^  workflow_dispatch:")
        self.assertRegex(source, r"(?m)^  push:")
        self.assertNotIn("workflow_run:", source)
        self.assertNotIn("github.event.workflow_run.event", source)
        self.assertIn("github.actor != 'github-actions[bot]'", source)
        # Least privilege: dispatching needs actions: write; nothing writes content.
        self.assertRegex(source, r"(?m)^  actions: write")
        self.assertRegex(source, r"(?m)^  contents: read")
        self.assertNotIn("contents: write", source)
        # Use the workflow-scoped token with the declared Actions permission;
        # do not depend on a separately maintained PAT/GitHub App secret.
        self.assertIn("GH_TOKEN: ${{ github.token }}", source)
        self.assertNotIn("secrets.WATCHDOG_GH_TOKEN", source)
        # Watchdog tests deliberately simulate API failures. Their diagnostic
        # output must never be parsed as real GitHub workflow-command annotations.
        guard_script = (ROOT / "scripts" / "discovery_schedule_guard.py").read_text(encoding="utf-8")
        self.assertNotIn("::error::", guard_script)
        self.assertNotIn("::warning::", guard_script)
        self.assertEqual(len(re.findall(r"- cron:", source)), 12)


    def test_epg_workflow_coalesces_callbacks_after_final_playlist_maintenance(self):
        import re

        source = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        concurrency = re.search(r"(?ms)^concurrency:\n(.*?)(?=^on:)", source)
        self.assertIsNone(concurrency, "Whole-workflow concurrency must not let no-op callbacks cancel the daily schedule.")
        refresh_job = re.search(r"(?ms)^  refresh:\n(.*?)(?=^  # assets/dashboard.svg and reports)", source)
        self.assertIsNotNone(refresh_job)
        self.assertIn("group: epg-refresh-publisher-v3", refresh_job.group(1))
        self.assertIn("cancel-in-progress: false", refresh_job.group(1))
        self.assertIn("queue: max", refresh_job.group(1))
        self.assertNotIn("Cancel superseded queued EPG callbacks", source)
        self.assertNotIn("gh api --paginate", source)

        callback = re.search(r"(?ms)^  workflow_run:\n(.*?)(?=^  workflow_dispatch:|^jobs:)", source)
        self.assertIsNotNone(callback)
        self.assertIn('"IPTV Playlist Update"', callback.group(1))
        for redundant_source in (
            "IPTV New Channel Discovery",
            "International Channel Discovery",
            "International Stream Health",
            "Playlist Logo Repair and Localization",
        ):
            self.assertNotIn(redundant_source, callback.group(1))

        self.assertRegex(source, r"(?m)^  schedule:")
        self.assertRegex(source, r"(?m)^  workflow_dispatch:")


    def test_workflow_run_listing_force_refresh_replaces_cached_snapshot(self):
        client = guard.GitHubActions("owner/repo", "token")
        calls = []

        def fake_request(method, path, payload=None):
            calls.append(path)
            status = "in_progress" if len(calls) == 1 else "completed"
            return {"total_count": 1, "workflow_runs": [
                {"id": 77, "status": status, "event": "workflow_dispatch"}
            ]}

        client.request = fake_request
        first = client.workflow_runs("epg-refresh.yml", self.today)
        refreshed = client.workflow_runs("epg-refresh.yml", self.today, refresh=True)
        cached = client.workflow_runs("epg-refresh.yml", self.today)
        self.assertEqual(first[0]["status"], "in_progress")
        self.assertEqual(refreshed[0]["status"], "completed")
        self.assertEqual(cached[0]["status"], "completed")
        self.assertEqual(len(calls), 2)

    def test_epg_wait_refreshes_run_and_job_snapshots_before_recovery_decision(self):
        active = {
            "id": 78, "event": "workflow_dispatch", "status": "in_progress",
            "created_at": "2026-11-07T01:00:00Z",
        }

        class FakeClient:
            def __init__(self):
                self.run_refreshes = []
                self.job_refreshes = []

            def workflow_run_jobs(self, run_id, *, refresh=False):
                self.job_refreshes.append(refresh)
                return [{"name": "refresh", "status": "in_progress", "conclusion": None}]

            def workflow_runs(self, workflow_file, target_date, *, refresh=False):
                self.run_refreshes.append(refresh)
                return [{
                    **active, "status": "completed", "conclusion": "success"
                }] if refresh else [active]

        client = FakeClient()
        settled = guard.wait_for_epg_runs_to_settle(
            client, self.today, [active], max_polls=2, poll_interval=0,
            sleep_fn=lambda _: None,
        )
        self.assertEqual(settled[0]["status"], "completed")
        self.assertEqual(client.run_refreshes, [True])
        self.assertTrue(client.job_refreshes)
        self.assertTrue(all(client.job_refreshes))

    def test_in_progress_epg_wrapper_with_skipped_refresh_job_does_not_block(self):
        run = {
            "id": 79, "event": "workflow_run", "status": "in_progress",
            "created_at": "2026-11-07T01:00:00Z",
        }

        class FakeClient:
            def workflow_run_jobs(self, run_id, *, refresh=False):
                return [
                    {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                    {"name": "refresh", "status": "completed", "conclusion": "skipped"},
                ]

        self.assertFalse(guard.is_active_production_run(
            run, FakeClient(), "epg-refresh.yml", refresh_jobs=True
        ))

    def test_skipped_and_failed_discovery_attempts_do_not_own_daily_slot(self):
        # Exact production failure pattern: several same-day wrappers completed,
        # but each required discover job was skipped or failed. None published
        # candidates, so the next run must be allowed to execute discovery.
        prior_runs = [
            {"id": 50579718453, "event": "push", "status": "completed",
             "conclusion": "success", "created_at": "2026-12-20T04:14:44Z"},
            {"id": 50579997713, "event": "push", "status": "completed",
             "conclusion": "failure", "created_at": "2026-12-20T04:17:50Z"},
            {"id": 50580534229, "event": "push", "status": "completed",
             "conclusion": "success", "created_at": "2026-12-20T04:23:57Z"},
            {"id": 50581561548, "event": "push", "status": "completed",
             "conclusion": "failure", "created_at": "2026-12-20T04:35:52Z"},
            {"id": 50581971588, "event": "push", "status": "completed",
             "conclusion": "success", "created_at": "2026-12-20T04:41:32Z"},
        ]
        jobs = {
            50579718453: [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "skipped"},
            ],
            50579997713: [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "failure"},
            ],
            50580534229: [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "skipped"},
            ],
            50581561548: [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "failure"},
            ],
            50581971588: [
                {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                {"name": "discover", "status": "completed", "conclusion": "skipped"},
            ],
        }

        class FakeClient:
            def workflow_run_jobs(self, run_id, *, refresh=False):
                return jobs[run_id]

        current = {
            "id": 50582000000, "event": "push", "status": "in_progress",
            "created_at": "2026-12-20T04:50:00Z",
        }
        self.assertTrue(guard.should_current_run_execute(
            prior_runs + [current], current["id"], date(2026, 12, 20),
            FakeClient(), event="push", workflow_file="new-channel-discovery.yml",
        ))

    def test_queued_guard_only_wrapper_does_not_own_discovery_slot(self):
        queued = {
            "id": 50582000001, "event": "push", "status": "queued",
            "created_at": "2026-12-20T04:51:00Z",
        }

        class FakeClient:
            def workflow_run_jobs(self, run_id, *, refresh=False):
                return [
                    {"name": "daily_guard", "status": "queued", "conclusion": None},
                    {"name": "discover", "status": "completed", "conclusion": "skipped"},
                ]

        self.assertFalse(guard.is_active_production_run(
            queued, FakeClient(), "new-channel-discovery.yml"
        ))

    def test_queued_required_discovery_job_reserves_slot(self):
        queued = {
            "id": 50582000002, "event": "push", "status": "queued",
            "created_at": "2026-12-20T04:52:00Z",
        }

        class FakeClient:
            def workflow_run_jobs(self, run_id, *, refresh=False):
                return [
                    {"name": "daily_guard", "status": "completed", "conclusion": "success"},
                    {"name": "discover", "status": "queued", "conclusion": None},
                ]

        self.assertTrue(guard.is_active_production_run(
            queued, FakeClient(), "new-channel-discovery.yml"
        ))

if __name__ == "__main__":
    unittest.main()
