# Update Report

_Last generated: **2026-11-30 15:16 UTC**_

Source playlist SHA-256: **cf34e33725b72a40c9bce08fa58d0de96df5d810ff6bed21647581fe9f5b617a**

| Metric | Current |
|---|---:|
| Streams | **1919** |
| Active Channel Identities | **1230** |
| Active Primary Streams | **1230** |
| Bangladesh | **74** |
| India | **361** |
| Backup Stream Entries | **636** |
| IPTV Local Logos | **96.7%** |
| IPTV EPG Programme Coverage | **44%** |
| IPTV EPG Mapping | **48.4%** |
| Stream Health Tested | **1919** |
| Stream Health Failures | **131** |
| Persistent Failures | **3** |
| Near-Duplicate URL Families | **9** |
| Audit findings (review warnings included) | **75** |
| Pre-Publish Gate | **PASS** |
| Pre-Publish Gate Generated | **2026-11-30T15:15:34+00:00** |

## Quality Controls 
- Duplicate stream URLs: **0**
- Metadata conflicts (canonical primary scope): **0**
- Same-name / different-ID collisions (canonical primary scope): **4**
- Cross-queue metadata identity variants: **0**
- Cross-queue same-name / different-ID collisions: **17**
- Duplicate primary identities: **0**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **0**
- Logo exceptions: **63**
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
- EPG IDs audited: **1230**
- Mapped: **595 (48.4%)**
- Current/future programme coverage: **536/1230 (43.6%)**
- No mapping: **635**
- EPG metric scope: **IPTV-Playlist.m3u published-guide row (verified against both current playlist inventories)**
- Programme coverage and freshness are measured from the published XMLTV; technical validation checks data integrity, not upstream licensing.

## Freshness
| Report | Last generated | Input freshness |
|---|---|---|
| Playlist audit | **2026-11-30T15:15:33.301913+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-11-30T15:11:22+00:00** | **CURRENT** |
| Stream health | **2026-11-30T15:16:34+00:00** | **CURRENT** |
| Pre-publish gate | **2026-11-30T15:15:34+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1919 → 1919**
- Latest health failures: **133 → 131**

Historical records are retained in reports/maintenance-history.json.
