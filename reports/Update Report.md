# Update Report

_Last generated: **2026-12-07 07:16 UTC**_

Source playlist SHA-256: **9b12ce17d7078d7da1bccbce3d1d3ca5d6928a7b2ac8871eeec0f1c3edfa14e5**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1626** |
| Active Channel Identities | **997** |
| Active Primary Streams | **997** |
| Bangladesh | **69** |
| India | **343** |
| Backup Stream Entries | **486** |
| IPTV Local Logos | **STALE** |
| IPTV EPG Programme Coverage | **47%** |
| IPTV EPG Mapping | **52.6%** |
| Stream Health Tested | **STALE** |
| Stream Health Failures | **STALE** |
| Persistent Failures | **STALE** |
| Near-Duplicate URL Families | **STALE / UNKNOWN** |
| Audit findings (review warnings included) | **STALE / UNKNOWN** |
| Pre-Publish Gate | **STALE / UNKNOWN** |
| Pre-Publish Gate Generated | **2026-12-07T05:04:11+00:00** |

## Quality Controls (STALE / UNKNOWN — saved audit values shown for reference)
- Duplicate stream URLs: **STALE / UNKNOWN (last saved: 1)**
- Metadata conflicts (canonical primary scope): **STALE / UNKNOWN (last saved: 0)**
- Same-name / different-ID collisions (canonical primary scope): **STALE / UNKNOWN (last saved: 0)**
- Cross-queue metadata identity variants: **1**
- Cross-queue same-name / different-ID collisions: **20**
- Duplicate primary identities: **STALE / UNKNOWN (last saved: 0)**
- Primary channel-number collisions: **STALE / UNKNOWN (last saved: 0)**
- Primary entries missing channel numbers: **STALE / UNKNOWN (last saved: 0)**
- Logo exceptions: **STALE / UNKNOWN (last saved: 4)**
- Malformed EXTINF entries: **STALE / UNKNOWN (last saved: 0)**
- Category block-order issues: **STALE / UNKNOWN (last saved: 0)**
- Alphabetical ordering issues: **STALE / UNKNOWN (last saved: 19)**
- Signed/tokenized URLs: **STALE / UNKNOWN (last saved: 9)**

## Safety & Automation
- Stream health is non-destructive and keeps per-URL failure history.
- Backup streams are never automatically deleted because of health failures.
- `Backup` stores alternate streams; `Review`, `New Channels`, and `New Backups` are review-only queues and are excluded from Xtream.
- Pre-publish gate status: **STALE / UNKNOWN**
- Canonical channel identity index: reports/channel-identity-index.json

## Counting Scope
- **Active Channel Identities / Active Primary Streams** count only canonical playlist groups.
- `Backup`, `Review`, `New Channels`, and `New Backups` are excluded from the active-primary count.
- EPG identity/programme coverage is reported only when the published XMLTV is valid, current, and its freshness report is PASS.
- **Backup Stream Entries** count playlist rows, not independent CDN/origin infrastructures. Backup independence is reviewed separately.

## EPG
- EPG IDs audited: **997**
- Mapped: **524 (52.6%)**
- Current/future programme coverage: **470/997 (47.1%)**
- No mapping: **473**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-07T05:04:10.290497+00:00** | **STALE** |
| EPG coverage / two-playlist inventory | **2026-12-07T07:10:39+00:00** | **CURRENT** |
| Stream health | **2026-12-07T05:05:20+00:00** | **STALE** |
| Pre-publish gate | **2026-12-07T05:04:11+00:00** | **STALE** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1613 → 1623**
- Latest health failures: **138 → 145**

Historical records are retained in reports/maintenance-history.json.
