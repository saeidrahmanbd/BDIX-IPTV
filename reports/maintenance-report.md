# IPTV Maintenance Report

_Generated: **2026-12-01 12:24 UTC**_

Source playlist SHA-256: **713e1f1f04105f336386f6c495ad1ca0438633d581a4ba182d5b0b26c2a85c18**

| Item | Result |
|---|---:|
| Current playlist streams | **1618** |
| Active channel identities | **1010** |
| Backup stream entries | **513** |
| EPG IDs audited | **1010** |
| Logo exceptions | **STALE / UNKNOWN** |
| EPG mapping | **50.5%** |
| EPG programme coverage | **45%** |
| Health failures | **STALE** |
| Persistent health failures | **STALE** |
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
