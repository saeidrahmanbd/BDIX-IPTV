# IPTV Maintenance Report

_Generated: **2026-11-30 15:11 UTC**_

Source playlist SHA-256: **cf34e33725b72a40c9bce08fa58d0de96df5d810ff6bed21647581fe9f5b617a**

| Item | Result |
|---|---:|
| Current playlist streams | **1919** |
| Active channel identities | **1230** |
| Backup stream entries | **636** |
| EPG IDs audited | **1230** |
| Logo exceptions | **STALE / UNKNOWN** |
| EPG mapping | **48.4%** |
| EPG programme coverage | **44%** |
| Health failures | **133** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **STALE / UNKNOWN** |
| Pre-publish gate | **STALE / UNKNOWN** |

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
