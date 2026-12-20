# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-20T09:38:36+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 2111 | 986 | 529 | 469 | 529 | 469 | 457 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 60 | 47 | 35 | 13 |
| Indian Bangla | 34 | 25 | 23 | 9 |
| Indian Entertainment | 169 | 126 | 120 | 43 |
| Indian Movies | 80 | 57 | 54 | 23 |
| Indian Music | 70 | 56 | 52 | 14 |
| International | 198 | 81 | 62 | 117 |
| Kids | 63 | 38 | 35 | 25 |
| Pakistani | 16 | 2 | 2 | 14 |
| Religious | 52 | 9 | 9 | 43 |
| Sports | 178 | 83 | 73 | 95 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **36dd9083efa37c0ea04bf1e1e7bbd8a038677ad54190f3fcca66196485bf9c63**
