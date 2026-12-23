# Cross-Playlist Metadata Backfill

Generated: **2026-12-23T05:36:01+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **a45072cf4bd7a08a4ffce50036e28ffb48f3570266cd39aae9d22e8410055022**
- International-Playlist.m3u SHA-256: **05af29a3cad35b64d11db15262ef989ea4d75d66a5c727ef8294a49f00b1167a**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (aa9fc2fba1c2...) | a45072cf4bd7a08a4ffce50036e28ffb48f3570266cd39aae9d22e8410055022 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 312 | unchanged (cbea2ddd9b13...) | 05af29a3cad35b64d11db15262ef989ea4d75d66a5c727ef8294a49f00b1167a |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

