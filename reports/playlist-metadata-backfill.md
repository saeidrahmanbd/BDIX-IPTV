# Cross-Playlist Metadata Backfill

Generated: **2027-01-01T00:17:11+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **3c9e2f5d3bb1c38d99c66e973915fe9e969dbb256125059f7fa54c2431771d06**
- International-Playlist.m3u SHA-256: **2e0c811897b4d0e5ef2558f35b8b725c21ab3254db69e3095c3a9806fc954eb1**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (40651c514fc9...) | 3c9e2f5d3bb1c38d99c66e973915fe9e969dbb256125059f7fa54c2431771d06 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 319 | unchanged (562c98c59fd0...) | 2e0c811897b4d0e5ef2558f35b8b725c21ab3254db69e3095c3a9806fc954eb1 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

