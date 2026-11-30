# IPTV Maintenance Report

_Generated: **2026-11-30 09:17 UTC**_

Source playlist SHA-256: **202a78d1e810ae3d88aa189518cb51d5f03459f0af63c2c9875532fb22e2b5a7**

| Item | Result |
|---|---:|
| Current playlist streams | **1922** |
| Active channel identities | **1212** |
| Backup stream entries | **612** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **81** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **123** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **503** |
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
