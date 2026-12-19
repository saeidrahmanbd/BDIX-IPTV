# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-19T07:51:37+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 2132 | 986 | 529 | 487 | 529 | 482 | 457 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 60 | 47 | 40 | 13 |
| Indian Bangla | 34 | 25 | 23 | 9 |
| Indian Entertainment | 169 | 126 | 120 | 43 |
| Indian Movies | 80 | 57 | 54 | 23 |
| Indian Music | 70 | 56 | 52 | 14 |
| International | 198 | 81 | 71 | 117 |
| Kids | 63 | 38 | 35 | 25 |
| Pakistani | 16 | 2 | 2 | 14 |
| Religious | 52 | 9 | 9 | 43 |
| Sports | 178 | 83 | 77 | 95 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **8bca9ef2e5e6d7867261132223a71810507f3686f119d59fdfd5dc80756c5fd7**
