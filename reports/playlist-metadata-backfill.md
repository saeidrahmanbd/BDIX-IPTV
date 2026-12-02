# Cross-Playlist Metadata Backfill

Generated: **2026-12-02T11:34:20+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **f27ddda5daa2a2e788b90bc3b24393b9c04e9dbd78fd68c9610d19123cbb96b1**
- International-Playlist.m3u SHA-256: **fc2914be2d27939d1462aa945a12bfe7dc7e314a6649cd8e3974fde4a1b74190**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | unchanged (34d7fd37e79c...) | f27ddda5daa2a2e788b90bc3b24393b9c04e9dbd78fd68c9610d19123cbb96b1 |
| International-Playlist.m3u | 13 | 0 | 13 | 0 | 0 | 0 | 12 | 210 | unchanged (1cf78a7da501...) | fc2914be2d27939d1462aa945a12bfe7dc7e314a6649cd8e3974fde4a1b74190 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

