# Cross-Playlist Metadata Backfill

Generated: **2027-01-02T09:24:20+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **622bb7cdcd6c288851a54768dd1dc751fd3377d0277aad5cf49de97a63c7064f**
- International-Playlist.m3u SHA-256: **3a574a050bfe0b27a5f6fd8a95e97b9e3ae6c5c2145d8f7d9892a53c98122efc**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (40f770ff1e6c...) | 622bb7cdcd6c288851a54768dd1dc751fd3377d0277aad5cf49de97a63c7064f |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 315 | unchanged (f4628efa9640...) | 3a574a050bfe0b27a5f6fd8a95e97b9e3ae6c5c2145d8f7d9892a53c98122efc |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

