# Cross-Playlist Metadata Backfill

Generated: **2026-12-11T12:24:11+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **ced1f758cffe24da033561d2804e5e5546463c60e500afed9f256d8ce46f578e**
- International-Playlist.m3u SHA-256: **daa8e3fd82eb78b6a77fb355ca14feb05937110e6ee9e1f841d4899dd1b71c24**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | unchanged (0e298d4a92de...) | ced1f758cffe24da033561d2804e5e5546463c60e500afed9f256d8ce46f578e |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 320 | unchanged (235cc9a98bc5...) | daa8e3fd82eb78b6a77fb355ca14feb05937110e6ee9e1f841d4899dd1b71c24 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

