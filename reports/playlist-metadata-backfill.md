# Cross-Playlist Metadata Backfill

Generated: **2026-12-30T00:17:56+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **18b4d7a36abc4c288e9388055ffa5b68e62622a589418733bd2561737a7d8ce8**
- International-Playlist.m3u SHA-256: **287359f326f4c9d23d310ad134f22eb564782a3cfb6f7c3614d995dc2a6181c9**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (41b21f9a6adc...) | 18b4d7a36abc4c288e9388055ffa5b68e62622a589418733bd2561737a7d8ce8 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 319 | unchanged (eb6ec59be933...) | 287359f326f4c9d23d310ad134f22eb564782a3cfb6f7c3614d995dc2a6181c9 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

