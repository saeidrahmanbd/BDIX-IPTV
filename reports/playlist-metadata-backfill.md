# Cross-Playlist Metadata Backfill

Generated: **2027-01-02T00:17:23+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **fecbfad0aa6c485aa4c808d7fe34bf12f8304ac96fa5cfa9854b1650a802b1a9**
- International-Playlist.m3u SHA-256: **2f76bf03a5f4078243c528ee4af4e6220561c63df5c2a20be58dd9e5c8a7af26**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (aee1def899fd...) | fecbfad0aa6c485aa4c808d7fe34bf12f8304ac96fa5cfa9854b1650a802b1a9 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 317 | unchanged (a4b4fd59e42d...) | 2f76bf03a5f4078243c528ee4af4e6220561c63df5c2a20be58dd9e5c8a7af26 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

