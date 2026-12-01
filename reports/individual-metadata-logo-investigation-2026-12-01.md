# Individual Country, Language and Missing-Logo Investigation — 2026-12-01

## Scope and baseline

Reviewed the current primary entries in `IPTV-Playlist.m3u` (1,153 primary entries; Backup, Review, New Channels and New Backups excluded). Each candidate was checked against the exact channel ID and, where available, the exact stream URL. Provider/CDN location, distribution region, programme subject, and language inferred from a channel name were not treated as proof of country or audio language.

This investigation found:
- 31 country gaps before this change; 4 country values were accepted, leaving **27**.
- 25 `tvg-language="und"` values before this change; 6 language values were accepted, leaving **19**.
- 15 missing primary logos before this change; 3 were restored using existing local brand artwork, leaving **12**.

No stream URLs, channel names, channel numbers or group assignments were changed.

## Country decisions

### Applied

| Channel | Country | Evidence and decision |
|---|---|---|
| Bang Bang TV | US | ZassTV's exact channel page identifies Bang Bang TV as a US channel. Its English feed identity matches the playlist's `BANG-BANG-TV-ENG` stream. |
| Best Action TV | IN | The exact SoFast/YuppTV feed UUID is listed as Best Action (India) in an independent playlist; AIDCF's published YuppTV channel list also includes BEST ACTION TV. Applied as the feed's India market, not from the YuppTV host location alone. |
| ACE TV Sports | GB | The exact Sportstribal/Amagi stream URL is independently listed as ACE TV; Topy identifies Ace TV as United Kingdom. The UK channel listing and exact feed match support GB. |
| HOOP TV | US | The exact Sportstribal/Amagi stream URL is independently listed as HOOP TV; Topy identifies Hoop TV as United States. |

### Still unresolved — 27 entries

| Channel | Why country remains blank |
|---|---|
| Best Thriller TV | YuppTV/SoFast distribution feed found, but no authoritative channel-origin or exact feed-market record. |
| Horror TV | SoFast feed UUID is identifiable; provider infrastructure does not establish the channel's country. |
| Kung Fu+ | SoFast feed identified; no reliable origin or market evidence. |
| LoL TV | YuppTV English feed identity is clear; YuppTV distribution does not establish country. |
| Love 2 Hate TV | SoFast feed identified; no reliable origin evidence. |
| Music Reload | Same OnAir-Radio server family appears in a third-party list as “Reload”/CY, but that is not an exact enough identity match for “Music Reload”; left blank. |
| Music Time | 5cents CDN endpoint is only a delivery host; no channel origin evidence. |
| Outer Vision TV | SoFast feed identified; no reliable channel-origin evidence. |
| Rakuten TV Viki | EU Wurl endpoint indicates distribution, not the origin of a global multilingual service. |
| Sci-Fi World | SoFast feed identified; no reliable channel-origin evidence. |
| Space Series | Appears in YuppTV line-ups, but line-up availability is not proof of country of origin. |
| Tensions TV | SoFast feed identified; no reliable channel-origin evidence. |
| Escape TV | Sportstribal EMEA feed and UK company records identify the distributor, not the channel's country of origin. |
| Chrono | The exact SoFast stream is marked CHRONO-TV-ENG, but public listings conflict on country (India versus United States); no country applied. |
| DIRECTV Sports | Latin American brand and a third-party IP endpoint do not identify the exact feed's country. |
| DSports 1 | A Peruvian provider endpoint is not sufficient evidence that the channel feed itself is Peruvian. |
| Eliminatorias CONCACAF | Event/competition region is not the channel's country of origin. |
| ESPN 3 | Latin America feed; backup metadata and external records point to different markets. |
| ESPN 4 | Latin America feed; no single country can be established for this exact stream. |
| ESPN 5 | Latin America feed; no single country can be established for this exact stream. |
| ESPN 6 (ch. 748) | Latin America feed; no reliable exact-market evidence. |
| ESPN 6 (ch. 1179) | Separate feed URL; no reliable exact-market evidence. |
| ESPN 7 | Latin America feed; no reliable exact-market evidence. |
| ESPN S2 | Spanish-language feed is established, but its country is not. |
| Pickle TV | Wurl URL contains SportsTribal-EU distribution metadata; this does not establish the channel's origin. |
| Sky Sports GT | “GT” may suggest Guatemala, but no exact broadcaster/feed record confirms it. |
| TUDN | The brand serves both US and Mexican markets; this stream's exact market is not established. |

## Language decisions

### Applied

| Channel | Language | Evidence and decision |
|---|---|---|
| Baraza Music TV | `ell` | Exact `eco.streams.ovh:8081/barazatv/index.m3u8` stream is catalogued as Baraza Greek Music/Baraza TV Greek Music Hits, with Greek language. |
| Rana Cable Movie | `hin` | The same RanaMovie stream endpoint is listed as Rana Cable Movie in a Hindi-language playlist. This is a directory-level, not broadcaster-owned, confirmation. |
| Islam TV | `eng` | UK channel records identify the Vision247 service; TVChannel.world lists Islam TV in its English-language channel directory. |
| MadeinBO TV | `ita` | The European Audiovisual Observatory's Mavise registry identifies CANALE 88 MADEINBO TV as an Italian sports channel; Teleora and Topy also list it as Italian-language. |
| ACE TV Sports | `eng` | The exact Sportstribal feed is listed as ACE TV; Topy identifies Ace TV as English-language. |
| HOOP TV | `eng` | The exact Sportstribal feed is listed as HOOP TV; Topy identifies Hoop TV as English-language. |

### Still unresolved — 19 entries

| Channel | Why language remains `und` |
|---|---|
| SGCN Music | The exact stream host is known, but no dependable channel profile or audio-language record was found. |
| Citi Channel Online | Teleora explicitly marks the exact India channel's language as undetermined. |
| Cinevault Murder and Mayhem | The exact US Roku/Wurl feed is known; available listings do not establish the default audio language. |
| DanceHits80 | Directory evidence reports both English and Russian / local-language programming; no single default audio language is confirmed. |
| EPIX TV | AynaOTT stream identity is known, but no reliable channel-specific audio-language listing was found. |
| FILMBOX+ Emotion Bulgaria | Published channel lists report English, Czech and Hungarian; the exact feed's default audio track is not established. |
| FILMBOX+ Festival | Published channel lists report English and Russian; the exact feed's default audio track is not established. |
| Music Reload | No reliable language record for the exact stream. |
| Music Time | No reliable language record for the exact stream. |
| Rakuten TV Viki | Global catalogue and multilingual content; no single audio language represents this feed. |
| TVPlus | Curaçao country metadata is present, but no reliable language evidence for this exact stream. |
| Eliminatorias CONCACAF | Spanish title is not proof of the feed's audio language; no exact feed-language source found. |
| Eurosport 1 | The feed may carry multiple language audio tracks; no default language established. |
| Eurosport 2 | The feed may carry multiple language audio tracks; no default language established. |
| Setanta Sport Moldova | Available regional Setanta listings show Romanian and Russian variants; exact stream audio is not verified. |
| Setanta Sport Premium UA | UA market does not prove Ukrainian audio; exact feed commentary language remains unverified. |
| Setanta Sports | Generic Setanta feed can vary by provider/region; no exact default language. |
| Sky Sports GT | The channel suffix and local endpoint do not prove Spanish audio. |
| Tennis TV Classics | ATP archive programming may retain original match commentary; no single default language for this FAST feed was verified. |

## Missing-logo research

### Restored from existing local artwork

- **Sky Sport LaLiga** and **Sky Sports GT** now use the existing local Sky Sports network mark at `logos/sky-sports-8cf9998ce00b62692a58.png`. It is the parent brand mark, not a dedicated LaLiga or Guatemala lock-up.
- **Первый Музыкальный RU BY** now uses the existing local First Music Channel logo at `logos/first-music-channel-russia-1080p.png`. Channel directories identify the Belarusian First Music Channel / Первый Музыкальный Канал, and the asset matches its historical orange/white arrow mark. Belarus cancelled the channel's registration in September 2025, so this is a historical identity logo, not a claim of current official registration.

The playlist continues to use local logo URLs.

### External sources found, but not localized into the repository

| Channel | External result | Why no logo was added |
|---|---|---|
| Genie K-Movie | Samsung TV Plus source playlist provides the exact US channel ID and Samsung-hosted square logo URL. | Official asset identified, but not copied into the local logo directory; direct remote references are not used in this repository. |
| RiC today | Official Your Family Entertainment page provides the current RiC.today logo/mascot artwork. | The existing local `ric` image is an older simplified mark, not the current artwork; it was not reused as if current. |
| Tennis TV Classics | A FreeLiveSports/Unreel platform logo asset is referenced alongside the exact ATP Media FAST stream in an independent playlist. | Platform asset found, but not localized/verified as the broadcaster's official standalone artwork. |
| Cinevault Murder and Mayhem | Plex provides general CINEVAULT artwork. | It is generic CINEVAULT branding, not the exact Murder and Mayhem subchannel lock-up. |
| FX2 | ParsaTV shows an “FX TV 2” logo matching the channel name. | Third-party directory artwork only; no broadcaster-owned source or local copy was verified. |
| Four in a Bed | Plex provides the programme's title artwork. | This is programme/show artwork with a bedroom background, not a channel logo. |
| Vision Punjab | Search results identify several different Vision Punjab services, including a Canadian news brand and Indian Punjabi listings. | Identity collision; no exact broadcaster logo was safe to match to this `VisionPunjab.in` feed. |
| MVMT Culture | CHIP reports that the MVMT – Movement of Culture logo changes several times per hour. | Dynamic branding; a fixed static logo would be misleading. |
| RS Sports 2 | RS News official page confirms the channel and publishes its exact M3U8/RTMP stream. | The official page does not expose a reusable logo asset; generic RS News artwork was rejected. |
| SportOutdoor tv | The official SportOutdoor.tv site confirms the brand and its GTO2000 operator. | No exact downloadable channel-logo asset was found on the official page. |

No exact static local logo asset was found for **Genie K-Drama** or **Al-Ataba Al-Alawiya Quran TV**. For MVMT Culture, RS Sports 2 and SportOutdoor tv, the official/credible sources identify the brand or feed but do not provide a suitable reusable static channel logo. No placeholder or generated imitation was inserted. Those 12 entries remain without a logo until a genuine source asset can be localized.

## Source links

- Bang Bang TV country/language: https://zasstv.com/tv/united-states/bang-bang-tv
- YuppTV channel line-up (AIDCF): https://ibdf.com/wp-content/uploads/2026/04/CP_06042026.pdf
- Best Action exact feed listing (independent playlist): https://github.com/miltonja/winsports
- Ace TV / Hoop TV country and language: https://topy.tv/browse/category/sports
- Exact Ace TV / Hoop TV Sportstribal stream references: https://gist.github.com/sh400sp-ctrl/6bbd74b685e6bd0b79d329767e237949
- Baraza exact stream language: https://database.freetuxtv.net/WebStream/10003
- Rana Cable Movie exact stream listing: https://pastecode.dev/s/jyvnvyjc
- Islam TV English directory: https://tvchannel.world/language/english/37/
- Islam TV / Vision247 UK channel identity: https://www.tvchannellists.com/w/Master_list_of_digital_television_channels_%28United_Kingdom_and_Ireland%29
- MadeinBO official audiovisual registry: https://mavise.obs.coe.int/advanced-search?provider=20632
- MadeinBO Italian-language directory: https://teleora.cc/language/ita
- Genie K-Movie Samsung TV Plus artwork reference: https://github.com/apistech/project/blob/main/playlists/samsungtvplus_all.m3u
- RiC.today official artwork: https://www.yfe.tv/storage/2024/06/RiC.today-weltweit.png
- Cinevault general artwork (not the exact subchannel logo): https://watch.plex.tv/live-tv/channel/cinevault
- FX TV 2 third-party logo candidate: https://www.parsatv.com/index_files/channels/fx2.png
- First Music Channel logo / identity: https://seeklogo.com/vector-logo/353182/perviy-muzikalny
- First Music Channel Belarus record: https://tvatlas.app/channel/FirstMusicChannel.by
- First Music Channel registration cancellation: https://en.belsat.eu/88703794/belarus-closes-iconic-music-channel-after-27-years
- MVMT dynamic logo note: https://www.chip.de/news/tv-streaming-sound/neuer-sportsender-so-kann-er-in-deutschland-empfangen-werden_39929720-5eba-4c0c-a115-de1c1d1812bf.html
- RS Sports 2 official stream and channel identity: https://www.rsnewswebtv.com.br/pagina/links-m3u8rtmp-dos-canais-da-rs-news
- SportOutdoor.tv official brand profile: https://www.sportoutdoor.tv/chi_siamo
- Four in a Bed show artwork (not a channel logo): https://watch.plex.tv/show/four-in-a-bed/season/2
- Tennis TV Classics platform logo reference: https://gist.github.com/sh400sp-ctrl/6bbd74b685e6bd0b79d329767e237949
