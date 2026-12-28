import json
import os
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts.verify_workflow_run import verify


class WorkflowRunContractTests(unittest.TestCase):
    def event(self, jobs, conclusion="success"):
        return {"workflow_run": {"conclusion": conclusion, "jobs_url": "https://api.github.test/jobs"}}

    def test_non_workflow_run_is_not_blocked(self):
        self.assertEqual(verify({}, "publish", []), (True, "not a workflow_run event"))

    def test_rejects_failed_upstream(self):
        ok, message = verify(self.event([],"failure"), "publish", [])
        self.assertFalse(ok)
        self.assertIn("conclusion", message)

    @patch("scripts.verify_workflow_run.load_jobs")
    def test_rejects_guard_only_successful_wrapper(self, load_jobs):
        load_jobs.return_value = (self.event([]), [
            {"name":"daily_guard","conclusion":"success","steps":[{"name":"Deduplicate","conclusion":"success"}]},
            {"name":"probe","conclusion":"skipped","steps":[]},
        ])
        ok, message = verify(self.event([]), "probe", ["Probe streams"])
        self.assertFalse(ok)
        self.assertIn("skipped", message)

    @patch("scripts.verify_workflow_run.load_jobs")
    def test_requires_named_work_step(self, load_jobs):
        load_jobs.return_value = (self.event([]), [
            {"name":"probe","conclusion":"success","steps":[
                {"name":"Set up job","conclusion":"success"},
                {"name":"Probe streams","conclusion":"skipped"},
                {"name":"Complete job","conclusion":"success"},
            ]}
        ])
        ok, message = verify(self.event([]), "probe", ["Probe streams"])
        self.assertFalse(ok)
        self.assertIn("did not complete", message)

    def test_workflow_run_consumers_verify_their_actual_upstream_work(self):
        root = Path(__file__).resolve().parents[1]
        contracts = {
            "changelog.yml": [
                ('"IPTV Playlist Update"', '--job maintain --step "Run maintenance"'),
            ],
            "check-xtream.yml": [
                ('"Deploy Xtream Gateway"', '--job deploy-main --step "Verify main IPTV Xtream login"'),
            ],
            "epg-refresh.yml": [
                ('"IPTV Playlist Update"', '--job maintain --step "Run maintenance"'),
            ],
            "playlist-logo-localization.yml": [
                ('IPTV Playlist Update', '--job maintain --step "Run maintenance"'),
                ('IPTV New Channel Discovery', '--job discover --step "Commit discovery queue additions only"'),
                ('International Channel Discovery', '--job discover --step "Commit discovery changes"'),
                ('International Stream Health', '--job check --step "Probe all International streams" --step "Commit health results"'),
            ],
            "readme-channel-showcase.yml": [
                ('"Refresh IPTV EPG"', '--job refresh --step "Regenerate, validate and publish XMLTV"'),
            ],
            "test-suite.yml": [
                ('"IPTV Playlist Update"', '--job maintain --step "Run maintenance"'),
                ('"IPTV New Channel Discovery"', '--job discover --step "Commit discovery queue additions only"'),
            ],
            "deploy-pages.yml": [
                ('"Refresh IPTV EPG"', '--job refresh --step "Regenerate, validate and publish XMLTV"'),
            ],
            "iptv-duplicate-third-stage.yml": [
                ('"IPTV Manifest Fingerprint Audit"', '--job audit --step "Run read-only manifest and segment comparison" --step "Publish report safely against latest main"'),
            ],
        }
        for filename, expected in contracts.items():
            source = (root / ".github" / "workflows" / filename).read_text(encoding="utf-8")
            with self.subTest(workflow=filename):
                self.assertIn("  verify_upstream:", source)
                self.assertIn("needs.verify_upstream.outputs.verified == 'true'", source)
                for workflow_name, command in expected:
                    self.assertIn(workflow_name, source)
                    self.assertIn(command, source)
        pages = (root / ".github" / "workflows" / "deploy-pages.yml").read_text(encoding="utf-8")
        self.assertIn("if: ${{ always() && needs.build.result == 'success' }}", pages)

    @patch("scripts.verify_workflow_run.load_jobs")
    def test_accepts_completed_work(self, load_jobs):
        load_jobs.return_value = (self.event([]), [
            {"name":"probe","conclusion":"success","steps":[
                {"name":"Set up job","conclusion":"success"},
                {"name":"Probe streams and reconcile report","conclusion":"success"},
                {"name":"Complete job","conclusion":"success"},
            ]}
        ])
        ok, _ = verify(self.event([]), "probe", ["Probe streams"])
        self.assertTrue(ok)


if __name__ == "__main__":
    unittest.main()
