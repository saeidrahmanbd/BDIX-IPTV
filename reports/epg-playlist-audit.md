# EPG Audit — Published Playlists

Generated: **2026-12-07T14:28:39+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1646 | 987 | 524 | 479 | 524 | 471 | 463 | OK |
| International-Playlist.m3u | 4161 | 2428 | 894 | 778 | 880 | 785 | 1534 | OK |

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
| Canada | 30 | 19 | 14 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 12 | 0 | 0 | 12 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 60 | 47 | 40 | 13 |
| Documentary & Wildlife | 101 | 61 | 44 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 6 | 0 | 0 | 6 |
| France | 20 | 13 | 11 | 7 |
| Germany | 74 | 18 | 12 | 56 |
| Greece | 7 | 1 | 1 | 6 |
| Hungary | 16 | 7 | 6 | 9 |
| Indian Bangla | 44 | 35 | 29 | 9 |
| Indian Entertainment | 262 | 197 | 183 | 65 |
| Indian Movies | 85 | 60 | 58 | 25 |
| Indian Music | 76 | 63 | 59 | 13 |
| Indonesia | 3 | 0 | 0 | 3 |
| International | 273 | 77 | 66 | 196 |
| Iran | 19 | 0 | 0 | 19 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 21 | 10 | 10 | 11 |
| Kids | 159 | 85 | 69 | 74 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 8 | 2 | 2 | 6 |
| North Macedonia | 6 | 0 | 0 | 6 |
| Pakistani | 27 | 2 | 1 | 25 |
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
| Slovakia | 4 | 3 | 3 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 277 | 134 | 117 | 143 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 7 | 0 | 0 | 7 |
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

- IPTV-Playlist.m3u SHA-256: **2ac53f6093a9508ca4436da361dece576a9af05e9752cfdc652e0dbbd79cb6cb**
- International-Playlist.m3u SHA-256: **45403fd66aaaf2b0e060ed240b4eeee0d6c682728d38b0959d7db1894538f6de**
