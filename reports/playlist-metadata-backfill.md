# Cross-Playlist Metadata Backfill

Generated: **2026-12-13T00:17:05+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **4a2a8a1e8b7592822f5e99538ed519631f2f5495fa30a90e809f465a2ee1a07d**
- International-Playlist.m3u SHA-256: **e6576cbda76fe6a123f3063b002d2cc749abea41880906d7ed07d985f92f07be**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (4412533ed453...) | 4a2a8a1e8b7592822f5e99538ed519631f2f5495fa30a90e809f465a2ee1a07d |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 318 | unchanged (a6c27098dc42...) | e6576cbda76fe6a123f3063b002d2cc749abea41880906d7ed07d985f92f07be |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

