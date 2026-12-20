# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-20T03:36:48+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 2132 | 986 | 529 | 486 | 529 | 483 | 457 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 60 | 47 | 40 | 13 |
| Indian Bangla | 34 | 25 | 22 | 9 |
| Indian Entertainment | 169 | 126 | 119 | 43 |
| Indian Movies | 80 | 57 | 54 | 23 |
| Indian Music | 70 | 56 | 51 | 14 |
| International | 198 | 81 | 71 | 117 |
| Kids | 63 | 38 | 35 | 25 |
| Pakistani | 16 | 2 | 2 | 14 |
| Religious | 52 | 9 | 9 | 43 |
| Sports | 178 | 83 | 79 | 95 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **c6cc24598e4500147d6738f358594ca335d71805bb50cda19c428e021cd6fedd**
