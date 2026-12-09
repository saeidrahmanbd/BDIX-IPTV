# IPTV New Channel Discovery Check — 2026-12-09

Generated: **2026-12-09 06:48 Asia/Dhaka** (Bangladesh time)

Repository: `saeidrahmanbd/BDIX-IPTV`

## Executive result

**No fresh discovery or playlist publication was completed on 2026-12-09.** Both primary discovery workflows were dispatched by the repository's watchdog recovery run, but their required pre-discovery validation failed. Their actual `discover` stages did not execute. No playlist additions or discovery commits were made.

## Scheduled-event audit

Inspected the repository's latest Actions run history on 2026-12-09. No `event=schedule` production discovery or watchdog run was present in the inspected current-day run window. This is a missing scheduled delivery observation; it does not prove a cron configuration defect and does not establish that cron delivery is fixed.

## Guarded manual recovery

The repository's existing Discovery Schedule Watchdog was run through `workflow_dispatch`:

- Watchdog run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48194379287
- Watchdog job `recover_missing_discovery`: success.
- The watchdog dispatched the missing discovery workflows. Daily guards and shared-writer protections were retained; no individual writer was manually launched by this check.

### IPTV stage

Run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48194410118

- `daily_guard`: PASS.
- `discover`: FAIL before discovery.
- Failed step: **Test discovery stream validator**.
- Subsequent candidate discovery, group-order checks, probing, and commit steps: skipped.
- Finalization/report artifact step ran, but its PASS status is not a successful discovery result.
- Playlist commit: none.

### International stage

Run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48194413207

- `daily_guard`: PASS.
- `policy_tests`: FAIL.
- Failed step: **Test discovery stream validator**.
- Test output blocker: `New Backups row has no already-represented channel identity: Orphan`.
- `discover`: SKIPPED.
- Candidate discovery, stream probing, final playlist validation, and playlist commit: not executed.
- Playlist commit: none.

The same backup-identity validator defect appears in the International stream-health callback run's 64-test suite, which also failed on the orphan `New Backups` row. This indicates a pre-existing playlist/validator state conflict, not a reason to bypass the backup identity rule.

## Candidate and stream results

| Metric | IPTV | International |
|---|---:|---:|
| Fresh source discovery completed | No | No |
| Fresh eligible candidates established | Not measured | Not measured |
| Fresh streams probed | No | No |
| New identities added | 0 | 0 |
| Alternative streams added | 0 | 0 |
| Rejected/held candidate count | Not measured | Not measured |
| Final playlist validation | Not reached | Not reached |
| Playlist commit | None | None |

**No justified additions can be claimed for this run.** Zero additions here means no discovery was performed, not that the source feeds contained zero eligible channels.

## Policy and preservation requirements

The configured discovery policies remain independent:

- IPTV: Bangladesh any legitimate live-TV genre; India/Pakistan dedicated Music, Movies, and genuine general Entertainment only.
- International: dedicated Movies and Music only, any verified country; Entertainment, Fashion TV, Adult, and all other non-Movie/Music genres excluded.
- New identities belong only in `New Channels`; verified alternatives for represented identities only in `New Backups`.
- No automatic promotion, no invented logos, no token/proxy streams, no broad playlist cleanup, and no cross-playlist group-order substitution.

Because both discovery stages failed before candidate discovery, these rules were not freshly exercised against new source candidates today. No playlist mutation was performed by this check.

## Exact blockers and next actions

1. Repair the failing `Test discovery stream validator` in the IPTV discovery workflow. The required test is failing before its discover step.
2. Resolve the orphan `New Backups` identity conflict in the International playlist/validator baseline without silently deleting or reclassifying existing curated entries. Determine whether the row is genuinely an invalid orphan or whether identity normalization/represented-primary detection is wrong; preserve the owner-curated playlist unless a separately authorized repair is justified.
3. Add regression coverage for backup identity matching and ensure the IPTV and International validators evaluate their own playlist independently.
4. Re-run through the existing watchdog and its guards; do not manually dispatch duplicate individual writers or bypass daily limits/locks.
5. Confirm both actual discover jobs, final validation, and playlist commits before reporting success.

## Commit and report status

- This report is a fresh dated audit report.
- No playlist commit was produced by either discovery workflow.
- The only recovery execution verified was the watchdog and its child workflow dispatches.
- The latest observed EPG refresh callbacks were still pending; no EPG completion is claimed.
- Push notification delivery is not assessed here.
