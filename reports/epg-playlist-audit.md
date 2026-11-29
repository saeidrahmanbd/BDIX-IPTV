# EPG Audit — Published Playlists

Generated: **2026-11-29T07:40:27+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1379 | 780 | 453 | 419 | 453 | 401 | 327 | OK |
| International-Playlist.m3u | 3330 | 2067 | 767 | 665 | 754 | 675 | 1300 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 366 | 13 | 13 | 353 |
| Argentina | 11 | 0 | 0 | 11 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 12 | 7 | 7 | 5 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 13 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 9 | 0 | 0 | 9 |
| Costa Rica | 8 | 0 | 0 | 8 |
| Czech Republic | 22 | 17 | 16 | 5 |
| DO | 11 | 1 | 1 | 10 |
| Documentary & Wildlife | 157 | 103 | 79 | 54 |
| Estonia | 6 | 0 | 0 | 6 |
| Fashion TV | 2 | 1 | 0 | 1 |
| France | 24 | 13 | 11 | 11 |
| Germany | 71 | 18 | 12 | 53 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 43 | 33 | 29 | 10 |
| Indian Entertainment | 206 | 157 | 146 | 49 |
| Indian Movies | 84 | 63 | 60 | 21 |
| Indian Music | 72 | 60 | 56 | 12 |
| International | 188 | 54 | 45 | 134 |
| Iran | 11 | 0 | 0 | 11 |
| Italy | 19 | 9 | 9 | 10 |
| Kids | 156 | 79 | 64 | 77 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 13 | 5 | 2 | 8 |
| Netherlands | 11 | 5 | 5 | 6 |
| News | 1 | 0 | 0 | 1 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 22 | 1 | 0 | 21 |
| Panama | 5 | 0 | 0 | 5 |
| Peru | 7 | 0 | 0 | 7 |
| Poland | 19 | 11 | 10 | 8 |
| Religious | 38 | 6 | 6 | 32 |
| Romania | 28 | 8 | 7 | 20 |
| Russia | 50 | 7 | 7 | 43 |
| Saudi Arabia | 8 | 0 | 0 | 8 |
| Spain | 14 | 4 | 3 | 10 |
| Sports | 264 | 134 | 122 | 130 |
| Sweden | 49 | 12 | 12 | 37 |
| Turkey | 13 | 0 | 0 | 13 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 12 | 2 | 2 | 10 |
| United States | 135 | 52 | 49 | 83 |
| Uzbekistan | 5 | 0 | 0 | 5 |
| Vietnam | 6 | 0 | 0 | 6 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **6b2c59026ddd038358936ceb8e9b9b892c3d42d57d5bba9997179fde64444071**
- International-Playlist.m3u SHA-256: **8d35224143c712a80de8e6327c66c8e9c706dca0ea17583027333cbf98efc5ff**
