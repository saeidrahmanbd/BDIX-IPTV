"""International Stream Health must report executed, intentionally skipped and failed states distinctly."""
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import international_health_outcome as outcome  # noqa: E402
import discovery_schedule_guard as guard  # noqa: E402

WORKFLOW = (ROOT / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")


def verdict(**overrides):
    base = dict(
        event_name="schedule",
        policy_result="skipped",
        guard_result="success",
        should_run="true",
        check_result="success",
        revision_current="true",
        probe_outcome="success",
    )
    base.update(overrides)
    return outcome.classify(**base)


class ClassifyMatrixTests(unittest.TestCase):
    def test_executed_probe_on_schedule_is_green_and_named_executed(self):
        v = verdict()
        self.assertTrue(v.ok)
        self.assertEqual(v.state, outcome.EXECUTED)

    def test_executed_probe_on_owner_dispatch_is_green(self):
        v = verdict(event_name="workflow_dispatch")
        self.assertEqual((v.ok, v.state), (True, outcome.EXECUTED))

    def test_duplicate_date_skip_is_intentional_and_green(self):
        # Shape of run 52046584570: guard success, should_run=false, check skipped.
        v = verdict(should_run="false", check_result="skipped", revision_current="", probe_outcome="")
        self.assertEqual((v.ok, v.state), (True, outcome.SKIPPED_DUPLICATE))

    def test_push_without_marker_is_an_expected_skip(self):
        v = verdict(event_name="push", check_result="skipped", revision_current="", probe_outcome="")
        self.assertEqual((v.ok, v.state), (True, outcome.SKIPPED_EVENT))

    def test_superseded_revision_skips_probe_intentionally(self):
        v = verdict(revision_current="false", probe_outcome="skipped")
        self.assertEqual((v.ok, v.state), (True, outcome.SKIPPED_SUPERSEDED))

    def test_pr_policy_success_is_green(self):
        v = verdict(event_name="pull_request", policy_result="success", guard_result="skipped",
                    should_run="", check_result="skipped", revision_current="", probe_outcome="")
        self.assertEqual((v.ok, v.state), (True, outcome.POLICY_EXECUTED))

    def test_pr_policy_failure_is_red(self):
        v = verdict(event_name="pull_request", policy_result="failure", guard_result="skipped",
                    should_run="", check_result="skipped", revision_current="", probe_outcome="")
        self.assertFalse(v.ok)
        self.assertEqual(v.state, outcome.FAILED)

    def test_pr_policy_skipped_is_red_not_green(self):
        v = verdict(event_name="pull_request", policy_result="skipped", guard_result="skipped",
                    should_run="", check_result="skipped", revision_current="", probe_outcome="")
        self.assertFalse(v.ok)

    def test_failed_guard_is_red_even_though_check_was_skipped(self):
        v = verdict(guard_result="failure", should_run="", check_result="skipped",
                    revision_current="", probe_outcome="")
        self.assertFalse(v.ok)

    def test_missing_guard_output_is_red(self):
        v = verdict(should_run="")
        self.assertFalse(v.ok)

    def test_requested_probe_whose_check_job_was_skipped_is_red(self):
        # The silent-green shape the finalizer exists to catch on scheduled/manual runs.
        v = verdict(check_result="skipped", revision_current="", probe_outcome="")
        self.assertFalse(v.ok)
        self.assertEqual(v.state, outcome.FAILED)

    def test_guard_false_but_check_ran_is_inconsistent_and_red(self):
        v = verdict(should_run="false", check_result="success")
        self.assertFalse(v.ok)

    def test_failed_check_job_is_red(self):
        for result in ("failure", "cancelled"):
            with self.subTest(result=result):
                v = verdict(check_result=result, revision_current="", probe_outcome="")
                self.assertFalse(v.ok)

    def test_probe_step_failure_is_red_even_when_job_wrapper_is_green(self):
        for probe in ("failure", "skipped", ""):
            with self.subTest(probe=probe):
                v = verdict(probe_outcome=probe)
                self.assertFalse(v.ok)
                self.assertEqual(v.state, outcome.FAILED)

    def test_missing_revision_decision_is_red(self):
        v = verdict(revision_current="")
        self.assertFalse(v.ok)


class MainEntryPointTests(unittest.TestCase):
    def _run(self, **env):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp, "out.txt")
            summary = Path(tmp, "summary.md")
            full = {
                "GITHUB_EVENT_NAME": "schedule", "POLICY_RESULT": "skipped",
                "GUARD_RESULT": "success", "SHOULD_RUN": "true", "CHECK_RESULT": "success",
                "REVISION_CURRENT": "true", "PROBE_OUTCOME": "success",
                "GITHUB_OUTPUT": str(output), "GITHUB_STEP_SUMMARY": str(summary),
            }
            full.update(env)
            with patch.dict(os.environ, full, clear=True):
                code = outcome.main([])
            return code, output.read_text(encoding="utf-8"), summary.read_text(encoding="utf-8")

    def test_executed_run_writes_state_and_summary_and_exits_zero(self):
        code, out, summary = self._run()
        self.assertEqual(code, 0)
        self.assertIn(f"state={outcome.EXECUTED}", out)
        self.assertIn(outcome.EXECUTED, summary)

    def test_silent_green_shape_exits_nonzero(self):
        code, out, _ = self._run(CHECK_RESULT="skipped", PROBE_OUTCOME="")
        self.assertEqual(code, 1)
        self.assertIn(f"state={outcome.FAILED}", out)


class WorkflowStructureTests(unittest.TestCase):
    def _job(self, name):
        match = re.search(rf"^  {name}:\n(?P<body>(?:    .*\n|\n)*)", WORKFLOW, re.M)
        self.assertIsNotNone(match, f"job {name} missing")
        return match.group("body")

    def test_finalize_runs_always_and_needs_every_health_job(self):
        body = self._job("finalize")
        self.assertIn("if: always()", body)
        self.assertRegex(body, r"needs: \[daily_guard, policy_tests, check\]")

    def test_finalize_does_not_take_the_shared_writer_lock(self):
        body = self._job("finalize")
        self.assertNotIn("concurrency:", body)
        self.assertNotIn("iptv-playlist-main-writer-v5", body)
        self.assertNotIn("git push", body)

    def test_finalize_runs_the_classifier_with_every_required_result(self):
        body = self._job("finalize")
        for variable in ("GUARD_RESULT", "SHOULD_RUN", "CHECK_RESULT", "REVISION_CURRENT", "PROBE_OUTCOME", "POLICY_RESULT"):
            self.assertIn(f"{variable}:", body)
        self.assertIn("python scripts/international_health_outcome.py", body)

    def test_check_exposes_revision_and_probe_outcome_for_finalize(self):
        body = self._job("check")
        self.assertIn("revision_current: ${{ steps.revision.outputs.current }}", body)
        self.assertIn("probe_outcome: ${{ steps.probe.outcome }}", body)
        self.assertIn("id: probe", body)

    def test_writer_lock_stays_on_check_and_is_not_added_to_guards(self):
        self.assertEqual(WORKFLOW.count("group: iptv-playlist-main-writer-v5"), 1)
        self.assertIn("group: international-stream-health-daily-guard-v1", WORKFLOW)

    def test_intentional_skip_semantics_are_unchanged(self):
        check = self._job("check")
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", check)
        self.assertIn("github.event_name != 'push'", check)


class WatchdogDistinguishesSkippedProbeTests(unittest.TestCase):
    def _jobs(self, probe_conclusion):
        return [{
            "name": "check", "status": "completed", "conclusion": "success",
            "steps": [{"name": "Probe all International streams and apply three-day policy",
                       "conclusion": probe_conclusion}],
        }]

    def test_successful_probe_counts_as_owner(self):
        self.assertTrue(guard.successful_required_job(self._jobs("success"), "international-stream-health.yml"))

    def test_green_wrapper_without_probe_does_not_count_as_owner(self):
        # A superseded/skipped revision leaves check green but never probes.
        self.assertFalse(guard.successful_required_job(self._jobs("skipped"), "international-stream-health.yml"))


if __name__ == "__main__":
    unittest.main()
