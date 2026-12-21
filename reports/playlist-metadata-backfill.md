# Cross-Playlist Metadata Backfill

Generated: **2026-12-21T02:21:55+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **c99537cf2368b789530e8e45a4b27a5b0deae261ad0161fdc3eb25d4ae059523**
- International-Playlist.m3u SHA-256: **f27e139996094d3bd8047a8ac1ad0ada38c7b9cb56d35adb9f2e8d42b5c522aa**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (0c39bff507f0...) | c99537cf2368b789530e8e45a4b27a5b0deae261ad0161fdc3eb25d4ae059523 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 293 | unchanged (0555f9ce7c85...) | f27e139996094d3bd8047a8ac1ad0ada38c7b9cb56d35adb9f2e8d42b5c522aa |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

