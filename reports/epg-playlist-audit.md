# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-11T15:11:46+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1650 | 983 | 521 | 476 | 521 | 471 | 462 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 67 | 5 | 4 | 62 |
| Documentaries | 61 | 46 | 39 | 15 |
| Indian Bangla | 35 | 27 | 23 | 8 |
| Indian Entertainment | 174 | 128 | 121 | 46 |
| Indian Movies | 70 | 48 | 46 | 22 |
| Indian Music | 67 | 55 | 51 | 12 |
| International | 189 | 74 | 63 | 115 |
| Kids | 64 | 36 | 33 | 28 |
| Pakistani | 17 | 2 | 2 | 15 |
| Religious | 55 | 9 | 9 | 46 |
| Sports | 184 | 91 | 85 | 93 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **ced1f758cffe24da033561d2804e5e5546463c60e500afed9f256d8ce46f578e**
