# Cross-Playlist Metadata Backfill

Generated: **2026-12-24T03:46:38+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **bf92f818bb9c502211e12f59394f7914fc468634c417d6488100d2163191cff0**
- International-Playlist.m3u SHA-256: **beb935bab4358582d425612d20784ed5fe4083cf7bb23e9640ec43841a9b1f2a**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | unchanged (037c38fd8de0...) | bf92f818bb9c502211e12f59394f7914fc468634c417d6488100d2163191cff0 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 290 | unchanged (526194c97aaf...) | beb935bab4358582d425612d20784ed5fe4083cf7bb23e9640ec43841a9b1f2a |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

