# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-17T04:52:25+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1662 | 982 | 518 | 471 | 518 | 471 | 464 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 67 | 5 | 4 | 62 |
| Documentaries | 61 | 47 | 40 | 14 |
| Indian Bangla | 35 | 26 | 22 | 9 |
| Indian Entertainment | 171 | 125 | 118 | 46 |
| Indian Movies | 72 | 49 | 45 | 23 |
| Indian Music | 67 | 54 | 49 | 13 |
| International | 196 | 80 | 70 | 116 |
| Kids | 62 | 37 | 34 | 25 |
| Pakistani | 17 | 2 | 2 | 15 |
| Religious | 54 | 8 | 8 | 46 |
| Sports | 180 | 85 | 79 | 95 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **832d9c6b0ee681c91999002a324b0e305642350f56015d2549fd286e13e6ed80**
