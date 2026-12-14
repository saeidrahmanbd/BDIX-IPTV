# Repository hygiene cleanup — 14 December 2026

Branch: `cleanup/repository-hygiene-2026-12-14`

## Scope

This conservative cleanup removes a confirmed obsolete one-time probe workflow and archives its generated output. It does not change either published playlist, channel metadata, stream URLs, logo files, EPG data, production automation schedules, deployment code, or Git history.

## Changes

- Removed `.github/workflows/international-not-playing-one-time.yml`. Its one-time probe targets the retired `Not Playing` group, while the maintained playlist convention is `Review`. The workflow has no scheduled role and its only in-repository reference is its own workflow definition.
- Moved the historical output `reports/international-not-playing-probe.csv` to `reports/archive/legacy-international-not-playing-probe.csv`. The data is retained for audit; the old workflow is not retained as an active action.
- Kept `.github/workflows/one-time-international-import.yml` because it is a separately gated manual recovery/import tool. It requires explicit boolean confirmation and runs under the shared playlist writer lock.
- Kept dated country and logo research CSVs in place because they contain evidence and are referenced by existing audit documentation. These should not be deleted as mere clutter.
- Kept `logos/unused/`, Automation V2, legacy production workflows, EPG, Xtream and Analytics components because active scripts, recovery paths, deployment documentation or migration contracts depend on them.

## Verification required

Run the full repository regression suite and inspect the PR diff before merging. Confirm the two production playlist blobs, EPG publication and all logo assets are unchanged. No direct commit to `main` and no history rewrite is part of this cleanup.
