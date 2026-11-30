# IPTV Maintenance Report

_Generated: **2026-11-30 16:52 UTC**_

Source playlist SHA-256: **079e414829fccf384895b91051f79c3bd93af3d66b151b69492dbaf85238d078**

| Item | Result |
|---|---:|
| Current playlist streams | **1919** |
| Active channel identities | **1230** |
| Backup stream entries | **636** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **56** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **180** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **69** |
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
