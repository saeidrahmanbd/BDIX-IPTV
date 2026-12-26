# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-26T15:24:31+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1549 | 925 | 517 | 465 | 517 | 473 | 408 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 61 | 49 | 39 | 12 |
| Indian Bangla | 39 | 30 | 27 | 9 |
| Indian Entertainment | 171 | 128 | 122 | 43 |
| Indian Movies | 80 | 57 | 53 | 23 |
| Indian Music | 67 | 52 | 49 | 15 |
| International | 157 | 63 | 52 | 94 |
| Kids | 59 | 38 | 33 | 21 |
| Pakistani | 15 | 6 | 3 | 9 |
| Religious | 49 | 10 | 10 | 39 |
| Sports | 161 | 79 | 73 | 82 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **1be043c2896605559c256a4ad35f45f4bb4fc6d2687678a8331fe70b5bd39a4f**
