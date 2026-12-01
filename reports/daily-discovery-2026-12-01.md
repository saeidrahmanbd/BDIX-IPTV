# Daily IPTV Discovery Report — 2026-12-01

**Generated:** 2026-12-01 06:56:00 +06:00 (Asia/Dhaka)  
**Repository:** [saeidrahmanbd/BDIX-IPTV](https://github.com/saeidrahmanbd/BDIX-IPTV)  
**Audited main revision:** `c8535ab68d14388eee56f3fce49f4d2edb16c6fa`  
**Overall result:** **PARTIAL — IPTV discovery completed; International discovery job failed.**

This is a fresh report for 1 December 2026. It uses today's Actions runs, job logs, generated stage reports, commit diffs, and an independent parse of both current M3U files. No earlier daily report was reused as today's result.

## Executive summary

- The current Bangladesh-date Actions window contained 19 runs in the latest 100-run history page. **Zero had `event=schedule`.**
- The primary discovery workflows were run through `workflow_dispatch`, not by their scheduled cron events.
- IPTV discovery run **#417** completed successfully, including its `discover` job and final validation. It committed four queue entries, but none was counted by its own probe report as a verified new primary or alternative stream.
- International discovery run **#434** completed its discovery and finalizer work but the overall `discover` job **failed** at the protected-stream preservation step. The finalizer reported PASS, but that does not override the failed safety guard.
- Despite that failed guard, the workflow's `if: always()` commit step published commit `a65a10a`. This is a workflow safety defect: the commit step checked the final report's PASS text but did not gate publication on the protected-stream guard's outcome.
- Watchdog #1981 completed successfully. It did not dispatch a third International attempt because the two-attempt automatic recovery circuit breaker was already open for the current main revision.
- EPG refresh #1859 was in progress and IPTV maintenance #1897 was pending behind the writer at the last check. No additional discovery or maintenance writer was started manually.

## 1. Schedule-event audit and watchdog

**Bangladesh-date window:** 2026-11-30 18:00 UTC through the audit time on 2026-12-01.

| Workflow | Configured schedule | Today's observed schedule event |
|---|---|---|
| IPTV New Channel Discovery | `07 23 * * *` UTC — 05:07 Asia/Dhaka | Missing |
| International Channel Discovery | `17 23 * * *` UTC — 05:17 Asia/Dhaka | Missing |
| Discovery Schedule Watchdog | Multiple recovery checkpoints | Missing |

The absence of schedule events is reported separately from the manual runs. The cron YAML is present; **cron delivery is not confirmed or declared fixed**.

### Watchdog #1981

[Discovery Schedule Watchdog #1981](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548512750) completed successfully via `workflow_dispatch`.

Its `recover_missing_discovery` job reported:

- IPTV discovery: no dispatch needed because today's successful run #417 existed.
- International discovery: **recovery circuit breaker open**; two automatic watchdog dispatches had already run for the current main revision (limit 2). No third dispatch was sent.
- EPG refresh: recovery attempt 1/2 dispatched and accepted.
- IPTV maintenance: recovery attempt 2/2 dispatched and accepted.
- Xtream health: deferred while IPTV maintenance had an active run.

The watchdog was already completed before this audit. No duplicate watchdog or individual writer was launched.

### Writer status at last check

- [EPG refresh #1859](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548645982): `daily_guard` passed; `refresh` was still in progress at XMLTV regeneration/validation/publication.
- [IPTV maintenance #1897](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548617170): `daily_guard` passed; `maintain` was pending.
- No successful XMLTV publication is claimed.

## 2. IPTV-Playlist.m3u — Bangladesh and India

**Run:** [IPTV New Channel Discovery #417](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46536665343)  
**Event:** `workflow_dispatch`  
**Actual jobs:** `daily_guard` success; `discover` success.  
**Stage report:** [reports/iptv-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md)  
**Playlist commit:** [472ff6a8ba4c7d7e6f6baff9f2b52a59c2e77477](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/472ff6a8ba4c7d7e6f6baff9f2b52a59c2e77477)

### Fresh discovery and probing

- Sources: current Bangladesh and India iptv-org country feeds.
- Source candidates rejected/held: **886**.
- Primary candidates staged before probing: **7**.
- Alternative-stream candidates staged before probing: **6**.
- Newly discovered/queued streams probed: **13**.
- Live-media responses: **3**.
- Verified new primary channels retained: **0**.
- Verified alternative streams retained: **0**.
- Inconclusive candidates retained: **0**.
- Unverified backup moved to Review: **1**.
- Definitively dead new candidates removed: **9**.
- Duplicate newly discovered stream entries: **0**.
- Authentic local logo references localized during this run: **1**.
- Candidates retained without an authentic local logo: **3**.

### Candidates and decisions

The discovery commit added four stream entries to the playlist:

| Candidate | Intended role | Current finding |
|---|---|---|
| NAN TV (Bangladesh) | New Channels | Present in the queue; the stage report does not provide a clear individual probe disposition. Treat as unverified, not as a confirmed addition. |
| Malabar Channel Live (India) | New Channels | Retained for review without an authentic local logo; not counted as a verified new primary. |
| Nattuvartha (India) | New Channels | Retained for review without an authentic local logo; not counted as a verified new primary. |
| Travelxp 4K HDR (India) | New Backups | HTTP 403; availability could not be confirmed. |

The report/current-playlist state is inconsistent for Travelxp 4K HDR: the probe report says it was moved from New Backups to Review after the inconclusive HTTP 403, while the current main playlist still places it in New Backups. This needs reconciliation before treating it as an approved backup.

Definitively dead candidates removed after probing:

- Primary: Green TV (HTTP 404), Kasargod Vision (404), Punjabi Beats HD (404), Win TV (404).
- Alternative streams: Boishakhi TV (404), T Sports (404), DD Manipur (404), DD Nagaland (404), DD Tripura (404).

NAN TV's individual probe result is not documented in the stage report; it remains held rather than counted as verified.

### Source rejection breakdown

| Reason | Count |
|---|---:|
| Duplicate stream URL | 340 |
| Indian news | 309 |
| Indian religious category (broad classification) | 124 |
| Permanent denylist | 32 |
| Unsupported stream path | 19 |
| Indian kids | 15 |
| Known prohibited Indian brand/category | 12 |
| Tokenized URL | 10 |
| Indian business | 9 |
| Indian education | 7 |
| Outside Bangladesh/India | 4 |
| Proxy/worker host | 2 |
| Indian knowledge | 2 |
| Duplicate queued identity | 1 |

The 124 religious rejections use a broad Indian-religious classification and do not distinguish Islamic from non-Islamic religious channels. This may over-reject channels that your policy allows.

### Independent current-file validation

Current file audited at main revision `c8535ab`:

| Check | Result |
|---|---:|
| EXTINF entries | 1,923 |
| Malformed EXTINF/URL pairs | 0 |
| Duplicate stream URL groups | 0 |
| Duplicate primary identities outside backup/review roles | 0 |
| Local `logos/` references | 0 |
| External logo URLs | 1,870 |
| Blank logo fields | 53 |
| New Channels | 3 |
| New Backups | 1 |
| Backup | 636 |

**Queue-order failure:** actual group tail is `Backup → New Channels → New Backups → Review`. Your required order is `Review → New Channels → New Backups → Backup`. The current playlist does not satisfy the required queue placement.

**Scope blockers preserved, not broadly deleted:** current IPTV groups still include Pakistani (34), International (312), Documentary & Wildlife (59), Kids (38), and Religious (55). These conflict with the Bangladesh/India-only scope. They were not removed or reclassified during this discovery run.

The four committed stream rows are not counted as verified additions. No broad playlist replacement or broad deletion was performed.

## 3. International-Playlist.m3u

**Run:** [International Channel Discovery #434](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46540257204)  
**Event:** `workflow_dispatch`  
**Actual jobs:** `daily_guard` success; `discover` **failure**.  
**Playlist/report commit nevertheless pushed:** [a65a10a7093a0ec8dff3df2245ef57ea66ec633f](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/a65a10a7093a0ec8dff3df2245ef57ea66ec633f)

### Fresh discovery and probing

- Source: current `iptv-org.github.io/iptv/index.category.m3u`.
- Source records parsed: **12,265**.
- Existing playlist records at scan: **3,382**.
- Exact source URLs already present: **2,234**.
- New eligible source records after the repository's current filters: **228**.
- Primary candidates staged: **50**.
- Alternative-stream candidates staged: **8**.
- New Adult primary channels routed directly into Adult: **0**.
- New Fashion TV channels: **0**.
- New/queued stream rows probed: **135**.
- Live-media responses: **70** (41 primary queue rows and 29 alternative queue rows retained by the stage report).
- Inconclusive candidates: **8**.
- Definitively dead candidates removed: **57**.
- Duplicate newly discovered stream entries: **0**.
- Candidates retained without an authentic local logo at probe time: **1**.

### Eligible addition and holds

The only clearly identified newly staged primary candidate in the commit diff is **4 Fun TV (Poland)**, classified as Music and placed in New Channels. The stage report labels it 288p and Not 24/7, and initially had no authentic local logo; the current main playlist now has a local logo path for it. It still needs a schedule/linearity check before being treated as fully verified.

No new Adult primary or Fashion TV channel was added. Existing Adult channels remain in Adult.

Eight candidates were held as inconclusive:

- BRIDGE RNB, BRIDGE Soul, BRIDGE Symphony and BRIDGE Vostok — HTTP 403.
- CCTV Kunnamkulam — connection could not be confirmed (URLError).
- CinemaWorld Vietnam — response did not clearly identify live media.
- Q TV and Sony Pal — RemoteDisconnected.

The 57 definitively dead/invalid candidates were removed from the discovery queues. Reasons included HTTP 404, HTML/error content instead of media, and dead source endpoints. The stage report lists the individual candidates and responses in [reports/international-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md).

### Exact failed action and why the run is not successful

The failed step was **“Verify protected International stream URLs survived reorganization”**, which ran:

`python scripts/verify_international_protected.py verify`

Exact error at 2026-12-01 05:53:20 Bangladesh time:

`ERROR: International protected baseline is missing`

The script expects `/tmp/international-protected-baseline.json`. The workflow snapshots the playlist with `cp International-Playlist.m3u /tmp/International-Playlist.before.m3u`, but does not run the script's required `snapshot` action before reorganization. The later `verify` action therefore has no baseline to compare.

The finalizer subsequently wrote **Validation status: PASS** (3,383 entries, zero malformed pairs, zero duplicate URLs, queue order passed, one candidate missing a logo, zero non-local discovery logos). That finalizer result does not make the overall job successful: the protected-stream guard failed.

**Publication safety defect:** the workflow's “Commit discovery changes” step runs with `if: always()` and only checks whether the final report contains `Validation status: PASS`. It does not require the protected-stream guard to have succeeded. Consequently, it still pushed commit `a65a10a` after the guard failed.

The commit changed `International-Playlist.m3u` and its stage report: 23 URL/EXTINF rows were added and 22 removed in the diff. The changes include the 4 Fun TV queue entry and multiple Review/Backup stream and role changes. The commit must be treated as **untrusted pending protected-baseline reconciliation**, not as a successful discovery publication.

### Repository policy mismatch

The current International discovery report still describes broader rules than your requested policy:

- Bangladesh and Pakistan accept all genres.
- India permits Kids and Sports.
- Other countries are filtered mainly to Movies/Music.
- The report's country-group threshold exempts Bangladesh and India.

Your current rule is worldwide Movies/Music, explicit Fashion TV, and clearly identified Adult only, with the five-primary-channel threshold applied to every country group. The repository's current policy and validator therefore do not prove compliance with your requested policy.

The current playlist still contains out-of-scope groups/content, including Kids (8), Sports (5), and Indian Entertainment (167), plus Bangladesh (51) and Pakistani (20) groups that can contain non-Movie/Music content. Existing rows were preserved; no broad deletion was performed.

### Independent current-file validation

Current file audited at main revision `c8535ab`:

| Check | Result |
|---|---:|
| EXTINF entries | 3,380 |
| Malformed EXTINF/URL pairs | 0 |
| Duplicate stream URL groups | 0 |
| Duplicate primary identities outside backup/review roles | 0 |
| Local `logos/` references | 2,998 |
| External logo URLs | 0 |
| Blank logo fields | 382 |
| Missing local logo paths in repository tree | 0 |
| Adult entries | 366 |
| Fashion TV group entries | 1 |
| Kids entries | 8 |
| Sports entries | 5 |
| New Channels | 46 |
| New Backups | 28 |
| Backup | 546 |

Queue placement is correct: `Review → New Channels → New Backups → Backup`.

The local paths exist, but this structural check does not independently prove the broadcaster authenticity of every local logo. Blank logos remain where no local asset is referenced.

## 4. Overall validation and blockers

| Requirement | IPTV | International |
|---|---|---|
| Fresh current-date discovery evidence | Pass | Pass |
| Actual discover job | Pass | **Fail** |
| Final report validator | Pass | Pass, but safety guard failed |
| M3U EXTINF/URL structure | Pass | Pass |
| Duplicate stream URLs | Pass | Pass |
| Duplicate primary identities | Pass | Pass |
| Required queue placement | **Fail** | Pass |
| Local-only logo references | **Fail** | Pass (382 blanks remain) |
| Strict user content policy | **Fail** — existing out-of-scope groups remain | **Fail** — existing out-of-scope groups and broader discovery policy remain |
| New Adult/Fashion TV handling | N/A | No new Adult or Fashion TV candidates |
| Safe publication | Pass for this discovery commit | **Fail** — protected-stream guard failed before commit |

### Required follow-up blockers

1. Fix International workflow protection by creating the protected baseline before any playlist mutation, then require the protected-guard step to succeed before playlist publication. The current workflow allowed a commit after this guard failed.
2. Do not dispatch another International discovery writer until the retry budget/lock policy permits it. Watchdog #1981 reported the two-attempt circuit breaker open for the current main revision.
3. Reconcile Travelxp 4K HDR's IPTV queue placement with the probe report.
4. Correct IPTV queue ordering to Review → New Channels → New Backups → Backup.
5. Apply the exact International genre policy, Fashion TV exception, and five-channel threshold consistently in the discovery script and validator.
6. Continue logo localization only for authentic broadcaster artwork; IPTV currently has 1,870 external logo references and no local logo paths.
7. Keep EPG and maintenance recovery under their existing writer locks; no manual duplicate writers were launched.

## 5. Commits and run links

- IPTV discovery commit: [472ff6a8ba4c7d7e6f6baff9f2b52a59c2e77477](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/472ff6a8ba4c7d7e6f6baff9f2b52a59c2e77477)
- International discovery commit (job failed at protected-stream guard): [a65a10a7093a0ec8dff3df2245ef57ea66ec633f](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/a65a10a7093a0ec8dff3df2245ef57ea66ec633f)
- Watchdog recovery: [#1981](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548512750)
- EPG recovery: [#1859](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548645982)
- IPTV maintenance recovery: [#1897](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46548617170)
- Audited main revision: [c8535ab68d14388eee56f3fce49f4d2edb16c6fa](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/c8535ab68d14388eee56f3fce49f4d2edb16c6fa)

## Final result

**PARTIAL — do not mark the overall task successful.**

IPTV discovery #417 completed successfully and committed four manual-review queue entries, but the report does not establish any verified new primary or backup stream. Independent validation finds the IPTV queue order and local-logo requirements still failing.

International discovery #434 failed at the protected-stream baseline check. Although its finalizer wrote PASS and the workflow pushed commit `a65a10a`, the safety guard failure makes that publication untrusted. The watchdog's retry circuit breaker prevented a third attempt, and EPG/maintenance recovery remained active/pending.

No playlist was replaced with a partial list, no broad deletion was performed, and no duplicate individual writer was launched.
