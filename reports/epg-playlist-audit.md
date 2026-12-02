# EPG Audit — Published Playlists

Generated: **2026-12-02T08:52:51+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1635 | 1010 | 510 | 464 | 510 | 453 | 500 | OK |
| International-Playlist.m3u | 4029 | 1833 | 629 | 563 | 615 | 539 | 1204 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 368 | 14 | 14 | 354 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 12 | 8 | 8 | 4 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 27 | 18 | 14 | 9 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 6 | 0 | 0 | 6 |
| Costa Rica | 8 | 0 | 0 | 8 |
| Czech Republic | 17 | 12 | 11 | 5 |
| Documentaries | 58 | 43 | 34 | 15 |
| Documentary & Wildlife | 7 | 3 | 3 | 4 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 19 | 13 | 11 | 6 |
| Germany | 71 | 18 | 12 | 53 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 47 | 35 | 31 | 12 |
| Indian Entertainment | 270 | 201 | 184 | 69 |
| Indian Movies | 88 | 63 | 56 | 25 |
| Indian Music | 77 | 61 | 58 | 16 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 279 | 82 | 68 | 197 |
| Iran | 13 | 0 | 0 | 13 |
| Iraq | 2 | 0 | 0 | 2 |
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
| Poland | 19 | 11 | 8 | 8 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 53 | 9 | 9 | 44 |
| Romania | 27 | 7 | 5 | 20 |
| Russia | 47 | 11 | 10 | 36 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 14 | 4 | 3 | 10 |
| Sports | 230 | 105 | 100 | 125 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 4 | 0 | 0 | 4 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 13 | 3 | 3 | 10 |
| United States | 113 | 49 | 45 | 64 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 9 | 0 | 0 | 9 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **8544307980c7978e5cbb61f345e385c37f416a0074d26873575cbca67b390d55**
- International-Playlist.m3u SHA-256: **bc26ae7a87ee7c7ecbe23ad1c1d784131778aefd8b3a62469a41ba6e46616a48**
