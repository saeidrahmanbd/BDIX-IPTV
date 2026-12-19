# Cross-Playlist Metadata Backfill

Generated: **2026-12-19T05:12:43+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **4742721a0afcbbf5456d202486174de394f60f97a46c68c9fac7ca308a532e14**
- International-Playlist.m3u SHA-256: **14b9a5d695df66fe3d6cc3e3057e48435112d2a6501aa0defde07bab93f4223d**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (f551bffe6c14...) | 4742721a0afcbbf5456d202486174de394f60f97a46c68c9fac7ca308a532e14 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 296 | unchanged (11ed1b5b9e2d...) | 14b9a5d695df66fe3d6cc3e3057e48435112d2a6501aa0defde07bab93f4223d |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

