# Update Report

_Last generated: **2026-12-17 08:44 UTC**_

Source playlist SHA-256: **da4781221807e142bfc7653a52d2851b6b398fef7e4f9160c5fea1130555fa74**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1705** |
| Active Channel Identities | **1011** |
| Active Primary Streams | **1011** |
| Bangladesh | **69** |
| India | **355** |
| Backup Stream Entries | **473** |
| IPTV Local Logos | **99.9%** |
| IPTV EPG Programme Coverage | **49%** |
| IPTV EPG Mapping | **53.4%** |
| Stream Health Tested | **1705** |
| Stream Health Failures | **293** |
| Persistent Failures | **75** |
| Near-Duplicate URL Families | **8** |
| Audit findings (review warnings included) | **24** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-12-17T08:42:29+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **2**
- Cross-queue metadata identity variants: **0**
- Cross-queue same-name / different-ID collisions: **14**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **17**
- Logo exceptions: **2**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **5**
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
- EPG IDs audited: **1011**
- Mapped: **540 (53.4%)**
- Current/future programme coverage: **492/1011 (48.7%)**
- No mapping: **471**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-17T08:42:28.751853+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-12-17T08:14:36+00:00** | **CURRENT** |
| Stream health | **2026-12-17T08:44:11+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-17T08:42:29+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1705 → 1705**
- Latest health failures: **246 → 293**

Historical records are retained in reports/maintenance-history.json.
