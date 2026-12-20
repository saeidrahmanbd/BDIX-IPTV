# Cross-Playlist Metadata Backfill

Generated: **2026-12-20T02:02:44+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **e97fae29c244bc982ee9a87ab3f7547ecbc2b4cd89c4e4d91b145e07f4fa1238**
- International-Playlist.m3u SHA-256: **198d1ebe3e27cac8e81b23e7aa5ca1cb05e58a000b7c0df7287cc3347fc0520a**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (4d3a99af3f2f...) | e97fae29c244bc982ee9a87ab3f7547ecbc2b4cd89c4e4d91b145e07f4fa1238 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 295 | unchanged (f5bac375e919...) | 198d1ebe3e27cac8e81b23e7aa5ca1cb05e58a000b7c0df7287cc3347fc0520a |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

