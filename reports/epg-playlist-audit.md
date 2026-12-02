# EPG Audit — Published Playlists

Generated: **2026-12-02T15:39:15+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1635 | 1010 | 511 | 476 | 511 | 463 | 499 | OK |
| International-Playlist.m3u | 4080 | 2482 | 923 | 798 | 909 | 823 | 1559 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 78 | 5 | 4 | 73 |
| Brazil | 13 | 9 | 8 | 4 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 30 | 19 | 15 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 8 | 0 | 0 | 8 |
| Costa Rica | 9 | 0 | 0 | 9 |
| Czech Republic | 19 | 12 | 11 | 7 |
| Documentaries | 58 | 43 | 35 | 15 |
| Documentary & Wildlife | 97 | 57 | 35 | 40 |
| Dominican Republic | 14 | 1 | 1 | 13 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 19 | 13 | 11 | 6 |
| Germany | 73 | 18 | 12 | 55 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 17 | 7 | 6 | 10 |
| Indian Bangla | 47 | 35 | 31 | 12 |
| Indian Entertainment | 270 | 201 | 186 | 69 |
| Indian Movies | 88 | 63 | 61 | 25 |
| Indian Music | 77 | 61 | 59 | 16 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 282 | 82 | 72 | 200 |
| Iran | 20 | 0 | 0 | 20 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 19 | 9 | 9 | 10 |
| Kids | 144 | 78 | 56 | 66 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 9 | 3 | 3 | 6 |
| North Macedonia | 4 | 0 | 0 | 4 |
| Pakistani | 28 | 2 | 2 | 26 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 26 | 14 | 10 | 12 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 56 | 9 | 9 | 47 |
| Romania | 29 | 9 | 6 | 20 |
| Russia | 48 | 12 | 10 | 36 |
| Saudi Arabia | 9 | 0 | 0 | 9 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 306 | 141 | 124 | 165 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 25 | 11 | 11 | 14 |
| United States | 152 | 73 | 69 | 79 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **f27ddda5daa2a2e788b90bc3b24393b9c04e9dbd78fd68c9610d19123cbb96b1**
- International-Playlist.m3u SHA-256: **ef9c334a5cd205868cbe8917604824980526783e83df980d4638ba9fd12b31fb**
