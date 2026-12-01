# IPTV Maintenance Report

_Generated: **2026-12-01 02:34 UTC**_

Source playlist SHA-256: **577644fcd1507230887302d431724161186b854c4161875aaeeb76927ebba144**

| Item | Result |
|---|---:|
| Current playlist streams | **1923** |
| Active channel identities | **1230** |
| Backup stream entries | **636** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **19** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **213** |
| Persistent health failures | **6** |
| Audit findings (review warnings included) | **32** |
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
