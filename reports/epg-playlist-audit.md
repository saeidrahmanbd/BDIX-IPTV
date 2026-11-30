# EPG Audit — Published Playlists

Generated: **2026-11-30T01:13:38+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1380 | 782 | 455 | 420 | 455 | 402 | 327 | OK |
| International-Playlist.m3u | 3379 | 1593 | 518 | 461 | 505 | 442 | 1075 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 366 | 13 | 13 | 353 |
| Argentina | 10 | 0 | 0 | 10 |
| Bangladesh | 78 | 5 | 4 | 73 |
| Brazil | 12 | 7 | 7 | 5 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 25 | 18 | 14 | 7 |
| Chile | 10 | 0 | 0 | 10 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 8 | 0 | 0 | 8 |
| Costa Rica | 8 | 0 | 0 | 8 |
| Czech Republic | 22 | 17 | 16 | 5 |
| DO | 10 | 1 | 1 | 9 |
| Documentary & Wildlife | 55 | 40 | 32 | 15 |
| Estonia | 6 | 0 | 0 | 6 |
| Fashion TV | 1 | 0 | 0 | 1 |
| France | 24 | 13 | 11 | 11 |
| Germany | 71 | 18 | 12 | 53 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 42 | 32 | 30 | 10 |
| Indian Entertainment | 205 | 156 | 145 | 49 |
| Indian Movies | 84 | 63 | 57 | 21 |
| Indian Music | 72 | 60 | 57 | 12 |
| International | 184 | 54 | 45 | 130 |
| Iran | 11 | 0 | 0 | 11 |
| Italy | 19 | 9 | 9 | 10 |
| Kids | 37 | 22 | 20 | 15 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 13 | 5 | 2 | 8 |
| Netherlands | 11 | 5 | 5 | 6 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 29 | 1 | 1 | 28 |
| Panama | 5 | 0 | 0 | 5 |
| Peru | 7 | 0 | 0 | 7 |
| Poland | 19 | 11 | 9 | 8 |
| Religious | 30 | 6 | 6 | 24 |
| Romania | 28 | 8 | 7 | 20 |
| Russia | 50 | 7 | 5 | 43 |
| Saudi Arabia | 8 | 0 | 0 | 8 |
| Spain | 14 | 4 | 3 | 10 |
| Sports | 170 | 92 | 89 | 78 |
| Sweden | 49 | 12 | 12 | 37 |
| Turkey | 12 | 0 | 0 | 12 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Kingdom | 12 | 2 | 2 | 10 |
| United States | 133 | 52 | 48 | 81 |
| Uzbekistan | 5 | 0 | 0 | 5 |
| Vietnam | 6 | 0 | 0 | 6 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **a1ba366fd962cc8dfcae4f582938bc7c0632fa21f4a8e5006ee918dfd6f103d7**
- International-Playlist.m3u SHA-256: **ef435fd4b91b419a56f066accff06ea6d547a9a61c51a1cc845a27ea86d8c944**
