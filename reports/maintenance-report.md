# IPTV Maintenance Report

_Generated: **2026-12-01 06:19 UTC**_

Source playlist SHA-256: **09e5874b41616866169011c784f7b4e76c7557f95f2c736a3551e2a5b5482c84**

| Item | Result |
|---|---:|
| Current playlist streams | **1743** |
| Active channel identities | **1153** |
| Backup stream entries | **495** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **19** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **93** |
| Persistent health failures | **5** |
| Audit findings (review warnings included) | **35** |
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
