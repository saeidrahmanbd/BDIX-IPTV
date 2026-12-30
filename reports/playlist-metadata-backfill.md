# Cross-Playlist Metadata Backfill

Generated: **2026-12-30T06:01:30+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **0adcc9a3bab4368c3f067040eefae80fdaf64a562d639ea0600b33a9753533ce**
- International-Playlist.m3u SHA-256: **d3d26b05a1178bf667910c58c5202306c21111c36fafa8d1b4604906f2525bbe**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (b15b67b4a088...) | 0adcc9a3bab4368c3f067040eefae80fdaf64a562d639ea0600b33a9753533ce |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 319 | unchanged (eb6ec59be933...) | d3d26b05a1178bf667910c58c5202306c21111c36fafa8d1b4604906f2525bbe |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

