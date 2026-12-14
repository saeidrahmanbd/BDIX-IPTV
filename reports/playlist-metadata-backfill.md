# Cross-Playlist Metadata Backfill

Generated: **2026-12-14T11:04:43+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **2aab4e7e2677db3f1d51fc17b032f3b2ac9edd1c84c03da56916614bdcc2325d**
- International-Playlist.m3u SHA-256: **7beecb4c5028c2d460b3cae6673c973a946d8f7cb885851b74b12425aca31080**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (fb47034ae44d...) | 2aab4e7e2677db3f1d51fc17b032f3b2ac9edd1c84c03da56916614bdcc2325d |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 318 | unchanged (623deff77cbd...) | 7beecb4c5028c2d460b3cae6673c973a946d8f7cb885851b74b12425aca31080 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

