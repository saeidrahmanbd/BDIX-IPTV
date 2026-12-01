# Report churn and logo cleanup — 1 December 2026

## Report write optimization

- `scripts/generate_logo_authenticity_manifest.py` compares the newly computed provenance manifest with the existing report while ignoring only `generated_at_utc`.
- When every substantive field is unchanged, the generator preserves the original timestamp and leaves the file bytes untouched. A real change to playlist fingerprints, registry-derived provenance, entry data, counts or status definitions still writes a fresh report.
- `scripts/record_maintenance_history.py` appends a history row only when at least one operational metric differs from the latest row. Its `--refresh` mode likewise rewrites the latest row only when metrics actually change.
- Dashboard, audit, health and freshness reports retain their existing generation and safety-gate behavior.

## Reconciled logo cleanup

- The pull-request diff contains **33 removed paths** under `logos/unused/` (not 16 or 36 as earlier draft text stated).
- Reconciliation against the base-branch Git tree confirms **all 33 removed files had a same-named canonical file under `logos/` with the identical Git blob SHA**.
- Both maintained playlists were scanned for the 33 removed paths; **zero references** were found.
- All 33 canonical files remain in the repository.
- The cleanup plan now records the exact removed paths and canonical counterparts. Of the original 20 low-risk candidates, 17 are already removed; 3 remain listed. The 148 uncertain assets remain held for review.
- The pre-cleanup scan snapshot was 762 exact-duplicate groups and 1,438 files. A post-cleanup group recount was not run, so no derived post-cleanup count is claimed.

## Storage impact

- Removed paths from the current checkout: **33**.
- Removed path-size: **1,687,639 bytes** (about **1.61 MiB**).
- Historical Git object storage reclaimed: **0 MiB**. Each removed file's identical blob remains referenced by its canonical copy.
- Unique or uncertain assets were not deleted or moved.

## Test-failure isolation

The PR's report/maintenance-history changes are not the source of the current broad regression failures. The failing suites are concentrated in existing playlist policy and discovery behavior:

- Channel discovery policy and country verification: expectations around Indian sports/kids policy, country-ID conflicts and review-queue purging.
- International discovery and stream-health policy: Review-group records are retained in `Review`, while tests expect genre groups such as `News`, `Religious`, `Kids` and `Sports`.
- International discovery adapter: expected classification/promotion behavior differs from current policy.
- Discovery report-order and protected-queue tests: assumptions about queue handling and preservation differ from current implementation.
- The dedicated International regression job has one failure in `test_existing_international_rows_are_revalidated_and_promoted_at_five`, where the fixture expects a generic channel to be promoted despite the current Movies/Music-only eligibility rule.

The Test Suite reported **23 failures, 1,265 passes and 612 passing subtests**. The separate International regression job reported **1 failure**. The Automation V2 Legacy Regression Audit also failed on legacy discovery-workflow assertions, including an expected workflow-step label that no longer matches the current workflow. The two new PR-specific regression tests (`test_unchanged_manifest_preserves_timestamp_and_file_bytes` and `test_identical_metrics_ignore_observation_timestamp`) both passed in the legacy job. Website SEO validation passed. These policy/workflow expectation failures need a separate reconciliation; they should not be “fixed” by changing either playlist's permanent group order or relaxing channel restrictions as part of logo cleanup.

## Rollout

PR #489 remains unmerged. No playlist files, stream URLs, channel metadata, group orders, EPG publication or production schedules were changed by this cleanup branch. Merge remains blocked pending an explicit decision on the unrelated policy/test mismatches and successful required checks.
