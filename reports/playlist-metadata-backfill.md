# Cross-Playlist Metadata Backfill

Generated: **2026-12-29T09:25:47+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **f72e9e016f9243dba3e99a32e0b77dbad51c8f466d9ddeaa8c9de2ed49c411c2**
- International-Playlist.m3u SHA-256: **e80daa65688e457e8c79efc49504c341447bd1ab595fc9009a64ea7ecbc7a9df**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (afc7673be970...) | f72e9e016f9243dba3e99a32e0b77dbad51c8f466d9ddeaa8c9de2ed49c411c2 |
| International-Playlist.m3u | 23 | 0 | 23 | 23 | 0 | 0 | 0 | 319 | unchanged (2387e9f34ca6...) | e80daa65688e457e8c79efc49504c341447bd1ab595fc9009a64ea7ecbc7a9df |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

