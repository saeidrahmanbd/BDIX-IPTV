# BDIX-IPTV Operational Wiki

The root [README](../README.md) is the project overview. This page records the current multi-country playlist policies and automation boundaries.

## Maintained playlists

- [IPTV-Playlist.m3u](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u) — the **Master Playlist**, primarily focused on Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- [International-Playlist.m3u](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u) — the **International Playlist**, containing every channel in the Master Playlist plus additional eligible channels from multiple countries worldwide. It is the expanded superset of the Master Playlist and includes an **Adult** category that is exclusive to this playlist. Adult channels must never be added to the Master Playlist.

## Automation permissions

### IPTV-Playlist.m3u — owner-curated and manually checked

The owner remains responsible for the final channel selection and manual review. Automation may only perform the following maintenance:

- Correct channel names, IDs, country/language metadata and other metadata when supported by reliable evidence.
- Repair missing or invalid logo references using verified, authentic repository-local assets under `/logos/`; never invent or substitute unrelated logos.
- Improve EPG identity mappings and report schedule gaps. The dedicated EPG workflow owns XMLTV generation/publication.
- Discover eligible Bangladesh/India channels and alternate streams into the manual `New Channels` and `New Backups` queues. These queues remain for owner approval; candidates are not automatically promoted.
- Streamable new candidates may remain in those queues when country/language/name metadata or an authentic local logo is unresolved. These are warning-only manual-review items and must not stop discovery or block other valid candidates. Never invent metadata or use a placeholder logo.
- Routine maintenance preserves existing `group-title`, `tvg-chno`, category placement and relative order. The only migration exceptions are exact, owner-approved rules in `restore_protected_review.py`: promote a verified orphan Backup channel to its evidenced primary group, or move an alternate feed to Backup when the same identity remains primary. New discoveries stay in `New Channels` / `New Backups` and are never promoted automatically.
- Probe streams and identify broken, blocked, restricted, fragile or inconclusive endpoints for owner review. Blocking/access restrictions are diagnostic only and never authorize deletion or URL replacement.

Automation must not make channel-selection decisions for the owner:

- Never delete an existing channel/stream row or automatically retire a channel after failed probes.
- Never replace an existing stream URL or make unapproved group changes. Only exact owner-approved Backup migrations and duplicate-feed moves declared in `restore_protected_review.py` are permitted; Review and discovery queues remain protected, and New Channels / New Backups are never promoted automatically.
- A stream failure, authentication block, geo-restriction, rate limit or transient network problem is diagnostic information—not authorization to delete or silently replace the stream.
- Do not alter `Adult` entries or guess country/genre metadata when evidence is ambiguous.

Metadata/logo repairs are allowed without changing stream URLs. Existing group assignments, channel numbers and row order are preserved except for the exact owner-approved migrations above. New discovery entries are permitted only in the manual New Channels/New Backups queues. Stream blocking/health results for this playlist are advisory and never trigger deletion or URL replacement; the three-day retirement rule applies only to International-Playlist.m3u.

### International-Playlist.m3u — automation-controlled

Daily automation manages the International playlist end to end:

- Maintain channel metadata, authentic local logos and correct country/genre grouping. EPG mappings are maintained only for the Master IPTV playlist.
- A missing authentic local logo is warning-only for discovery: retain an otherwise eligible, stream-verified candidate in its prescribed destination with `tvg-logo` omitted. Never invent, substitute or attach an unverified logo; report the artwork gap for later repair.
- Probe all stream entries and retain a consecutive Bangladesh-calendar-day failure history.
- On the first definitive failure, move the stream to `Review`. Remove it only after **three consecutive Bangladesh calendar days** of definitive failure.
- A missed calendar day restarts the failure streak. Inconclusive results—including authentication, rate-limit and geo-restriction responses—do not count as definitive failures and cannot authorize deletion.
- Re-test `Review` entries. A working entry that still satisfies the regional/genre policy must be restored to its correct primary group. When that channel identity already has a primary stream, place the recovered alternate in `Backup`. Keep failed, ambiguous or policy-ineligible entries in `Review`.
- A dedicated country group requires at least **five unique primary channel identities**. Backup alternates and Review rows do not count. Bangladesh and India retain their established fixed groups; Pakistan and every other country-specific group follow the five-identity threshold. Below the threshold, eligible rows stay in `International`.
- Reorganize and validate the playlist under the current regional policy while preserving protected `Adult`, `Review`, `New Channels` and `New Backups` rules.

A single failed probe, an inconclusive response or a runner-wide reachability incident must never cause stream removal. The health batch safety gate must block publication when results indicate a global network anomaly.

## Current channel eligibility

| Origin / collection | IPTV-Playlist.m3u | International-Playlist.m3u |
|---|---|---|
| Bangladesh | Eligible; owner-curated | Dedicated Movies/Music and clearly identified Adult channels are eligible for new discoveries; Adult goes only into the exclusive Adult group, and existing curated entries are preserved |
| India | In IPTV-Playlist.m3u, News, Kids, Education, Knowledge, Business/Finance and all Religious channels are prohibited. Sports remain eligible. | The six IPTV-specific Indian exclusions do not apply to International-Playlist.m3u; dedicated Movies/Music and clearly identified Adult channels are eligible under its separate rules. |
| Pakistan | Supported only where explicitly accepted by the main playlist's manual curation | Dedicated Movies/Music and clearly identified Adult channels are eligible; Adult goes only into the exclusive Adult group |
| Other countries | Existing owner-curated entries remain subject to manual selection | Dedicated Movie/Music channels and clearly identified Adult channels are eligible; Adult goes only into the exclusive Adult group |

The Master Playlist's source scope for new discovery is Bangladesh and India; its New Channels/New Backups queues exist for manual owner review. The International Playlist must retain all Master Playlist channels while adding eligible extra channels discovered under its own policy. The International Playlist also contains the Adult category; clearly identified Adult channels may be discovered directly into that category and are exclusive to this playlist. They must never be copied into IPTV-Playlist.m3u. Other new channels must be dedicated Movie/Music services worldwide. Existing Fashion TV entries are preserved as a legacy exception, not accepted as a new discovery genre.

## Grouping and Review rules

- The International country-group threshold is five **unique primary identities**, not five stream URLs. Backup and Review entries are excluded from the count.
- Working and policy-eligible International Review entries are migrated automatically: to the correct primary group for a new identity, or to Backup when a primary identity already exists.
- Failed, ambiguous or policy-ineligible International entries stay in Review; only definitive failures on three consecutive Bangladesh calendar dates are removed.
- Main-playlist Review, Backup, New Channels and New Backups remain under owner control and are never automatically promoted or removed.
- `Review`, `New Channels` and `New Backups` are excluded from Xtream. Adult entries remain protected and are exclusive to International-Playlist.m3u.

## Metadata, logos and EPG

Keep channel IDs, names, logo paths, country, language, group, channel number and displayed name consistent. Do not invent channel IDs or assign a logo merely because a filename looks similar. Published playlists use repository-local logo files under `/logos/`; only verified identity matches are accepted.

The IPTV-only EPG mapping registry is `reports/epg-channel-mapping.csv`. The EPG refresh workflow audits only `IPTV-Playlist.m3u` and publishes the public guide to `epg/epg.xml` only after source, freshness and quality checks pass. International-only channel IDs never contribute to EPG coverage. The last-known-good guide is protected from empty, stale or degraded publication. Adult-group rows are excluded from the public mapping report.

## Daily automation schedule

All times below are Bangladesh time (`Asia/Dhaka`). GitHub Actions cron expressions are stored in UTC (Bangladesh is UTC+6).

| Bangladesh time | Workflow | UTC cron | Scope |
|---|---|---|---|
| 05:00 | IPTV New Channel Discovery | `0 23 * * *` (previous UTC day) | Discover eligible Bangladesh/India candidates into the owner-review queues |
| 05:10 | International Channel Discovery | `10 23 * * *` (previous UTC day) | Discover and organize eligible International playlist channels |
| 05:25 | Playlist Logo Repair and Localization | `25 23 * * *` (previous UTC day) | Repair authentic repository-local logos for both playlists |
| 05:35 | International Stream Health | `35 23 * * *` (previous UTC day) | Probe International streams, recover Review entries and enforce the three-day failure policy |
| 05:50 | IPTV Playlist Update | `50 23 * * *` (previous UTC day) | Owner-safe IPTV metadata/report maintenance and policy-based International maintenance |
| 06:10 | Refresh IPTV EPG | `10 0 * * *` | Audit IPTV master mappings and regenerate, validate and publish XMLTV for IPTV-Playlist.m3u only |
| 06:30 | Xtream health check | `30 0 * * *` | Check the configured Xtream gateway and related deployment health |

### Recovery checkpoints

The Discovery Schedule Watchdog checks for missing or failed daily work at 05:15, 05:30, 05:45, 06:00, 06:15, 06:30, 06:45, 06:55, 07:15, 08:15, 09:15 and 10:15 Bangladesh time. It dispatches only work that its daily guard identifies as missing or failed. It also rechecks after completion events from the production workflows. These are recovery checks, not extra scheduled full maintenance runs when the required work has already succeeded.

The International Stream Health workflow also listens for completion of `IPTV Playlist Update` as a secondary recovery trigger. The EPG workflow listens for maintenance completion and relevant playlist, mapping or EPG-code changes so that it can rebuild after upstream changes. Per-day guards and concurrency controls prevent duplicate daily work.

GitHub scheduled Actions are best-effort and may start late. A configured cron time or a successful wrapper/guard job is not proof that the substantive job completed. Verify the actual production job, its conclusion, and the freshness/source fingerprints of its output reports.

## Operations and reports

Reports are generated snapshots, not live status pages. Check the generation timestamp and source fingerprint before relying on them.

- [IPTV playlist audit](../reports/iptv-playlist-audit.md)
- [International stream health](../reports/international-stream-health.md)
- [Stream health](../reports/stream-health.md)
- [Backup independence](../reports/backup-independence-audit.md)
- [Maintenance report](../reports/maintenance-report.md)
- [Update report](../reports/Update%20Report.md)
- [Stream risk review](../reports/stream-risk-review.md)
- [Project dashboard](../assets/dashboard.svg)

For an EPG gap, verify both the channel identity and whether a usable matching schedule source exists. A correctly formatted channel ID does not prove that programme data is available.

## Related documentation

- [Multi-country IPTV playlist guide](PLAYLISTS.md)
- [Download Center](DOWNLOADS.md)
- [Playlist Studio guide](PLAYLIST-STUDIO.md)
- [Xtream Gateway](../xtream/README.md)
- [Playlist Automation Policy](PLAYLIST-AUTOMATION-POLICY.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

Report broken streams, incorrect metadata or missing logos via [GitHub Issues](https://github.com/saeidrahmanbd/BDIX-IPTV/issues). Never include credentials, private tokens or private provider URLs in public issues.
