# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-17T06:00:31+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1687 | 994 | 527 | 483 | 527 | 480 | 467 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 69 | 5 | 4 | 64 |
| Documentaries | 64 | 50 | 43 | 14 |
| Indian Bangla | 35 | 26 | 23 | 9 |
| Indian Entertainment | 171 | 125 | 119 | 46 |
| Indian Movies | 73 | 50 | 46 | 23 |
| Indian Music | 67 | 54 | 50 | 13 |
| International | 196 | 80 | 70 | 116 |
| Kids | 65 | 40 | 37 | 25 |
| Pakistani | 17 | 2 | 2 | 15 |
| Religious | 54 | 8 | 8 | 46 |
| Sports | 183 | 87 | 81 | 96 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **424d228162bb8102dd7f9f3fe02997a90b9af1e66ced5852ced4a91c456c339b**
