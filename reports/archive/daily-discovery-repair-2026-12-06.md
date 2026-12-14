# Daily Discovery and Reliability Repair Report — 6 December 2026

Generated: **2026-12-06T09:00:00+06:00** (Asia/Dhaka)

Repository: `saeidrahmanbd/BDIX-IPTV`
Main revision inspected: `3e8a39eb6e09eecfb687c609220ff67bb2098326`

## Executive status

- IPTV discovery: completed successfully; no verified new channel or backup additions remained after probing.
- International discovery: executed, but final validation failed; no playlist additions were published.
- Discovery Schedule Watchdog: completed successfully; it correctly withheld further dispatches because daily retry limits were exhausted.
- International stream health: failed validation on a pre-existing legacy row.
- IPTV maintenance: failed because a shell heredoc was not terminated at column zero.
- No `event=schedule` workflow runs were found in the 6 December Bangladesh-date window. Cron delivery is not declared fixed.
- Targeted code repairs are prepared in the repair branch; production rediscovery remains blocked until the guarded daily retry policy permits it and CI passes.

## 1. Schedule-event inspection and guarded recovery

Inspection window: **2026-12-05 18:00 UTC through 2026-12-06 03:00 UTC** (Bangladesh calendar date 6 December).

- GitHub Actions query filtered to `event=schedule`: **0 runs**.
- IPTV New Channel Discovery still declares cron `7 23 * * *` UTC (05:07 Bangladesh).
- International Channel Discovery still declares cron `17 23 * * *` UTC (05:17 Bangladesh).
- Discovery Schedule Watchdog still declares independent recovery checkpoints from 23:15 UTC through 04:15 UTC.

Guarded watchdog run: [#47601042652](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47601042652)

- Event: `workflow_dispatch`
- Required job: `recover_missing_discovery` — **success**
- Job ID: `145929091516`
- IPTV: no dispatch required; successful required discovery run #47582419665 already owned the Bangladesh date.
- International discovery: circuit breaker OPEN; two automatic watchdog dispatches already used the daily limit of two.
- International stream health: circuit breaker OPEN; daily limit reached.
- IPTV maintenance: circuit breaker OPEN; daily limit reached.

The watchdog did not start duplicate writers. It did not dispatch another International or maintenance run. A new main revision does not reset the daily retry counter. No individual writer was manually launched.

## 2. IPTV-Playlist.m3u — run and commit provenance

Workflow run: [#47582419665](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47582419665)

- Event: `workflow_dispatch` (watchdog recovery), not `schedule`.
- `daily_guard`: success.
- `discover` job: success — job ID `145869904194`.
- Source scope: Bangladesh, India and Pakistan iptv-org country feeds.
- New first-time identities: **0**.
- New alternate-stream candidates: **1**.
- Rejected/held source candidates: **968**.
- The one alternate candidate was T Sports (1080p), sourced from Bangladesh. Its probe returned HTTP 404, so it was removed from New Backups.
- Final discovery validation: **PASS**; retained new candidates: **0**.

Rejection counts from the run report:

- Indian: Business 9; Education 5; Kids 13; Knowledge 2; News 304; Religious 119.
- Pakistani: Education 1; Kids 8; News 31; Religious 18.
- Conflicting channel-ID country 22; country outside BD/IN/PK (CA 1, NL 3); mixed/ambiguous genre 2.
- Duplicate channel identity 1; duplicate stream URL 259; unverified genre 92.
- Permanently banned 31; prohibited Indian brand/category 11; prohibited MH One Prime 1.
- Proxy/worker host 1; tokenized URL 9; unsupported stream path 6; non-permitted genre 19.

Published commit: [be881933c9dafa61e6f6f30f8fcd4004bf946291](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/be881933c9dafa61e6f6f30f8fcd4004bf946291)

The commit changed only the `# Last Updated` date in `IPTV-Playlist.m3u` and refreshed `reports/iptv-channel-discovery.md`. It did not add, remove or rewrite any EXTINF/URL channel row. This establishes the successful discovery run's actual production commit provenance.

## 3. International-Playlist.m3u — previous discovery and classification repair

Workflow run: [#47585490331](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47585490331)

- Event: `workflow_dispatch` (watchdog recovery), not `schedule`.
- `daily_guard`: success.
- `policy_tests`: success.
- `discover` job: **failure** — job ID `145879640024`; the discover/probe stages ran, but final validation blocked publication.
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`.
- Source records parsed: **12,208**.
- Existing playlist records: **4,115**.
- Eligible source records after initial policy and URL filtering: **70**.
- Working-copy candidates before probing: 50 first-time primaries and 11 alternates.
- Newly probed entries: **61**; verified live media responses: **30**.
- Verified working-copy primaries: **23**; verified working-copy alternates: **7**.
- Dead candidates excluded: **29**; inconclusive candidates excluded: **2**.
- Authentic local logos were unavailable for 17 candidates; no substitute artwork was created.

### CTV and Busuioc classification

- **CTV (India)** — country evidence `IN`; source classification was Music. The previous writer mapped it to `Indian Music`, while the final validator expected a worldwide International Music destination. Under the corrected queue-only rule it belongs in `New Channels`, with `tvg-content="Music"`.
- **Busuioc TV** — country evidence `MD`; source classification was Music. The previous writer placed it in `International`, while the validator expected International Music. Under the corrected queue-only rule it belongs in `New Channels`, with `tvg-content="Music"`.
- Neither candidate had an authentic local `/logos/` asset in the prior run. The repair does not invent or substitute artwork; the logo field remains blank unless a genuine local asset is available.

Final validation failed specifically on those two permanent-group placements. No International playlist additions were published.

Report-only blocker commit: [ba93f7daba8dfcf022b0e4d3102094e91fc9d3de](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/ba93f7daba8dfcf022b0e4d3102094e91fc9d3de). It updated the discovery report; it did not publish the candidate playlist changes.

Principal rejection/hold reasons from the International source scan:

- Source category not Movies or Music: 6,513.
- Non-Movie/Music genre: 1,387.
- News: 758; test/VOD/non-TV: 301; unsafe/tokenized URL: 197.
- General entertainment: 63; ambiguous/non-dedicated genre: 39; TV series: 24.
- Indian prohibited brand/category: 19; unknown/ambiguous country: 11; permanently banned: 11; non-real/test channel: 1.
- The two inconclusive streams were B4U Music (URLError) and Sony Movies Latin America (TimeoutError); neither was placed in an automatic queue.

## 4. International stream-health failure

Workflow run: [#47589992353](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47589992353)

- `daily_guard`: success.
- `check` job: failure — job ID `145894093022`.
- Stream-health scan: 4,115 checked; 2,960 OK; 76 failed; 1,079 inconclusive; 33 reviewed; 31 recovered; 7 removed in the working copy.
- Final validation rejected the existing **AS3 Sport TV** row in the `International` group because the validator applied the new Movies/Music-only discovery rule to a legacy row.
- This was a validation-scope defect. The rule governs new candidates only; the repair changes strict genre validation to apply only to rows absent from the pre-run baseline.
- No health-run playlist publication was accepted.

## 5. IPTV maintenance failure

Workflow run: [#47589986877](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47589986877)

- `daily_guard`: success.
- `maintain` job: failure — job ID `145894096650`.
- Exact shell exception: `line 141: syntax error: unexpected end of file from 'for' command on line 67`.
- Root cause: an indented Python heredoc terminator was not at the shell's required column-zero position, so the shell consumed the remainder of the script as heredoc input and never closed the `for` loop.
- Repair: replace that heredoc with an equivalent single-line `python -c` command. The maintenance workflow's mutation guards and protected-stream checks are not weakened.
- No successful maintenance publication was established from this run.

## 6. Targeted repairs prepared

- International first-time identities route only to `New Channels`.
- Verified alternates route only to `New Backups`, and only when a primary identity is represented in a permanent group or `New Channels`.
- New candidates are not automatically promoted to permanent groups or `Backup`.
- CTV and Busuioc are treated as Music candidates based on their source classification and routed to `New Channels`; the new rows must declare verified `tvg-content="Music"`.
- The International registry and its independent group-order contract now include `New Channels` and `New Backups`. Existing EXTINF/URL rows, groups and relative order are preserved; only the registry header is extended.
- Discovery and validators now preserve pre-run row order and do not consolidate or alphabetically rewrite existing blocks.
- Strict Movies/Music checks are applied to new International rows only. Existing legacy entries are not reclassified by discovery or by a health-only validation run without a baseline.
- International stream health accepts the two queues, preserves their rows, and does not auto-promote or retire queue-origin entries. Existing row order within each group is preserved.
- New tests cover queue routing, CTV/Busuioc Music classification, represented-identity backups, queue validation, relative-order preservation, legacy-row health validation and the permanent group-order contract.
- Push and workflow-run callbacks cannot bypass the daily guard to start production writers; discovery, health and maintenance writers require an authorized schedule or workflow-dispatch event plus the guard. The watchdog remains the recovery dispatcher.
- The maintenance heredoc syntax error is corrected without bypassing the protected-stream safeguards.

## 7. Current blockers and next permitted actions

- The guarded daily retry circuit breaker is open for International discovery, International stream health and IPTV maintenance. No further dispatch is permitted today by the repository watchdog.
- The repair branch must pass its pull-request checks before merging.
- After the daily guard permits a run, use the repository watchdog again; let its guards and shared writer lock dispatch recovery. Do not manually launch individual writers.
- After recovery, verify the actual `discover` job, stream probe, official final validation, protected-stream guard and commit for each playlist separately.
- Investigate missing `event=schedule` runs separately. The cron YAML remains present, but the absence of schedule events is not proof of a YAML defect and no cron-delivery fix is claimed.

**Overall result: incomplete.** IPTV discovery is verified with zero retained additions. International discovery is blocked pending the queue-routing repair and a guarded retry. No unvalidated International playlist changes were published.

## CI follow-up — 09:25 Bangladesh time

- The first PR check identified that the International stream-health validator still rejected the two new queue groups. The health engine was updated to retain `New Channels` and `New Backups`, preserve queue rows and queue-origin Review holds, and avoid automatic promotion or retirement of those rows.
- Health rendering now preserves the original row order within each group instead of globally alphabetizing the playlist. The maintenance, health and discovery writer jobs are gated so push/workflow-run callbacks cannot bypass the watchdog's recovery path.
- The first health test rerun exposed a newline-escaping defect in the revised renderer; that was corrected in the latest repair commit. Final CI results are pending; the PR remains unmerged.

- The legacy International reorganization helper now refuses to rewrite a playlist containing `New Channels` or `New Backups`; it leaves the file byte-for-byte unchanged rather than promoting or deleting manual-review rows.
- International discovery now rejects radio-only services explicitly, in addition to VOD, one-off, non-TV and non-Movies/Music candidates.

CI follow-up — latest repair commit: `ae56e28`. The regression suite now also verifies that legacy queue rows are left byte-for-byte unchanged by the reorganization helper and that radio-only services are excluded. Awaiting fresh checks on this revision.

CI follow-up — the legacy reorganization helper's direct `classify()` path now rejects radio-only channel names as non-TV, matching the discovery gate. This closes the remaining legacy regression identified by the audit.

Additional regression coverage now verifies that direct legacy classification preserves both manual-review queue names and that radio-only candidates are rejected by both the discovery and legacy policy helpers.
