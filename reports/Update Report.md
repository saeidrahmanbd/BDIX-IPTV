# Update Report

_Last generated: **2026-12-19 07:51 UTC**_

Source playlist SHA-256: **8bca9ef2e5e6d7867261132223a71810507f3686f119d59fdfd5dc80756c5fd7**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **2132** |
| Active Channel Identities | **986** |
| Active Primary Streams | **986** |
| Bangladesh | **66** |
| India | **353** |
| Backup Stream Entries | **454** |
| IPTV Local Logos | **STALE** |
| IPTV EPG Programme Coverage | **49%** |
| IPTV EPG Mapping | **53.7%** |
| Stream Health Tested | **2132** |
| Stream Health Failures | **607** |
| Persistent Failures | **80** |
| Near-Duplicate URL Families | **9** |
| Audit findings (review warnings included) | **STALE / UNKNOWN** |
| Pre-Publish Gate | **STALE / UNKNOWN** |
| Pre-Publish Gate Generated | **2026-12-19T05:13:16+00:00** |

## Quality Controls (STALE / UNKNOWN — saved audit values shown for reference)
- Duplicate stream URLs: **STALE / UNKNOWN (last saved: 0)**
- Metadata conflicts (canonical primary scope): **STALE / UNKNOWN (last saved: 0)**
- Same-name / different-ID collisions (canonical primary scope): **STALE / UNKNOWN (last saved: 2)**
- Cross-queue metadata identity variants: **29**
- Cross-queue same-name / different-ID collisions: **63**
- Duplicate primary identities: **STALE / UNKNOWN (last saved: 0)**
- Primary channel-number collisions: **STALE / UNKNOWN (last saved: 0)**
- Primary entries missing channel numbers: **STALE / UNKNOWN (last saved: 0)**
- Logo exceptions: **STALE / UNKNOWN (last saved: 3)**
- Malformed EXTINF entries: **STALE / UNKNOWN (last saved: 0)**
- Category block-order issues: **STALE / UNKNOWN (last saved: 0)**
- Alphabetical ordering issues: **STALE / UNKNOWN (last saved: 8)**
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
- EPG IDs audited: **986**
- Mapped: **529 (53.7%)**
- Current/future programme coverage: **482/986 (48.9%)**
- No mapping: **457**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-19T05:13:14.514159+00:00** | **STALE** |
| EPG coverage / two-playlist inventory | **2026-12-19T07:51:37+00:00** | **CURRENT** |
| Stream health | **2026-12-19T05:15:41+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-19T05:13:16+00:00** | **STALE** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **2132 → 2132**
- Latest health failures: **595 → 607**

Historical records are retained in reports/maintenance-history.json.
