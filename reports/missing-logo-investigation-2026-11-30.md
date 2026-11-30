# Remaining missing-logo investigation — 2026-11-30

## Results

The initial count was 52 missing logo paths in regular groups. This pass localized two exact broadcaster/platform logos as new repository assets (DSports 1 and RugbyPass TV), and assigned an existing exact Hadi TV network logo to its own Dua Channel. The remaining count is **49**.

No similar-looking assets were substituted. In particular:
- Cinevault 80s/Westerns were not assigned to Cinevault Murder and Mayhem.
- Cowboy Channel Canada / Cowboy Movie Channel were not assigned to Cowboy TV.
- Pluto TV Wild West was not assigned to Wild West TV.
- Pickleball Now was not assigned to Pickle TV.
- Outdoor Channel was not assigned to SportOutdoor TV.
- The Win Sports mark was not assigned to Win+ Sport.
- Generic Quran TV/Saudi Quran artwork was not assigned to Qatar Quran TV or Al-Ataba Al-Alawiya Quran TV.
- The generic Sky Sports logo was not assigned to Sky Sports GT or Sky Sport LaLiga.

## Exact source matches found, but not localized

YuppTV's own CDN artwork references are identifiable for these exact YuppTV channel/stream identities. The stream UUIDs in the source playlist match the UUIDs in this repository's stream URLs:
- Colour Blind — `idvans.png`
- Best Thriller TV — `ewehpt.png`
- Horror TV — `horror-tv.png`
- Kung Fu — `kung-fu.png`
- Love 2 Hate TV — `vfjgky.png`
- Outer Vision TV — `ewwdxf.png`
- Sci-Fi World — `oxsgsi.png`
- Tensions TV — `tensions-tv.png`
- Urban Action — `urban-action.png`
- Chrono TV — `imwzux.png`

The original assets are hosted at `https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/`. The exact image URLs were confirmed from the YuppTV CDN references in a public playlist. Binary retrieval from the CDN was unavailable in the current execution environment, so **none of these were replaced with remote links or fabricated local images**. Source evidence: https://sultanovic.info/forum/12-2347-100

Other exact source leads:
- **Genie K-Drama / Genie K-Movie:** official Samsung TV Plus feed IDs and square-logo endpoints are present in Samsung's channel playlist; the binary images could not be localized here. https://github.com/apistech/project/blob/main/playlists/samsungtvplus_all.m3u
- **Popflix:** Samsung's UK channel guide explicitly lists Popflix and its logo; the channel's UK market is already reflected in metadata. https://images.samsung.com/is/content/samsung/assets/uk/tvs/smart-tv/samsung-tv-plus/u/Samsung_TVP_UK_Channel_Descriptions_2022_06_16_English.pdf
- **Oye Music:** JioTV's channel directory supplies a dedicated Oye Music logo URL; it is not in the local repository and the current stream endpoint is a separate provider feed, so no cross-provider logo was copied. https://github.com/playtvdxb/jio-epg/blob/main/channels.json
- **Sky Sport LaLiga:** exact Sky Sports LaLiga México SVG artwork is documented by TV Channel Lists, but no local copy was obtained. The repository's generic Sky Sports artwork was rejected. https://www.tvchannellists.com/wiki/File:Sky_Sports_LaLiga.svg
- **Muslim Network TV:** its official media kit and live page expose the broadcaster's globe/wordmark, but no reusable local logo file was obtained. https://www.muslimnetwork.tv/wp-content/uploads/2024/03/Muslim-Network-TV-Media-Kit.pdf
- **Qatar Quran TV:** Qatar Media Corporation's dedicated Holy Quran channel logo is shown in the official launch coverage; the repository's generic Quran marks are not the same artwork. https://qna.org.qa/en/news/news-details?date=16%2F02%2F2026&id=qatar-media-corporation-to-launch-dedicated-holy-quran-tv-channel-at-start-of-ramadan
- **Rana Cable TV / Rana Cable Music:** Jagobd lists these exact channels, but the review did not locate a verified local logo file. https://www.jagobd.com/category/bangla-channel
- **Comedy Tadka:** the YuppTV channel catalogue uses the spelling "Comedy Takda"; no exact channel-logo binary was recovered. https://ibdf.com/wp-content/uploads/2026/04/CP_06042026.pdf
- **Cinevault Murder and Mayhem:** the playlist stream is a Roku/Wurl Cinevault feed, but the available local Cinevault artwork is for 80s and Westerns, not Murder and Mayhem. https://gitlab.openpli.org/openpli/hanssettings/-/blob/master/e2_hanssettings_19e_23e/userbouquet.stream_usa.tv

## Remaining 49 active logo gaps

| Group | Channel | tvg-id | Country | Language |
|---|---|---|---|---|
| Indian Bangla | Rana Cable TV | `RanaCableTV.in` | IN | ben |
| Indian Movies | Colour Blind | `ColourBlind.intl` | IN | eng |
| Indian Movies | Rana Cables | `custom.ranacables` | IN | und |
| Indian Music | Oye Music | `OyeMusic.in` | IN | hin |
| Indian Music | Rana Cable Music | `custom.ranacablemusic` | IN | und |
| Indian Entertainment | Comedy Tadka | `ComedyTadka.intl` | IN | hin |
| International | Best Thriller TV | `BestThrillerTV.intl` | — | und |
| International | Cinevault Murder and Mayhem | `CinevaultMurder.us` | US | und |
| International | EN / FX2 | `FX2` | IR | fas |
| International | Four in a Bed | `FourinaBed.intl` | GB | eng |
| International | Genie K-Drama | `US2000012KX` | US | und |
| International | Genie K-Movie | `US200001137` | US | und |
| International | Horror TV | `HorrorTV.intl` | — | eng |
| International | Kung Fu+ | `KungFuPlus.intl` | — | eng |
| International | Love 2 Hate TV | `Love2HateTV.intl` | — | eng |
| International | Outer Vision TV | `OuterVisionTV.intl` | — | eng |
| International | Persiana Vibe | `PersianaVibe.fr@HD` | FR | fas |
| International | Popflix | `GBAJ400045P5` | GB | und |
| International | Sci-Fi World | `SciFiWorld.intl` | — | eng |
| International | Silent Witness & New Tricks | `SilentWitness.uk` | GB | und |
| International | Space Series | `SpaceSeries.intl` | — | eng |
| International | Tensions TV | `TensionsTV.intl` | — | eng |
| International | Unchained TV | `UnchainedTV.intl` | — | eng |
| International | Urban Action | `UrbanAction.us` | US | eng |
| International | Vevo Schlager Pop | `custom.vevoschlagerpop` | DE | deu |
| International | Wild West TV | `WildWestTV.us` | US | eng |
| International | Wipeout Xtra Powered by Banijay | `Wipeout Xtra Powered by Banijay` | US | eng |
| International | Первый Музыкальный RU BY | `RUBY.intl` | BY | rus |
| Documentary & Wildlife | Highway Thru Hell | `custom.highwaythruhell` | — | eng |
| Kids | RiC today | `RiCtoday.de@HD` | DE | eng |
| Religious | Al Wafa Tarim TV | `AlWafaTarim.ye` | ID | ind;msa |
| Religious | Al-Ataba Al-Alawiya Quran TV | `AlAtabaQuran.iq` | IQ | ara |
| Religious | Muslim Network TV | `MuslimNetworkTV.us` | US | eng |
| Religious | Qatar Quran TV | `QatarQuranTV.qa` | QA | ara |
| Religious | The Islamic Network (TIN TV) | `TheIslamicNetwork.us` | TT | eng |
| Sports | Chrono | `Chrono.intl` | — | eng |
| Sports | Cornhole TV | `Cornhole TV` | US | eng |
| Sports | Cowboy TV | `CowboyTV` | US | eng |
| Sports | FrankenPlus | `FrankenPlus.intl` | DE | deu |
| Sports | MVMT Culture | `MVMT Culture` | US | eng |
| Sports | Nascar | `Nascar.intl` | US | eng |
| Sports | Pickle TV | `Pickle TV` | — | und |
| Sports | Racing Australia | `RacingAustralia.intl` | AU | eng |
| Sports | RS Sports 2 | `RSSports2.sports` | BR | por |
| Sports | Sky Sport LaLiga | `custom.skysportlaliga` | MX | spa |
| Sports | Sky Sports GT | `custom.skysportsgt` | — | und |
| Sports | SportOutdoor tv | `SportOutdoorTV.it` | IT | ita |
| Sports | Tennis TV Classics | `Tennis TV Classics` | — | und |
| Sports | Win+ Sport | `WinSport.sports` | CO | spa |

## Country and language changes in this pass

- FX2: Iran / Persian.
- Popflix: United Kingdom market.
- Первый Музыкальный RU BY: Belarus.
- Colour Blind: English, corrected from Hindi using the exact YuppTV ENG stream identity.
- Love 2 Hate TV, Outer Vision TV, Sci-Fi World, Urban Action, Chrono: English, using exact YuppTV stream UUIDs and explicit ENG labels.
- RiC.today: English, confirmed by Your Family Entertainment's official 2025 release describing it as an English-language learning channel. https://www.eqs-news.com/news/media/fixfoxi-tv-and-ric-today-set-new-standards-in-family-entertainment-on-magenta-tv-austria/ca042cf8-30fa-4b0d-a6d4-1598c9a40c7d_en
- Hadi TV Dua: assigned the existing official Hadi TV network wordmark; Hadi TV's channel app explicitly lists Dua Channel within the network. https://apps.apple.com/us/app/hadi-tv-channels/id1078951527

## EPG research conclusion

- **Pakistan:** iptv-org/epg has a legacy PK1 channel list for 8 channels, but the configured EPGShare PK1 XMLTV URL returned HTTP 404 on 2026-11-30. Open-EPG lists a 14-channel Pakistan guide, but the latest visible directory timestamp was 2026-11-21 and the XML IDs/programme rows could not be independently checked. TV Guide API's terms prohibit republishing its data; its XMLTV export is paid. No Pakistan source was safe to activate.
- **Bangladesh:** no new public, current, redistributable XMLTV source was found. The repository's official BTV/Maasranga/HUM/RTV adapters remain the better route; the RTV TLS failure still needs source-side resolution.
- **India:** EPGShare IN1/IN4 and other existing India sources already run through the repository's source audit. Their redistribution rights remain `REVIEW_REQUIRED`; no new feed was added.
- Overall EPG mapping remains unchanged at **673 unmapped identities**. No IDs were guessed.

## Integrity

- No stream URLs, channel IDs, channel numbers, or group ordering changed.
- All new logo assignments point to files already present in `logos/`.
- No remote image URL was inserted for the YuppTV/Samsung/Jio candidates.


### TV Guide API live coverage refresh

As of 2026-11-30, the provider's country pages report 2 Bangladesh channels (3 with a schedule today) and 20 Pakistan channels (27 with a schedule today). The XMLTV export is paid, and the terms prohibit republishing the data as a public feed. This remains a research-only source, not a valid source for this repository's published XMLTV.
