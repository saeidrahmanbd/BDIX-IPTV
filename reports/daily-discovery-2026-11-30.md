# Daily IPTV Discovery Report — 2026-11-30

Generated: **2026-11-30 06:57 +06:00 (Asia/Dhaka)**

Repository: [saeidrahmanbd/BDIX-IPTV](https://github.com/saeidrahmanbd/BDIX-IPTV)

Audited main snapshot: **64a4cd5d53112233a70cd96bd324a75f0e5289b4**  
IPTV playlist blob: **c4e9598ce0add1ef21c438f042ed3c0c54b6f78b**  
International playlist blob: **23217de45a046eecb636f2af26e5f8a04332f641**

**Overall status: PARTIAL.** Both actual discovery jobs completed successfully and both workflow-level final validations passed. However, no scheduled events were recorded for the Bangladesh date; discovery runs were push-triggered earlier that day. The watchdog independently confirmed those same-day successes and avoided duplicate discovery dispatches. IPTV produced one inconclusive retained candidate and no verified additions. International produced no net-new stream URLs; its staged backup candidates all failed. The repository's International genre rules still differ from the user's stricter global Movies/Music/Fashion TV/Adult policy. EPG publication is in progress and IPTV maintenance recovery is pending behind the shared writer.

This report is based on 30 November Actions history, job-level steps/logs, fresh stage reports, commit diffs and a current whole-file M3U audit. No previous daily report was reused.

## 1. Schedule-event audit and watchdog

Bangladesh-date window checked: **2026-11-30 00:00–06:57 Asia/Dhaka**, equivalent to **2026-11-29T18:00Z–2026-11-30T00:57Z**.

- Actions runs in the checked window: **56**.
- Runs with event=schedule: **0**.
- The production workflow YAML still defines the IPTV discovery schedule at 05:07 and International discovery at 05:17 Bangladesh time. The watchdog also defines independent recovery checkpoints.
- Missing schedule events are reported separately from successful non-schedule runs. The absence of schedule events does not prove the cron YAML is incorrect. **Cron delivery is not considered fixed.**

Both discovery workflows did run earlier on the same Bangladesh date, but their event was **push**, not schedule or workflow_dispatch:

- IPTV run [#403 / 46293922450](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922450), created 00:12:45 Bangladesh time.
- International run [#422 / 46293922416](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922416), created 00:12:45 Bangladesh time.

The existing watchdog was independently invoked through workflow_dispatch:

- [Discovery Schedule Watchdog #1499 / 46331294218](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46331294218), 06:50:35 Bangladesh time.
- Actual job: recover_missing_discovery — success.
- Its log confirmed that both discovery workflows already had one successful required job for Bangladesh date 2026-11-30, so it correctly did **not** launch duplicate discovery writers.
- It accepted EPG recovery attempt 1/2 and IPTV maintenance recovery attempt 2/2.
- Xtream health was deferred while maintenance remained active.

Thus, today's discovery completion is evidence from successful push-triggered runs, not successful schedule delivery and not manual discovery recovery.

## 2. Required production job verification

| Workflow | Run | Event | Required job result |
|---|---|---|---|
| IPTV New Channel Discovery | [#403](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922450) | push | daily_guard success; discover success |
| International Channel Discovery | [#422](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922416) | push | daily_guard success; discover success |
| Playlist Logo Repair and Localization | [#608](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922389) | push | localize success |
| International Stream Health | [#591](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922419) | push | check success |
| IPTV Playlist Update | [#1815](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922410) | push | maintain failure |
| Refresh IPTV EPG | [#1808](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46331371860) | workflow_dispatch | daily_guard success; refresh in progress |
| IPTV Playlist Update recovery | [#1817](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46331357675) | workflow_dispatch | daily_guard success; maintain pending |

The actual IPTV discover job's completed steps included candidate discovery, stream probing, final validation, owner-curated row protection, commit and report upload. The actual International discover job's completed steps included source discovery, attribution enforcement, stream/local-logo probing, playlist validation, final validation, commit and report upload.

## 3. IPTV-Playlist.m3u — Bangladesh and India

- Fresh stage report generated **00:15:16 Bangladesh time**: [iptv-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md).
- Discovery workflow: [#403 / 46293922450](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922450).
- Actual jobs: daily_guard success; discover success.
- Discovery commit: [b039f2be596b7709032a368364ebba35e9910004 — Add IPTV candidates to manual review queues](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/b039f2be596b7709032a368364ebba35e9910004).

### Candidate and probe results

| Metric | Result |
|---|---:|
| Source candidates rejected/held | 886 |
| New Channels staged before probing | 6 |
| New Backups staged before probing | 5 |
| Staged streams probed | 11 |
| Live-media responses | 0 |
| Inconclusive candidates retained | 1 |
| Definitively dead candidates removed | 10 |
| Verified primary additions | 0 |
| Verified alternative streams retained | 0 |

New primary candidates and outcomes:

- **ATN Music (Bangladesh):** HTTP 500; inconclusive. Retained in New Channels for manual review, without tvg-logo because no authentic local logo was available.
- **Green TV, NAN TV, Kasargod Vision, Punjabi Beats HD and Win TV:** HTTP 404; removed.

New backup candidates and outcomes:

- **Boishakhi TV, T Sports, DD Manipur, DD Nagaland and DD Tripura:** HTTP 404; removed.

Independent before/after URL comparison confirms exactly **one** new stream URL was added by the IPTV discovery commit: ATN Music in New Channels. It is unverified, so it is not counted as a justified addition. No backup URL was added.

### Source rejection reasons

| Reason | Count |
|---|---:|
| Duplicate stream URL | 339 |
| Indian news | 309 |
| Indian religious category | 124 |
| Permanently banned | 32 |
| Unsupported stream path | 19 |
| Indian kids | 15 |
| Known prohibited Indian brand/category | 12 |
| Tokenized URL | 10 |
| Indian business | 9 |
| Indian education | 7 |
| Country metadata outside Bangladesh/India | 4 |
| Proxy/worker host | 2 |
| Indian knowledge | 2 |
| Duplicate queued identity | 1 |
| Known prohibited MH One Prime | 1 |
| **Total** | **886** |

The 124 religious rejections use a broad Indian-religious label. The user's rule excludes non-Islamic religious channels but permits Islamic religious channels. The report does not split those categories, so possible over-filtering remains unresolved.

### Current whole-file IPTV snapshot

Current main file: [IPTV-Playlist.m3u](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/IPTV-Playlist.m3u).

- Entries: **1,380**
- Malformed EXTINF/URL pairs: **0**
- Duplicate stream URL groups: **0**
- Exact duplicate primary tvg-id groups outside backup/review queues: **0**
- New Channels: **19**, including today's ATN Music candidate.
- New Backups: **0**; no group is present because all five newly staged alternatives failed.
- Backup: **503**
- Review: **48**
- Tail order: Review → New Channels → Backup. The empty New Backups queue is omitted, so the nonempty queues remain immediately before Backup.

Other current groups include Bangladesh 67, Indian Bangla 36, Indian Movies 66, Indian Music 59, Indian Entertainment 159, Pakistani 18, International 87, Documentary & Wildlife 55, Kids 36, Religious 32 and Sports 195.

The Pakistani, International, Documentary, Kids and Religious groups are existing whole-playlist scope blockers under the Bangladesh/India-only requirement. They were preserved rather than broadly deleted or reclassified.

### IPTV logo audit

- Relative local logos/ paths: **0**
- Absolute raw.githubusercontent.com URLs into this repository: **1,378**
- Other external logo hosts: **0**
- Blank logo fields: **2**

The raw GitHub URLs point into the repository but remain external tvg-logo URLs, so the strict local-only requirement is **not passed**.

Latest provenance report: [logo-provenance-review.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/logo-provenance-review.md).

| Provenance status | Count |
|---|---:|
| Officially verified | 0 |
| Third-party verified | 26 |
| Generated fallback | 2 |
| Needs review | 1,352 |

## 4. International-Playlist.m3u

- Fresh stage report generated **00:18:07 Bangladesh time**: [international-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md).
- Discovery workflow: [#422 / 46293922416](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46293922416).
- Actual jobs: daily_guard success; discover success.
- Final validation step: success at **00:18:17 Bangladesh time**.
- Discovery commit: [9aba7f12d1c92bacfb015a7ac1fa383cc6e7ea65 — Discover and add international channels](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/9aba7f12d1c92bacfb015a7ac1fa383cc6e7ea65).

### Source and candidate counts

| Metric | Result |
|---|---:|
| Source records parsed | 12,245 |
| Existing playlist records at scan | 3,383 |
| Exact source URLs already present | 2,234 |
| New eligible source records after filtering | 224 |
| New primary candidates staged | 50 |
| New backup candidates staged | 7 |
| New Adult primaries routed directly into Adult | 0 |
| New Fashion TV primaries | 0 |

The 50 staged primary candidates were:

HarPal Geo, City Channel HD, Kasargod Vision, NM Media Channel HD, Green TV, AMC Latin America, Film & Arts, FilmUA Live, HomePlus, ICC plus, More TV Sci-fi, Mosfilm Gold Collection, Patriot, Pluto TV Ferne Galaxien, Pluto TV Film Ancora Piu Romantici, Pluto TV Notti di Sangue, Pluto TV Notti di Terrore, Pluto TV Weihnachten im Sommer, Rakuten TV Action Movies and its Finland/Germany/Italy/UK feeds, Rakuten TV Comedy Movies and its Finland/Germany/Italy/UK feeds, Rakuten TV Drama Movies and its Finland/Germany/Italy/UK feeds, Rakuten TV Family Movies and its Finland/Germany/Italy/UK feeds, Rakuten TV Nordic Films, Rakuten TV Top Movies and its Finland/Germany/Italy feeds, Summer of Movies, TVS Film Noir Network, Viasat Kino (Ukraine) Romania, 4 Fun TV, 7 RadioVisione, Andina RTV and ATN Music.

The seven staged backup candidates were Colors Bangla, Zee Bangla, Boishakhi TV, DD Manipur, DD Nagaland, DD Tripura and 8XM.

### Stream verification and exact net-addition check

The stage report says 153 newly discovered/queued entries were probed:

| Probe result | Count |
|---|---:|
| Live-media responses across primary and backup queues | 88 |
| Primary queue rows passing the probe | 64 |
| Alternative queue rows passing the probe | 24 |
| Inconclusive candidates | 8 |
| Definitively dead candidates removed | 57 |
| Duplicate newly discovered stream URLs | 0 |

The 64/24 figures are **combined queue-probe counts**, not counts of new source-feed channels. Independent before/after comparison of the International playlist at the discovery commit found:

- Before: 3,383 entries.
- After: 3,383 entries.
- New stream URLs added: **0**.
- Stream URLs removed by the discovery commit: **0**.

Therefore the discovery commit did not add a net-new International stream URL. The 50/7 staged figures describe candidate/queue staging, not 57 newly published channels. No new Adult or Fashion TV channel was added.

All seven newly staged backup candidates returned HTTP 404 and were removed.

### Inconclusive candidates held

- BRIDGE RNB — HTTP 403.
- BRIDGE Soul — HTTP 403.
- BRIDGE Symphony — HTTP 403.
- BRIDGE Vostok — HTTP 403.
- CCTV Kunnamkulam — URLError.
- CinemaWorld Vietnam — response did not clearly identify a live media stream.
- Q TV — RemoteDisconnected.
- Sony Pal — RemoteDisconnected.

**Powran Media (720p) [Not 24/7]** was also retained in New Channels without a logo because no authentic local asset was available. Its non-24/7 status needs manual review; it is not counted as a verified new addition.

### Definitively dead or invalid candidates

The 57 removals were:

- 4 Fun TV, 7 RadioVisione, AMC Latin America, Andina RTV, ATN Music, City Channel HD, Film & Arts, FilmUA Live, Green TV, HarPal Geo, HomePlus, ICC plus, Kasargod Vision, More TV Sci-fi, Mosfilm Gold Collection, Patriot.
- Pluto TV Ferne Galaxien, Pluto TV Film Ancora Piu Romantici, Pluto TV Notti di Sangue, Pluto TV Notti di Terrore, Pluto TV Weihnachten im Sommer.
- Rakuten TV Action Movies (base, Finland, Germany, Italy, UK); Rakuten TV Comedy Movies (base, Finland, Germany, Italy, UK); Rakuten TV Drama Movies (base, Finland, Germany, Italy, UK); Rakuten TV Family Movies (base, Finland, Germany, Italy, UK); Rakuten TV Nordic Films; Rakuten TV Top Movies (base, Finland, Germany, Italy).
- Summer of Movies.
- TVS Film Noir Network — HTTP success but HTML/error content, not a TV stream.
- Viasat Kino (Ukraine) Romania — HTTP success but HTML/error content, not a TV stream.
- 8XM, Boishakhi TV, Colors Bangla, DD Manipur, DD Nagaland, DD Tripura and Zee Bangla — HTTP 404.

### Source rejection reasons

| Reason | Count |
|---|---:|
| Source category not Movies or Music | 6,526 |
| Only Movies/Music eligible outside Bangladesh, India and Pakistan | 2,194 |
| Indian news | 296 |
| Indian religious | 130 |
| Combined Indian News/Religious/Educational/Knowledge/Business/Finance/Farming | 13 |
| Test/VOD/non-TV name | 301 |
| Unsafe/tokenized URL | 193 |
| General entertainment | 70 |
| TV series | 24 |
| Known Indian prohibited brand/category | 20 |
| Permanently banned | 13 |
| Unknown or ambiguous country | 5 |
| Ambiguous Movie/Music classification | 1 |
| Non-real/test channel | 1 |
| **Total rejected/held after source deduplication** | **9,787** |

### Important International policy mismatch

The repository's current discovery policy says Bangladesh and Pakistan accept all genres, and India allows Kids and Sports while excluding selected categories. It applies Movies/Music-only eligibility mainly to other countries. The user's current requirement is stricter: worldwide Movies, Music, Fashion TV and clearly identified Adult only.

The current New Channels queue still includes obvious out-of-scope examples such as Ayush Next Communication Network (education), ETV Life (lifestyle) and general-entertainment feeds. New Backups includes examples such as Nickelodeon (India) (kids) and MTV (India) (general entertainment). Existing groups also include Indian Entertainment 159, Kids 9 and Sports 5. The stage validator's zero policy-issue result is under the repository's broader current rules, **not** proof of compliance with the user's stricter global policy.

The stage report also exempts Bangladesh and India from the five-primary-identity country-group threshold. The user's instruction requires five qualifying primary identities for every country. No new country group was created today, but the configuration exception remains a blocker.

### Current whole-file International snapshot

Current main file: [International-Playlist.m3u](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/International-Playlist.m3u).

- Current entries: **3,379** (the discovery-stage snapshot had 3,383; four Review rows are absent from the later current snapshot: AMC (United States), Az Cinema, Cedros TV and NAN TV).
- Malformed EXTINF/URL pairs: **0**.
- Duplicate stream URL groups: **0**.
- Exact duplicate primary tvg-id groups outside backup/review queues: **0**.
- Current queue order: Review 1,162 → New Channels 49 → New Backups 42 → Backup 533; passed.
- Adult: **366**.
- Fashion TV: **2**.
- New Adult/Fashion TV additions: **0**.

Other current out-of-scope group examples: Indian Entertainment 159, Kids 9 and Sports 5. Existing rows were preserved rather than broadly deleted or reclassified.

### International logo audit

- Relative local logos/ paths: **8**.
- Absolute raw.githubusercontent.com URLs into this repository: **2,988**.
- Other external logo hosts: **0**.
- Blank logo fields: **383**.

The strict local-only requirement is not passed.

Latest provenance status:

| Provenance status | Count |
|---|---:|
| Officially verified | 0 |
| Third-party verified | 999 |
| Generated fallback | 0 |
| Needs review | 2,380 |

## 5. Independent structural and metadata validation

| Check | IPTV | International |
|---|---:|---:|
| Current EXTINF entries | 1,380 | 3,379 |
| Malformed EXTINF/URL pairs | 0 | 0 |
| Duplicate stream URL groups | 0 | 0 |
| Exact duplicate primary IDs outside backup/review | 0 | 0 |
| Relative local logos/ paths | 0 | 8 |
| Raw repository logo URLs | 1,378 | 2,988 |
| Other external logo hosts | 0 | 0 |
| Blank logo fields | 2 | 383 |
| Queue placement | Pass with empty New Backups omitted | Pass |

M3U structure and stream URL uniqueness passed. Strict local-logo path and provenance requirements did not pass. Whole-playlist policy compliance did not pass because legacy/out-of-scope rows remain and the International discovery policy is broader than the user's instructions.

## 6. EPG and maintenance recovery at report time

- [EPG refresh #1808 / 46331371860](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46331371860): daily_guard success; refresh in progress. EPG configuration validation passed; Regenerate, validate and publish XMLTV remained in progress. A live job-log retrieval returned BlobNotFound, so the publish result could not be independently read. No XMLTV publication success is claimed.
- [IPTV maintenance retry #1817 / 46331357675](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46331357675): daily_guard success; maintain pending behind the EPG writer.
- Previous maintenance attempt [#1816 / 46327888489](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46327888489) failed in the maintain job. Exact owner-protection blocker: **New primary identity/name conflict for sonymax.in: sonymax.** The pre-publish gate's later dashboard-recovery check passed, but the owner-protection failure still caused the maintenance job to fail.
- Xtream health was deferred by the watchdog while maintenance remained active.

No manual individual writer was launched and no shared writer lock or retry limit was bypassed. The report was not committed to main while EPG still held the shared writer lock.

## 7. Commits and report status

- IPTV discovery: [b039f2be596b7709032a368364ebba35e9910004](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/b039f2be596b7709032a368364ebba35e9910004).
- International discovery: [9aba7f12d1c92bacfb015a7ac1fa383cc6e7ea65](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/9aba7f12d1c92bacfb015a7ac1fa383cc6e7ea65).
- Audited main snapshot: [64a4cd5d53112233a70cd96bd324a75f0e5289b4](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/64a4cd5d53112233a70cd96bd324a75f0e5289b4).

This dated report is committed separately on an isolated report branch because the main-branch EPG writer was still active. It does not change either playlist or bypass the shared writer lock.

## 8. Final result

- **IPTV:** Actual discover job and final validation passed. Six primary and five backup candidates were staged; ten failed with HTTP 404 and one (ATN Music) remained inconclusive with HTTP 500. No verified primary or backup addition was justified. The only new URL in the discovery commit is that unverified ATN Music candidate.
- **International:** Actual discover job and final validation passed under the repository's current broader policy. Fifty primary and seven backup candidates were staged, but the discovery commit added zero net-new stream URLs. The seven staged backup candidates all failed with HTTP 404. Eight candidates remained inconclusive, and Powran Media remains without a local logo and marked Not 24/7. No new Adult or Fashion TV channel was found.
- **Schedule:** Zero schedule-triggered runs were recorded for the Bangladesh date. Successful push-triggered discovery runs satisfied the daily guards; the watchdog workflow_dispatch correctly avoided duplicate discovery writers. EPG and maintenance recovery were dispatched by the watchdog, but remain in progress/pending.
- **Overall:** **PARTIAL.** Discovery jobs passed, but no verified IPTV additions and no net-new International stream URLs were justified. Strict International genre compliance, strict local logo paths/provenance, EPG publication and maintenance recovery remain unresolved.

No playlist was replaced with a partial list. No broad channel deletion/reclassification was performed.
