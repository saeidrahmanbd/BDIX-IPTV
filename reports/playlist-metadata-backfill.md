# Cross-Playlist Metadata Backfill

Generated: **2026-12-02T10:34:36+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **f27ddda5daa2a2e788b90bc3b24393b9c04e9dbd78fd68c9610d19123cbb96b1**
- International-Playlist.m3u SHA-256: **1a9991d5937768a2607ba8d3cf96bf67b6d963f943cac64f85e2aef1eede5da9**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 5 | 0 | 5 | 5 | 0 | 0 | 0 | 25 | unchanged (34d7fd37e79c...) | f27ddda5daa2a2e788b90bc3b24393b9c04e9dbd78fd68c9610d19123cbb96b1 |
| International-Playlist.m3u | 138 | 1 | 123 | 89 | 42 | 0 | 7 | 198 | unchanged (ab2ab95dc298...) | 1a9991d5937768a2607ba8d3cf96bf67b6d963f943cac64f85e2aef1eede5da9 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

