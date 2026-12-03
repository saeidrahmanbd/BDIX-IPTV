# IPTV Maintenance Report

_Generated: **2026-12-03 07:34 UTC**_

Source playlist SHA-256: **abd6e8002c6e5335a6df5302526fbfc5c05a77a3d72f9104c14ab99c6bc02cab**

| Item | Result |
|---|---:|
| Current playlist streams | **1620** |
| Active channel identities | **995** |
| Backup stream entries | **485** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **1** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **195** |
| Persistent health failures | **12** |
| Audit findings (review warnings included) | **2** |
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
