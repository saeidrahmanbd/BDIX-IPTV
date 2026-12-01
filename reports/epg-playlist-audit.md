# EPG Audit — Published Playlists

Generated: **2026-12-01T01:54:48+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1923 | 1230 | 594 | 537 | 594 | 517 | 636 | OK |
| International-Playlist.m3u | 3384 | 1584 | 531 | 479 | 519 | 459 | 1053 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 365 | 12 | 12 | 353 |
| Argentina | 10 | 0 | 0 | 10 |
| Bangladesh | 82 | 5 | 3 | 77 |
| Brazil | 12 | 7 | 7 | 5 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 13 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 6 | 0 | 0 | 6 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 17 | 12 | 11 | 5 |
| DO | 11 | 1 | 1 | 10 |
| Documentary & Wildlife | 59 | 44 | 35 | 15 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 18 | 13 | 11 | 5 |
| Germany | 70 | 18 | 11 | 52 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 13 | 7 | 6 | 6 |
| Indian Bangla | 45 | 34 | 30 | 11 |
| Indian Entertainment | 234 | 174 | 163 | 60 |
| Indian Movies | 97 | 71 | 64 | 26 |
| Indian Music | 82 | 64 | 59 | 18 |
| International | 398 | 130 | 109 | 268 |
| Iran | 13 | 0 | 0 | 13 |
| Italy | 17 | 9 | 9 | 8 |
| Kids | 39 | 22 | 20 | 17 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 12 | 5 | 2 | 7 |
| Netherlands | 8 | 3 | 3 | 5 |
| North Macedonia | 3 | 0 | 0 | 3 |
| Pakistani | 40 | 1 | 1 | 39 |
| Panama | 5 | 0 | 0 | 5 |
| Peru | 7 | 0 | 0 | 7 |
| Poland | 18 | 10 | 9 | 8 |
| Religious | 55 | 9 | 9 | 46 |
| Romania | 23 | 7 | 6 | 16 |
| Russia | 29 | 6 | 6 | 23 |
| Saudi Arabia | 8 | 0 | 0 | 8 |
| Spain | 13 | 4 | 3 | 9 |
| Sports | 298 | 129 | 124 | 169 |
| Sweden | 49 | 12 | 12 | 37 |
| Turkey | 4 | 0 | 0 | 4 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 12 | 2 | 2 | 10 |
| United States | 112 | 46 | 44 | 66 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Vietnam | 6 | 0 | 0 | 6 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **4ab2ad60269c64962a0501d05f7ae2f68859d2d7b0c34a2758329cf47fb3ce45**
- International-Playlist.m3u SHA-256: **ca8284fcecd8a38726922692f3bac8887fb09986bc1341127174047e9dac33b7**
