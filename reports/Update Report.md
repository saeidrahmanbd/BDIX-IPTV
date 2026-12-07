# Update Report

_Last generated: **2026-12-07 00:29 UTC**_

Source playlist SHA-256: **125be757f0fbb3879ec506a3a03c38dbef33948d0181dedca47bc94ba57fed78**

## Playlist Definitions
- **IPTV-Playlist.m3u — Master Playlist:** primarily Bangladeshi, Indian, Pakistani, sports and selected international channels. Religious, kids and documentary channels are complementary categories.
- **International-Playlist.m3u — International Playlist:** contains every channel in the Master Playlist, plus additional eligible channels from multiple countries worldwide and an Adult category exclusive to this playlist. It is the expanded superset; its additional entries follow the International Playlist's country- and genre-specific eligibility rules. Adult channels are not included in the Master Playlist.

| Metric | Current |
|---|---:|
| Streams | **1613** |
| Active Channel Identities | **981** |
| Active Primary Streams | **981** |
| Bangladesh | **67** |
| India | **340** |
| Backup Stream Entries | **481** |
| IPTV Local Logos | **STALE** |
| IPTV EPG Programme Coverage | **48%** |
| IPTV EPG Mapping | **53.1%** |
| Stream Health Tested | **1613** |
| Stream Health Failures | **140** |
| Persistent Failures | **14** |
| Near-Duplicate URL Families | **10** |
| Audit findings (review warnings included) | **STALE / UNKNOWN** |
| Pre-Publish Gate | **STALE / UNKNOWN** |
| Pre-Publish Gate Generated | **2026-12-06T17:14:22+00:00** |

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
- Alphabetical ordering issues: **STALE / UNKNOWN (last saved: 15)**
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
- EPG IDs audited: **981**
- Mapped: **521 (53.1%)**
- Current/future programme coverage: **466/981 (47.5%)**
- No mapping: **460**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-12-06T17:14:21.761472+00:00** | **STALE** |
| EPG coverage / two-playlist inventory | **2026-12-07T00:29:19+00:00** | **CURRENT** |
| Stream health | **2026-12-06T17:15:25+00:00** | **CURRENT** |
| Pre-publish gate | **2026-12-06T17:14:22+00:00** | **STALE** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1613 → 1613**
- Latest health failures: **149 → 140**

Historical records are retained in reports/maintenance-history.json.
