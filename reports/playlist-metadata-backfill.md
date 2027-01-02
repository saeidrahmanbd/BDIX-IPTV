# Cross-Playlist Metadata Backfill

Generated: **2027-01-02T05:01:05+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **3498a69f96f8d7e8c4c5108207c63b230c85d422d2974d6a46b1fd59f39d06cf**
- International-Playlist.m3u SHA-256: **108198eca6345775562b9511273c7e23ebee9b66aecf71d57ba696c52d366755**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 33 | unchanged (6b06d6d5e8bc...) | 3498a69f96f8d7e8c4c5108207c63b230c85d422d2974d6a46b1fd59f39d06cf |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 317 | unchanged (04b722db1d16...) | 108198eca6345775562b9511273c7e23ebee9b66aecf71d57ba696c52d366755 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

