# Cross-Playlist Metadata Backfill

Generated: **2026-12-09T00:18:03+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **1729648e6bf4e65d55f9d1027099fdb987177446a0ddecf8763fbf619b3001ee**
- International-Playlist.m3u SHA-256: **efdc1222f6fe162d858ac85e98b4dd6776b0dc44bb1b66ccc3f97bd23f7cadb9**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (1145d61c268e...) | 1729648e6bf4e65d55f9d1027099fdb987177446a0ddecf8763fbf619b3001ee |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (7506550e3c7d...) | efdc1222f6fe162d858ac85e98b4dd6776b0dc44bb1b66ccc3f97bd23f7cadb9 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

