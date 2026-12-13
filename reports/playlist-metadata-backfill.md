# Cross-Playlist Metadata Backfill

Generated: **2026-12-13T10:21:04+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **92bec78802770392ed12ffdc130fb9980cd1fa07a7d6867a50295c054454a13f**
- International-Playlist.m3u SHA-256: **a814071e63758142b81112b0fcb41d2769be9db3e9a1819cbad171b2e4084c28**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (fb47034ae44d...) | 92bec78802770392ed12ffdc130fb9980cd1fa07a7d6867a50295c054454a13f |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (cf3450e47b4e...) | a814071e63758142b81112b0fcb41d2769be9db3e9a1819cbad171b2e4084c28 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

