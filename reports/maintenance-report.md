# IPTV Maintenance Report

_Generated: **2026-12-15 06:04 UTC**_

Source playlist SHA-256: **b52ff868271aa1133a801d33fb71ca8f99a6a818e0209c43a0ac041a3491d600**

| Item | Result |
|---|---:|
| Current playlist streams | **1667** |
| Active channel identities | **991** |
| Backup stream entries | **440** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **2** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **218** |
| Persistent health failures | **70** |
| Audit findings (review warnings included) | **6** |
| Pre-publish gate | **PASS** |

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
