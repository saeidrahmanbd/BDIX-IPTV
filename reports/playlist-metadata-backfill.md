# Cross-Playlist Metadata Backfill

Generated: **2026-12-13T10:07:32+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **bab37e58c2238738cc7550f70274b2c9af9d2fef2c3e38208e547782a0cce667**
- International-Playlist.m3u SHA-256: **91d730063e18829bc34e9f0b09ab14da2207054f310327f1babd1801f3c2e0e9**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (fb47034ae44d...) | bab37e58c2238738cc7550f70274b2c9af9d2fef2c3e38208e547782a0cce667 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (592968c39e55...) | 91d730063e18829bc34e9f0b09ab14da2207054f310327f1babd1801f3c2e0e9 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

