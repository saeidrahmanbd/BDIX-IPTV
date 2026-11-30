# EPG Audit — Published Playlists

Generated: **2026-11-30T06:31:28+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1464 | 859 | 469 | 435 | 469 | 417 | 390 | OK |
| International-Playlist.m3u | 3379 | 1623 | 540 | 485 | 527 | 465 | 1083 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 366 | 13 | 13 | 353 |
| Argentina | 11 | 0 | 0 | 11 |
| Bangladesh | 78 | 5 | 4 | 73 |
| Brazil | 12 | 7 | 7 | 5 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 13 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 9 | 0 | 0 | 9 |
| Costa Rica | 8 | 0 | 0 | 8 |
| Czech Republic | 22 | 17 | 16 | 5 |
| DO | 10 | 1 | 1 | 9 |
| Documentary & Wildlife | 55 | 40 | 32 | 15 |
| Estonia | 5 | 0 | 0 | 5 |
| Fashion TV | 1 | 0 | 0 | 1 |
| France | 21 | 13 | 11 | 8 |
| Germany | 70 | 18 | 12 | 52 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 44 | 34 | 30 | 10 |
| Indian Entertainment | 216 | 166 | 156 | 50 |
| Indian Movies | 89 | 67 | 62 | 22 |
| Indian Music | 72 | 60 | 57 | 12 |
| International | 228 | 62 | 53 | 166 |
| Iran | 12 | 0 | 0 | 12 |
| Italy | 19 | 9 | 9 | 10 |
| Kids | 37 | 22 | 20 | 15 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 13 | 5 | 2 | 8 |
| Netherlands | 10 | 4 | 4 | 6 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 42 | 1 | 1 | 41 |
| Panama | 5 | 0 | 0 | 5 |
| Peru | 7 | 0 | 0 | 7 |
| Poland | 19 | 11 | 10 | 8 |
| Religious | 31 | 7 | 7 | 24 |
| Romania | 23 | 7 | 6 | 16 |
| Russia | 51 | 8 | 7 | 43 |
| Saudi Arabia | 8 | 0 | 0 | 8 |
| Spain | 14 | 4 | 3 | 10 |
| Sports | 182 | 96 | 93 | 86 |
| Sweden | 49 | 12 | 12 | 37 |
| Turkey | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 12 | 2 | 2 | 10 |
| United States | 121 | 50 | 47 | 71 |
| Uzbekistan | 4 | 0 | 0 | 4 |
| Vietnam | 6 | 0 | 0 | 6 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **b387e27fe5bd3a1d67a4a7057d26e7c6f80d7489ff6cc1ffdf6a12ed22373d93**
- International-Playlist.m3u SHA-256: **c74942813cb49a02c4fb5dca968a26a6129311ecd029c4390975e77a4d1f98e5**
