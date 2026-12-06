# Master Audit — IPTV-Playlist.m3u

**Audit date:** 2026-12-06 (Bangladesh time)  
**Scope:** Current main branch after PR #548, #549 and #550, plus the proposed non-destructive identity repairs in PR #551. Playlist blob SHA on this branch: `449cf2682dffe906b98705d5e945f19350ca1737`.  
**Playlist:** [IPTV-Playlist.m3u](../IPTV-Playlist.m3u)

## Snapshot after proposed PR #551 repairs

| Measure | Result |
|---|---:|
| Total playlist entries | 1,613 |
| Primary entries | 981 |
| Backup entries | 481 |
| Review entries | 151 |
| Total protected queue entries | 632 |
| Primary entries missing channel numbers | 0 |
| Protected queue entries incorrectly numbered | 0 |
| Duplicate primary `tvg-id` values | 0 |
| Exact duplicate stream URLs | 0 |
| Primary entries missing a local-logo reference | 9 |
| Primary entries with `tvg-language=und` | 47 |
| Backup entries without an exact primary `tvg-id` match | 0 |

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
| Backup | 481 |
| Review | 151 |

The existing group-block order matches the configured IPTV playlist order. The New Channels and New Backups queues are currently empty and therefore do not appear as populated blocks.

## Repairs applied in PR #548/#549 and proposed in PR #551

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

No stream URL was changed and no playlist row was deleted. All promoted, demoted and reviewed feeds remain present. Moved the HTTP-only Matribhumi TV variant to Review because its host and path match the HTTPS primary and differ only by scheme. The distinct JagoBD Backup stream remains.

- Moved eleven unverified or metadata-conflicting Backup rows to Review: Amar Bangla, Discovery, G Series Drama, Matribhumi TV, Sony Entertainment, ESPN 4/5/6 with US/English identity metadata, DD Assam with Hindi metadata against the Assamese primary, ESPN 3 with US country metadata against the International primary, and Rongeen TV with Hindi metadata against the Bengali primary. All original stream URLs and metadata were preserved.
- Normalized the Backup `tvg-id` values for Channel S, Peace TV Urdu and Star Plus to match their exact primary identities.
- The Backup group now has zero entries without an exact primary `tvg-id` match. No playlist row was deleted and no stream URL was changed.

## Current owner eligibility criteria

This audit uses the latest owner criteria, not older repository policy text: Bangladesh channels are broadly eligible; Indian Bangla channels must be Bengali-language and not news; Indian Movies, Indian Music and Indian Entertainment accept Indian languages; Pakistani primary channels are music, movies and entertainment; prominent Sports, Documentaries and Kids channels are eligible; International is for notable news, movies and music, with all Fashion channels allowed; Religious is Islamic-only; diaspora channels are allowed regardless of country. Backup is for alternatives to existing identities, and Review holds uncertain/unclassified streams.

PR #550 is merged. The policy document, discovery code and regression tests now align with the current owner criteria: eligible Indian Kids/Sports and Documentaries, South Asian diaspora, Fashion and approved International-news exceptions are allowed; Religious requires positive Islamic identity evidence; education, business, agriculture and knowledge-only categories remain excluded. The manifest audit now triggers on playlist changes, and third-stage verification follows a successful first-stage audit.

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

The eight previously flagged same-name/different-ID Backup identities have been resolved conservatively. Channel S, Peace TV Urdu and Star Plus had only suffix-level ID differences; their Backup IDs were normalized to the exact primary IDs. Amar Bangla, Discovery, G Series Drama, Matribhumi TV and Sony Entertainment were moved to Review because their country, language, ID or endpoint evidence did not establish an exact alternate identity. Three additional ESPN 4/5/6 Backup rows using `ESPN.us` with US/English metadata were moved to Review because their corresponding primaries are INT/Spanish. Three more Backup rows with country/language conflicts were moved to Review: DD Assam (Hindi versus Assamese), ESPN 3 (US versus INT) and Rongeen TV (Hindi versus Bengali).

The Backup group now contains 481 rows and every Backup `tvg-id` matches a primary identity exactly. The eleven moved rows remain preserved in Review; no stream URL was changed or deleted. The seven earlier unpaired Backup identities and Salam Bangla remain in Review pending their separate verification.


## Stream duplicate verification

The existing third-stage report at [reports/iptv-duplicate-third-stage.json](iptv-duplicate-third-stage.json) checked 53 flagged stream entries and recorded 37 pair comparisons: 33 strong duplicate-evidence pairs, 2 possible-overlap pairs and 2 with no sampled overlap. It was generated against an older playlist blob and is historical, not verified for this branch snapshot. The first-stage manifest audit run #6 (GitHub run `47646009291`) is currently in progress against the post-PR #550 main snapshot; third-stage verification is configured to run after it succeeds. The playlist changes in PR #551 will trigger another fresh audit after merge.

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

The EPG workflow has run #2364 (GitHub run `47644410281`) in progress and #2366 (`47646098819`) pending; intervening runs #2361–#2363 and #2365 were cancelled. No successful XMLTV publication for the current playlist snapshot has been verified. Playlist Logo Repair and Localization runs #1801–#1805 are pending; none has completed. The nine missing local logos therefore remain unresolved.

## Outstanding work

1. Complete source-verified localization for the nine missing logos; runs #1801–#1805 are queued/pending and need a successful final result.
2. Verify manifest audit run #6 and its subsequent third-stage report. Only then decide whether any remaining Backup streams are redundant; preserve primary rows and valid provider URLs.
3. Regenerate the older `reports/iptv-playlist-audit.md` from the current playlist snapshot.
4. Verify successful EPG publication after run #2364/#2366; no current XMLTV publication has yet been confirmed.
5. Continue source-aware review of the 345 HTTP endpoints and the single token-parameter URL. Preserve provider-specific `#EXTHTTP` headers and do not replace working URLs based solely on transport scheme, geo-blocking or transient failures.

## Safety boundary

This audit includes the explicitly owner-approved migrations and non-destructive metadata/queue-number repairs described above. Existing stream URLs were preserved, and no Backup or Review row was deleted.
