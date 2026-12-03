# EPG Audit — Published Playlists

Generated: **2026-12-03T09:43:18+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1620 | 995 | 497 | 445 | 497 | 438 | 498 | OK |
| International-Playlist.m3u | 4096 | 2449 | 898 | 780 | 884 | 790 | 1551 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 13 | 9 | 8 | 4 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 30 | 19 | 14 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 7 | 0 | 0 | 7 |
| Costa Rica | 9 | 0 | 0 | 9 |
| Czech Republic | 21 | 12 | 11 | 9 |
| Documentaries | 57 | 43 | 34 | 14 |
| Documentary & Wildlife | 97 | 57 | 41 | 40 |
| Dominican Republic | 15 | 1 | 1 | 14 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 19 | 13 | 11 | 6 |
| Germany | 73 | 18 | 12 | 55 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 17 | 7 | 6 | 10 |
| Indian Bangla | 44 | 34 | 28 | 10 |
| Indian Entertainment | 259 | 191 | 176 | 68 |
| Indian Movies | 84 | 59 | 52 | 25 |
| Indian Music | 80 | 63 | 58 | 17 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 274 | 77 | 63 | 197 |
| Iran | 20 | 0 | 0 | 20 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 10 | 10 | 10 |
| Kids | 140 | 74 | 58 | 66 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 11 | 5 | 5 | 6 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 28 | 2 | 2 | 26 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 26 | 14 | 11 | 12 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 58 | 9 | 9 | 49 |
| Romania | 29 | 9 | 6 | 20 |
| Russia | 46 | 11 | 11 | 35 |
| Saudi Arabia | 10 | 0 | 0 | 10 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 299 | 138 | 123 | 161 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 27 | 13 | 13 | 14 |
| United States | 151 | 71 | 67 | 80 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **0131d84eb38482b48764906691dabdb4bc1eb5510a5c70dc761d2aec79507382**
- International-Playlist.m3u SHA-256: **cfcd350b279064d2a82419365636617a5b340a40aae1f3a71f5990d35275fc41**
