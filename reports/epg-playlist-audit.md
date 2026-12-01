# EPG Audit — Published Playlists

Generated: **2026-12-01T12:24:25+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1618 | 1010 | 510 | 476 | 508 | 459 | 500 | OK |
| International-Playlist.m3u | 4014 | 2507 | 956 | 823 | 948 | 851 | 1551 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 316 | 6 | 6 | 310 |
| Argentina | 15 | 1 | 0 | 14 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 8 | 0 | 0 | 8 |
| Bangladesh | 76 | 5 | 4 | 71 |
| Brazil | 18 | 10 | 7 | 8 |
| Bulgaria | 24 | 8 | 4 | 16 |
| Canada | 40 | 29 | 24 | 11 |
| Chile | 15 | 0 | 0 | 15 |
| China | 11 | 3 | 3 | 8 |
| Colombia | 9 | 0 | 0 | 9 |
| Costa Rica | 10 | 0 | 0 | 10 |
| Czech Republic | 41 | 31 | 16 | 10 |
| Documentaries | 58 | 43 | 35 | 15 |
| Documentary & Wildlife | 7 | 3 | 3 | 4 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 6 | 0 | 0 | 6 |
| France | 29 | 17 | 15 | 12 |
| Germany | 84 | 26 | 19 | 58 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 36 | 24 | 9 | 12 |
| Indian Bangla | 45 | 34 | 30 | 11 |
| Indian Entertainment | 273 | 202 | 185 | 71 |
| Indian Movies | 86 | 61 | 59 | 25 |
| Indian Music | 77 | 61 | 59 | 16 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 310 | 88 | 79 | 222 |
| Iran | 21 | 0 | 0 | 21 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 34 | 21 | 18 | 13 |
| Kids | 43 | 21 | 19 | 22 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 18 | 9 | 5 | 9 |
| Netherlands | 12 | 5 | 5 | 7 |
| North Macedonia | 4 | 0 | 0 | 4 |
| Pakistani | 28 | 1 | 1 | 27 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 4 | 0 | 0 | 4 |
| Peru | 10 | 0 | 0 | 10 |
| Poland | 45 | 29 | 19 | 16 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 54 | 9 | 9 | 45 |
| Romania | 29 | 8 | 6 | 21 |
| Russia | 61 | 16 | 12 | 45 |
| Saudi Arabia | 12 | 0 | 0 | 12 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 21 | 6 | 5 | 15 |
| Sports | 240 | 104 | 99 | 136 |
| Sweden | 50 | 13 | 12 | 37 |
| Türkiye | 11 | 2 | 1 | 9 |
| Ukraine | 14 | 5 | 5 | 9 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 43 | 23 | 23 | 20 |
| United States | 253 | 127 | 117 | 126 |
| Uzbekistan | 7 | 0 | 0 | 7 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **713e1f1f04105f336386f6c495ad1ca0438633d581a4ba182d5b0b26c2a85c18**
- International-Playlist.m3u SHA-256: **9cbc4240ce6504eda557c184548da82ca4d871d4a94c23bb4c71acb5ead41301**
