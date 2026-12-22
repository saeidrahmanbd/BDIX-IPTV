# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-22T05:17:27+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1597 | 985 | 530 | 484 | 530 | 481 | 455 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 67 | 5 | 4 | 62 |
| Documentaries | 60 | 47 | 39 | 13 |
| Indian Bangla | 34 | 25 | 23 | 9 |
| Indian Entertainment | 174 | 129 | 123 | 45 |
| Indian Movies | 82 | 58 | 54 | 24 |
| Indian Music | 72 | 55 | 51 | 17 |
| International | 193 | 79 | 69 | 114 |
| Kids | 63 | 38 | 34 | 25 |
| Pakistani | 17 | 3 | 2 | 14 |
| Religious | 48 | 9 | 9 | 39 |
| Sports | 175 | 82 | 76 | 93 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **d754c62789b28b2ac58cd692b13c660e7c70eef336da094701e82af1be9206fd**
