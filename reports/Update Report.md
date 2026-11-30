# Update Report

_Last generated: **2026-11-30 09:17 UTC**_

Source playlist SHA-256: **202a78d1e810ae3d88aa189518cb51d5f03459f0af63c2c9875532fb22e2b5a7**

| Metric | Current |
|---|---:|
| Streams | **1922** |
| Active Channel Identities | **1212** |
| Active Primary Streams | **1260** |
| Bangladesh | **73** |
| India | **364** |
| Backup Stream Entries | **612** |
| IPTV Local Logos | **95.8%** |
| IPTV EPG Programme Coverage | **PENDING** |
| IPTV EPG Mapping | **PENDING** |
| Stream Health Tested | **1922** |
| Stream Health Failures | **123** |
| Persistent Failures | **3** |
| Near-Duplicate URL Families | **12** |
| Audit findings (review warnings included) | **503** |
| Pre-Publish Gate | **BLOCK** |
| Pre-Publish Gate Generated | **2026-11-30T09:16:46+00:00** |

## Quality Controls 
- Duplicate stream URLs: **3**
- Metadata conflicts (canonical primary scope): **13**
- Same-name / different-ID collisions (canonical primary scope): **56**
- Cross-queue metadata identity variants: **18**
- Cross-queue same-name / different-ID collisions: **94**
- Duplicate primary identities: **15**
- Primary channel-number collisions: **0**
- Primary entries missing channel numbers: **375**
- Logo exceptions: **81**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Alphabetical ordering issues: **16**
- Signed/tokenized URLs: **14**

## Safety & Automation
- Stream health is non-destructive and keeps per-URL failure history.
- Backup streams are never automatically deleted because of health failures.
- `Backup` stores alternate streams; `Review`, `New Channels`, and `New Backups` are review-only queues and are excluded from Xtream.
- Pre-publish gate status: **BLOCK**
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
| Playlist audit | **2026-11-30T09:16:46.073931+00:00** | **CURRENT** |
| EPG coverage / two-playlist inventory | **2026-11-30T06:31:28+00:00** | **PENDING — guide missing or freshness not PASS** |
| Stream health | **2026-11-30T09:17:43+00:00** | **CURRENT** |
| Pre-publish gate | **2026-11-30T09:16:46+00:00** | **CURRENT** |

## Maintenance History
- Recent records displayed: **30** (latest 30 entries; the stored history is retained separately)
- Latest entries change: **1464 → 1922**
- Latest health failures: **128 → 123**

Historical records are retained in reports/maintenance-history.json.
