# EPG Audit — Primary IPTV Playlist

Generated: **2026-12-30T06:47:10+00:00**

This report measures active channel identities from the primary IPTV playlist only.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1566 | 911 | 509 | 441 | 509 | 441 | 402 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 62 | 5 | 3 | 57 |
| Documentaries | 61 | 49 | 39 | 12 |
| Indian Bangla | 37 | 28 | 24 | 9 |
| Indian Entertainment | 169 | 129 | 122 | 40 |
| Indian Movies | 76 | 53 | 50 | 23 |
| Indian Music | 68 | 53 | 49 | 15 |
| International | 156 | 61 | 45 | 95 |
| Kids | 58 | 38 | 32 | 20 |
| Pakistani | 15 | 6 | 2 | 9 |
| Religious | 48 | 10 | 9 | 38 |
| Sports | 161 | 77 | 66 | 84 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **0adcc9a3bab4368c3f067040eefae80fdaf64a562d639ea0600b33a9753533ce**
