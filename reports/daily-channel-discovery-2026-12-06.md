# Daily Channel Discovery Report — 2026-12-06

- Generated: 2026-12-06 06:53 Asia/Dhaka
- Repository: `saeidrahmanbd/BDIX-IPTV`
- Playlists: `IPTV-Playlist.m3u`, `International-Playlist.m3u`
- Overall status: **INCOMPLETE — International stage failed; no overall success**
- Scope: today's GitHub Actions run history, discovery run outputs/reports, stage jobs and commit outcomes

## Schedule and watchdog inspection

- GitHub Actions query for `event=schedule` and `created=2026-12-06`: **0 runs found**.
- This is a missing scheduled delivery observation, not evidence that the cron YAML is invalid.
- Discovery Schedule Watchdog run [#47589914004](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47589914004): completed successfully. Its `recover_missing_discovery` job and guarded dispatch step succeeded.
- Earlier watchdog runs [#47586789221](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47586789221) and [#47585412055](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47585412055) also succeeded.
- The watchdog had already dispatched guarded recovery workflows. No individual discovery writer was manually launched by this run.
- At inspection, International Stream Health recovery [#47589992353](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47589992353) was still in progress; its daily guard passed and its probe step was running. IPTV maintenance recovery [#47589986877](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47589986877) was pending. Their completion was not assumed.

## IPTV-Playlist.m3u

Source report: [IPTV channel discovery report](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md)

- Discovery report timestamp: 2026-12-06 05:27:38 Asia/Dhaka.
- Source scope: Bangladesh, India and Pakistan country feeds.
- Reported first-time New Channels: **0**.
- Candidate alternate stream: T Sports (1080p), proposed for New Backups; probe returned **HTTP 404**, so it was removed.
- Net verified additions: **0 primary channels; 0 backup streams**.
- Rejections/holds: 968, including prohibited Indian/Pakistani genres, country conflicts, duplicate URLs, ambiguous genre, tokenized/proxy endpoints and other out-of-scope candidates.
- Stream verification: 1 new entry probed; 0 live media responses; 1 definitively dead stream removed.
- Reported final validation: **PASS**; malformed EXTINF/URL pairs 0; duplicate new stream URLs 0; queue-placement violations 0; prohibited Indian rows in discovery queues 0.
- No existing queue rows were purged or migrated; existing playlist blocks and ordering were reported preserved.
- Important limitation: the report describes country/language/genre metadata as advisory in places. That does not fully demonstrate the requested positive evidence threshold for every candidate, although no new candidates survived the stream probe. A separate run ID/commit for this IPTV report was not established in the available run-history results.

## International-Playlist.m3u

Discovery run: [Watchdog-dispatched International discovery #47585490331](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47585490331)

- Source report timestamp: 2026-12-06 06:35:28 Asia/Dhaka.
- Source scope: iptv-org category feed; 12,208 source records parsed; 4,115 existing playlist records.
- Discovery/policy tests, source discovery, attribution, stream/logo verification, protected URL check and report generation completed.
- Runner report counts: 70 eligible source records after URL/policy filtering; 61 new entries probed; 30 live media responses; 23 primary candidates and 7 alternate streams retained by the runner; 29 dead candidates removed; 2 inconclusive candidates excluded; 0 duplicate newly discovered stream entries.
- The runner placed 23 primary candidates directly into permanent country/category groups and 7 alternates in Backup, with 0 New Channels and 0 New Backups rows. **This does not comply with the current instruction that all first-time identities go only to New Channels and represented-identity alternates go only to New Backups.** These runner changes were not published.
- Authentic local logo references added: 0; 17 retained runner candidates had no authentic local logo and were left without placeholder artwork.
- Rejections included 6,513 records whose source category was not Movies/Music, 758 News, 63 general entertainment, 39 ambiguous Movie/Music classification, 24 TV-series, 1,387 other non-Movie/Music genres, 11 unknown/ambiguous country, and unsafe/tokenized or test/VOD records.
- Final structural validation: 4,145 entries parsed; malformed EXTINF/URL pairs 0; duplicate stream URLs 0; permanent group order passed; geography/content policy checks 0.
- Final validation nevertheless **FAILED** on two permanent-group assignments:
  - CTV (India) (1080p): placed in Indian Music; validator expected International Music or a qualified country group.
  - Busuioc TV (1080p): placed in International; validator expected International Music or a qualified country group.
- The failed job was `discover`, specifically step **Commit discovery changes**. The workflow refused to commit playlist/logo changes and exited 1 with: `International discovery validation failed; playlist/logo changes were not committed.`
- A report-only blocker commit succeeded: [ba93f7d](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/ba93f7d). This is not a playlist publication commit.
- Full run: [#47585490331](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47585490331).

## Validation and publication summary

| Check | IPTV | International |
|---|---|---|
| Fresh dated stage report | Present | Present |
| Discovery/probe evidence | Present | Present |
| Final validation | PASS in report | FAIL |
| Net verified additions | 0 | 0 published |
| New Channels / New Backups queue-only rule | No surviving candidates | **Runner did not follow queue-only rule** |
| Playlist publication commit | Not independently verified | Aborted |
| Existing-entry preservation | Reported append-only | Existing non-discovery entries reported retained |

## Blockers and next safe actions

1. Do not promote or publish the 23 International primary candidates or 7 alternates from the failed runner attempt.
2. Align the International discovery workflow with the current queue-only requirement: first-time identities to New Channels; verified alternates for represented identities to New Backups. Do not alter existing playlist entries or group-order contracts.
3. Resolve the two failed group classifications and rerun only through the repository's guarded watchdog after its daily retry/lock policy permits it. The current run history shows the watchdog has already made its guarded dispatch decisions today; do not bypass its daily guard.
4. Verify the pending International health and maintenance recovery runs before any further writer dispatch.
5. Investigate why IPTV's report calls metadata advisory, and establish its exact run/commit provenance before treating that stage as fully audited.
6. Scheduled event delivery remains unconfirmed for 2026-12-06. Do not describe cron delivery as repaired.

**Conclusion:** IPTV's report records no surviving eligible additions and a passing final validation, but its exact workflow/commit provenance remains unverified. International discovery ran and probed candidates, but final validation failed and publication was correctly blocked. Overall discovery is **not successful**.
