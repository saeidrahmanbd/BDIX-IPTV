# GitHub Actions Schedule Delivery Investigation — 11 December 2026

## Current cron configuration

The repository's scheduled workflows have valid UTC cron expressions with Bangladesh-time comments:

| Workflow | Configured UTC cron | Intended Bangladesh time |
|---|---|---|
| IPTV New Channel Discovery | `8 23 * * *` | 05:08 |
| International Channel Discovery | `18 23 * * *` | 05:18 |
| IPTV Playlist Update | `48 23 * * *` | 05:48 |
| Refresh IPTV EPG | `8 0 * * *` | 06:08 |
| Discovery Schedule Watchdog | 12 staggered checkpoints | 05:24–10:24 |

The cron expressions are not malformed. The watchdog also has `workflow_dispatch` and a daily guard that checks actual production jobs, not wrapper conclusions.

## Actual schedule events observed on 11 December

The GitHub Actions API shows that the primary schedule events eventually arrived, but many arrived much later than their intended morning checkpoints.

| Workflow | Scheduled event run | Bangladesh start time | Actual production result |
|---|---|---:|---|
| IPTV New Channel Discovery | [#48778199217](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48778199217) | 17:59 | Discovery, probing, validation and queue commit completed |
| International Channel Discovery | [#48778670329](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48778670329) | 18:02 | Discovery and probing ran; final queue-preservation validator blocked publication |
| International Stream Health | [#48781052061](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48781052061) | 18:18 | Actual stream probing, three-day policy, report and commit completed |
| IPTV Playlist Update | [#48781542185](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48781542185) | 18:21 | Full maintenance job completed |
| Refresh IPTV EPG | [#48807788626](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48807788626) | 20:56 | Refresh wrapper completed, but actual refresh was skipped because a newer queued revision superseded it |
| Discovery Schedule Watchdog | [#48818482963](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/48818482963) | 21:52 | Watchdog recovery check completed |

The morning audit's earlier "missing" checkpoints were accurate at its 08:33 cutoff. Later GitHub schedule events did arrive. The correct full-day diagnosis is **severely delayed schedule delivery**, not permanent absence of all schedule events.

## Root causes separated

1. **GitHub schedule delivery:** events can be delayed or dropped by GitHub's best-effort scheduler. The current cron expressions are valid; changing them to evening times would hide the delay and break the intended Bangladesh morning schedule.
2. **International discovery:** its scheduled job genuinely ran, but publication failed because the validator found a New Channels identity collision and orphan New Backups candidates. The validator should remain strict; the writer-side identity classification is repaired in this branch.
3. **EPG refresh:** the scheduled wrapper was green but the actual refresh job skipped as superseded. A prior guarded recovery had already published the guide, so this is not a failed publication, but the scheduled run itself did not regenerate XMLTV.
4. **Recovery:** the watchdog's schedule checkpoints and the two independent ChatGPT scheduled checks remain the recovery layer. They must continue to inspect actual writer/probe/publish steps and never count guard-only or skipped runs as completed production work.

## Decision

No cron time was shifted. There is no repository-side setting that can force GitHub's scheduler to deliver every event on time. The existing watchdog and independent scheduled checks are the safe compensation mechanism. The branch's controlled merge markers will trigger the post-repair discovery and maintenance verification runs without launching duplicate writers.
