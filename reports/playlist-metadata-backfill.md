# Cross-Playlist Metadata Backfill

Generated: **2026-12-03T08:28:16+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **0131d84eb38482b48764906691dabdb4bc1eb5510a5c70dc761d2aec79507382**
- International-Playlist.m3u SHA-256: **0384c84bfdb6513b030c45eb26bf9325b32f280a3431907178fc0ef065421b89**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | unchanged (04b1973a0369...) | 0131d84eb38482b48764906691dabdb4bc1eb5510a5c70dc761d2aec79507382 |
| International-Playlist.m3u | 7 | 0 | 7 | 6 | 0 | 0 | 0 | 317 | unchanged (d20f89e646f3...) | 0384c84bfdb6513b030c45eb26bf9325b32f280a3431907178fc0ef065421b89 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

