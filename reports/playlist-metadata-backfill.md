# Cross-Playlist Metadata Backfill

Generated: **2026-12-10T12:04:59+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **7e16420de5298bcfc179ca876a705c3cbfe900df106c1251a6e3631a27c93a0e**
- International-Playlist.m3u SHA-256: **575e956faf1120b7de75b0a89d708bf4f353f4cf3dc17d86b5274b333618b585**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (3aa6b7ddef73...) | 7e16420de5298bcfc179ca876a705c3cbfe900df106c1251a6e3631a27c93a0e |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (43f8cef96fa5...) | 575e956faf1120b7de75b0a89d708bf4f353f4cf3dc17d86b5274b333618b585 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

