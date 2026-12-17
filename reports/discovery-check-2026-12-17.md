# Discovery Check — 17 December 2026

Generated: 2026-12-17 06:46:18 Asia/Dhaka (UTC+06:00)

Repository: saeidrahmanbd/BDIX-IPTV

## Executive result

- IPTV-Playlist.m3u discovery completed, probed and passed final validation. No new identity or backup stream was retained.
- International-Playlist.m3u discovery completed, probed and passed final validation. Four first-time identities were retained in New Channels; no New Backups were retained.
- Neither primary discovery workflow had an event=schedule run in the Bangladesh-date window checked (2026-12-16 18:00 UTC onward).
- The existing Discovery Schedule Watchdog was manually dispatched and completed successfully. It confirmed both primary discovery workflows already had successful runs for Bangladesh date 2026-12-17, so it correctly did not dispatch duplicate discovery writers.
- Native cron delivery is not certified as fixed.

## Schedule and watchdog audit

GitHub Actions API query:
`actions/runs?event=schedule&created=>=2026-12-16T18:00:00Z&per_page=100`

Result: total_count=0, workflow_runs=[].

The unfiltered run history contained the two successful production discovery dispatches and the watchdog run.

Watchdog:
- Run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/49939571080
- Trigger: workflow_dispatch
- Job: recover_missing_discovery — success
- Log decision: no dispatch needed for new-channel-discovery.yml; successful owner run 49931399871.
- Log decision: no dispatch needed for international-channel-discovery.yml; successful owner run 49933112076.
- The watchdog dispatched IPTV maintenance because no successful required maintenance job existed for the Bangladesh date. That separate recovery failed its code-level tests; it did not invalidate either discovery run.
- The watchdog hit the daily automatic-dispatch circuit breaker for playlist-logo-localization.yml after two attempts. This is unrelated to discovery publication.

No individual discovery writer was manually launched outside the watchdog.

## IPTV-Playlist.m3u

Production run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/49931399871
- Trigger: workflow_dispatch (not schedule)
- daily_guard: success
- discover: success
- Country eligibility/policy, URL identity, stream validator, workflow isolation and permanent IPTV group-order checks: success
- Actual discovery and stream-probe steps: success
- Final discovery validation: success
- Commit discovery queue additions only: success
- Report upload: success

Fresh report timestamp: 2026-12-17 05:28:00 Asia/Dhaka.
Source scope: iptv-org Bangladesh, India and Pakistan country feeds.
- New Channels staged: 0
- New Backups staged before probing: 2
- Probe responses: 0 verified live
- Dead staged streams removed: 2
- Final New Channels additions: 0
- Final New Backups additions: 0
- Rejected/held candidates: 959

The two staged backup candidates were T Sports (Bangladesh) and FashionTV (India); both returned HTTP 404 and were removed. FashionTV India is not an eligible Indian Music/Movie/Entertainment identity under the requested policy and must be rejected before backup staging in future runs, regardless of its stream result.

Report validation:
- M3U/EXTINF pairing and final new queue structure: pass
- Duplicate new stream URLs: 0
- Final prohibited rows in New Channels/New Backups: 0
- Permanent IPTV group order: pass
- Existing playlist blocks/order preserved: reported pass
- Final retained additions: none

Playlist discovery commit: https://github.com/saeidrahmanbd/BDIX-IPTV/commit/bf6cc0b8af7b91479439ba941f6f8789005ecc7f
Fresh report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md

## International-Playlist.m3u

Production run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/49933112076
- Trigger: workflow_dispatch (not schedule)
- policy_tests: success
- daily_guard: success
- discover: success
- Strict Movies/Music policy, retired endpoint, stream validator and permanent International group-order tests: success
- Candidate discovery, stream verification, placement/preservation validation and final validation: success
- Commit and report upload: success

Fresh report timestamp: 2026-12-17 05:36:55 Asia/Dhaka.
Source: iptv-org index.category.m3u.
- Source records parsed: 12,230
- Existing playlist records: 4,127
- Exact source URLs already present: 2,322
- Duplicate source URLs: 0
- New eligible source records after initial URL/policy filtering: 72
- New Channels staged: 25
- New Backups staged: 3
- Newly discovered entries probed: 28
- Verified live media responses: 4
- Verified first-time identities retained: 4
- Verified alternative streams retained: 0
- Definitively dead new candidates removed: 19
- Inconclusive new candidates excluded from automatic queues: 5
- Final New Channels additions: 4
- Final New Backups additions: 0

Four retained first-time identities:
- Look Thoong TV (Laos) — source classification Music; marked [Not 24/7]; no authentic local logo.
- Memorias TV Classic (Colombia) — Music; no authentic local logo.
- Memorias TV Tropical (Colombia) — Music; no authentic local logo.
- Messatida TV (Greece) — Music; no authentic local logo.

No invented or remote logo artwork was assigned. The report states four retained candidates without authentic local logo assets.

Quality-control hold: Look Thoong TV is marked [Not 24/7]. The source report classifies it as Music, but the report does not document independent broadcaster evidence that its programming is dedicated exclusively to Music. Keep this classification under review; do not treat the source label alone as conclusive genre proof.

Probe exclusions included HTTP 404 responses, HTML instead of media, and inconclusive HTTP 401/429/connection failures. Inconclusive candidates were excluded from automatic queues.

Final validation:
- M3U entries parsed: 4,131
- Malformed EXTINF/URL pairs: 0
- Duplicate stream URLs: 0
- International permanent group-order validation: pass
- Geography/content policy issues reported: 0
- Non-local discovery logo references: 0
- Existing non-discovery entries removed by stream validation: 0
- New Channels: 4
- New Backups: 0

Playlist discovery commit: https://github.com/saeidrahmanbd/BDIX-IPTV/commit/4e8d2054430509764e90362a48a44ad0bb5b2f31
Fresh report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md

## Separate maintenance blocker

Watchdog-dispatched IPTV maintenance run:
https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/49939597517

The daily guard passed, but the maintenance test job failed before the maintenance writer ran. Exact failure:
- Test: test_stale_registry_paths_are_archived_without_losing_original_records
- File: tests/test_logo_authenticity_manifest.py, line 124
- Expected registry length: 1,234
- Actual registry length: 1,245
- Result: 1 failure in 6 tests; maintenance job skipped.

This is a separate maintenance blocker, not a discovery-stage failure.

## Preservation and policy notes

- The two discovery workflows ran as separate stages with separate policy and group-order validation.
- Existing playlist entries were not broadly deleted, regrouped or promoted by discovery.
- New candidates were confined to New Channels/New Backups; no automatic promotion occurred.
- The International report's Look Thoong TV classification merits independent genre confirmation.
- IPTV's FashionTV India backup was staged transiently despite being ineligible under the requested India genre policy; it was dead and absent from the final published queues. Add a pre-staging policy rejection test for backup candidates.
- The reports and workflow logs do not establish that native scheduled delivery is repaired.

## Final status

IPTV discovery: completed; zero justified retained additions.
International discovery: completed; four first-time identities retained; zero backups.
Both production discover jobs: success.
Both final validation steps: success.
Both playlist commits: verified.
Native primary schedule events: absent in the queried Bangladesh-date window.
Watchdog manual recovery: successful; no duplicate discovery dispatches.
Cron delivery: unresolved / not certified fixed.
