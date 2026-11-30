# IPTV Maintenance Report

_Generated: **2026-11-30 10:30 UTC**_

Source playlist SHA-256: **392bafb35fc61617cdcb934be5e1b7825247cdb813cb1795ff98f5bc2cbdc861**

| Item | Result |
|---|---:|
| Current playlist streams | **1922** |
| Active channel identities | **1230** |
| Backup stream entries | **642** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **67** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **132** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **78** |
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
