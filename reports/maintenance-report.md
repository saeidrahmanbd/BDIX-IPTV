# IPTV Maintenance Report

_Generated: **2026-11-29 14:56 UTC**_

Source playlist SHA-256: **8f7f36f48818cd6f7607b3d13647a12e46081c4e55730950057892d124ef8ec5**

| Item | Result |
|---|---:|
| Current playlist streams | **1379** |
| Active channel identities | **782** |
| Backup stream entries | **503** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **5** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **92** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **9** |
| Pre-publish gate | **PASS** |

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
