# IPTV Maintenance Report

_Generated: **2026-11-30 04:51 UTC**_

Source playlist SHA-256: **205f19f761f89a29f1455385f4fa445f021d30e89ac906ea6a59cb3b2330cdaa**

| Item | Result |
|---|---:|
| Current playlist streams | **1419** |
| Active channel identities | **817** |
| Backup stream entries | **507** |
| EPG IDs audited | **PENDING — guide not current** |
| Logo exceptions | **2** |
| EPG mapping | **PENDING — guide not current** |
| EPG programme coverage | **PENDING** |
| Health failures | **120** |
| Persistent health failures | **3** |
| Audit findings (review warnings included) | **8** |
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
