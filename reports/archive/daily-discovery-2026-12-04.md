# Daily IPTV New-Channel Discovery Report — 2026-12-04

**Generated:** 2026-12-04 06:53 Asia/Dhaka (UTC+06:00)  
**Repository:** [saeidrahmanbd/BDIX-IPTV](https://github.com/saeidrahmanbd/BDIX-IPTV)  
**Scope:** Fresh discovery verification for `IPTV-Playlist.m3u` and `International-Playlist.m3u`.

## Executive result

**NOT COMPLETED — no fresh discovery stage run was verified today.** No playlist additions are authorized by this report. Existing playlist entries were not changed.

## Schedule-event audit

The repository's `event=schedule` run history for 2026-12-04 returned one run:

- [Discovery Schedule Watchdog #3451](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47233151389), run ID `47233151389`, scheduled event, completed successfully at 2026-12-04 00:04:58 UTC (06:04:58 Bangladesh).

This confirms delivery of the watchdog schedule event, **not** delivery or success of the primary discovery workflows. The watchdog job `recover_missing_discovery` completed successfully; its guard step succeeded. Today's visible run history did not show a completed or running `IPTV New Channel Discovery` or `International Channel Discovery` stage.

Other same-day runs visible in repository run history were watchdog manual checkpoints and a `Watchdog recovery` run for `check-xtream.yml`. These do not constitute either playlist discovery stage.

## Watchdog recovery

The watchdog workflow YAML confirms a `workflow_dispatch` entry point and invokes `scripts/discovery_schedule_guard.py watchdog` for maintenance, both discovery workflows, logo localization, International health, EPG and Xtream checks. It is designed to dispatch only workflows without a successful required job for the Bangladesh date.

A further owner-triggered dispatch was **not issued from this execution**: the available GitHub actions connector exposes read operations for workflow history/jobs and repository file writes, but no workflow-dispatch action. No individual writer was launched and no guard, retry limit or shared lock was bypassed. Thus manual recovery remains unverified.

## Stage A — IPTV-Playlist.m3u

- Required workflow: `.github/workflows/new-channel-discovery.yml`.
- Actual discover job today: **NOT VERIFIED / no same-day discovery run found**.
- Final validation: **NOT RUN / NOT VERIFIED**.
- Commit: **none verified**.
- Eligible candidates: none verified in a fresh run.
- Added first-time identities: **0 verified**.
- Added alternative streams: **0 verified**.
- Rejected/held candidates: unavailable because today's discover stage did not execute or expose a fresh result.
- Policy gate to enforce: Bangladesh legitimate live channels of any genre; India/Pakistan dedicated Music, Movies or genuine general Entertainment only. New identities go only to `New Channels`; represented identities' verified alternatives go only to `New Backups`. Country/genre ambiguity must be held.

## Stage B — International-Playlist.m3u

- Required workflow: `.github/workflows/international-channel-discovery.yml`.
- Actual discover job today: **NOT VERIFIED / no same-day discovery run found**.
- Final validation: **NOT RUN / NOT VERIFIED**.
- Commit: **none verified**.
- Eligible candidates: none verified in a fresh run.
- Added first-time identities: **0 verified**.
- Added alternative streams: **0 verified**.
- Rejected/held candidates: unavailable because today's discover stage did not execute or expose a fresh result.
- Policy gate to enforce: dedicated Movies and Music only, all countries equally. Entertainment, Adult, Fashion TV and every other genre are ineligible. New identities go only to `New Channels`; represented identities' verified alternatives go only to `New Backups`. Ambiguous or mixed-genre candidates must be held.

## Preservation and validation

No playlist write was performed. Consequently there is no new playlist diff to validate and no claim of M3U, duplicate, local-logo, queue-placement or group-order validation for today's discovery. Existing playlist entries, URLs, groups, channel numbers and order remain untouched by this run.

Before any discovery commit, each workflow must independently verify:
1. Its own permanent group-title/order contract (never copy the other playlist's order).
2. M3U header, EXTINF/URL pairing and URL uniqueness.
3. Duplicate channel identity rules, with alternatives allowed only in the proper backup queue.
4. Country/language/genre evidence and the independent policy filters above.
5. New identity vs represented-identity queue placement.
6. Live stream evidence and absence of proxy/token dependence.
7. Authentic local broadcaster logos only under `/logos/`.
8. Final validation and commit after writer contention clears.

## Blockers and next action

1. **Primary workflow schedule events absent from the observed same-day run list.** The watchdog schedule event itself was delivered successfully; this is a distinct finding.
2. **No same-day primary discovery job, final validation or commit was verified** for either playlist.
3. **Owner-triggered watchdog dispatch unavailable in this execution interface.** A permitted repository workflow_dispatch must run the existing watchdog; do not dispatch individual writers.
4. After watchdog recovery, inspect each stage's actual discover job, final validation and commit, then publish a new report with verified candidate/rejection counts.

**Overall status: BLOCKED — not a discovery success.** No claim is made that cron delivery is fixed or that either playlist was freshly discovered today.
