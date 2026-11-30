# Cross-Playlist Metadata Backfill

Generated: **2026-11-30T04:57:46+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **0970047158ab7b5653e6a56cd7b834377f880ce50acdfa4f5393159ae80c5b57**
- International-Playlist.m3u SHA-256: **c74942813cb49a02c4fb5dca968a26a6129311ecd029c4390975e77a4d1f98e5**

Only missing country/language fields and blank channel-id fields were filled. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (70562ab54a43...) | 0970047158ab7b5653e6a56cd7b834377f880ce50acdfa4f5393159ae80c5b57 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | unchanged (f6a20ce83e71...) | c74942813cb49a02c4fb5dca968a26a6129311ecd029c4390975e77a4d1f98e5 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

