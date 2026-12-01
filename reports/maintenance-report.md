# IPTV Maintenance Report

_Generated: **2026-12-01 05:21 UTC**_

Source playlist SHA-256: **968b26263993d28490331133a6f0a87fa120cc7777ec9d015a19150a80e09bde**

| Item | Result |
|---|---:|
| Current playlist streams | **1743** |
| Active channel identities | **1157** |
| Backup stream entries | **495** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **19** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **141** |
| Persistent health failures | **5** |
| Audit findings (review warnings included) | **38** |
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
