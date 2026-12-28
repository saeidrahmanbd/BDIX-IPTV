# Main-branch protection — required configuration

**Verified 2026-12-28:** repository ruleset `main` (ID `25769357`) is active
for `refs/heads/main`, but currently contains only the `deletion` and
`non_fast_forward` rules. It does **not** require pull requests or status checks.
The classic branch-protection endpoint was not readable through the connected
GitHub integration, so this note records the ruleset that was readable; it does
not claim that classic branch protection is absent.

## Required main-branch rules

Update the existing `main` ruleset in GitHub repository Settings → Rules →
Rulesets:

- Target: `refs/heads/main`.
- Require a pull request before merging.
- Require the following GitHub Actions job checks:
  - `python-tests` — Test Suite.
  - `stage2-validation` — Stage 2 isolated repair validation.
  - `regression` — Playlist Policy Regression Tests.
  - `legacy-regression` — Automation V2 Legacy Regression Audit.
- Require branches to be up to date before merging.
- Keep deletion and non-fast-forward protections enabled.
- Do not add bypass actors for routine users or GitHub Actions.

Check names are job-level contexts; select the matching GitHub Actions checks
from the ruleset UI and verify them on a test pull request before relying on the
rule. Do not select the skipped `verify_upstream` helper or deployment jobs as
required checks.

## Enforcement status

The current connected GitHub integration can read rulesets but does not expose
a ruleset-write operation. GitHub also rejected the branch-protection read with
HTTP 403 (administration endpoint unavailable to this integration). Therefore
the required-check rule could not be applied from this session. An administrator
must save the settings above in GitHub; until then, the existing ruleset is only
protecting deletion and force-push behavior.
