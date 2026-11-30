# IPTV Maintenance Report

_Generated: **2026-11-30 00:19 UTC**_

Source playlist SHA-256: **a1ba366fd962cc8dfcae4f582938bc7c0632fa21f4a8e5006ee918dfd6f103d7**

| Item | Result |
|---|---:|
| Current playlist streams | **1380** |
| Active channel identities | **782** |
| Backup stream entries | **503** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **2** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **145** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **6** |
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
