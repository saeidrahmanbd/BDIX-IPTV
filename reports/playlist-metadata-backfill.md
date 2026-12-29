# Cross-Playlist Metadata Backfill

Generated: **2026-12-29T08:24:18+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **dd490f7524641870c2506d06e2077a23478efe1beb859d8eb38fe42edcc9367f**
- International-Playlist.m3u SHA-256: **3fc0e2129fc73be8df4af6e9617445ef39e3eb9e4d85d386b5f71cfb8ac960fb**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (41b21f9a6adc...) | dd490f7524641870c2506d06e2077a23478efe1beb859d8eb38fe42edcc9367f |
| International-Playlist.m3u | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 342 | unchanged (3af793e474ec...) | 3fc0e2129fc73be8df4af6e9617445ef39e3eb9e4d85d386b5f71cfb8ac960fb |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

