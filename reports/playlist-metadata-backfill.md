# Cross-Playlist Metadata Backfill

Generated: **2026-12-17T07:08:22+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **3bf144dd60467a7571021e98e92f064b2005055b1f318208c7662e0ddc5df522**
- International-Playlist.m3u SHA-256: **10055b4075553e43059c1fb2639bdad638c4ed710ed908170e547d32b4206c19**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | unchanged (9b0c5d08a264...) | 3bf144dd60467a7571021e98e92f064b2005055b1f318208c7662e0ddc5df522 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 301 | unchanged (2f77bef35e96...) | 10055b4075553e43059c1fb2639bdad638c4ed710ed908170e547d32b4206c19 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

