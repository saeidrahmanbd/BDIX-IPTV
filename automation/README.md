# Automation V2 — paused

<badge>PAUSED — NOT PRODUCTION</badge>

**Status date:** 2026-12-28

Automation V2 remains a non-production shadow/experimental system. The legacy
playlist and EPG workflows on `main` remain the production source of truth.

## What may run while paused

- Branch CI and legacy-regression workflows may run for validation on
  `automation-v2/*` branches and pull requests.
- The candidate-bundle workflow is manual-dispatch only. It creates diagnostic
  artifacts and candidate state; it does not publish production playlists or
  XMLTV to `main`.
- Missed-run and stale-lock recovery are manual diagnostic tools, not scheduled
  production recovery.
- Publication/rollback preparation requires explicit manual dispatch and
  confirmation, creates a review PR, and does not auto-merge.

## What is not enabled

- No scheduled V2 candidate production.
- No automatic V2 publication or rollback.
- No automatic disabling or replacement of the legacy production workflows.
- No migration of the production writer/concurrency ownership to V2.

## Conditions before resuming migration

1. Complete a fresh end-to-end shadow run against the current production baseline.
2. Verify playlist, EPG, identity, preservation, rollback and concurrency contracts.
3. Run the full regression suite and resolve all failures.
4. Review the candidate evidence and migration plan.
5. Obtain explicit owner approval before enabling any production migration or
   publication workflow.

Until those conditions are met and the owner approves the migration, keep V2
paused and retain the legacy production automation.
