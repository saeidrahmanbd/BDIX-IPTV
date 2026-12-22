# Update Report

_Last generated: **2026-12-22 04:26 UTC**_

Source playlist SHA-256: **38f7f33424d1d3e35d1bf2b3527772edef0f88a437bb90867ab92abd9ca4d672**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1598** |
| Active Channel Identities | **984** |
| Active Primary Streams | **986** |
| Bangladesh | **67** |
| India | **363** |
| Backup Stream Entries | **469** |
| IPTV Local Logos | **100.0%** |
| IPTV EPG Programme Coverage | **PENDING** |
| IPTV EPG Mapping | **PENDING** |
| Stream Health Tested | **1598** |
| Stream Health Failures | **189** |
| Persistent Failures | **93** |
| Near-Duplicate URL Families | **6** |
| Audit findings (review warnings included) | **22** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-22T04:25:25+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **1**
- Same-name / different-ID collisions (canonical primary scope): **0**
- Cross-queue metadata identity variants: **3**
- Cross-queue same-name / different-ID collisions: **4**
- Duplicate primary identities: **2**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **0**
- Logo exceptions: **1**
- Malformed EXTINF entries: **1**
- Category block-order issues: **0**
- Alphabetical ordering issues: **17**
- Signed/tokenized URLs: **9**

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
| Playlist audit | **2026-12-22T04:25:24.495052+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-22T04:03:36+00:00** | **PENDING — guide missing or freshness not PASS** |
| Stream health | **2026-12-22T04:26:12+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-22T04:25:25+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1590 → 1599**
- Latest health failures: **185 → 189**

Historical records are retained in reports/maintenance-history.json.
