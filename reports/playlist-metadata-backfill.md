# Cross-Playlist Metadata Backfill

Generated: **2026-12-19T07:58:26+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **8bca9ef2e5e6d7867261132223a71810507f3686f119d59fdfd5dc80756c5fd7**
- International-Playlist.m3u SHA-256: **280cbc4fe2d4d01cf4043523b045aef29fb63c63fde5f520c9c08ece118d39c2**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (f551bffe6c14...) | 8bca9ef2e5e6d7867261132223a71810507f3686f119d59fdfd5dc80756c5fd7 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 296 | unchanged (11ed1b5b9e2d...) | 280cbc4fe2d4d01cf4043523b045aef29fb63c63fde5f520c9c08ece118d39c2 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

