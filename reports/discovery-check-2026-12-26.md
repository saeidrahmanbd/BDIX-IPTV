# Discovery Check — 26 December 2026

- Report timestamp: 2026-12-26 06:45:24 Asia/Dhaka (UTC+06:00)
- Repository: saeidrahmanbd/BDIX-IPTV
- Scope: `IPTV-Playlist.m3u` and `International-Playlist.m3u`
- Overall status: PARTIAL — IPTV discovery failed preflight; International discovery completed with no New Channels/New Backups additions.

## 1. Native schedule audit

GitHub Actions run-list query:
- Created window: 2026-12-25T18:00:00Z through 2026-12-26T23:59:59Z (Bangladesh calendar date 26 December).
- `event=schedule`: 0 runs.
- `event=workflow_dispatch`: 16 runs returned.
- Native schedule delivery is missing in the queried window. This does not prove the cron expressions are invalid.

The current workflow definitions retain:
- IPTV discovery: `8 23 * * *` (05:08 Asia/Dhaka).
- International discovery: `18 23 * * *` (05:18 Asia/Dhaka).
- Watchdog has multiple recovery checkpoints and a workflow_dispatch trigger.

## 2. Watchdog recovery

Latest watchdog:
- Run: [#51869485006](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51869485006)
- Event: workflow_dispatch
- Actual job: `recover_missing_discovery` — SUCCESS.
- Log decision: IPTV `new-channel-discovery.yml` recovery dispatch accepted, attempt 1/2; International dispatch skipped because successful required run #51865134315 already owned Bangladesh date 2026-12-26.
- The watchdog also dispatched IPTV maintenance and logo localization recovery.

The watchdog's run and job logs confirm that recovery was actually dispatched. This does not repair or reclassify the missing native schedule event.

## 3. IPTV-Playlist.m3u

Latest recovery:
- Run: [#51869547158](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51869547158)
- Event: workflow_dispatch
- `daily_guard`: PASS.
- `discover`: FAIL.
- `verify_outcome`: FAIL.
- Candidate discovery command: SKIPPED.
- Stream probe: SKIPPED.
- Publication: SKIPPED.
- No playlist commit.

Exact failing step:
- `Test country metadata is advisory`
- Test: `test_primary_country_and_indian_bangla_group_consistency`
- File: `tests/test_country_verification.py:95`
- Assertion: expected country `IN`, actual `BD`.
- Existing row: `Amar Bangla`, `tvg-id="amarbangla.bd"`, `tvg-country="BD"`, `group-title="Indian Bangla"`.

The row's country metadata conflicts with the current Indian Bangla group expectation. The preflight test failed before discovery. The workflow's finalizer step ran but did not constitute final discovery validation: the outcome verifier confirms writer failure, probe/final/publication completion markers empty.

The runner log also shows exact owner-authorized and prohibited legacy queue rows removed from the temporary workspace before snapshot; this failed run did not publish those workspace changes.

Results:
- New candidates evaluated: not run.
- New Channels additions: 0 confirmed.
- New Backups additions: 0 confirmed.
- Stream probes: 0.
- Publication commit: none.
- Blocker: country/group consistency preflight failure.

## 4. International-Playlist.m3u

Production run:
- Run: [#51865134315](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51865134315)
- Event: workflow_dispatch.
- Bangladesh run date: 26 December 2026.
- `policy_tests`: PASS.
- `daily_guard`: PASS.
- Actual `discover` job: PASS.
- Candidate probing and logo checks: executed.
- Final validation: PASS.
- Commit: PASS.

Source scope:
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`
- Source records parsed: 12,167.
- Existing playlist records: 4,230.
- New eligible source records after URL/policy filtering: 82.
- New first-time identities initially staged: 5.
- Alternative streams initially staged: 1.
- Newly discovered entries probed: 6.

Probe results:
- Verified live media responses: 0.
- Definitively dead candidates excluded: 5 (Az Cinema, TVS Film Noir Network, ATN Music, Mi Musica Hits, 8XM); each HTTP 404 confirmed by three attempts.
- Inconclusive candidate: Celestial Classic Movies (Hong Kong); connection timeout, not classified as dead.
- Celestial Classic Movies was quarantined in the existing `Review` group, not New Channels or New Backups.
- Final New Channels additions: 0.
- Final New Backups additions: 0.
- Final Review additions: 1.
- No authentic logo was invented or substituted.

Final validation:
- M3U entries parsed: 4,231.
- Malformed EXTINF/URL pairs: 0.
- Duplicate stream URLs: 0.
- International permanent group order: PASS.
- Non-local discovery logo references: 0.
- Geography/content policy issues: 0.
- Existing non-discovery rows preserved by the stream-validation stage.

Commit:
- SHA: `288456b8ced08e153ea2c9929c266d176aebe896`
- [Commit details](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/288456b8ced08e153ea2c9929c266d176aebe896)
- Files changed: `International-Playlist.m3u` and `reports/international-channel-discovery.md`.
- Playlist change: Last Updated date and one inconclusive Celestial Classic Movies row in Review. No New Channels or New Backups additions.

Policy note:
The current International workflow/report still describes direct permanent-group/Backup placement and says no discovery queue is used. This conflicts with the owner's current New Channels/New Backups requirement. Today's final queue counts were zero, so no candidate was promoted to either queue; the one inconclusive candidate was quarantined in Review. The workflow policy/implementation should be aligned before future eligible additions.

## 5. Other recovery failures

The same watchdog dispatched additional recovery workflows:
- Logo localization run [#51869552016](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51869552016): daily guard PASS; `localize` FAIL in logo conversion/asset-quality regression tests; localization and commit skipped.
- IPTV maintenance run [#51869544338](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51869544338): daily guard PASS; `maintain` FAIL in code-level maintenance/report-freshness tests; maintenance skipped. Dashboard recovery job passed.

## 6. Recovery and dispatch limitations

All inspected runs had completed; no active writer was present in the returned run history. The latest watchdog already dispatched IPTV recovery (attempt 1/2), which failed in preflight. The available connected GitHub actions expose read/list/job/log operations and rerun operations, but no authenticated workflow_dispatch action. No additional dispatch was attempted and no individual writer was manually launched.

## 7. Final outcome

- Native schedule events: 0 found in the queried Bangladesh-date window.
- Watchdog manual recovery: executed successfully.
- IPTV discovery: failed before candidate discovery; no playlist publication.
- International discovery: actual discover job and final validation passed; zero New Channels and zero New Backups additions; one inconclusive candidate quarantined in Review.
- Fresh consolidated report: this file.
- Cron delivery: unresolved; no claim of repair.
