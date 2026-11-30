# IPTV Maintenance Report

_Generated: **2026-11-30 06:31 UTC**_

Source playlist SHA-256: **b387e27fe5bd3a1d67a4a7057d26e7c6f80d7489ff6cc1ffdf6a12ed22373d93**

| Item | Result |
|---|---:|
| Current playlist streams | **1464** |
| Active channel identities | **859** |
| Backup stream entries | **510** |
| EPG IDs audited | **859** |
| Logo exceptions | **STALE / UNKNOWN** |
| EPG mapping | **54.6%** |
| EPG programme coverage | **48%** |
| Health failures | **STALE** |
| Persistent health failures | **STALE** |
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
