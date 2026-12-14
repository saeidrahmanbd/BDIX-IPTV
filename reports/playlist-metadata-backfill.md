# Cross-Playlist Metadata Backfill

Generated: **2026-12-14T17:46:49+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **5a7444c8650c397cbc6cf1325deca89134695d4ccf4877b833432151c5468dad**
- International-Playlist.m3u SHA-256: **3a9b12436e8d4a5de2538fbd2269e5542e8e12f87a031818a06a5915d36cf5cb**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (3c98244de291...) | 5a7444c8650c397cbc6cf1325deca89134695d4ccf4877b833432151c5468dad |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (17c14e8ba41c...) | 3a9b12436e8d4a5de2538fbd2269e5542e8e12f87a031818a06a5915d36cf5cb |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

