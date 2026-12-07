# EPG Audit — Published Playlists

Generated: **2026-12-07T10:54:33+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1646 | 988 | 525 | 481 | 525 | 472 | 463 | OK |
| International-Playlist.m3u | 4161 | 2413 | 887 | 760 | 873 | 780 | 1526 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 14 | 1 | 0 | 13 |
| Australia | 6 | 3 | 3 | 3 |
| Austria | 8 | 0 | 0 | 8 |
| Bangladesh | 76 | 5 | 4 | 71 |
| Brazil | 12 | 9 | 8 | 3 |
| Bulgaria | 22 | 6 | 4 | 16 |
| Canada | 30 | 19 | 15 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 12 | 0 | 0 | 12 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 60 | 47 | 40 | 13 |
| Documentary & Wildlife | 98 | 58 | 37 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 6 | 0 | 0 | 6 |
| France | 20 | 13 | 11 | 7 |
| Germany | 73 | 17 | 11 | 56 |
| Greece | 7 | 1 | 1 | 6 |
| Hungary | 16 | 7 | 6 | 9 |
| Indian Bangla | 43 | 34 | 29 | 9 |
| Indian Entertainment | 260 | 196 | 183 | 64 |
| Indian Movies | 86 | 61 | 58 | 25 |
| Indian Music | 76 | 63 | 59 | 13 |
| Indonesia | 3 | 0 | 0 | 3 |
| International | 276 | 77 | 66 | 199 |
| Iran | 19 | 0 | 0 | 19 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 9 | 9 | 11 |
| Kids | 159 | 85 | 63 | 74 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 8 | 2 | 2 | 6 |
| North Macedonia | 6 | 0 | 0 | 6 |
| Pakistani | 26 | 2 | 1 | 24 |
| Panama | 4 | 0 | 0 | 4 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 26 | 15 | 11 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 57 | 8 | 8 | 49 |
| Romania | 29 | 11 | 9 | 18 |
| Russia | 47 | 11 | 9 | 36 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 4 | 3 | 3 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 277 | 134 | 116 | 143 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 6 | 0 | 0 | 6 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 3 | 1 | 0 | 2 |
| United Kingdom | 25 | 11 | 10 | 14 |
| United States | 153 | 67 | 64 | 86 |
| Uzbekistan | 4 | 0 | 0 | 4 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **2467021e8c454d3892c2ace30cbd13f0b2eb7de7f0b841e078a0227afa7365cd**
- International-Playlist.m3u SHA-256: **b7cfcff52a6c9fbe60fcb0cdd172baaf13e9011aba9f00a0099535d3c200ea57**
