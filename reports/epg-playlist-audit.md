# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-30T03:42:08+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1562 | 911 | 509 | 456 | 509 | 459 | 402 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 62 | 5 | 5 | 57 |
| Documentaries | 61 | 49 | 40 | 12 |
| Indian Bangla | 37 | 28 | 24 | 9 |
| Indian Entertainment | 169 | 129 | 122 | 40 |
| Indian Movies | 76 | 53 | 51 | 23 |
| Indian Music | 68 | 53 | 49 | 15 |
| International | 156 | 61 | 51 | 95 |
| Kids | 58 | 38 | 33 | 20 |
| Pakistani | 15 | 6 | 2 | 9 |
| Religious | 48 | 10 | 9 | 38 |
| Sports | 161 | 77 | 70 | 84 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **18b4d7a36abc4c288e9388055ffa5b68e62622a589418733bd2561737a7d8ce8**
