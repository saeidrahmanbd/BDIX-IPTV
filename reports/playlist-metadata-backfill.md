# Cross-Playlist Metadata Backfill

Generated: **2026-12-18T12:50:01+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **bf9bf10299917a64fc5a2fc60139843ac55659dede41dea4510c1e3c159cee52**
- International-Playlist.m3u SHA-256: **c304f055e060992bc489a07c211af99056db87ac51e553722e54cb41cf42ee68**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | unchanged (eea3c680653d...) | bf9bf10299917a64fc5a2fc60139843ac55659dede41dea4510c1e3c159cee52 |
| International-Playlist.m3u | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 297 | unchanged (daee0005ffd2...) | c304f055e060992bc489a07c211af99056db87ac51e553722e54cb41cf42ee68 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

