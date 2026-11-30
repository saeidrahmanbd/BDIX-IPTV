# Cross-Playlist Metadata Backfill

Generated: **2026-11-30T03:12:35+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **0f63a3df9848e9c37d963e0af8f46ee16c69ecb53e01e57c3997a004785ae926**
- International-Playlist.m3u SHA-256: **5717c07c9864013f893012123e3e3e33547cd815cdf7509a6bf3c68b0003a3d8**

Only missing country/language fields and blank channel-id fields were filled. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (26ddcfd53030...) | 0f63a3df9848e9c37d963e0af8f46ee16c69ecb53e01e57c3997a004785ae926 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | unchanged (010a72109dc8...) | 5717c07c9864013f893012123e3e3e33547cd815cdf7509a6bf3c68b0003a3d8 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

