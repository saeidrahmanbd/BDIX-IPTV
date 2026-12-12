# Cross-Playlist Metadata Backfill

Generated: **2026-12-12T17:27:39+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **1a0b2e6af19a3659625e8bb13f9db7d0ca95126a01d7b72ff42aa40a40841468**
- International-Playlist.m3u SHA-256: **98ffd728761d48726650fa770e54112028a815ec0ec4593d08a40eccb9744cd2**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (4412533ed453...) | 1a0b2e6af19a3659625e8bb13f9db7d0ca95126a01d7b72ff42aa40a40841468 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 316 | unchanged (f83c08a87f63...) | 98ffd728761d48726650fa770e54112028a815ec0ec4593d08a40eccb9744cd2 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

