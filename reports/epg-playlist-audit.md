# EPG Audit — Published Playlists

Generated: **2026-12-02T02:47:46+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1634 | 1010 | 510 | 462 | 510 | 448 | 500 | OK |
| International-Playlist.m3u | 4004 | 1744 | 597 | 530 | 583 | 502 | 1147 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 368 | 14 | 14 | 354 |
| Argentina | 10 | 0 | 0 | 10 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 12 | 8 | 8 | 4 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 13 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 6 | 0 | 0 | 6 |
| Costa Rica | 8 | 0 | 0 | 8 |
| Czech Republic | 17 | 12 | 11 | 5 |
| DO | 10 | 1 | 1 | 9 |
| Documentaries | 58 | 43 | 34 | 15 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 19 | 13 | 11 | 6 |
| Germany | 71 | 18 | 12 | 53 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 45 | 33 | 28 | 12 |
| Indian Entertainment | 264 | 195 | 177 | 69 |
| Indian Movies | 84 | 59 | 51 | 25 |
| Indian Music | 77 | 61 | 58 | 16 |
| International | 294 | 86 | 70 | 208 |
| Iran | 12 | 0 | 0 | 12 |
| Italy | 18 | 9 | 9 | 9 |
| Kids | 40 | 23 | 21 | 17 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 12 | 5 | 2 | 7 |
| Netherlands | 9 | 3 | 3 | 6 |
| North Macedonia | 3 | 0 | 0 | 3 |
| Pakistani | 28 | 1 | 1 | 27 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 19 | 11 | 9 | 8 |
| Religious | 52 | 9 | 9 | 43 |
| Romania | 27 | 7 | 5 | 20 |
| Russia | 45 | 10 | 10 | 35 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Spain | 14 | 4 | 3 | 10 |
| Sports | 230 | 105 | 100 | 125 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 4 | 0 | 0 | 4 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 13 | 3 | 3 | 10 |
| United States | 112 | 47 | 43 | 65 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Vietnam | 9 | 0 | 0 | 9 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **146872b8b905525b128d7c029d974c6bf68cc0f33452a0c45eae48f23ebe136d**
- International-Playlist.m3u SHA-256: **851edb0d1dec159ae505815d64ec3f67c0ea8dccf006590678da4c04e8802ce9**
