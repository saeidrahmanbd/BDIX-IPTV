# Cross-Playlist Metadata Backfill

Generated: **2026-12-19T02:21:41+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **3f3093c9645b5490195ea3b1c70b47f822207bbaebda2c5a19c2b19481e3ae1e**
- International-Playlist.m3u SHA-256: **c687958e6ba2cfef002d0c5c12311bd4c39d1afd91a944c513c6d04632a04779**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (f551bffe6c14...) | 3f3093c9645b5490195ea3b1c70b47f822207bbaebda2c5a19c2b19481e3ae1e |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 294 | unchanged (63710033f1ab...) | c687958e6ba2cfef002d0c5c12311bd4c39d1afd91a944c513c6d04632a04779 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

