# Update Report

_Last generated: **2026-12-03 04:04 UTC**_

Source playlist SHA-256: **182e180eee6feb9ed4d2787a74611c7b0f995cf8f64ef66c0e7e9d43b20949c4**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1622** |
| Active Channel Identities | **988** |
| Active Primary Streams | **991** |
| Bangladesh | **71** |
| India | **346** |
| Backup Stream Entries | **490** |
| IPTV Local Logos | **99.4%** |
| IPTV EPG Programme Coverage | **PENDING** |
| IPTV EPG Mapping | **PENDING** |
| Stream Health Tested | **1622** |
| Stream Health Failures | **148** |
| Persistent Failures | **12** |
| Near-Duplicate URL Families | **8** |
| Audit findings (review warnings included) | **47** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-03T04:02:47+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **1**
- Same-name / different-ID collisions (canonical primary scope): **2**
- Cross-queue metadata identity variants: **2**
- Cross-queue same-name / different-ID collisions: **13**
- Duplicate primary identities: **3**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **22**
- Logo exceptions: **9**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **12**
- Signed/tokenized URLs: **10**

## Safety & Automation
- Stream health is non-destructive and keeps per-URL failure history.
- Backup streams are never automatically deleted because of health failures.
- `Backup` stores alternate streams; `Review`, `New Channels`, and `New Backups` are review-only queues and are excluded from Xtream.
- Pre-publish gate status: **PASS**
- Canonical channel identity index: reports/channel-identity-index.json

## Counting Scope
- **Active Channel Identities / Active Primary Streams** count only canonical playlist groups.
- `Backup`, `Review`, `New Channels`, and `New Backups` are excluded from the active-primary count.
- EPG identity/programme coverage is reported only when the published XMLTV is valid, current, and its freshness report is PASS.
- **Backup Stream Entries** count playlist rows, not independent CDN/origin infrastructures. Backup independence is reviewed separately.

## EPG
- EPG IDs audited: **PENDING — guide not current**
- Mapped: **PENDING — no current validated guide**
- Current/future programme coverage: **PENDING — no current validated guide**
- No mapping: **PENDING — guide not current**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (awaiting a valid, fresh published guide)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-03T04:02:46.684333+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-03T03:50:17+00:00** | **PENDING — guide missing or freshness not PASS** |
| Stream health | **2026-12-03T04:04:02+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-03T04:02:47+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1622 → 1622**
- Latest health failures: **153 → 148**

Historical records are retained in reports/maintenance-history.json.
