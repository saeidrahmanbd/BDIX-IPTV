# Cross-Playlist Metadata Backfill

Generated: **2026-12-02T18:36:49+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **3d9508fa6417ae54cef4ff7a56aeb630c938a689ac8e609e183282967dfa1836**
- International-Playlist.m3u SHA-256: **1869b85aac509a8869a2f9b7a7ed37d9b98904a58a4ea0eb7ddc6d169930bc91**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | unchanged (34d7fd37e79c...) | 3d9508fa6417ae54cef4ff7a56aeb630c938a689ac8e609e183282967dfa1836 |
| International-Playlist.m3u | 46 | 2 | 36 | 26 | 14 | 0 | 6 | 327 | unchanged (ee4f0df2a57c...) | 1869b85aac509a8869a2f9b7a7ed37d9b98904a58a4ea0eb7ddc6d169930bc91 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

