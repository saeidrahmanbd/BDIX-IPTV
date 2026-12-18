# Update Report

_Last generated: **2026-12-18 14:40 UTC**_

Source playlist SHA-256: **58b900cf32d1267e590bfe83425809f636bcd1ea209b8503fb01f01509f662b4**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **2087** |
| Active Channel Identities | **999** |
| Active Primary Streams | **999** |
| Bangladesh | **66** |
| India | **355** |
| Backup Stream Entries | **456** |
| IPTV Local Logos | **81.4%** |
| IPTV EPG Programme Coverage | **PENDING** |
| IPTV EPG Mapping | **PENDING** |
| Stream Health Tested | **2087** |
| Stream Health Failures | **586** |
| Persistent Failures | **77** |
| Near-Duplicate URL Families | **9** |
| Audit findings (review warnings included) | **258** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-18T14:37:06+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **2**
- Cross-queue metadata identity variants: **24**
- Cross-queue same-name / different-ID collisions: **52**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **0**
- Logo exceptions: **250**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **8**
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
| Playlist audit | **2026-12-18T14:37:04.812249+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-18T13:24:32+00:00** | **PENDING — guide missing or freshness not PASS** |
| Stream health | **2026-12-18T14:39:58+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-18T14:37:06+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1700 → 2087**
- Latest health failures: **252 → 586**

Historical records are retained in reports/maintenance-history.json.
