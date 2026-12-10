# EPG Audit — Published Playlists

Generated: **2026-12-10T07:04:47+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1643 | 985 | 519 | 477 | 519 | 469 | 466 | OK |
| International-Playlist.m3u | 4170 | 2361 | 889 | 765 | 874 | 788 | 1472 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 15 | 15 | 377 |
| Argentina | 13 | 1 | 1 | 12 |
| Australia | 6 | 3 | 3 | 3 |
| Austria | 8 | 0 | 0 | 8 |
| Bangladesh | 74 | 5 | 4 | 69 |
| Brazil | 12 | 9 | 8 | 3 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 30 | 19 | 15 | 11 |
| Chile | 9 | 0 | 0 | 9 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 11 | 1 | 0 | 10 |
| Costa Rica | 7 | 0 | 0 | 7 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 61 | 46 | 39 | 15 |
| Documentary & Wildlife | 100 | 60 | 39 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 6 | 0 | 0 | 6 |
| France | 20 | 13 | 11 | 7 |
| Germany | 72 | 18 | 12 | 54 |
| Greece | 6 | 1 | 1 | 5 |
| Hungary | 16 | 7 | 6 | 9 |
| Indian Bangla | 44 | 35 | 30 | 9 |
| Indian Entertainment | 260 | 196 | 183 | 64 |
| Indian Movies | 88 | 61 | 59 | 27 |
| Indian Music | 78 | 64 | 60 | 14 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 273 | 76 | 65 | 197 |
| Iran | 19 | 0 | 0 | 19 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 9 | 9 | 11 |
| Kids | 159 | 86 | 64 | 73 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 8 | 2 | 2 | 6 |
| North Macedonia | 6 | 0 | 0 | 6 |
| Pakistani | 26 | 2 | 2 | 24 |
| Panama | 4 | 0 | 0 | 4 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 26 | 15 | 11 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Qatar | 1 | 0 | 0 | 1 |
| Religious | 60 | 9 | 9 | 51 |
| Romania | 32 | 15 | 13 | 17 |
| Russia | 39 | 12 | 10 | 27 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 16 | 4 | 3 | 12 |
| Sports | 263 | 127 | 111 | 136 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 6 | 0 | 0 | 6 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 3 | 1 | 0 | 2 |
| United Kingdom | 24 | 10 | 9 | 14 |
| United States | 153 | 67 | 64 | 86 |
| Uzbekistan | 4 | 0 | 0 | 4 |
| Vietnam | 9 | 0 | 0 | 9 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **d9f6a798e3b3be41e15f753371c22f677c1012cdaade7e652de05206dc4ffcfd**
- International-Playlist.m3u SHA-256: **6715c14c74748a287e8bd9d5c4dd029dcdfa2fd1d42018ecdb29a50bd5c9cbc6**
