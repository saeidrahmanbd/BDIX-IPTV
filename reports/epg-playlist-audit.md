# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-22T07:17:13+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1536 | 925 | 504 | 459 | 504 | 460 | 421 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 61 | 47 | 39 | 14 |
| Indian Bangla | 39 | 30 | 26 | 9 |
| Indian Entertainment | 171 | 127 | 120 | 44 |
| Indian Movies | 80 | 57 | 54 | 23 |
| Indian Music | 67 | 52 | 48 | 15 |
| International | 157 | 61 | 53 | 96 |
| Kids | 59 | 36 | 33 | 23 |
| Pakistani | 15 | 3 | 2 | 12 |
| Religious | 49 | 9 | 9 | 40 |
| Sports | 161 | 77 | 71 | 84 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **3845c36f3a5796de2985a2a8492bf3e753aeec420a60d6199377d676d66d8c80**
