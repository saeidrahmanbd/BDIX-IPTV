# IPTV Maintenance Report

_Generated: **2026-12-17 08:14 UTC**_

Source playlist SHA-256: **da4781221807e142bfc7653a52d2851b6b398fef7e4f9160c5fea1130555fa74**

| Item | Result |
|---|---:|
| Current playlist streams | **1705** |
| Active channel identities | **1011** |
| Backup stream entries | **473** |
| EPG IDs audited | **1011** |
| Logo exceptions | **STALE / UNKNOWN** |
| EPG mapping | **53.4%** |
| EPG programme coverage | **49%** |
| Health failures | **246** |
| Persistent health failures | **75** |
| Audit findings (review warnings included) | **STALE / UNKNOWN** |
| Pre-publish gate | **STALE / UNKNOWN** |

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels; religious, kids and documentary channels are complementary.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; adult channels are not included in the Master Playlist and additional entries follow the International Playlist's country- and genre-specific eligibility rules.

## Audit metric scope
- Audit findings combine blocking defects with non-blocking review warnings, including preserved row-order/category-order and channel-number sequence observations.
- The Pre-Publish Gate is the authoritative hard-safety-blocker decision; PASS means no hard blockers were detected for this source revision.

## Protection
- Duplicate stream URLs are blocking.
- Primary streams are protected from silent removal.
- Backup streams are never deleted because of health failures.
- Review, New Channels and New Backups remain hidden review queues.
- Backup counts do not imply independent CDN/origin redundancy.
- Report freshness is checked against current source hashes or the current two-playlist inventory; mismatched metrics are labelled stale instead of shown as current.
