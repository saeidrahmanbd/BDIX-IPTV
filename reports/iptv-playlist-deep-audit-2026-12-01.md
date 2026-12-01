# IPTV Playlist Deep Audit — 2026-12-01

## Snapshot

- Playlist: `IPTV-Playlist.m3u`
- Before repair blob: `b2c8445b85662c6f64cc027aa6f182bf33c5b227`
- After repair blob: `bf7917fd0f30d43443976cb01c27e9e173e99822`
- Entries: **1,745**
- Groups in use: **13**
- Group registry: **15** canonical categories; New Channels and New Backups are currently empty.
- Stream URL inventory: **unchanged** (1,745 URLs; no duplicate URL occurrences)

## Structural validation after repair

| Check | Result |
|---|---:|
| Malformed EXTINF / missing URL pairs | **0** |
| Duplicate stream URLs | **0** |
| Duplicate primary channel identities | **0** |
| Duplicate primary channel numbers | **0** |
| Primary entries missing channel numbers | **0** |
| Backup entries missing channel numbers | **0** |
| Numbered Review / discovery-queue entries | **0** |
| Missing tvg-id | **0** |
| Missing tvg-name | **0** |
| Missing channel-id mirror | **0** |
| Group block order | **Canonical** |

The Review queue contains **91** entries and is intentionally non-numbered. Backup remains a separate alternate-stream group. No stream was removed, replaced, or rewritten.

## Repairs applied

- Corrected Sananda TV's misassigned Animal Planet ID using the repository's prior identity/EPG ledger (`custom.sananda-tv`).
- Removed the known contaminated Sananda logo reference rather than reusing it.
- Moved the ambiguous Sananda TV News variant to Review to avoid a primary identity collision.
- Added missing `channel-id` mirrors only where a trusted `tvg-id` already existed.
- Corrected Malabar Channel's identity mirror and exact `IN` / `mal` metadata.
- Repaired the orphan RTV backup's identity from the exact Bangladesh primary record.
- Filled 11 missing primary channel numbers using vacant legacy numbers; existing positive primary numbers were preserved.
- Filled five missing Backup channel numbers from exact matching primary identities.
- Removed channel numbers from Review entries.
- Moved two India-origin Peace TV backup rows to Review under the Indian Religious exclusion policy.
- Restored canonical group-block order after queue reclassification.

## Remaining evidence-based work

These are not silent publication failures; they are unresolved metadata or manual-review items.

| Item | Count | Treatment |
|---|---:|---|
| Active rows missing local logos | **20** | No generic, placeholder, or unrelated artwork assigned |
| Review rows missing logos | **1** | Retained for manual review |
| Active rows missing country | **36** | Left blank where exact origin evidence is insufficient |
| Backup rows missing country | **6** | Left blank where exact identity evidence is insufficient |
| `tvg-language="und"` rows | **99** | Retained where no exact-ID language evidence is available |
| Orphan Backup rows | **19 rows / 13 identities** | Protected; no automatic promotion without exact channel/URL migration approval |

The 19 orphan Backup rows include possible candidates and ambiguous cases (including same-name/different-ID cases and an audio/radio service). They should not be bulk-promoted based only on a missing primary match. Existing repository policy requires exact identity and stream-specific approval for protected Backup migrations.

### Missing-logo groups

- Indian Bangla: 1
- Indian Entertainment: 2
- International: 6
- Kids: 1
- Religious: 2
- Sports: 8
- Review: 1

### Undetermined language distribution

- Indian Bangla: 1
- Indian Music: 3
- Indian Entertainment: 2
- International: 43
- Documentary & Wildlife: 2
- Kids: 1
- Religious: 5
- Sports: 40
- Backup: 2

## Stale audit reports

The previous published audit and pre-publish reports describe a **1,923-entry** playlist and a different source hash. They predate the user's latest removals and must not be treated as validation of this 1,745-entry snapshot.

## Playback and compatibility

This audit validates M3U structure and metadata consistency; it does **not** claim that live playback was retested. IPTV `tvg-*` attributes are de-facto player conventions rather than one universally enforced formal standard, so player-specific behavior still needs testing in the target apps.
