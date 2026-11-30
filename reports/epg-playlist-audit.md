# EPG Audit — Published Playlists

Generated: **2026-11-30T15:11:22+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1919 | 1230 | 595 | 557 | 595 | 536 | 635 | OK |
| International-Playlist.m3u | 3379 | 1623 | 540 | 486 | 528 | 467 | 1083 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 365 | 12 | 12 | 353 |
| Argentina | 10 | 0 | 0 | 10 |
| Bangladesh | 84 | 5 | 4 | 79 |
| Brazil | 12 | 7 | 7 | 5 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 13 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 6 | 0 | 0 | 6 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 17 | 12 | 11 | 5 |
| DO | 10 | 1 | 1 | 9 |
| Documentary & Wildlife | 59 | 44 | 36 | 15 |
| Estonia | 5 | 0 | 0 | 5 |
| Fashion TV | 1 | 0 | 0 | 1 |
| France | 18 | 13 | 11 | 5 |
| Germany | 70 | 18 | 12 | 52 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 45 | 34 | 30 | 11 |
| Indian Entertainment | 233 | 175 | 165 | 58 |
| Indian Movies | 97 | 71 | 68 | 26 |
| Indian Music | 82 | 64 | 60 | 18 |
| International | 399 | 131 | 120 | 268 |
| Iran | 12 | 0 | 0 | 12 |
| Italy | 17 | 9 | 9 | 8 |
| Kids | 39 | 22 | 20 | 17 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 13 | 5 | 2 | 8 |
| Netherlands | 9 | 3 | 3 | 6 |
| North Macedonia | 3 | 0 | 0 | 3 |
| Pakistani | 44 | 1 | 1 | 43 |
| Panama | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 18 | 10 | 9 | 8 |
| Religious | 55 | 10 | 10 | 45 |
| Romania | 23 | 7 | 6 | 16 |
| Russia | 46 | 8 | 7 | 38 |
| Saudi Arabia | 8 | 0 | 0 | 8 |
| Spain | 13 | 4 | 3 | 9 |
| Sports | 298 | 128 | 124 | 170 |
| Sweden | 49 | 12 | 12 | 37 |
| Turkey | 4 | 0 | 0 | 4 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 12 | 2 | 2 | 10 |
| United States | 112 | 47 | 45 | 65 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Vietnam | 6 | 0 | 0 | 6 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **cf34e33725b72a40c9bce08fa58d0de96df5d810ff6bed21647581fe9f5b617a**
- International-Playlist.m3u SHA-256: **c74942813cb49a02c4fb5dca968a26a6129311ecd029c4390975e77a4d1f98e5**
