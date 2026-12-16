# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-16T06:25:54+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1645 | 980 | 516 | 442 | 516 | 448 | 464 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 67 | 5 | 4 | 62 |
| Documentaries | 61 | 47 | 39 | 14 |
| Indian Bangla | 35 | 26 | 17 | 9 |
| Indian Entertainment | 171 | 125 | 108 | 46 |
| Indian Movies | 71 | 48 | 40 | 23 |
| Indian Music | 66 | 53 | 43 | 13 |
| International | 196 | 80 | 69 | 116 |
| Kids | 62 | 37 | 33 | 25 |
| Pakistani | 17 | 2 | 2 | 15 |
| Religious | 54 | 8 | 8 | 46 |
| Sports | 180 | 85 | 79 | 95 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **01fa58dc06cd4c408574b69b989fadb18804dc1ee1dc7123eb4075381ce5f497**
