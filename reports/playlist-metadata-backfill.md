# Cross-Playlist Metadata Backfill

Generated: **2026-12-20T08:31:06+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **36dd9083efa37c0ea04bf1e1e7bbd8a038677ad54190f3fcca66196485bf9c63**
- International-Playlist.m3u SHA-256: **c9e9ea038ce14c90ba442387fd58a4399e0826b892b6ff1f6d6241686010abc0**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (8378f6dac36f...) | 36dd9083efa37c0ea04bf1e1e7bbd8a038677ad54190f3fcca66196485bf9c63 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 296 | unchanged (4b7b926c828c...) | c9e9ea038ce14c90ba442387fd58a4399e0826b892b6ff1f6d6241686010abc0 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

