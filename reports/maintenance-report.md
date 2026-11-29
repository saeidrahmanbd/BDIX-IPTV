# IPTV Maintenance Report

_Generated: **2026-11-29 13:32 UTC**_

Source playlist SHA-256: **6b2c59026ddd038358936ceb8e9b9b892c3d42d57d5bba9997179fde64444071**

| Item | Result |
|---|---:|
| Current playlist streams | **1379** |
| Active channel identities | **780** |
| Backup stream entries | **489** |
| EPG IDs audited | **780** |
| Logo exceptions | **7** |
| EPG mapping | **58.1%** |
| EPG programme coverage | **51%** |
| Health failures | **92** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **29** |
| Pre-publish gate | **BLOCK** |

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
