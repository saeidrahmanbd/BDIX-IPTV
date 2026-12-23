# Cross-Playlist Metadata Backfill

Generated: **2026-12-23T08:24:25+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **7e5d5411d46374167469af5d47c22b34067365f87195bd67bf4586fd13ab0414**
- International-Playlist.m3u SHA-256: **4c752dbea9eef7d88cafc5f86f05055e18cd52933bfa03a76c27b5a01295931c**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (83481a662990...) | 7e5d5411d46374167469af5d47c22b34067365f87195bd67bf4586fd13ab0414 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 291 | unchanged (526194c97aaf...) | 4c752dbea9eef7d88cafc5f86f05055e18cd52933bfa03a76c27b5a01295931c |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

