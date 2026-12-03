# Daily IPTV Discovery Verification — 2026-12-03

Generated: 2026-12-03 06:46:39 Asia/Dhaka

## Executive result

**NOT PASSED — the two existing discovery stages ran, but their published behavior does not fully satisfy the current owner policy.** No further writer was dispatched from this session. Existing playlists were not edited by this verification.

## Schedule delivery and recovery

- Required production workflow files: `.github/workflows/new-channel-discovery.yml` and `.github/workflows/international-channel-discovery.yml`; each requires its actual `discover` job, not a guard-only wrapper success.
- The current GitHub connector exposed per-commit run lookup and per-run job inspection, but did not expose repository-wide Actions run listing or workflow-dispatch mutation. The repository Actions API run-list URL was rejected by the connector's public-fetch allowlist.
- Therefore today's complete `event=schedule` history, active-writer state, actual run IDs/job steps, and watchdog dispatch outcome could not be independently verified here. **No claim is made that scheduled events were delivered or that cron delivery is fixed.**
- The existing `Discovery Schedule Watchdog` workflow supports `workflow_dispatch`, and its repository guard is designed to check required job/step completion, daily limits and shared-writer contention. It was **not** dispatched because this session had no GitHub workflow-dispatch action. No individual writer was launched, so no duplicate writer protection was bypassed.

## IPTV-Playlist.m3u

Source scope in the fresh stage report: Bangladesh, India and Pakistan iptv-org country feeds; 968 candidates rejected/held.

- Stage report timestamp: 2026-12-03 00:10:56 Asia/Dhaka.
- Fresh report: [iptv-channel-discovery.md](iptv-channel-discovery.md).
- First-time primary candidates added: 0.
- Proposed alternative: T Sports (1080p), Bangladesh, to New Backups; probe returned HTTP 404 and it was removed.
- Verified live media responses: 0; verified alternative streams retained: 0.
- Final stage validation recorded PASS; zero new malformed pairs, duplicate URLs, or invalid queue placements.
- No new channel additions are justified by this stage's evidence.
- Policy caveat: the stage's stated rejection summary is not a complete proof of every current owner exclusion (including lifestyle, farming/agriculture and all other non-approved Indian/Pakistani genres). Its final note also contains a cross-playlist International policy statement. Treat the stage PASS as its own validator result, not certification against this entire report's stricter policy.

## International-Playlist.m3u

Source scope in the fresh stage report: iptv-org category feed; 12,096 source records parsed, 4,080 existing playlist records, 78 eligible source records after the engine's filters.

- Stage report timestamp: 2026-12-03 00:15:04 Asia/Dhaka; probing/final validation completed at 00:15:16 Asia/Dhaka.
- Fresh report: [international-channel-discovery.md](international-channel-discovery.md).
- The stage reports 50 proposed permanent-group primary additions and one proposed Backup alternate. After probing, 9 live media responses remained; 30 candidates were removed as dead/invalid, 11 were held in Review, and the Backup alternate was not retained.
- Stage validator recorded PASS: 4,101 entries parsed, zero malformed EXTINF/URL pairs, zero duplicate URLs, International permanent group order passed, and zero non-local logo references among new candidates.
- **Policy violation:** the engine explicitly allowed Adult and added candidates directly to permanent country groups/Backup. The current owner policy prohibits Adult and requires first-time identities in New Channels and represented-identity alternatives in New Backups. The stage report says zero New Channels/New Backups rows were created. Therefore its PASS is not a pass against the current policy.
- The candidate list includes mixed/uncertain programming and several candidates described as [Not 24/7], geo-blocked or otherwise questionable. The report's 9 live-response count alone does not prove dedicated Movies/Music identity for every retained item.
- No additional International additions are approved by this verification. Do not treat the 50 staged permanent-group entries as authorized under the current queue-only instruction.

## Existing playlist and order protection

- Both current playlist files were fetched from the repository. Their headers show last-updated date 03-12-2026.
- IPTV declares its own category order ending in Backup, New Channels, New Backups, Review.
- International declares a separate country/category registry and its own Review, Backup, Adult and Fashion TV tail. No attempt was made to copy IPTV order into International.
- The International discovery validator reports its permanent group order passed, but this does not cure the queue-placement and Adult-policy violations above.
- No broad cleanup, reclassification, regrouping, renumbering, logo localization, or playlist rewrite was performed by this verification.

## Final validation matrix

| Check | IPTV | International |
|---|---|---|
| Fresh stage report dated 2026-12-03 | Present | Present |
| Stage's own final validation | PASS | PASS |
| New live additions surviving probe | 0 | 9 reported |
| Queue-only placement per current owner rule | No surviving additions to assess | FAIL — direct permanent-group publication; queues empty |
| Adult/Fashion exclusion | Not applicable to IPTV | FAIL — Adult explicitly allowed by engine policy |
| Dedicated Movies/Music evidence for every retained candidate | Not fully certified | Not fully certified |
| Actual workflow run ID, discover job steps and commit verified in this session | BLOCKED | BLOCKED |
| Today's schedule event history / watchdog recovery independently verified | BLOCKED | BLOCKED |

## Blockers and next safe action

1. Inspect repository-wide Actions runs for 2026-12-03 with `event=schedule`; inspect each required `discover` job and the exact required discovery/validation/commit steps.
2. If either required job is missing or failed and no writer is active, invoke only `discovery-schedule-watchdog.yml` through `workflow_dispatch`. Let its daily guard, retry budget and shared writer lock decide recovery.
3. Before another International writer is permitted, align its discovery eligibility and publication behavior with the current rule: Movies/Music only, Adult and Fashion TV excluded, first-time identities to New Channels, verified represented-identity alternatives to New Backups, append-only preservation.
4. Re-run both stages separately only through the guarded recovery path; verify actual `discover` jobs, final validators, queue placement, protected groups, and commits after writer contention clears.

**No discovery commit link is asserted in this report:** the connector did not provide today's workflow run/commit linkage, and this verification made no playlist commit.
