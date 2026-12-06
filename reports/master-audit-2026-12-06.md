# Master Audit — IPTV-Playlist.m3u

**Audit date:** 2026-12-06 (Bangladesh time)  
**Scope:** Current main-branch playlist snapshot after the non-destructive repairs in PR #548 and PR #549 (merged). Current playlist blob SHA: `85ae4763e1a03c300606dc88f4744bc7e59ae976`.  
**Playlist:** [IPTV-Playlist.m3u](../IPTV-Playlist.m3u)

## Snapshot after PR #549 repairs

| Measure | Result |
|---|---:|
| Total playlist entries | 1,613 |
| Primary entries | 981 |
| Backup entries | 492 |
| Review entries | 140 |
| Total protected queue entries | 632 |
| Primary entries missing channel numbers | 0 |
| Protected queue entries incorrectly numbered | 0 |
| Duplicate primary `tvg-id` values | 0 |
| Exact duplicate stream URLs | 0 |
| Primary entries missing a local-logo reference | 9 |
| Primary entries with `tvg-language=und` | 47 |
| Backup entries without an exact primary `tvg-id` match | 8 |

## Group distribution

| Group | Entries |
|---|---:|
| Bangladesh | 67 |
| Indian Bangla | 34 |
| Indian Movies | 73 |
| Indian Music | 64 |
| Indian Entertainment | 169 |
| Pakistani | 17 |
| Sports | 197 |
| International | 185 |
| Documentaries | 60 |
| Kids | 62 |
| Religious | 53 |
| Backup | 492 |
| Review | 140 |

The existing group-block order matches the configured IPTV playlist order. The New Channels and New Backups queues are currently empty and therefore do not appear as populated blocks.

## Repairs applied in PR #548 and PR #549

- Filled 12 blank primary `tvg-chno` values by assigning numbers after the existing maximum.
- Preserved all 968 previously assigned primary numbers, row order, group membership and stream URLs.
- Removed channel numbers from seven Backup/Review queue rows.
- Corrected the one `channel-id` / `tvg-id` mismatch on RK TV by aligning `channel-id` with its existing `RKTV.in` value.
- Corrected the regression test so it enforces the documented owner-preserving numbering policy rather than demanding a global renumbering.
- Applied seven exact owner-approved Backup-to-primary migrations: Channel S, Desh Bangla TV, Peace TV English, Peace TV Urdu, SA TV, Sport 1 and Sport 2.
- Moved the exact, owner-approved DD Yadagiri and G TV backup routes into Review.
- Moved the five previous primary feeds for Channel S, Desh Bangla TV, Peace TV English, Peace TV Urdu and SA TV into Backup, retaining one primary feed per identity.
- Assigned new primary numbers 996–1002 to the seven promoted streams. Existing numbers on retained primary rows were not changed.
- Moved seven unpaired Backup rows into Review: two beIN SPORTS alternatives, Channel 24, Choppertown, Radio Norba TV, Sananda TV and TVM3. Their streams remain preserved for verification rather than being published as unmatched Backup identities.
- Moved Salam Bangla from Religious to Review because its Islamic programming could not be confirmed from a reliable source; it can be promoted back if verified.

No stream URL was changed and no playlist row was deleted. All promoted, demoted and reviewed feeds remain present. Matribhumi TV has an HTTP Backup entry whose host and path match the HTTPS primary and differ only by scheme. Treat it as a likely transport duplicate; keep it for review rather than counting it as a distinct verified alternative.

## Current owner eligibility criteria

This audit uses the latest owner criteria, not older repository policy text: Bangladesh channels are broadly eligible; Indian Bangla channels must be Bengali-language and not news; Indian Movies, Indian Music and Indian Entertainment accept Indian languages; Pakistani primary channels are music, movies and entertainment; prominent Sports, Documentaries and Kids channels are eligible; International is for notable news, movies and music, with all Fashion channels allowed; Religious is Islamic-only; diaspora channels are allowed regardless of country. Backup is for alternatives to existing identities, and Review holds uncertain/unclassified streams.

PR #550 updates `docs/PLAYLIST-AUTOMATION-POLICY.md`, the discovery eligibility code and regression tests to match the current owner criteria. It removes stale Indian Kids/Sports exclusions, allows eligible Documentaries and diaspora channels, permits Fashion and approved International-news exceptions, and requires positive Islamic identity evidence for Religious. It also adds automatic first-stage manifest auditing on playlist changes and runs third-stage verification after a successful first-stage audit. These changes are awaiting CI and merge.

## Metadata and logo findings

All 981 primary entries have `tvg-id`, `tvg-name`, `channel-id`, `tvg-country`, `tvg-language`, `tvg-chno` and `group-title` values.

Nine primary rows still lack a logo reference:

- RK TV
- Heritage+
- History Hunters
- History2
- Untold Stories of the E.R.
- Xplore
- LooLoo Kids TV
- Mattel Jr.
- Al-Ataba Al-Alawiya Quran TV

Forty-seven primary rows use `tvg-language=und`. These values are retained where a reliable language source is not established; they must not be guessed. The nine missing logo assets remain unresolved until an authentic image can be verified and stored locally. Placeholder artwork and remote logo URLs are not acceptable repairs.

Additional primary metadata checks:

- `tvg-name` and the displayed channel name match on all 981 primary rows.
- No remaining primary `channel-id` / `tvg-id` mismatches after the RK TV correction.
- No duplicate primary channel IDs or duplicate exact stream URLs.
- No obvious resolution/codec suffix clutter was found in display names; the one `4K Travel` match is part of the channel name, not a resolution tag.

## Backup identity review

Eight Backup rows do not have an exact `tvg-id` match in the primary groups, but all eight have a same-name primary: Amar Bangla, Channel S, Discovery, G Series Drama, Matribhumi TV, Peace TV Urdu, Sony Entertainment and Star Plus. They remain in Backup as possible alternate feeds pending exact identity/region verification. There are now **zero Backup rows without any primary identity match** by normalized name or channel ID.

The seven previously unpaired Backup identities (beIN SPORTS ×2, Channel 24, Choppertown, Radio Norba TV, Sananda TV and TVM3) were moved to Review, not deleted. Their eligibility and stream status can be checked before any promotion. Salam Bangla was also moved from Religious to Review pending confirmation that its programming is Islamic.

## Stream duplicate verification

The existing third-stage report at [reports/iptv-duplicate-third-stage.json](iptv-duplicate-third-stage.json) checked 53 flagged stream entries. It was generated against playlist blob `0b109552b7d788fda646bb560d102d6cf5cee290`, while the current playlist is `85ae4763e1a03c300606dc88f4744bc7e59ae976`; it is therefore historical, not verified for the current snapshot. The first-stage manifest report is also stale (blob `b535e900...`). PR #550 adds sequential automatic reruns so the first-stage report refreshes before third-stage verification.

- 37 pair comparisons were recorded.
- 33 pairs had strong duplicate evidence from matching segment fingerprints or identical manifest bytes.
- 2 pairs showed possible overlap but insufficient evidence.
- 2 pairs had no sampled overlap; that does not prove independent programming.

These results do not imply 33 channels should be deleted. The rows are protected Backup alternatives, and no stream URLs were changed. The first/second/third-stage reports should be used together before any future owner-approved backup cleanup.

## Transport and URL-risk review

| Measure | Result |
|---|---:|
| HTTPS stream URLs | 1,268 |
| HTTP stream URLs | 345 |
| Unique hosts serving HTTP URLs | 128 |
| HTTP entries using IP-literal hosts | 217 |
| Unique IP-literal HTTP hosts | 79 |
| URLs with a query parameter named `token` | 1 |
| Exact duplicate stream URLs | 0 |

The current snapshot has 345 HTTP endpoints (not the 374 counted in an earlier audit). HTTP is not automatically a defect: some providers publish only HTTP endpoints, and changing schemes or hosts without a provider-side check can break working streams. No URL was upgraded, rewritten or removed.

Fifty-one URLs match a broad Xtream-like path shape, but that pattern alone does not prove that a username/password is embedded. They remain flagged for source-aware review rather than being treated as confirmed credentials. One URL (Colors Bangla Cinema) contains a query parameter named `token`; its value is deliberately not reproduced in this report. Review its provider authorization and exposure before any rotation or URL change.

## Xtream and protected queues

The Xtream worker explicitly excludes `Review`, `New Channels` and `New Backups` (and the legacy `Not Playing` alias). The playlist leaves all 632 protected queue entries unnumbered.

## EPG status

The latest available combined EPG coverage report was generated at **2026-12-06 06:11 UTC** and audits both maintained playlists, not this IPTV playlist alone. It reports 1,013 of 2,644 active IDs mapped (38.3%) and 871 with usable current/future schedules (32.9%). Those figures are a historical combined baseline, not a current IPTV-only coverage result.

The main-playlist update run #2142 completed successfully on commit `e12b2cf`. EPG run #2358 and successor #2359 were cancelled; #2360 remains pending. Older EPG run #2353 (commit `b08bf98`) is still in progress at XMLTV regeneration/publication. The post-PR #549 EPG run #47644249069 was cancelled. No successful EPG publication for the current playlist snapshot has been verified. Logo-localization run #1800 (GitHub run #47644249169) is pending with no completed result. Do not treat XMLTV publication or logo localization as complete.

## Outstanding work

1. Complete source-verified localization for the nine missing logos.
2. Resolve the eight same-name/different-ID Backup variants individually. Three additional ESPN 4/5/6 Backup rows use US/English identity metadata while their corresponding primaries are INT/Spanish; keep these under review until exact identity is verified. Do not delete valid provider URLs.
3. Regenerate the older `reports/iptv-playlist-audit.md` from the current playlist.
4. After PR #550 merges, verify the fresh manifest-fingerprint and third-stage reports against the current playlist blob; only then consider cleanup of confirmed redundant Backup alternatives.
5. Re-run EPG publication and logo localization, then verify the published XMLTV and local assets.
6. Continue treating provider access failures, geo-blocking, authentication errors and transient HTTP failures as diagnostics—not permission to replace or remove valid URLs.

## Safety boundary

This audit includes the explicitly owner-approved migrations and non-destructive metadata/queue-number repairs described above. Existing stream URLs were preserved, and no Backup or Review row was deleted.
