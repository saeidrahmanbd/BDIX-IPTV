# EPG Audit — Published Playlists

Generated: **2026-12-02T11:19:55+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1635 | 1010 | 510 | 463 | 510 | 452 | 500 | OK |
| International-Playlist.m3u | 4056 | 1846 | 633 | 564 | 619 | 543 | 1213 | OK |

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
| Canada | 27 | 18 | 13 | 9 |
| Chile | 11 | 0 | 0 | 11 |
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
| Indian Bangla | 47 | 35 | 30 | 12 |
| Indian Entertainment | 270 | 201 | 183 | 69 |
| Indian Movies | 88 | 63 | 57 | 25 |
| Indian Music | 77 | 61 | 58 | 16 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 282 | 82 | 68 | 200 |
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
| Poland | 20 | 11 | 9 | 9 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 53 | 9 | 9 | 44 |
| Romania | 29 | 9 | 5 | 20 |
| Russia | 47 | 11 | 11 | 36 |
| Saudi Arabia | 10 | 0 | 0 | 10 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 15 | 4 | 3 | 11 |
| Sports | 230 | 105 | 99 | 125 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 4 | 0 | 0 | 4 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 13 | 3 | 3 | 10 |
| United States | 115 | 50 | 46 | 65 |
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
- International-Playlist.m3u SHA-256: **cc9fa50f281f526bd07d6bb2e0b233e2b633c634b0f2572140fd4a730ab5d43d**
