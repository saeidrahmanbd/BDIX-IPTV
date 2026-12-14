# Daily IPTV Discovery Report — 2026-11-29

Generated: **2026-11-29T06:54:57+06:00** (Asia/Dhaka)

Repository: [saeidrahmanbd/BDIX-IPTV](https://github.com/saeidrahmanbd/BDIX-IPTV)

Audited main snapshot before this report commit: `d6c0b52a4edd9e66ee50eb58fe7324ae39e5497a`.

**Overall status: PARTIAL.** Both playlist discovery workflows completed through their actual `discover` jobs, both final discovery validations passed, and both discovery commits were published. No scheduled Actions runs were recorded during the 29 November Bangladesh-date window. The repository's existing watchdog was run through `workflow_dispatch`; its logs confirm guarded dispatch of the two discovery workflows and later EPG/maintenance recovery. EPG publication is still in progress and maintenance recovery is queued. Independent whole-file validation found IPTV queue-order and duplicate-primary blockers, plus the strict IPTV local-logo-path requirement is not met.

This is a fresh 29 November report built from current Actions history, job steps/logs, current stage reports, discovery commits, and current playlist blobs. No earlier daily report was reused.

## 1. Bangladesh-date schedule audit

Exact Bangladesh-date window checked: **2026-11-28T18:00:00Z through 2026-11-29T00:54:57Z** (00:00–06:54:57 on 29 November, Asia/Dhaka).

- Actions run history returned 21 runs created in this exact window.
- Events in that window: 13 `workflow_dispatch`, 4 `pull_request`, 2 `dynamic`, 2 `workflow_run`.
- **Runs with `event=schedule` in the Bangladesh-date window: 0.**
- A separate `event=schedule` query covering UTC dates 28–29 November returned 19 runs, but none fell inside the Bangladesh-date window above.

The watchdog workflow YAML still contains its independent cron checkpoints and `workflow_dispatch` trigger. The absence of schedule events is a delivery finding; it does not prove the cron expressions are invalid. **Cron delivery is not considered fixed.**

## 2. Watchdog recovery and production-job verification

The repository watchdog was already invoked through `workflow_dispatch`; its actual job logs were inspected. No individual production writer was manually launched and no daily guard, retry limit or shared writer lock was bypassed.

| Bangladesh time | Watchdog / production run | Required job result |
|---|---|---|
| 05:25 | [Watchdog #46201542621](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46201542621) | `recover_missing_discovery` success; dispatched IPTV discovery attempt 1/2 |
| 05:26 | [IPTV discovery #46201591475](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46201591475) | `daily_guard` success; `discover` success |
| 05:35 | [Watchdog #46202346726](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46202346726) | `recover_missing_discovery` success; dispatched International discovery attempt 1/2 |
| 05:36 | [International discovery #46202392643](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46202392643) | `daily_guard` success; `discover` success |
| 05:51 | [Logo localization #46203579689](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46203579689) | `daily_guard` success; `localize` success |
| 06:01 | [International stream health #46204353727](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46204353727) | `daily_guard` success; `check` success |
| 06:15 | [IPTV maintenance #46205572388](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46205572388) | `daily_guard` success; `maintain` failure |
| 06:50 | [Watchdog #46208330996](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46208330996) | `recover_missing_discovery` success; evaluated actual required jobs and accepted guarded recovery dispatches |
| 06:51 | [EPG refresh #46208401172](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46208401172) | `daily_guard` success; `refresh` in progress |
| 06:51 | [IPTV maintenance retry #46208392406](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46208392406) | `daily_guard` success; `maintain` pending behind the active EPG writer |

The 06:50 watchdog log confirms:
- No dispatch was needed for IPTV discovery: today's required `discover` job had already succeeded in run #46201591475.
- No dispatch was needed for International discovery: today's required `discover` job had already succeeded in run #46202392643.
- No dispatch was needed for logo localization or International stream health; their required jobs had succeeded.
- IPTV maintenance had one failed attempt; watchdog accepted retry attempt 1/2.
- EPG had no successful required `refresh` job for today's Bangladesh date; watchdog accepted recovery attempt 1/2.
- Xtream health was deferred because IPTV maintenance had an active run for today's Bangladesh date.

The maintenance retry is queued while EPG owns the shared main-playlist writer. At the report timestamp, EPG's configuration validation step had passed and **Regenerate, validate and publish XMLTV** was in progress. Maintenance's `maintain` job remained pending. The discovery jobs completed earlier, before this EPG writer contention began; International discovery does not need a second run.

## 3. IPTV-Playlist.m3u — Bangladesh and India

- Workflow: [IPTV New Channel Discovery #46201591475](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46201591475), event `workflow_dispatch`.
- Actual jobs: `daily_guard` success; `discover` success.
- Discovery, stream-probe, final-validation and commit steps all completed successfully.
- Fresh stage report: [reports/iptv-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md), generated **05:27:35 Bangladesh time**.
- Discovery commit: [12244245b34e7ecb526385c9a2f23737641a18e6 — Add IPTV candidates to manual review queues](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/12244245b34e7ecb526385c9a2f23737641a18e6).

### Fresh discovery and stream results

| Metric | Result |
|---|---:|
| Source candidates rejected/held | 879 |
| New Channels candidates staged before probing | 11 |
| New Backups candidates staged before probing | 5 |
| New entries/queued streams probed | 16 |
| Live-media responses | 5 |
| Definitively dead candidates removed | 11 |
| Verified new primary channels promoted/retained | 0 |
| Verified alternative streams retained in New Backups | 0 |
| Manual-review candidates retained in New Channels | 5 |
| Duplicate newly discovered URLs | 0 |

**No justified verified primary or backup additions were made today.** The five remaining candidates were retained for owner review, not counted as verified additions:

- NDTV Good Times
- Sristi TV
- Travelxp HD — explicitly marked geo-blocked
- WeatherSpy (India)
- Zodiak TV

Sristi TV was explicitly retained without a logo because no authentic local repository asset was available. No placeholder artwork was used.

Dead candidates removed (HTTP 404):
- New Channels: ATN Music, Green TV, NAN TV, Kasargod Vision, Punjabi Beats HD and Win TV.
- New Backups: Boishakhi TV, T Sports, DD Manipur, DD Nagaland and DD Tripura.

The probe report records five live-media responses but zero verified new primaries/alternates. A live HTTP/media response alone was not treated as sufficient evidence for promotion.

### Source rejection reasons

| Reason | Count |
|---|---:|
| Duplicate stream URL | 333 |
| Indian news | 308 |
| Indian religious category | 124 |
| Permanently banned | 32 |
| Unsupported stream path | 19 |
| Indian kids | 15 |
| Known prohibited Indian brand/category | 12 |
| Tokenized URL | 10 |
| Indian business | 9 |
| Indian education | 7 |
| Indian knowledge | 2 |
| Country metadata outside Bangladesh/India | 4 |
| Proxy/worker host | 2 |
| Duplicate queued identity | 1 |
| Known prohibited MH One Prime | 1 |
| **Total** | **879** |

Policy caveat: the 124 religious rejections use a broad Indian religious category. The current rule excludes non-Islamic religious channels but permits Islamic religious channels. The stage report does not separate the two, so possible over-filtering remains.

### Discovery-stage final validation

The stage report records **Validation status: PASS** at 05:27:37 Bangladesh time:
- 0 new malformed EXTINF/URL pairs.
- 0 new duplicate stream URLs.
- 0 prohibited Indian rows remaining in the discovery queues.
- 0 New Backup identity/duplicate-primary issues.
- 5 new manual-review candidates retained.
- 1 retained candidate without an authentic local logo; no placeholder used.

### Current whole-file IPTV snapshot

Current main playlist blob: [IPTV-Playlist.m3u](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/IPTV-Playlist.m3u).

| Group | Current entries |
|---|---:|
| Bangladesh | 67 |
| Indian Bangla | 36 |
| Indian Movies | 66 |
| Indian Music | 59 |
| Indian Entertainment | 159 |
| Pakistani | 18 |
| International | 87 |
| Documentary & Wildlife | 54 |
| Kids | 36 |
| Religious | 32 |
| Sports | 210 |
| Backup | 489 |
| New Channels | 17 |
| New Backups | 0 |
| Review | 48 |
| **Total** | **1,378** |

Independent checks against the current whole file:
- EXTINF entries: **1,378**.
- Malformed EXTINF/URL pairs: **0**.
- Duplicate stream URLs: **0**.
- New Channels-to-primary identity collisions: **0**.
- Eight duplicate primary tvg-id groups remain inside Sports: beIN SPORTS 1, beIN SPORTS 2, beIN SPORTS 6, beIN SPORTS XTRA, ESPN 2, Turkmenistan Sport, Win Sports and World of Freesports. These are not in the proper backup role and remain a whole-file blocker.
- Actual tail order: **Sports → Backup → New Channels → Review**. New Backups is empty. This fails the requested queue placement; the required arrangement is Review → New Channels → New Backups → Backup.

Existing Pakistani, International, Documentary & Wildlife, Kids and Religious groups remain outside the requested Bangladesh/India-only scope. They were preserved rather than broadly deleted or reclassified.

### IPTV logo-path audit

- Relative local `logos/` references: **0**.
- Absolute raw.githubusercontent.com URLs pointing to this repository: **1,371**.
- Other external logo hosts: **0**.
- Blank logo fields: **7**.

Although the absolute raw URLs point into the repository, they are still URLs, not relative local `logos/` paths. The strict local-only requirement is therefore **not passed**.

## 4. International-Playlist.m3u

- Workflow: [International Channel Discovery #46202392643](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46202392643), event `workflow_dispatch`.
- Actual jobs: `daily_guard` success; `discover` success.
- The actual `discover` job completed source discovery, stream probing, final playlist validation and the commit step successfully.
- Fresh stage report: [reports/international-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md), generated **05:37:07 Bangladesh time**; stream verification/final validation at **05:37:19**.
- Discovery commit: [3b324cf8b094b903da6e218d0293ecbfb6ac1d7a — Discover and add international channels](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/3b324cf8b094b903da6e218d0293ecbfb6ac1d7a).

### Fresh discovery and stream results

| Metric | Result |
|---|---:|
| Source records parsed | 12,223 |
| Existing playlist records at scan | 3,332 |
| Exact source URLs already present | 2,185 |
| Eligible source records after filtering | 139 |
| New primary candidates staged | 50 |
| New backup candidates staged | 1 |
| Adult primaries discovered directly into Adult | 0 |
| Fashion TV primaries discovered directly into Fashion TV | 0 |
| New/queued streams probed | 102 |
| Live-media responses | 41 |
| Verified primary entries retained in New Channels | 26 |
| Verified alternative rows retained in New Backups | 15 |
| Inconclusive candidates held for manual review | 10 |
| Definitively dead candidates removed | 51 |
| Duplicate newly discovered stream URLs | 0 |

The stage report records 26 verified primary entries retained in New Channels and 15 verified alternate rows retained in New Backups. The only newly staged backup candidate, **8XM**, returned HTTP 404 and was removed; therefore **no newly sourced backup candidate survived today's probe**. The 15 retained alternatives are the already-queued alternatives that passed the probe, not 15 newly discovered source-feed additions.

No new Adult or Fashion TV primary was discovered. Existing Adult and Fashion TV groups remain intact.

### Inconclusive candidates

Ten candidates were not confirmed playable and remain held for manual review:
- BRIDGE Dance — HTTP 403.
- BRIDGE Jazz — HTTP 403.
- BRIDGE Rap — HTTP 403.
- BRIDGE RNB — HTTP 403 / geo-blocked.
- BRIDGE Soul — HTTP 403 / geo-blocked.
- BRIDGE Symphony — HTTP 403 / geo-blocked.
- BRIDGE Vostok — HTTP 403 / geo-blocked.
- Hollywood Ukraine — URLError.
- Prokino — URLError.
- Viasat Kino (Ukraine) — URLError.

Two candidates were left without a logo during the probe rather than given placeholder artwork. The discovery commit added a local Favorit TV2 logo asset.

Dead endpoints included 4 Fun TV, 7 RadioVisione, AMC Latin America, Andina RTV, ATN Music, BRIDGE Classic/Hits, Concert Channel, D Music, Farra Play, Film & Arts, Film Mania Romania, HomePlus, ICC plus, More TV Sci-fi, Mosfilm Gold Collection, Patriot, multiple Rakuten TV movie variants, Summer of Movies, TVS Film Noir Network (HTML/error response rather than a TV stream), Viasat Kino (Ukraine) Romania (HTML/error response) and 8XM (HTTP 404), among others.

### Source rejection reasons

| Reason | Count |
|---|---:|
| Source category not Movies or Music | 6,601 |
| News | 1,087 |
| Religious | 783 |
| Kids | 317 |
| Sports | 305 |
| Test/VOD/non-TV name | 301 |
| Documentary & Wildlife | 194 |
| Unsafe/tokenized URL | 193 |
| General entertainment | 68 |
| TV series | 24 |
| Known Indian prohibited brand/category | 13 |
| Permanently banned | 10 |
| Indian religious category | 1 |
| Ambiguous Movie/Music classification | 1 |
| Non-real/test channel | 1 |
| **Total rejected/held after source deduplication** | **9,899** |

The source inventory also contained 2,185 exact URLs already present and 139 eligible new source records.

### Discovery-stage final validation

The International stage report records **Validation status: PASS** at 05:37:19 Bangladesh time:
- 3,332 entries parsed at the discovery-run snapshot.
- 0 malformed EXTINF/URL pairs.
- 0 duplicate stream URLs.
- Review → New Channels → New Backups → Backup ordering passed.
- 2 candidates without authentic local logos were left blank rather than given placeholders.
- 0 non-local discovery logo references.
- 0 geography/content-policy issues reported by the stage validator.
- Existing non-discovery entries were not removed by stream validation.
- Commit discovery changes step completed successfully.

### Current whole-file International snapshot

Current main playlist blob: [International-Playlist.m3u](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/International-Playlist.m3u).

| Group | Current entries |
|---|---:|
| Adult | 366 |
| Fashion TV | 5 |
| Review | 947 |
| New Channels | 28 |
| New Backups | 15 |
| Backup | 283 |
| All other country/genre groups | 1,684 |
| **Total** | **3,328** |

Independent checks:
- EXTINF entries: **3,328**.
- Malformed EXTINF/URL pairs: **0**.
- Duplicate stream URLs: **0**.
- Duplicate primary identities outside Backup/New Backups: **0**.
- No New Channels identity collision with an existing primary was found.
- Queue order: **Review → New Channels → New Backups → Backup**, passed.
- Adult group remains 366; Fashion TV remains 5; no new Adult/Fashion entries today.

The current country-threshold description in the stage report still exempts Bangladesh and India from the five-primary-identity threshold. No new country group was created today, but the configuration does not exactly match the user's all-country threshold wording.

Existing out-of-scope legacy groups remain:
- Indian Entertainment: 159.
- News: 11.
- Documentary & Wildlife: 129.
- Kids: 147.
- Religious: 31.
- Sports: 176.

They were preserved rather than broadly deleted or reclassified.

### International logo-path audit

- Relative local `logos/` references: **2,940**.
- Absolute raw GitHub logo URLs: **0**.
- Other external logo hosts: **0**.
- Blank logo fields: **388**.

Nonblank logo paths are relative repository paths. Blank fields were left blank rather than filled with unverified artwork.

## 5. Logo provenance snapshot

The latest provenance review available at the audit snapshot was generated **2026-11-29T00:20:45Z** (06:20:45 Bangladesh time), after both discovery commits.

| Playlist | Officially verified | Third-party verified | Generated fallback | Needs review |
|---|---:|---:|---:|---:|
| IPTV | 0 | 24 | 2 | 1,352 |
| International | 0 | 994 | 0 | 2,334 |

The provenance report explicitly says `needs_review` means missing/ambiguous source attribution, not proof that the image is incorrect. The two IPTV generated-fallback assets remain unofficial. Logo-path locality and source authenticity are separate checks: International passes the relative-path check for nonblank entries, but most assets still lack complete provenance.

Reference: [reports/logo-provenance-review.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/logo-provenance-review.md).

## 6. EPG, maintenance and writer status at report time

- [EPG refresh #46208401172](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46208401172): `daily_guard` success; `refresh` in progress. Configuration validation passed; XMLTV regenerate/validate/publish step was still in progress.
- [IPTV maintenance retry #46208392406](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46208392406): `daily_guard` success; `maintain` pending behind the EPG writer.
- Previous [IPTV maintenance #46205572388](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/46205572388) failed because the pre-publish gate remained BLOCK after its correction pass. Exact blocking reason: **8 duplicate primary identities**. The same eight Sports identities are present in the current independent audit. The workflow also reported 7 orphan Backup entries, 63–66 active entries with incomplete identity/country/logo metadata, 7 missing language values, 9 numbered Backup/Review/discovery rows, 2 same-ID metadata name conflicts, 6 raw resolution/geoblock name tags and 7 missing logos. It did not bypass the safety gate.
- The 06:50 watchdog deferred Xtream health while maintenance had an active run.

No additional playlist write was attempted while EPG held the shared writer. The paired discovery itself had already completed and published before this later EPG contention.

## 7. Commits

| Stage | Commit |
|---|---|
| IPTV discovery | [12244245b34e7ecb526385c9a2f23737641a18e6](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/12244245b34e7ecb526385c9a2f23737641a18e6) |
| International discovery | [3b324cf8b094b903da6e218d0293ecbfb6ac1d7a](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/3b324cf8b094b903da6e218d0293ecbfb6ac1d7a) |
| Latest audited main snapshot | [d6c0b52a4edd9e66ee50eb58fe7324ae39e5497a](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/d6c0b52a4edd9e66ee50eb58fe7324ae39e5497a) |

The daily report is a separate report-only commit. It does not modify either playlist.

## 8. Final result and blockers

- **IPTV discovery:** actual `discover` job succeeded; final discovery validation PASS; five new candidates remain in New Channels for manual review; 11 dead candidates removed; no verified primary or New Backup additions justified.
- **International discovery:** actual `discover` job succeeded; final validation PASS; 26 primary entries retained as verified in New Channels; 15 existing alternative rows re-probed as verified in New Backups; the only newly staged backup, 8XM, was removed as HTTP 404; 10 candidates remain inconclusive. No Adult or Fashion TV additions.
- **Scheduled delivery:** zero `event=schedule` runs in the checked Bangladesh-date window. Watchdog workflow_dispatch recovery completed both discovery stages. Cron delivery is not fixed or claimed fixed.
- **Whole-file validation:** M3U structure and URL uniqueness passed for both files. International queue placement passed. IPTV queue placement failed and eight duplicate primary Sports identities remain.
- **Logo policy:** International nonblank paths are relative/local; IPTV still has 1,371 absolute raw GitHub logo URLs and fails the strict local-only requirement. Provenance remains incomplete for both playlists.
- **Other blockers:** legacy out-of-scope groups remain; International threshold configuration exempts Bangladesh/India; IPTV's broad religious rejection does not distinguish Islamic from non-Islamic channels; EPG publication is still running and maintenance recovery is queued.
- **Overall status: PARTIAL.** Both discovery stages are genuinely complete and published, but whole-playlist policy compliance, IPTV queue/identity defects, logo policy, and EPG/maintenance recovery remain unresolved.

No playlist was replaced with a partial list. No broad channel deletion/reclassification or duplicate individual writer dispatch was performed.
