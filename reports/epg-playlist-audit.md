# EPG Audit — Published Playlists

Generated: **2026-12-06T04:19:31+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1627 | 995 | 497 | 452 | 497 | 442 | 498 | OK |
| International-Playlist.m3u | 4115 | 2423 | 890 | 777 | 876 | 784 | 1533 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 13 | 9 | 8 | 4 |
| Bulgaria | 22 | 6 | 4 | 16 |
| Canada | 30 | 19 | 14 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 7 | 0 | 0 | 7 |
| Costa Rica | 9 | 0 | 0 | 9 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 57 | 43 | 34 | 14 |
| Documentary & Wildlife | 96 | 56 | 41 | 40 |
| Dominican Republic | 13 | 1 | 1 | 12 |
| Estonia | 7 | 0 | 0 | 7 |
| France | 20 | 13 | 11 | 7 |
| Germany | 72 | 17 | 11 | 55 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 17 | 7 | 6 | 10 |
| Indian Bangla | 44 | 34 | 28 | 10 |
| Indian Entertainment | 259 | 192 | 178 | 67 |
| Indian Movies | 83 | 58 | 55 | 25 |
| Indian Music | 80 | 63 | 59 | 17 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 274 | 77 | 66 | 197 |
| Iran | 20 | 0 | 0 | 20 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 10 | 10 | 10 |
| Kids | 138 | 73 | 57 | 65 |
| Lebanon | 5 | 1 | 0 | 4 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 8 | 2 | 2 | 6 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 28 | 2 | 2 | 26 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 4 | 0 | 0 | 4 |
| Peru | 5 | 0 | 0 | 5 |
| Poland | 25 | 14 | 11 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 58 | 9 | 9 | 49 |
| Romania | 32 | 12 | 9 | 20 |
| Russia | 45 | 11 | 11 | 34 |
| Saudi Arabia | 10 | 0 | 0 | 10 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 298 | 137 | 121 | 161 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 25 | 12 | 12 | 13 |
| United States | 147 | 68 | 64 | 79 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **a24da0ecb763096781c75fb09a5d0a87ccb1db6d21fba791c79fcdb3ab6990d9**
- International-Playlist.m3u SHA-256: **f921502620efc3ffbe60d25849da3b1d8d4d22aa5dcbac71584b063039dbe78b**
