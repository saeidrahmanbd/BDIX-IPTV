# Update Report

_Last generated: **2026-12-01 12:27 UTC**_

Source playlist SHA-256: **713e1f1f04105f336386f6c495ad1ca0438633d581a4ba182d5b0b26c2a85c18**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1618** |
| Active Channel Identities | **1010** |
| Active Primary Streams | **1010** |
| Bangladesh | **67** |
| India | **342** |
| Backup Stream Entries | **513** |
| IPTV Local Logos | **99.4%** |
| IPTV EPG Programme Coverage | **45%** |
| IPTV EPG Mapping | **50.5%** |
| Stream Health Tested | **1618** |
| Stream Health Failures | **142** |
| Persistent Failures | **5** |
| Near-Duplicate URL Families | **8** |
| Audit findings (review warnings included) | **24** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-01T12:26:05+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **1**
- Cross-queue metadata identity variants: **2**
- Cross-queue same-name / different-ID collisions: **14**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **0**
- Logo exceptions: **9**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **15**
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
- EPG IDs audited: **1010**
- Mapped: **510 (50.5%)**
- Current/future programme coverage: **459/1010 (45.4%)**
- No mapping: **500**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-01T12:26:04.203015+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-01T12:24:25+00:00** | **CURRENT** |
| Stream health | **2026-12-01T12:27:15+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-01T12:26:05+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1612 → 1618**
- Latest health failures: **144 → 142**

Historical records are retained in reports/maintenance-history.json.
