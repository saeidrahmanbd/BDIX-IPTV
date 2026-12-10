# Update Report

_Last generated: **2026-12-10 06:05 UTC**_

Source playlist SHA-256: **86b97c587650db576460b3afc53ad946925f6c3403330e5d14e0c8edc7798e67**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1636** |
| Active Channel Identities | **979** |
| Active Primary Streams | **979** |
| Bangladesh | **67** |
| India | **346** |
| Backup Stream Entries | **455** |
| IPTV Local Logos | **99.9%** |
| IPTV EPG Programme Coverage | **48%** |
| IPTV EPG Mapping | **52.9%** |
| Stream Health Tested | **1636** |
| Stream Health Failures | **249** |
| Persistent Failures | **18** |
| Near-Duplicate URL Families | **9** |
| Audit findings (review warnings included) | **25** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-10T06:03:14+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **5**
- Cross-queue metadata identity variants: **0**
- Cross-queue same-name / different-ID collisions: **16**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **12**
- Logo exceptions: **1**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **12**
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
- EPG IDs audited: **978**
- Mapped: **517 (52.9%)**
- Current/future programme coverage: **468/978 (47.9%)**
- No mapping: **461**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-10T06:03:13.677676+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-10T05:21:06+00:00** | **CURRENT** |
| Stream health | **2026-12-10T06:04:48+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-10T06:03:14+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1646 → 1636**
- Latest health failures: **200 → 249**

Historical records are retained in reports/maintenance-history.json.
