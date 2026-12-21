# Discovery Check — 2026-12-20

Generated: **2026-12-20T06:46:26+06:00** (Asia/Dhaka)

## Executive result

**PARTIAL — IPTV discovery published; International discovery did not reach its discover stage.**

This report records current GitHub Actions evidence. It does not claim that scheduled delivery is fixed.

## Native schedule-event audit

Queried the repository Actions run history with `event=schedule` and the Bangladesh date window `2026-12-20T00:00:00Z..2026-12-20T23:59:59Z`.

- Scheduled runs returned: **0**.
- Required primary discovery schedule events: **missing for 2026-12-20**.
- The watchdog workflow YAML contains independent recovery checkpoints and `workflow_dispatch`; correct YAML does not prove cron delivery.
- No scheduled production discovery run was found for either primary discovery workflow.

## Guarded watchdog recovery

The repository's existing watchdog was manually dispatched at 06:15:33 Bangladesh time:

- Run: [50558264706](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50558264706)
- Job: `recover_missing_discovery`
- Result: **success**.

Its job log records:
- IPTV `new-channel-discovery.yml`: no dispatch needed because successful required run **50553583905** already owned the Bangladesh date.
- International `international-channel-discovery.yml`: dispatched a guarded recovery attempt after previous attempts had failed.
- IPTV maintenance: dispatched recovery; run **50558296850** completed successfully.
- International stream health: already had a successful required run.
- EPG refresh and Xtream check: deferred until 06:45 Asia/Dhaka.

The watchdog respected its daily guard and recovery limits. The recovery runs had completed by 06:20 Bangladesh time; no active writer remained in the inspected run list.

## IPTV-Playlist.m3u

**PASS — fresh discovery completed and published.**

- Run: [50553583905](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50553583905)
- Trigger: `workflow_dispatch`, initiated by watchdog recovery.
- Bangladesh start: 05:25:47.
- Actual jobs: `daily_guard` PASS; `discover` PASS.
- Discovery sources: 44 independent country, regional, language and curated feeds. Supplemental feeds were treated as candidate indexes; channel identity/country was independently checked.
- Eligibility: Bangladesh all genres; India/Pakistan only allowed Music, Movies and genuine Entertainment categories.
- New Channels staged: **76**.
- New Backups staged: **131**.
- Rejected/held candidates: **81,483**.
- Final validation at 05:30:56: **PASS**.
- Malformed new EXTINF/URL pairs: 0.
- Duplicate new stream URL occurrences: 0.
- New candidates outside New Channels/New Backups or approved Review holds: 0.
- Out-of-scope/prohibited Indian rows remaining in discovery queues: 0.
- Discovery queue rows with non-local/broken logos: 0.
- New Backup identity/duplicate-primary issues: 0.
- New candidates with country metadata requiring manual review: 2.
- New candidates lacking authentic local logos: 96; left blank, no substitute artwork.
- Manual-review candidates retained: 96.

The job's owner-protection check reported 2,036 protected URL occurrences, row order, group assignments and primary channel numbers preserved. The workflow ran its permanent-group normalization step; its final protection and group-order checks passed. No automatic promotion from either discovery queue occurred.

Commit: [0c4f03059](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/0c4f03059)

Detailed report: [reports/iptv-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md)

## International-Playlist.m3u

**FAIL — discovery did not execute; no additions were published.**

Two guarded manual recovery attempts were observed:

1. [Run 50556860583](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50556860583), approximately 06:00 Bangladesh time.
2. [Run 50558300072](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50558300072), approximately 06:15 Bangladesh time.

For the latest run 50558300072:
- `daily_guard`: PASS.
- `policy_tests`: FAIL.
- `discover`: SKIPPED.
- Stream probing, final discovery validation and commit: not executed.

Exact failing test:
`test_current_iptv_new_backups_all_match_a_represented_primary`

File:
`tests/test_discovery_run_validation.py`, line 1547.

Failure:
`New Backups row lacks a represented identity: Movies Now + (1080p)`.

The same regression failed in both International recovery attempts. This is an existing IPTV New Backups baseline/identity issue caught by the International workflow's shared preflight tests; it is not evidence that an International candidate passed discovery.

The validator also reported these International playlist policy/queue blockers:
- Fashion TV in group `Fashion TV`.
- Adult Channel in group `Adult`.
- AMC Europe Romania in group `International`.

The current discovery instructions apply to new candidates and explicitly prohibit broad cleanup or reclassification of existing entries. These rows were not removed or rewritten. The preflight validator needs to distinguish protected pre-existing rows from rows introduced by the current discovery run, while continuing to reject any newly discovered Fashion TV, Adult, or non-Movie/Music row.

- Eligible candidates evaluated by the current discovery job: **0** (discover skipped).
- New Channels added: **0**.
- New Backups added: **0**.
- New candidate rejection counts: unavailable; discovery never ran.
- International permanent group-order test: skipped in the latest failed run; no publication gate was reached.
- Commit: **none**.

Last previously published International discovery report (19 December) is not a substitute for today's fresh discovery:
[reports/international-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md)

## Other recovery jobs

- IPTV maintenance run [50558296850](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50558296850): `daily_guard` PASS; `maintain` PASS; dashboard recovery skipped.
- International stream-health recovery [50556864258](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50556864258): completed successfully.
- No active writer was present in the inspected 06:20 Bangladesh-time run history.

## Blockers and next safe action

1. Correct the shared preflight validator so protected pre-existing queue rows are not misclassified as additions from the current run. Preserve strict new-candidate policy checks.
2. Resolve or explicitly quarantine the existing orphan IPTV New Backups identity `Movies Now + (1080p)` through a separately authorized, targeted maintenance change; do not silently alter it during discovery.
3. Rerun International only through the existing guarded watchdog path after the test baseline is corrected and the shared writer lock is clear.
4. Reconfirm International discover, probe, final validation, exact permanent group-order gate and commit before declaring paired success.
5. Continue reporting missing native schedule events separately. Do not claim cron delivery is fixed.

No International discovery additions are justified by today's failed run. The IPTV discovery additions are published; International remains incomplete.
