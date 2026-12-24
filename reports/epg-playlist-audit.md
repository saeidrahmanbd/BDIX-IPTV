# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-24T01:09:31+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1546 | 925 | 508 | 462 | 508 | 464 | 417 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 66 | 5 | 4 | 61 |
| Documentaries | 61 | 48 | 40 | 13 |
| Indian Bangla | 39 | 30 | 27 | 9 |
| Indian Entertainment | 171 | 128 | 121 | 43 |
| Indian Movies | 80 | 57 | 53 | 23 |
| Indian Music | 67 | 52 | 48 | 15 |
| International | 157 | 61 | 53 | 96 |
| Kids | 59 | 37 | 33 | 22 |
| Pakistani | 15 | 4 | 3 | 11 |
| Religious | 49 | 9 | 9 | 40 |
| Sports | 161 | 77 | 71 | 84 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **85eb8eb62b7e01c10d62f9e33d35056b4b0826426d7878eff91a4eebe9ea5362**
