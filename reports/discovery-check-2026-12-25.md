# Discovery Check — 25 December 2026

Generated: **2026-12-25 06:46:45 Asia/Dhaka (UTC+06:00)**

Repository: `saeidrahmanbd/BDIX-IPTV`

## Executive result

**Overall paired discovery: INCOMPLETE.** No new playlist additions were published today. International discovery completed its discover, probe, final-validation and report-publication stages, but all five newly probed streams were definitively dead. IPTV discovery did not reach the discover stage because a country-verification preflight test failed.

This report is a report-only commit. It does not modify either playlist.

## 1. Native schedule audit

Queried GitHub Actions runs for the Bangladesh-date window:
`2026-12-24T18:00:00Z` through `2026-12-25T18:00:00Z`.

- Native `event=schedule` runs returned: **0**.
- The unfiltered Actions run query returned 17 runs in the same window.
- The absence of schedule events is reported separately from workflow_dispatch recovery.
- This does not prove the cron expressions are invalid and does not establish that cron delivery is fixed.

The primary workflow definitions remain active and include schedules:
- IPTV: `new-channel-discovery.yml`, cron `8 23 * * *` (05:08 Asia/Dhaka).
- International: `international-channel-discovery.yml`, cron `18 23 * * *` (05:18 Asia/Dhaka).

## 2. Watchdog recovery

Watchdog run: [#51692430775](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51692430775)

- Event: `workflow_dispatch`.
- Actual job: `recover_missing_discovery` — **success**.
- The watchdog log states that the IPTV workflow had four unsuccessful prior attempts and dispatched recovery attempt 1/2.
- It did not dispatch International discovery because successful required run #51689260442 already owned the Bangladesh date.
- It also dispatched recovery for IPTV maintenance and logo localization.
- EPG refresh and Xtream recovery were deferred until the 06:45 Asia/Dhaka checkpoint.

The watchdog's own guarded recovery therefore ran. No duplicate individual discovery writer was manually launched.

## 3. IPTV-Playlist.m3u

Production recovery run: [#51692463870](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51692463870)

Actual jobs:
- `daily_guard`: success.
- `discover`: failure.
- `verify_outcome`: failure.

The discovery job never reached the discovery script, stream probing, or publication.

Exact failing step: **Test country metadata is advisory**.

Test:
`test_primary_country_and_indian_bangla_group_consistency`

File and line:
`tests/test_country_verification.py:95`

Exact assertion:
`AssertionError: 'BD' != 'IN'`

The row identified by the test was:
`#EXTINF:-1 tvg-id="amarbangla.bd" channel-id="amarbangla.bd" tvg-language="ben" tvg-logo="logos/amar-bangla.png" tvg-country="BD" group-title="Indian Bangla" tvg-name="Amar Bangla",Amar Bangla`

The test expected country `IN`, while the row metadata says `BD`. This is a country/group consistency defect in an existing playlist row encountered by the preflight test. It is not evidence that a new candidate was discovered.

The workflow's preflight also removed three exact owner-authorized permanent-removal rows in its runner workspace before the protected snapshot. Because the discovery preflight then failed, no playlist commit was made from this run.

Results:
- Discovery script executed: **no**.
- New candidate count: **not evaluated**.
- New Channels additions: **0 confirmed**.
- New Backups additions: **0 confirmed**.
- Stream probes: **not run**.
- Final discovery validation: **not completed**.
- Publication commit: **none**.
- Report artifact uploaded: yes, but the current main-branch IPTV report remains dated 24 December; no fresh IPTV report was published by this failed run.

## 4. International-Playlist.m3u

Production recovery run: [#51689260442](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51689260442)

This workflow_dispatch run started at 2026-12-24 23:50:48 UTC (25 December 05:50:48 Bangladesh time).

Actual discover job: success. The following named production steps all succeeded:
- Snapshot playlist before discovery.
- Discover only Movies/Music channels and eligible backup streams.
- Snapshot discovery additions.
- Migrate new discovery rows while preserving the pre-run playlist.
- Enforce required playlist attribution.
- Verify newly discovered streams and local logos.
- Validate permanent-group/Backup placement, Review quarantine and preservation.
- Verify protected International stream URLs survived reorganization.
- Record final discovery validation results.
- Commit discovery changes.
- Upload discovery report.

Source scope:
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`.
- Source records parsed: 12,144.
- Existing playlist records: 4,231.
- Exact source URLs already present: 2,303.
- Duplicate URLs in source: 0.
- New eligible records after initial URL/policy filtering: 79.

Initial discovery candidates:
- Four first-time identities were staged for permanent-group placement: Az Cinema, TVS Film Noir Network, ATN Music, and Mi Musica Hits.
- One alternate stream was staged for 8XM.

Stream verification:
- Newly discovered entries probed: 5.
- Verified live media responses: 0.
- Definitively dead candidates: 5.
- Inconclusive candidates: 0.
- Verified first-time identities retained: 0.
- Verified alternative streams retained: 0.

All five failed with HTTP 404 confirmed by three independent attempts:
- Az Cinema — Mexico.
- TVS Film Noir Network — United States.
- ATN Music — Bangladesh.
- Mi Musica Hits — United States.
- 8XM — Pakistan.

Final validation:
- Status: **PASS**.
- M3U entries parsed: 4,231.
- Malformed EXTINF/URL pairs: 0.
- Duplicate stream URLs: 0.
- International permanent group order: passed.
- Non-local discovery logo references: 0.
- Geography/content-policy issues: 0.
- New permanent-group entries: 0.
- New Backup entries: 0.
- New Review entries: 0.
- Existing non-discovery entries were not removed by the stream-validation step.

Commit:
- [Report-only commit 0f1c3a7e58c5389bc783dd8cc682d34978cb6da9](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/0f1c3a7e58c5389bc783dd8cc682d34978cb6da9).
- GitHub's commit file list shows only `reports/international-channel-discovery.md` changed. The International playlist itself was not changed.
- The report was refreshed with the five dead-stream exclusions and zero retained additions.

**Policy implementation note:** The current International workflow says candidates are assigned directly to permanent groups or Backup and explicitly says no discovery queue is used. This differs from the owner's current instruction that first-time identities must enter `New Channels` and represented-identity alternates must enter `New Backups`. No surviving candidates were published today, but this workflow-level mismatch remains to be corrected before future candidates can be published in the required queues.

## 5. Other watchdog-dispatched workflows

- [IPTV maintenance #51692460724](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51692460724): daily guard passed; `maintain` failed; dashboard recovery succeeded.
- [Logo localization #51692468016](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51692468016): daily guard passed; `localize` failed in logo conversion/asset-quality regression tests.
- [International stream health #51690503719](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/51690503719): `check` succeeded; this is separate from discovery.

## 6. Current commit and publication status

Latest repository commit observed during this audit:
- `efaa55d79d45997f243400c187ea6bebe1324689` — “Refresh IPTV dashboard diagnostics” (2026-12-25 00:20:30 UTC).

Discovery commits:
- IPTV: none today.
- International: report-only commit `0f1c3a7e58c5389bc783dd8cc682d34978cb6da9`; no playlist change.

No EPG publication or notification delivery is claimed by this discovery audit.

## 7. Blockers and next safe actions

1. Resolve the existing Amar Bangla country/group mismatch in the correct owner-authorized maintenance process; do not misclassify it as a new discovery candidate.
2. Retry IPTV only through the existing watchdog's remaining guarded retry allowance; do not manually dispatch the individual writer.
3. Align International workflow placement with the owner's New Channels/New Backups requirement before accepting future candidates.
4. Keep all five HTTP-404 International candidates excluded.
5. Investigate the missing native schedule events separately; successful workflow_dispatch recovery does not repair or erase the missed schedule events.

## Final verdict

- Native schedule events: **0**.
- Watchdog manual recovery job: **success**.
- IPTV: **preflight failed; discovery did not run; no playlist commit**.
- International: **discovery, probing and final validation succeeded; all five candidates were dead; report-only commit; no playlist additions**.
- Both playlists remain unchanged by today's discovery publication attempts.
- Paired discovery status: **incomplete**.
