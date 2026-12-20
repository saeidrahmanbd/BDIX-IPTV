# Cross-Playlist Metadata Backfill

Generated: **2026-12-20T03:41:01+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **c6cc24598e4500147d6738f358594ca335d71805bb50cda19c428e021cd6fedd**
- International-Playlist.m3u SHA-256: **7f4771f3b158f9c151e9e657d6924807b955fa497c79530f82532e923264262d**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (4d3a99af3f2f...) | c6cc24598e4500147d6738f358594ca335d71805bb50cda19c428e021cd6fedd |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 296 | unchanged (9e2e554ea38c...) | 7f4771f3b158f9c151e9e657d6924807b955fa497c79530f82532e923264262d |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

