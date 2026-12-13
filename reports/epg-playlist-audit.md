# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-13T06:20:52+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1650 | 983 | 521 | 422 | 521 | 462 | 462 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 67 | 5 | 2 | 62 |
| Documentaries | 61 | 46 | 30 | 15 |
| Indian Bangla | 35 | 27 | 23 | 8 |
| Indian Entertainment | 174 | 128 | 120 | 46 |
| Indian Movies | 70 | 48 | 45 | 22 |
| Indian Music | 67 | 55 | 50 | 12 |
| International | 189 | 74 | 47 | 115 |
| Kids | 64 | 36 | 32 | 28 |
| Pakistani | 17 | 2 | 1 | 15 |
| Religious | 55 | 9 | 9 | 46 |
| Sports | 184 | 91 | 63 | 93 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **4a2a8a1e8b7592822f5e99538ed519631f2f5495fa30a90e809f465a2ee1a07d**
