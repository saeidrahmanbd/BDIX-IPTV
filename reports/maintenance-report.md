# IPTV Maintenance Report

_Generated: **2026-11-30 14:31 UTC**_

Source playlist SHA-256: **cd5028e025df220ccec4ecc37a7dff3b8233a9f70984c4044bc3cc0d13c93607**

| Item | Result |
|---|---:|
| Current playlist streams | **1919** |
| Active channel identities | **1230** |
| Backup stream entries | **636** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **63** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **133** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **75** |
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
