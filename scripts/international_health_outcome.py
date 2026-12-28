"""Classify one International Stream Health workflow run from its job results.

The health workflow mixes intentional skips (duplicate Bangladesh-date guard,
push without the manual marker, superseded queued revision, PR-only policy
jobs) with real failures. GitHub reports the wrapper as green whenever no job
failed, so this module turns the individual job and step results into one
explicit verdict that the `finalize` job enforces.

Pure function: no network, no writes, so the job-combination matrix can be
tested directly.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass

# Verdict states. ``ok`` is True for every state that is acceptable; only the
# ``failed`` state makes the workflow red.
EXECUTED = "executed"
SKIPPED_DUPLICATE = "skipped-duplicate-date"
SKIPPED_EVENT = "skipped-event-not-requested"
SKIPPED_SUPERSEDED = "skipped-superseded-revision"
POLICY_EXECUTED = "policy-executed"
FAILED = "failed"


@dataclass(frozen=True)
class Verdict:
    state: str
    ok: bool
    reason: str


def _norm(value: str | None) -> str:
    return str(value or "").strip().casefold()


def classify(
    *,
    event_name: str,
    policy_result: str,
    guard_result: str,
    should_run: str,
    check_result: str,
    revision_current: str,
    probe_outcome: str,
) -> Verdict:
    """Return the verdict for one run.

    ``policy_result`` is the PR-only policy_tests job result; ``guard_result``
    the daily_guard job result; ``should_run`` its output; ``check_result`` the
    check job result; ``revision_current`` the check job's revision output
    ("true"/"false"/""); ``probe_outcome`` the outcome of the probe step.
    Empty strings mean the job or step never produced that value.
    """
    event = _norm(event_name)
    policy = _norm(policy_result)
    guard = _norm(guard_result)
    run = _norm(should_run)
    check = _norm(check_result)
    current = _norm(revision_current)
    probe = _norm(probe_outcome)

    if event == "pull_request":
        if policy == "success":
            return Verdict(POLICY_EXECUTED, True, "PR policy tests passed.")
        return Verdict(FAILED, False, f"PR policy tests did not succeed (result={policy or 'missing'}).")

    # Scheduled, manual and callback runs: the guard decides whether work is due.
    if guard != "success":
        return Verdict(FAILED, False, f"Daily guard did not succeed (result={guard or 'missing'}); no health decision was made.")

    if run not in {"true", "false"}:
        return Verdict(FAILED, False, f"Daily guard produced no valid should_run output ({run or 'missing'}).")

    if run == "false":
        if check == "skipped":
            return Verdict(SKIPPED_DUPLICATE, True, "Intentional skip: the Bangladesh-date guard found an owner run for today.")
        return Verdict(FAILED, False, f"Guard said not to run but the check job ran (result={check}); outputs are inconsistent.")

    # should_run == "true": the check job was requested.
    if check == "skipped":
        if event == "push":
            return Verdict(SKIPPED_EVENT, True, "Push without the manual-international-health marker; health probe not requested.")
        return Verdict(FAILED, False, "Health probe was requested but the check job was skipped; required work did not run.")
    if check != "success":
        return Verdict(FAILED, False, f"Check job did not succeed (result={check or 'missing'}).")

    if current == "false":
        return Verdict(SKIPPED_SUPERSEDED, True, "Intentional skip: the queued revision was superseded or already reflected in the published report.")
    if current != "true":
        return Verdict(FAILED, False, f"Check job produced no valid revision decision ({current or 'missing'}).")
    if probe == "success":
        return Verdict(EXECUTED, True, "Health probe executed and succeeded.")
    return Verdict(FAILED, False, f"Health probe step did not succeed (outcome={probe or 'missing'}).")


def main(argv: list[str]) -> int:
    import os

    keys = {
        "event_name": "GITHUB_EVENT_NAME",
        "policy_result": "POLICY_RESULT",
        "guard_result": "GUARD_RESULT",
        "should_run": "SHOULD_RUN",
        "check_result": "CHECK_RESULT",
        "revision_current": "REVISION_CURRENT",
        "probe_outcome": "PROBE_OUTCOME",
    }
    verdict = classify(**{name: os.environ.get(env, "") for name, env in keys.items()})
    line = f"International health run outcome: {verdict.state} — {verdict.reason}"
    print(line)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(f"### International Stream Health\n\n- **Outcome:** `{verdict.state}`\n- {verdict.reason}\n")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as stream:
            stream.write(f"state={verdict.state}\n")
    if not verdict.ok:
        print(f"::error::{verdict.reason}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
