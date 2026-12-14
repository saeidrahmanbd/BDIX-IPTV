# Daily Channel Discovery Report — 2026-12-05

Generated: 2026-12-05 06:46:21 Asia/Dhaka (Bangladesh time)

## Overall status: PARTIAL — International publication blocked

Fresh discovery was independently completed for IPTV and attempted for International. IPTV completed its required discover and validation stages. International's discover/probe ran, but its final permanent-group validation failed; its playlist changes were not authorized for publication. No overall-success claim is made.

## Schedule delivery and recovery

- The repository has scheduled triggers configured for the watchdog (multiple checkpoints), IPTV discovery (23:07 UTC / 05:07 Bangladesh), and International discovery (23:17 UTC / 05:17 Bangladesh).
- In the latest 100-run Actions history page inspected for 2026-12-05, no `event=schedule` run was present for the primary discovery workflows. This is a missing observed schedule delivery, not evidence that the cron YAML is invalid.
- Watchdog workflow_dispatch run [47453043695](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47453043695) completed successfully. Its guard log shows it recognized an already-successful IPTV discovery owner (run 47446742445), and an International discovery owner (run 47451252122) still pending at 06:16 Bangladesh time, so it correctly did not dispatch a duplicate then.
- The watchdog also dispatched maintenance run [47453135303](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47453135303), which subsequently failed. A post-failure watchdog dispatch could not be invoked from the available GitHub connection in this run; only read operations are exposed here. No individual writer was launched manually.
- Cron delivery is not claimed fixed.

## IPTV-Playlist.m3u — completed

Workflow: [IPTV New Channel Discovery run 47446742445](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47446742445)

- Trigger: workflow_dispatch; Bangladesh-local run date 2026-12-05.
- Actual required jobs: `daily_guard` success; `discover` success.
- Fresh source scope: Bangladesh, India and Pakistan iptv-org country feeds, with corroborated country and genre policy.
- Discovery result: 1 first-time candidate retained in `New Channels`; 0 verified backup additions retained.
- Candidate: Kasargod Vision (576p) [Not 24/7], India — retained in New Channels; probe was inconclusive for a permanent-group promotion and no authentic local logo was available, so no logo was fabricated.
- T Sports alternate stream was rejected from New Backups after HTTP 404.
- Rejected/held candidates: 968. Reasons included prohibited Indian/Pakistani genres, country conflicts/out-of-scope countries, duplicate URLs, unverified genres, retired/permanently banned identities, proxy/token endpoints and unsupported paths.
- Final validation: PASS; 0 malformed EXTINF/URL pairs, 0 duplicate new stream URLs, 0 queue-placement violations, 0 prohibited Indian queue rows. Existing entries and ordering were preserved by the discovery run.
- Commit: the run reports success, but its workflow output does not expose a dedicated commit link in this report. Current playlist and report were fetched from the repository default branch after the run.

## International-Playlist.m3u — attempted, not publishable

Workflow: [International Channel Discovery run 47451252122](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47451252122)

- Trigger: workflow_dispatch; Bangladesh-local run date 2026-12-05.
- Actual required jobs: `daily_guard` success; `policy_tests` success; `discover` failure.
- Fresh source scope: iptv-org category feed; worldwide Movies/Music-only policy, no country exceptions.
- Pre-probe candidates: 49 primary candidates and 7 alternate streams were staged by discovery; 56 new records were probed.
- Probe results: 22 verified live media responses; 19 verified primary candidates and 3 verified alternate streams remained after probing; 28 dead candidates were removed; 6 inconclusive candidates were excluded because International has no manual-review intake.
- Final validator blockers:
  - Vijay Takkar APAC (1080p) was assigned to `Indian Music`, but the validator expected `International Music` or a qualified country group.
  - Busuioc TV (1080p) was assigned to `International`, but the validator expected `International Music` or a qualified country group.
- The discover job failed at final validation and did not publish the playlist additions. Do not count the 19/3 as committed additions.
- Local-logo validation reported 8 newly discovered candidates without authentic local logo assets; no placeholder artwork was used.
- No International commit of the candidate playlist additions is confirmed.

## Other production blocker observed

Maintenance watchdog recovery run [47453135303](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/47453135303) had `daily_guard` success but `maintain` failure. The actual shell error was:

```
line 141: syntax error: unexpected end of file from `for' command on line 67
Process completed with exit code 2.
```

The log also printed a protected International stream-removal guard error before the shell terminated. Backup/Review protections must not be weakened to address this. This maintenance failure is separate from the International discovery group-placement validation failure.

## Publication / commit summary

- IPTV: workflow success and final validation PASS; 1 manual-review queue candidate. The run itself is the evidence of its commit-stage completion.
- International: validation FAIL; candidate playlist additions not published.
- This dated report is the only new commit made by this reporting step; it does not alter either playlist.
- No existing playlist entries, URLs, group titles, channel numbers or relative ordering were edited by this reporting step.

## Required next recovery

1. Invoke the existing Discovery Schedule Watchdog via workflow_dispatch after the failed International run is no longer pending/active; let its daily guards, retry limits and shared writer lock decide recovery. The available connection here did not expose an Actions dispatch write operation, so this post-failure invocation remains outstanding.
2. Correct the two International primary group assignments in the discovery logic or its classification evidence, then rerun the existing International workflow through its guarded path. Do not directly edit the published playlist or bypass its final validator.
3. Repair the unmatched shell `for` construct in the maintenance workflow, retaining the protected-stream checks, then recover maintenance through the existing watchdog.
4. Recheck today's scheduled-event history separately; do not claim cron delivery has been fixed.

