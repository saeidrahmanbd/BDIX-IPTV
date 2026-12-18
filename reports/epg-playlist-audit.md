# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-18T17:39:57+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 2169 | 999 | 535 | 492 | 535 | 490 | 464 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 64 | 50 | 43 | 14 |
| Indian Bangla | 34 | 25 | 23 | 9 |
| Indian Entertainment | 171 | 127 | 121 | 44 |
| Indian Movies | 80 | 57 | 53 | 23 |
| Indian Music | 70 | 56 | 52 | 14 |
| International | 201 | 83 | 73 | 118 |
| Kids | 63 | 38 | 35 | 25 |
| Pakistani | 16 | 2 | 2 | 14 |
| Religious | 55 | 9 | 9 | 46 |
| Sports | 179 | 83 | 77 | 96 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **fc29e49206ef233d370971625cba42d4f0f17cb34cde21d9bfe94f259aba99c9**
