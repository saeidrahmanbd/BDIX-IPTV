# Logo, country and EPG research — 2026-11-30

## Exact artwork localized

| Playlist channel | Local file | Source | Match basis |
|---|---|---|---|
| DSports 1 | `logos/dsports.png` | [tv-logo/tv-logos — DSports Latin America](https://github.com/tv-logo/tv-logos/blob/main/countries/world-latin-america/dsports-lam.png); [Wikimedia Commons DSports logo](https://commons.wikimedia.org/wiki/File:DSports_logo_2022.svg) | Official DSports brand wordmark; channel is a numbered DSports service. Wikimedia identifies the mark as Vrio Corp./DSports and tags the text logo public domain. |
| RugbyPass TV | `logos/rugby-pass-tv-int.png` | [tv-logo/tv-logos — RugbyPass TV International](https://github.com/tv-logo/tv-logos/blob/main/countries/international/rugby-pass-tv-int.png); [World Rugby brand toolkit](https://resources.worldrugby-rims.pulselive.com/worldrugby/document/2024/08/01/84aa9be3-7664-45d3-b1cb-0895db45f7a1/World-Rugby-TMCO-Content-Toolkit-Vol-1.pdf) | Exact RugbyPass TV wordmark; the World Rugby toolkit identifies RugbyPass TV as its official OTT platform. |

The two source images were added as binary files under `logos/`, then assigned to the matching exact channel IDs. The logo source catalogue now recognizes both files. No generic sport or genre artwork was substituted.

## Country and language corrections

- **FX2** — `tvg-country=IR`, `tvg-language=fas`. Its broadcaster site and independent channel records identify the Iran feed and Persian audio: https://fxtv2.wns.live/ ; https://invisiblenetwork.ai/live/FX2.ir
- **Popflix** — `tvg-country=GB`. Samsung's UK channel lineup lists Popflix, and the exact ID `GBAJ400045P5` is the UK Samsung feed: https://images.samsung.com/is/content/samsung/assets/uk/tvs/smart-tv/samsung-tv-plus/u/Samsung_TVP_UK_Channel_Descriptions_2022_06_16_English.pdf ; https://github.com/apistech/project/blob/main/playlists/samsungtvplus_all.m3u
- **Первый Музыкальный RU BY** — `tvg-country=BY`. The exact stream endpoint `rtmp.one.by:2200` is listed for this RU BY feed and public channel directories classify it as Belarus: https://github.com/Ivan070377/Russia-TV/blob/main/%22%22%22%D0%A0%D0%BE%D1%81%D1%81%D0%B8%D1%8F.m3u ; https://iptvcat.net/europe/2

## EPG source research

### Public sources checked

- **iptv-epg.org** currently publishes country XMLTV files for 42 markets, including India, but not Bangladesh or Pakistan: https://iptv-epg.org/guides
- **epg.pw** publishes country XMLTV files for 21 markets, including India, but not Bangladesh or Pakistan: https://epg.pw/xmltv.html?lang=en
- **iptv-org/epg** lists no Bangladesh or Pakistan guide source in its current supported-site catalogue; its documented model uses supported site grabbers and exact XMLTV channel IDs: https://github.com/iptv-org/epg/blob/master/SITES.md ; https://github.com/iptv-org/epg
- **Open-EPG** has a Pakistan XMLTV file (14 channels, up to two days of listings, rebuilt at least twice daily) but no Bangladesh file. The XML itself could not be independently fetched/parsed in this environment, so no IDs were added: https://www.open-epg.com/app/epgguide.php
- **TV Guide API** advertises Bangladesh and Pakistan coverage, but its current country pages show only 2 Bangladesh channels and 18 Pakistan channels. Its free key provides yesterday's data only; XMLTV export is paid, and its terms prohibit republishing the data as a public feed. It is therefore not eligible for the public repository's EPG pipeline: https://tvguideapi.com/guide/bangladesh ; https://tvguideapi.com/guide/pakistan ; https://tvguideapi.com/documentation/xmltv ; https://tvguideapi.com/terms

### Decision

No new EPG ID was assigned in this pass. The available Open-EPG Pakistan XML requires direct channel-ID and schedule validation before use; TV Guide API data cannot legally be republished as this repository's public XMLTV feed under its published terms. No Bangladesh source with both a verifiable channel match and redistributable schedule data was found. Existing EPG mapping and published guide remain unchanged.

## Integrity

- No stream URLs, entry count, channel IDs, channel numbers, or group order changed.
- Only the three exact country corrections above and one verified Persian language correction were made.
- No placeholder logos or guessed EPG IDs were added.
