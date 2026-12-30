# Update Report

_Last generated: **2026-12-30 00:19 UTC**_

Source playlist SHA-256: **18b4d7a36abc4c288e9388055ffa5b68e62622a589418733bd2561737a7d8ce8**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1562** |
| Active Channel Identities | **911** |
| Active Primary Streams | **911** |
| Bangladesh | **62** |
| India | **350** |
| Backup Stream Entries | **467** |
| IPTV Local Logos | **100.0%** |
| IPTV EPG Programme Coverage | **PENDING** |
| IPTV EPG Mapping | **PENDING** |
| Stream Health Tested | **1562** |
| Stream Health Failures | **216** |
| Persistent Failures | **106** |
| Near-Duplicate URL Families | **5** |
| Audit findings (review warnings included) | **16** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-30T00:18:24+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **0**
- Cross-queue metadata identity variants: **4**
- Cross-queue same-name / different-ID collisions: **10**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **0**
- Logo exceptions: **0**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **16**
- Signed/tokenized URLs: **6**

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
| Playlist audit | **2026-12-30T00:18:23.180093+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-29T09:55:40+00:00** | **PENDING — guide missing or freshness not PASS** |
| Stream health | **2026-12-30T00:19:17+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-30T00:18:24+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1562 → 1562**
- Latest health failures: **202 → 216**

Historical records are retained in reports/maintenance-history.json.
