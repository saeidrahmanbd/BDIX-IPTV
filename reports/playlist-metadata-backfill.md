# Cross-Playlist Metadata Backfill

Generated: **2026-12-08T00:17:42+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **b03f0990768d98c6efea4c1dd08a59ad060a9ef6889f2b6769a1d20534a5faf7**
- International-Playlist.m3u SHA-256: **3856a10e5264bedca4eef1157df19ca94b727e795e0aa3642d50c31a1c92641c**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (1145d61c268e...) | b03f0990768d98c6efea4c1dd08a59ad060a9ef6889f2b6769a1d20534a5faf7 |
| International-Playlist.m3u | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 321 | unchanged (ca47eee1eb5f...) | 3856a10e5264bedca4eef1157df19ca94b727e795e0aa3642d50c31a1c92641c |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

