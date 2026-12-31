# Cross-Playlist Metadata Backfill

Generated: **2026-12-31T00:30:26+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **d4228faa8e3e1a17239062c5841a566d8db9b441c18557a16f5cab71c68bfa6a**
- International-Playlist.m3u SHA-256: **61fe3d9fc9350f77b30dd47a285548ead327e89db4f7bb452dae4d119d95e627**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (5cde4599f5a7...) | d4228faa8e3e1a17239062c5841a566d8db9b441c18557a16f5cab71c68bfa6a |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 319 | unchanged (52994c94e2a3...) | 61fe3d9fc9350f77b30dd47a285548ead327e89db4f7bb452dae4d119d95e627 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

