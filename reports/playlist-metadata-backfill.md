# Cross-Playlist Metadata Backfill

Generated: **2026-12-26T14:42:18+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **1be043c2896605559c256a4ad35f45f4bb4fc6d2687678a8331fe70b5bd39a4f**
- International-Playlist.m3u SHA-256: **f285f1e7d5a2dd6821bdcc4c16421251e352fa35cfd91199a99af3f4f4e74113**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | unchanged (2147491fb87f...) | 1be043c2896605559c256a4ad35f45f4bb4fc6d2687678a8331fe70b5bd39a4f |
| International-Playlist.m3u | 83 | 9 | 75 | 63 | 0 | 0 | 2 | 341 | unchanged (9aca132089b1...) | f285f1e7d5a2dd6821bdcc4c16421251e352fa35cfd91199a99af3f4f4e74113 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

