# Cross-Playlist Metadata Backfill

Generated: **2026-12-16T05:22:31+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **ccc3227a8acd6400d7147842c58d53850de17b5e49f21f15ec659581db4abc64**
- International-Playlist.m3u SHA-256: **d28a232e9aca2e49e19ae76eee16b28e3b8547d3bf08c3f70fc5ceff35c7e025**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 3 | 0 | 3 | 3 | 0 | 0 | 0 | 34 | unchanged (807bb341d9e7...) | ccc3227a8acd6400d7147842c58d53850de17b5e49f21f15ec659581db4abc64 |
| International-Playlist.m3u | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 313 | unchanged (efe7e5ca08b0...) | d28a232e9aca2e49e19ae76eee16b28e3b8547d3bf08c3f70fc5ceff35c7e025 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

