# EPG Audit — Published Playlists

Generated: **2026-12-09T03:29:14+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1646 | 987 | 525 | 482 | 525 | 477 | 462 | OK |
| International-Playlist.m3u | 4172 | 2370 | 891 | 777 | 876 | 788 | 1479 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 15 | 15 | 377 |
| Argentina | 14 | 1 | 1 | 13 |
| Australia | 6 | 3 | 3 | 3 |
| Austria | 8 | 0 | 0 | 8 |
| Bangladesh | 73 | 5 | 4 | 68 |
| Brazil | 12 | 9 | 8 | 3 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 30 | 19 | 14 | 11 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 10 | 1 | 0 | 9 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 60 | 47 | 40 | 13 |
| Documentary & Wildlife | 100 | 60 | 42 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 6 | 0 | 0 | 6 |
| France | 20 | 13 | 11 | 7 |
| Germany | 72 | 18 | 12 | 54 |
| Greece | 6 | 1 | 1 | 5 |
| Hungary | 14 | 7 | 6 | 7 |
| Indian Bangla | 44 | 35 | 29 | 9 |
| Indian Entertainment | 260 | 196 | 182 | 64 |
| Indian Movies | 85 | 60 | 58 | 25 |
| Indian Music | 76 | 63 | 59 | 13 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 270 | 77 | 66 | 193 |
| Iran | 19 | 0 | 0 | 19 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 21 | 10 | 10 | 11 |
| Kids | 158 | 85 | 69 | 73 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 7 | 2 | 2 | 5 |
| North Macedonia | 6 | 0 | 0 | 6 |
| Pakistani | 27 | 2 | 2 | 25 |
| Panama | 4 | 0 | 0 | 4 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 26 | 15 | 12 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 57 | 8 | 8 | 49 |
| Romania | 29 | 11 | 9 | 18 |
| Russia | 47 | 11 | 11 | 36 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 16 | 4 | 3 | 12 |
| Sports | 276 | 135 | 121 | 141 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 6 | 0 | 0 | 6 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 3 | 1 | 0 | 2 |
| United Kingdom | 24 | 10 | 9 | 14 |
| United States | 152 | 67 | 64 | 85 |
| Uzbekistan | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **1729648e6bf4e65d55f9d1027099fdb987177446a0ddecf8763fbf619b3001ee**
- International-Playlist.m3u SHA-256: **c0021f2427848f11fed2de022e4a9469e9956befdf876a4f23d25cd1f9eeffbe**
