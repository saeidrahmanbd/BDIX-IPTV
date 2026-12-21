# Cross-Playlist Metadata Backfill

Generated: **2026-12-21T00:17:17+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **97a5b80bcbeec4398c7d1dd697d1093c8125d105948ff56ce5d1b51bb60575cc**
- International-Playlist.m3u SHA-256: **20b8a0688cd887b11d204b1ad8263962fe666c7cf7d38ab0730b371b33e97a08**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (a70b135e40a0...) | 97a5b80bcbeec4398c7d1dd697d1093c8125d105948ff56ce5d1b51bb60575cc |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 293 | unchanged (6a51a2a81dca...) | 20b8a0688cd887b11d204b1ad8263962fe666c7cf7d38ab0730b371b33e97a08 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

