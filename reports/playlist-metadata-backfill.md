# Cross-Playlist Metadata Backfill

Generated: **2026-12-10T00:17:13+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **8e0bc36b918130a5a9859e34063cc505e761f67aca04e80131fd14211769b3a4**
- International-Playlist.m3u SHA-256: **6715c14c74748a287e8bd9d5c4dd029dcdfa2fd1d42018ecdb29a50bd5c9cbc6**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (1145d61c268e...) | 8e0bc36b918130a5a9859e34063cc505e761f67aca04e80131fd14211769b3a4 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 317 | unchanged (3b93f6a92a6b...) | 6715c14c74748a287e8bd9d5c4dd029dcdfa2fd1d42018ecdb29a50bd5c9cbc6 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

