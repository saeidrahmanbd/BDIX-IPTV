import json
import os
import tempfile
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
