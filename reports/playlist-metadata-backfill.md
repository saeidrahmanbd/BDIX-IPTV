# Cross-Playlist Metadata Backfill

Generated: **2026-12-23T04:57:57+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **673d8f92848bd06980c9a46b1fa1290bf229346fe054532b14423b57cfa708ad**
- International-Playlist.m3u SHA-256: **e135d6ff828a9d673297300ce2d453ddda149a97c56a29714950d81cd240d866**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 33 | unchanged (c7c540990297...) | 673d8f92848bd06980c9a46b1fa1290bf229346fe054532b14423b57cfa708ad |
| International-Playlist.m3u | 11 | 0 | 11 | 0 | 0 | 0 | 2 | 313 | unchanged (389463d51778...) | e135d6ff828a9d673297300ce2d453ddda149a97c56a29714950d81cd240d866 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

