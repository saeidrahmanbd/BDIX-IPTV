# Daily IPTV Discovery Check — 21 December 2026

Generated: **2026-12-21 06:54:18 Asia/Dhaka**

## Schedule-event audit

GitHub Actions API query for `event=schedule` and the full UTC date window 2026-12-21T00:00:00Z through 2026-12-22T00:00:00Z returned **0 runs**. Required native schedule events for the primary discovery workflows were absent in the checked window. This is a delivery observation only; it does not prove the cron YAML is invalid or that cron delivery is fixed.

## Guarded watchdog recovery

The repository's existing Discovery Schedule Watchdog was manually dispatched and completed successfully:

- Run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50703508012
- Job: `recover_missing_discovery` — success.
- Its own log verified successful required production runs for `new-channel-discovery.yml` (run 50694548227) and `international-channel-discovery.yml` (run 50695575655), so it correctly did not dispatch duplicate discovery writers.
- It dispatched EPG refresh and Xtream checks because those required jobs were missing for the Bangladesh date. Those are separate from the two discovery results.

## IPTV-Playlist.m3u

- Production run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50694548227
- Event: `workflow_dispatch`, initiated by watchdog recovery.
- `daily_guard`: PASS.
- `discover`: PASS; actual writer, source discovery, new-stream probing, final validation, owner-protection validation, permanent group-order validation, and queue-only commit all executed.
- `verify_outcome`: PASS.
- Commit: https://github.com/saeidrahmanbd/BDIX-IPTV/commit/ede4db56fe6183b5014942bac01181c501059244
- Fresh report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md
- Report timestamp: 2026-12-21 05:27:55 +06:00.
- Source scope: 44 independent country, regional, language and curated playlist feeds.
- Reported discovery totals: 50 new channel identities and 132 new backup candidates; 81,513 rejected/held.
- Final validation: PASS; 77 manual-review candidates retained; zero malformed new EXTINF/URL pairs; zero duplicate new stream URLs; zero prohibited/out-of-scope Indian rows in the discovery queues; zero new backup identity/duplicate-primary issues.
- Logo/country caveats: 77 new candidates lack an authentic local logo (left blank, no substitute artwork); one candidate has country metadata requiring manual review. Manual playback remains the owner's final check.

## International-Playlist.m3u

- Production run: https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50695575655
- Event: `workflow_dispatch`, initiated by watchdog recovery.
- `daily_guard`: PASS.
- `policy_tests`: PASS, including strict Movies/Music-only policy and permanent International group order.
- `discover`: PASS; discovery, stream verification, queue placement/preservation, final validation, and commit all executed.
- Commit: https://github.com/saeidrahmanbd/BDIX-IPTV/commit/7465326879dfbb0e09c8a55caa069b352b79933b
- Fresh report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md
- Report timestamp: 2026-12-21 05:37:05 +06:00; final validation 05:37:55 +06:00.
- Source scope: iptv-org category index; 12,207 records parsed.
- Candidate pool after URL/policy filtering: 80; 25 first-time identities and 5 alternate streams staged before probing.
- Final verified additions: 2 New Channels and 1 New Backup. 21 definitively dead new candidates removed from the candidate set; 6 inconclusive candidates excluded from automatic queues; 13 unknown/ambiguous-country candidates rejected; 41 unclear-genre candidates rejected. The report lists the full rejection breakdown.
- Final validation: PASS; 4,179 M3U entries parsed; zero malformed EXTINF/URL pairs; zero duplicate stream URLs; permanent International group order passed; zero geography/content-policy issues; three entries without authentic local logos left blank; no automatic promotion.

## Recovery status and blockers

- Both discovery stages completed successfully; no duplicate discovery dispatch was made by the watchdog.
- The watchdog's separate EPG refresh was still running at the last observed Actions check; it does not block the already completed discovery commits.
- Native scheduled discovery events were absent. Manual watchdog recovery succeeded. No claim is made that cron delivery is fixed.
- The workflows preserve existing entries outside their explicitly governed discovery queues; this report does not authorize broad cleanup or reclassification.
