# IPTV Playlist Structure Audit — 2026-11-30

## Scope

Live `main` snapshot after PRs #431–#433. This audit covers playlist structure and metadata presence. Stream playback was not retested.

- Source playlist Git blob SHA: `670a2266a29fe7c903a3fe64278512c8d69a8100`
- Total entries: **1,922**
- Active primary entries: **1,229**
- Backup alternatives: **640**
- Review queue entries: **53** (excluded from Xtream view)
- Empty discovery queues: New Channels and New Backups
- Required group order: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → International → Documentary & Wildlife → Kids → Religious → Sports → Backup → Review

## Structural validation

| Check | Result |
|---|---:|
| Duplicate stream URLs | **0** |
| Duplicate primary channel IDs | **0** |
| Duplicate primary channel numbers | **0** |
| Orphan Backup identities | **0** |
| Malformed EXTINF entries | **0** |
| Missing primary channel IDs | **0** |
| Missing primary languages | **0** |
| Missing primary channel numbers | **0** |
| Invalid `tvg-country="UK"` values | **0** |
| Stream URL set changed in repairs | **No** |

All logo references remain repository-hosted assets. No stream URL was added, removed, or rewritten by the metadata/structure repairs.

## Primary metadata completeness

| Group | Primary entries | Missing country | Missing local logo |
|---|---:|---:|---:|
| Bangladesh | 73 | 0 | 0 |
| Indian Bangla | 37 | 0 | 1 |
| Indian Movies | 75 | 0 | 3 |
| Indian Music | 70 | 0 | 2 |
| Indian Entertainment | 179 | 0 | 1 |
| Pakistani | 34 | 0 | 1 |
| International | 312 | 40 | 23 |
| Documentary & Wildlife | 59 | 2 | 1 |
| Kids | 38 | 0 | 1 |
| Religious | 55 | 2 | 7 |
| Sports | 297 | 37 | 21 |
| **Total** | **1,229** | **81** | **61** |

Missing country values remain blank where exact-ID or explicit identity evidence is insufficient or ambiguous. Missing logos are listed in `docs/logo-unresolved-20261130.csv`; no placeholder or unrelated artwork was assigned.

## Repairs included

- Applied 22 additional verified country identity aliases, including the exact DAZN 3 catalogue match and recorded their evidence in the country reconciliation ledger.
- Restored 11 Indian Kids channels to the Kids group, consistent with the current curated-playlist policy; kept the duplicate Disney Channel feed in Backup.
- Kept Indian Religious channels in Review under the current exclusion policy.
- Fixed the duplicate primary channel number by assigning ACE TV Sports channel number 1261.
- Normalized the MyTime Movie Network Brazil and Setanta Sports 2 alternate streams to their existing primary identities.
- Promoted the verified ESPN 2 Argentina feed to Sports with its Argentina identity, Spanish language and channel number 1262.
- Normalized the four `tvg-country="UK"` values to ISO alpha-2 `GB`.
- Restored canonical group blocks and natural alphabetical ordering.

## Validation

GitHub Test Suite and Website SEO validation passed on the final repair PRs. This report does not claim live stream playback validation.
