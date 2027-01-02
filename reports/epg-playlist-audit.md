# EPG Audit — Primary IPTV Playlist

Generated: **2027-01-02T11:51:58+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1659 | 909 | 514 | 457 | 514 | 458 | 395 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 56 | 5 | 4 | 51 |
| Documentaries | 62 | 50 | 41 | 12 |
| Indian Bangla | 30 | 23 | 21 | 7 |
| Indian Entertainment | 180 | 136 | 129 | 44 |
| Indian Movies | 78 | 56 | 52 | 22 |
| Indian Music | 68 | 53 | 51 | 15 |
| International | 151 | 58 | 48 | 93 |
| Kids | 61 | 39 | 34 | 22 |
| Pakistani | 17 | 7 | 2 | 10 |
| Religious | 48 | 9 | 8 | 39 |
| Sports | 158 | 78 | 67 | 80 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **4e4e66a6c9746e82c078338cde3090127a76a1c93be8755929651f43db98423b**
