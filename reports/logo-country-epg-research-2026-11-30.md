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
- **iptv-org/epg** has no Bangladesh guide source. It retains a legacy EPGShare PK1 channel definition for eight Pakistani services, but the configured upstream PK1 XMLTV file currently returns HTTP 404: https://github.com/iptv-org/epg/blob/master/sites/epgshare01.online/epgshare01.online_PK1.channels.xml ; https://github.com/iptv-org/epg
- **Open-EPG** lists a Pakistan XMLTV file (14 channels) but the visible directory timestamp was 2026-11-21, nine days old at this review; its XML IDs and current/future programme rows were not independently validated. No Bangladesh file is listed: https://www.open-epg.com/app/epgguide.php
- **TV Guide API** advertises Bangladesh and Pakistan coverage, but its current country pages show only 2 Bangladesh channels and 20 Pakistan channels. Its free key provides yesterday's data only; XMLTV export is paid, and its terms prohibit republishing the data as a public feed. It is therefore not eligible for the public repository's EPG pipeline: https://tvguideapi.com/guide/bangladesh ; https://tvguideapi.com/guide/pakistan ; https://tvguideapi.com/documentation/xmltv ; https://tvguideapi.com/terms

### Decision

No new EPG ID was assigned in this pass. The available Open-EPG Pakistan XML requires direct channel-ID and schedule validation before use; TV Guide API data cannot legally be republished as this repository's public XMLTV feed under its published terms. No Bangladesh source with both a verifiable channel match and redistributable schedule data was found. Existing EPG mapping and published guide remain unchanged.

## Integrity

- No stream URLs, entry count, channel IDs, channel numbers, or group order changed.
- Only the three exact country corrections above and one verified Persian language correction were made.
- No placeholder logos or guessed EPG IDs were added.


## Follow-up exact-stream language reconciliation

The following language corrections are supported by the exact stream UUIDs in the YuppTV provider playlist (the same UUIDs appear in this repository's stream URLs) and its explicit `-ENG` stream labels:

- Colour Blind: Hindi → English
- Love 2 Hate TV: und → English
- Outer Vision TV: und → English
- Sci-Fi World: und → English
- Urban Action: und → English
- Chrono: und → English

RiC.today: und → English. Your Family Entertainment's March 2025 release describes RiC.today as its English-language learning channel. https://www.eqs-news.com/news/media/fixfoxi-tv-and-ric-today-set-new-standards-in-family-entertainment-on-magenta-tv-austria/ca042cf8-30fa-4b0d-a6d4-1598c9a40c7d_en

Hadi TV Dua received the existing official Hadi TV network mark already stored in `logos/hadi-tv-1-38c0fcb267a0bae57a0e.png`. The Hadi TV Channels app lists Dua Channel as one of the Hadi TV network's channels, so the shared network wordmark is appropriate. https://apps.apple.com/us/app/hadi-tv-channels/id1078951527 ; https://commons.wikimedia.org/wiki/File:Logo_HadiTV.jpg

## EPG follow-up — Pakistan and Bangladesh

- The iptv-org/epg adapter catalogue does contain a legacy EPGShare PK1 channel definition for eight Pakistani channels (AJK TV, Bolan, PTV Global, PTV Home, PTV National, PTV News, PTV Sports and PTV World): https://github.com/iptv-org/epg/blob/master/sites/epgshare01.online/epgshare01.online_PK1.channels.xml
- However, its configured upstream file `https://epgshare01.online/epgshare01/epg_ripper_PK1.xml.gz` returned HTTP 404 on 2026-11-30. The current EPGShare directory index also does not publish a PK1 file. This is a stale source definition, not a usable guide.
- EPGShare's current `ALL_SOURCES1.txt` does list some South Asian schedules (for example Zee Bangla, Colors Bangla and ARY Digital in UAE/Canada/UK feeds), but those are not verified Pakistan domestic editions. The existing IN1/IN4 feeds are already probed by this repository; their rights remain `REVIEW_REQUIRED` in `epg/source-rights-register.csv`.
- Open-EPG lists a Pakistan XMLTV file with 14 channels, but its directory timestamp was 2026-11-21 (nine days old at the time of this review), and its XML channel IDs/programme rows could not be independently validated. No Bangladesh file is listed. It remains a candidate, not a publishable mapping.
- TV Guide API lists only 2 Bangladesh and 20 Pakistan channels in its country coverage pages. Its free key provides a limited API for research, but XMLTV export is a paid feature and the terms explicitly prohibit republishing the data as a feed/API. It cannot be used to build this public repository guide. https://tvguideapi.com/guide/bangladesh ; https://tvguideapi.com/guide/pakistan ; https://tvguideapi.com/documentation/xmltv ; https://tvguideapi.com/terms
- Teleonline's public EPG project has no BD/PK country feed among its configured source regions; it does not close the domestic coverage gap. https://github.com/teleonline/epg

No new EPG source was activated and no channel IDs were guessed. The existing 673 unmapped playlist identities remain unmapped until a current, schedule-backed, redistributable source is available.


## Corrections to initial EPG-source assessment

The legacy PK1 definition in iptv-org/epg was found during follow-up. It is not a live usable feed: its upstream EPGShare URL returned 404 on 2026-11-30. Open-EPG Pakistan is listed but stale (2026-11-21 last visible timestamp), and its programme rows have not been validated. The source-rights register now records both candidates without enabling them.


### TV Guide API coverage refresh — 2026-11-30

The provider's live country pages now report **2 Bangladesh channels (3 with a schedule today)** and **20 Pakistan channels (27 with a schedule today)**. The free key reads yesterday's schedules; the XMLTV endpoint is explicitly marked as a paid-plan feature. The Terms prohibit republishing or redistributing the underlying data in a public feed, so the API remains unsuitable for this repository's published XMLTV. Sources: https://tvguideapi.com/guide/bangladesh ; https://tvguideapi.com/guide/pakistan ; https://tvguideapi.com/documentation/xmltv ; https://tvguideapi.com/terms
