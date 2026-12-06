# EPG Audit — Published Playlists

Generated: **2026-12-06T12:51:46+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1613 | 981 | 521 | 478 | 521 | 470 | 460 | OK |
| International-Playlist.m3u | 4153 | 2401 | 884 | 773 | 870 | 780 | 1517 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 13 | 1 | 0 | 12 |
| Australia | 6 | 3 | 3 | 3 |
| Austria | 8 | 0 | 0 | 8 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 12 | 9 | 8 | 3 |
| Bulgaria | 22 | 6 | 4 | 16 |
| Canada | 30 | 19 | 14 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 10 | 0 | 0 | 10 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 60 | 47 | 40 | 13 |
| Documentary & Wildlife | 98 | 58 | 42 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 7 | 0 | 0 | 7 |
| France | 20 | 13 | 11 | 7 |
| Germany | 74 | 18 | 12 | 56 |
| Greece | 7 | 1 | 1 | 6 |
| Hungary | 16 | 7 | 6 | 9 |
| Indian Bangla | 44 | 34 | 28 | 10 |
| Indian Entertainment | 256 | 194 | 180 | 62 |
| Indian Movies | 88 | 61 | 58 | 27 |
| Indian Music | 75 | 62 | 58 | 13 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 266 | 74 | 63 | 192 |
| Iran | 19 | 0 | 0 | 19 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 9 | 9 | 11 |
| Kids | 159 | 84 | 68 | 75 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 8 | 2 | 2 | 6 |
| North Macedonia | 6 | 0 | 0 | 6 |
| Pakistani | 25 | 2 | 2 | 23 |
| Panama | 4 | 0 | 0 | 4 |
| Paraguay | 4 | 0 | 0 | 4 |
| Peru | 5 | 0 | 0 | 5 |
| Poland | 26 | 15 | 12 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Qatar | 1 | 0 | 0 | 1 |
| Religious | 57 | 8 | 8 | 49 |
| Romania | 29 | 11 | 9 | 18 |
| Russia | 47 | 11 | 11 | 36 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 4 | 3 | 3 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 276 | 134 | 120 | 142 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 6 | 0 | 0 | 6 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 3 | 1 | 0 | 2 |
| United Kingdom | 25 | 11 | 11 | 14 |
| United States | 154 | 68 | 65 | 86 |
| Uzbekistan | 4 | 0 | 0 | 4 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **7231d50770ecbab8bf6065e32b7663130aaef2711c2352a51fb8949631e449c5**
- International-Playlist.m3u SHA-256: **d5d2a3fa5461e7cfecb0f489f976899b95cb135930c013b6c0a7450b10963d2f**
