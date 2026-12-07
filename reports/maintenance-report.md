# IPTV Maintenance Report

_Generated: **2026-12-07 00:39 UTC**_

Source playlist SHA-256: **125be757f0fbb3879ec506a3a03c38dbef33948d0181dedca47bc94ba57fed78**

| Item | Result |
|---|---:|
| Current playlist streams | **1613** |
| Active channel identities | **981** |
| Backup stream entries | **481** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **4** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **138** |
| Persistent health failures | **22** |
| Audit findings (review warnings included) | **20** |
| Pre-publish gate | **BLOCK** |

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
