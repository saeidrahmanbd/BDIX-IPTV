# Cross-Playlist Metadata Backfill

Generated: **2026-12-06T04:30:11+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **e73127f9d3647f3527797717b190e573b35246a7dcf078eb14efe80559c96e5e**
- International-Playlist.m3u SHA-256: **f75a3656bf11d9d7cac747800b11fc29e6665c42aeeb2ab42056a82543114808**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | unchanged (25afc2705df2...) | e73127f9d3647f3527797717b190e573b35246a7dcf078eb14efe80559c96e5e |
| International-Playlist.m3u | 9 | 0 | 9 | 0 | 0 | 0 | 1 | 312 | unchanged (9495da32d616...) | f75a3656bf11d9d7cac747800b11fc29e6665c42aeeb2ab42056a82543114808 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

