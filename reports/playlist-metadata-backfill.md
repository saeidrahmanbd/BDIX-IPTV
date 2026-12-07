# Cross-Playlist Metadata Backfill

Generated: **2026-12-07T12:07:28+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **1fce7ab56b8641c6091fcbbf8e2d0fe3b979f88a9f67dee15f8682a3500fd31a**
- International-Playlist.m3u SHA-256: **6efcb59147eeaebc111b791968dbc0ab795c17776c826ce65c861281984c5e3b**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (1145d61c268e...) | 1fce7ab56b8641c6091fcbbf8e2d0fe3b979f88a9f67dee15f8682a3500fd31a |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 322 | unchanged (ee1a4446ac4a...) | 6efcb59147eeaebc111b791968dbc0ab795c17776c826ce65c861281984c5e3b |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

