# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-17T08:14:36+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1705 | 1011 | 540 | 495 | 540 | 492 | 471 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 69 | 5 | 4 | 64 |
| Documentaries | 64 | 50 | 43 | 14 |
| Indian Bangla | 35 | 26 | 22 | 9 |
| Indian Entertainment | 173 | 127 | 120 | 46 |
| Indian Movies | 79 | 56 | 53 | 23 |
| Indian Music | 68 | 54 | 49 | 14 |
| International | 204 | 85 | 75 | 119 |
| Kids | 65 | 40 | 37 | 25 |
| Pakistani | 17 | 2 | 2 | 15 |
| Religious | 54 | 8 | 8 | 46 |
| Sports | 183 | 87 | 82 | 96 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **da4781221807e142bfc7653a52d2851b6b398fef7e4f9160c5fea1130555fa74**
