# Cross-Playlist Metadata Backfill

Generated: **2026-12-18T13:30:34+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **0c84eb7d35febf0319524bd994d59f9881969dabde65323de767facfe93294bf**
- International-Playlist.m3u SHA-256: **827af91bd33094f7266f045b76b557da53d9d25a46771e4886b045588c513cc7**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | unchanged (f4f595823b07...) | 0c84eb7d35febf0319524bd994d59f9881969dabde65323de767facfe93294bf |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 296 | unchanged (b883e54c5a2c...) | 827af91bd33094f7266f045b76b557da53d9d25a46771e4886b045588c513cc7 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

