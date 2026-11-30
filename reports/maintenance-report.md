# IPTV Maintenance Report

_Generated: **2026-11-30 13:27 UTC**_

Source playlist SHA-256: **4e54170bbb425fb480ef8df6e4b2295196e1a7a3ba417b205d5be0ad4bc1b75a**

| Item | Result |
|---|---:|
| Current playlist streams | **1922** |
| Active channel identities | **1229** |
| Backup stream entries | **640** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **65** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **134** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **79** |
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
