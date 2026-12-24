# Discovery Check — 24 December 2026

- Audit timestamp: 2026-12-24 06:49:49 Asia/Dhaka
- Repository: saeidrahmanbd/BDIX-IPTV
- Scope: independent Actions event audit, watchdog recovery, IPTV and International discovery production jobs.
- Overall status: PARTIAL — neither playlist completed a validated playlist publication.

## 1. Native schedule audit

GitHub Actions run-list query:
`created=2026-12-23T18:00:00Z..2026-12-24T18:00:00Z&event=schedule`

Result: `total_count=0`, no `event=schedule` runs returned.

A separate unfiltered query returned 15 runs in the window. They were workflow_dispatch events, not schedule events. Missing native schedule delivery is reported separately; no claim is made that cron delivery is fixed.

## 2. Watchdog recovery

Discovery Schedule Watchdog run:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51471246310

Event: workflow_dispatch. Job `recover_missing_discovery`: success.

Its log explicitly dispatched recovery attempt 1/2 for:
- `new-channel-discovery.yml`
- `international-channel-discovery.yml`
- `iptv-maintenance.yml`
- `international-stream-health.yml`

It deferred EPG and Xtream recovery until 06:45 Asia/Dhaka. The watchdog used its own daily checks and retry limits. Both discovery recovery runs completed; no active writer remained in the inspected 15-run window.

## 3. IPTV-Playlist.m3u

Production recovery:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51471289266

Actual jobs:
- `daily_guard`: success.
- `discover`: failed overall.
- Candidate discovery step: success.
- Stream re-probe step: success.
- Final discovery validation step: executed; report records FAIL.
- Owner-curated-row check: success.
- Permanent IPTV group-order check: success.
- Playlist publication commit step: failed intentionally because candidate validation did not pass.
- `verify_outcome`: failed because writer/probe/publication completion contract was not satisfied.
- Discovery report artifact: uploaded successfully.

The latest report records 13 manual-review candidates retained, 0 malformed new EXTINF/URL pairs, 0 duplicate new stream URLs, 0 non-local logo references, and 1 new candidate with country metadata requiring manual review. The blocker is Colors Bangla: it lacks a matching independently country-coded identity. It was not published as a primary queue candidate.

The workflow committed only the validation-blocker report, not the playlist:
https://github.com/saeidrahmanbd/BDIX-IPTV/commit/e9d4d8d8e

No IPTV playlist additions are claimed.

## 4. International-Playlist.m3u

Production recovery:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51471293418

Actual jobs:
- `policy_tests`: success.
- `daily_guard`: success.
- `discover`: failed overall.
- Discovery script `scripts/discover_international_channels.py`: executed; logged `new_primary=6 backups=2`.
- Migration/reorganization step: failed.
- Attribution, stream/logo verification and placement validation: skipped.
- Protected-stream verification: success.
- Finalizer executed and reported M3U parse, duplicate URL and permanent group-order checks as passing, with 6 primary and 2 Backup rows in the in-memory discovery result.
- Commit step: skipped.
- Discovery report artifact: uploaded successfully.

Exact migration error:
`Immutable International baseline rows were removed or had their URLs changed; refusing to publish organizer output.`

The protection gate prevented publication. The finalizer's PASS does not override the failed migration or skipped publication. No International playlist additions are claimed.

## 5. Other watchdog recovery

IPTV maintenance:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51471285177
- `daily_guard`: success.
- `maintain`: success.
- Dashboard recovery: skipped.

International stream health:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51471299520
- `daily_guard`: success.
- `check`: failed during “Probe all International streams and apply three-day policy”.
- Health report uploaded; reconciliation and commit skipped.

## 6. Candidate policy and preservation

IPTV discovery policy tests passed, including country metadata advisory, stream identity protection and permanent group order tests. One candidate (Colors Bangla) remained held for manual country verification.

International strict Movies/Music policy tests passed. Six new identities and two alternates were identified by discovery, but migration failed the immutable-baseline guard. No automatic promotion or playlist publication occurred.

Existing playlist entries were protected by the publication guards. No broad cleanup, regrouping or rewrite is claimed.

## 7. Final status

| Required result | Status |
|---|---|
| Native scheduled discovery events | Missing (0) |
| Watchdog recovery job | Passed |
| IPTV actual discover script | Executed |
| IPTV stream re-probe | Executed |
| IPTV final validation | Failed: country evidence blocker |
| IPTV playlist commit | Not published; report-only commit |
| International actual discover script | Executed |
| International migration | Failed: immutable baseline guard |
| International final publication | Skipped |
| Fresh playlist additions | None confirmed |
| Fresh consolidated report | This report |

Blockers:
1. Independently verify the country identity of Colors Bangla or keep it held.
2. Investigate why International reorganization removed/changed immutable baseline rows; fix the organizer without weakening the preservation guard.
3. Resolve missing native schedule events separately; no cron fix is claimed.

No push-notification delivery is asserted.
