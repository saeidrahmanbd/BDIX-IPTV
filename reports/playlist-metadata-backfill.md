# Cross-Playlist Metadata Backfill

Generated: **2026-12-21T09:44:45+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **e712ee671e6050c913edf9fdb18a3aa50c33d5ff238df856e3c8c935e45fad45**
- International-Playlist.m3u SHA-256: **3b91739a3f1aa4b5cef9e4ba45ee5b255820ba78bb893346e3965e5ee73a73b7**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | unchanged (64e8cdfa8fbd...) | e712ee671e6050c913edf9fdb18a3aa50c33d5ff238df856e3c8c935e45fad45 |
| International-Playlist.m3u | 78 | 0 | 78 | 1 | 0 | 0 | 19 | 312 | unchanged (8c61777798a6...) | 3b91739a3f1aa4b5cef9e4ba45ee5b255820ba78bb893346e3965e5ee73a73b7 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

