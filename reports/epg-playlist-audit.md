# EPG Audit — Published Playlists

Generated: **2026-12-04T05:40:33+00:00**

This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.

| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IPTV-Playlist.m3u | 1626 | 995 | 497 | 444 | 497 | 432 | 498 | OK |
| International-Playlist.m3u | 4122 | 2448 | 900 | 781 | 886 | 781 | 1548 | OK |

## Group coverage

| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 13 | 9 | 8 | 4 |
| Bulgaria | 22 | 6 | 4 | 16 |
| Canada | 30 | 19 | 14 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 7 | 0 | 0 | 7 |
| Costa Rica | 9 | 0 | 0 | 9 |
| Czech Republic | 21 | 12 | 11 | 9 |
| Documentaries | 57 | 43 | 33 | 14 |
| Documentary & Wildlife | 96 | 56 | 40 | 40 |
| Dominican Republic | 15 | 1 | 1 | 14 |
| Estonia | 7 | 0 | 0 | 7 |
| France | 20 | 13 | 11 | 7 |
| Germany | 72 | 18 | 12 | 54 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 15 | 7 | 6 | 8 |
| Indian Bangla | 44 | 34 | 28 | 10 |
| Indian Entertainment | 260 | 192 | 177 | 68 |
| Indian Movies | 84 | 59 | 53 | 25 |
| Indian Music | 80 | 63 | 58 | 17 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 277 | 77 | 63 | 200 |
| Iran | 20 | 0 | 0 | 20 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 10 | 10 | 10 |
| Kids | 138 | 73 | 57 | 65 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 10 | 5 | 5 | 5 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 27 | 2 | 2 | 25 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 6 | 0 | 0 | 6 |
| Poland | 25 | 14 | 11 | 11 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 58 | 9 | 9 | 49 |
| Romania | 32 | 12 | 9 | 20 |
| Russia | 45 | 11 | 11 | 34 |
| Saudi Arabia | 10 | 0 | 0 | 10 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 298 | 137 | 121 | 161 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 25 | 12 | 12 | 13 |
| United States | 152 | 72 | 68 | 80 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Interpretation

- Mapped IDs means a playlist identity was connected to a source XMLTV ID.
- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.
- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.
- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.


## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **f395b1103799e242ca5a10c87865e2814344a5cbde85df73e066146ba1c598c5**
- International-Playlist.m3u SHA-256: **0e9cc4689edd6ebeabf52fda7598c75eec548e22cd898f500a48d33f91fa178c**
