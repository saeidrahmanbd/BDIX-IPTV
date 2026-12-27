# Cross-Playlist Metadata Backfill

Generated: **2026-12-27T07:11:17+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **348b942fc411c788b39555021f5e160873453c8b40e42fc6ff1c52e3108332c0**
- International-Playlist.m3u SHA-256: **ad318263d336e85ffbefa9a304009d3400342f2d28ec8ead6e3457a510071673**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (a5446625620d...) | 348b942fc411c788b39555021f5e160873453c8b40e42fc6ff1c52e3108332c0 |
| International-Playlist.m3u | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 341 | unchanged (4e133cf2d67a...) | ad318263d336e85ffbefa9a304009d3400342f2d28ec8ead6e3457a510071673 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

