# Google-researched IPTV metadata repairs

Date: 2026-11-30

This report documents metadata assigned in the accompanying playlist change. Missing country/language fields are filled only where research supports the value; one existing country conflict (360TuneBox) is also corrected using the regulator's origin-country record. All other existing non-empty country/language metadata is preserved. Stream URLs, channel IDs and groups are unchanged. Existing primary channel numbers are preserved; 633 Backup channel numbers are copied from exact primary identities. Four verified local logo references are added, and one display-name typo is normalized.

## Country assignments

| Channel | tvg-country | Evidence |
|---|---|---|
| 1Mus | BY | Exact stream URL and channel are cross-listed as 1Mus with FirstMusicChannel.by in a Belarus playlist reference: https://gitea.jpt.land/jpt/IPTV/src/commit/312a252b860c1e2698516cf4cb4b36afd7aad790/lists/belarus.md |
| AMC TV | TR | Exact Ayna OTT AMC stream path is independently identified as AMC TV; channel directory identifies the matching Ayna/WNS AMC TV service as Turkish: https://github.com/konanda-sg/Mrgify-Tv/blob/main/playlist.m3u ; https://iptv-org.github.io/channels/tr/AMCTV |
| America's Got Talent | US | Fremantle's official announcement identifies this as the US-origin America's Got Talent FAST channel: https://fremantle.com/news/fremantle-launches-first-ever-agt-fast-channel-to-mark-20-year-anniversary |
| BBC Top Gear | GB | BBC programme identity and UK-origin Top Gear channel branding; language/country values correspond to the BBC-origin service |
| Bravo | US | NBCUniversal's Bravo channel is identified as an American cable channel: https://www.tvsa.co.za/channels/viewchannel.aspx?channelid=21 |
| Family Feud | US | Tubi's official live channel listing confirms the FAST service: https://tubitv.com/live/400000196/family-feud |
| Four in a Bed | GB | Channel 4 confirms the programme as a Channel 4 daytime series: https://www.channel4.com/press/news/channel-4-brings-back-undercover-boss-and-four-bed |
| FX 1 Movies | IR | Satellite and broadcaster stream references identify FX 1 Movies as an Iran/Persian service: https://www.satfrq.com/EN/Channel/FX-1-Movies-HD ; https://fxtv.wns.live/ |
| Hot Ones | US | Official Hot Ones site and US audio listing: https://hotones.com/pages/about ; https://tv.apple.com/us/show/hot-ones/umc.cmc.5vx5tl4gks473bik6sw8o4z80 |
| Kiss Kiss Italia TV | IT | Channel identity and Italian-language programming: https://babaktv.com/kiss-kiss-italia-tv/ |
| MAD | GR | Official MAD site identifies the group as Greek and based in Athens: https://mad.tv/ |
| Saudi Quran | SA | Official Saudi Quran channel identity and broadcasts from the Grand Mosque: https://www.youtube.com/@SaudiQuran |
| Big 12 Studios | US | Official Big 12 Conference launch announcement: https://big12sports.com/news/2024/9/20/general-big-12-conference-launches-big-12-studios-leagues-first-ever-24-7-fast-channel-in-partnership-with-raycom-sports-2024.aspx |
| Canal+ Sport | FR | French audiovisual regulator's convention for Canal+ Sport: https://www.arcom.fr/sites/default/files/2025-09/Arcom-convention-Canal-Plus-Sport.pdf |
| Cornhole TV | US | Channel directory identifies ACL Cornhole TV as US/English: https://invisiblenetwork.ai/live/ACLCornholeTV.us |
| Cowboy TV | US | Stream endpoint identifies the Teton Ridge FAST service distributed by US DistroTV |
| FrankenPlus | DE | Bavarian media regulator identifies FrankenPlus as a regional German service: https://www.blm.de/de/wir-fuer-sie/sendersuche/tv/lokal/tvo.cfm |
| NASCAR | US | Tubi lists NASCAR as a live FAST channel: https://tubitv.com/category/recommended_linear_channels |
| Racing Australia | AU | Racing Victoria stream endpoint and Australian Racing identity |
| Speed Sports 1 | US | Stirr FAST distribution endpoint |
| 360TuneBox | PL | Canadian regulator's decision identifies 360TuneBox as originating in Poland: https://crtc.gc.ca/eng/archive/2017/2017-458.htm |
| ESPN CO | CO | Channel name/market designation identifies the Colombian ESPN feed |
| Win Sports 2 | CO | Colombian sports broadcaster identity |

## Language assignments

Language codes use ISO 639-3. The following channel-specific language evidence was used: 1HD Music Television (Russian) https://amo.watch/live-tv/channel/1hd-music-television/ ; 247 Box TV (Persian) https://publiciptv.com/channels/247boxtvir ; 4 Music (Persian) https://tvchannel.world/channel/4-music-fr/ ; 4 Kurd (Kurdish) https://invisiblenetwork.ai/tv/world/language/kur ; Alb UK TV (Albanian and English) https://iptvshub.net/channels/stations/gb/albuktv/ ; Ajyal TV (Arabic) https://publiciptv.com/channels/ajyaltvps ; 360TuneBox (90% English-language feed) https://crtc.gc.ca/eng/archive/2017/2017-458.htm ; Family Feud (English) https://tubitv.com/series/300001965/family-feud ; Four in a Bed (Channel 4, English-language UK series) https://www.channel4.com/press/news/channel-4-brings-back-undercover-boss-and-four-bed ; Hot Ones (English audio) https://tv.apple.com/us/show/hot-ones/umc.cmc.5vx5tl4gks473bik6sw8o4z80 ; MAD (Greek media group) https://mad.tv/ ; Big 12 Studios (US channel) https://big12studios.com/ ; Canal+ Sport (French-language regulatory convention) https://www.arcom.fr/sites/default/files/2025-09/Arcom-convention-Canal-Plus-Sport.pdf ; and the official channel/brand records cited above.

YuppTV's published channel schedule identifies Bang Bang TV as English, and the same English-language catalog lists Horror TV, Kung Fu, Space Series, Tensions TV and Unchained TV: https://dmca.yupptv.com/DMCA/BossIPTV/YuppTV_USA_Complaint%2822-May-2025%29.pdf

Latin American ESPN, DSports, DIRECTV Sports, TUDN and Win Sports 2 entries use Spanish-language feed metadata. ESPN's Latin American feed listing distinguishes regional versions, so no single country is assigned to the pan-regional feeds: https://newikis.com/en/ESPN_International ; https://newikis.com/en/DSports

## Additional language verification (iptv-org channel records)

The following channel records expose feed language metadata. The corresponding language codes were applied only to playlist rows whose value was `und`; existing values were not overwritten:

- AfroLandTV — https://iptv-org.github.io/channels/us/AfroLandTV
- Are We There Yet? — https://iptv-org.github.io/channels/us/AreWeThereYet
- Binge — https://iptv-org.github.io/channels/us/Binge
- BRIDGE — https://iptv-org.github.io/channels/ru/BRIDGE
- BritBox Mysteries — https://iptv-org.github.io/channels/us/BritBoxMysteries
- BUZZR — https://iptv-org.github.io/channels/us/Buzzr
- Canada One — https://iptv-org.github.io/channels/ca/CanadaOne
- Canal 33 Madrid — https://iptv-org.github.io/channels/es/Canal33Madrid
- Cape Town TV — https://iptv-org.github.io/channels/za/CapeTownTV
- Channel 5 (Singapore) — https://iptv-org.github.io/channels/sg/Channel5
- Cool TV — https://iptv-org.github.io/channels/mk/CoolTV
- Cumbia Mix — https://iptv-org.github.io/channels/ar/CumbiaMix
- Eawaz TV — https://iptv-org.github.io/channels/ca/EawazTV
- Euro Indie Music Chart TV — https://iptv-org.github.io/channels/it/EuroIndieMusicChartTV
- FailArmy — https://iptv-org.github.io/channels/us/FailArmy
- Folk Klub TV — https://iptv-org.github.io/channels/au/FolkKlubTV
- Folk TV — https://iptv-org.github.io/channels/mk/FolkTV
- Grjngo Western Movies — https://iptv-org.github.io/channels/de/GrjngoWesternMovies
- Hype Visual Radio — https://iptv-org.github.io/channels/nl/HypeVisualRadio
- KC2 — https://iptv-org.github.io/channels/rw/KC2
- Med Muzik — https://iptv-org.github.io/channels/tr/MedMuzik
- Movies Action — https://iptv-org.github.io/channels/sa/MoviesAction
- Music Box Classic — https://iptv-org.github.io/channels/cz/MusicBoxClassic
- Music Box Dance — https://iptv-org.github.io/channels/cz/MusicBoxDance
- Music Box Hits — https://iptv-org.github.io/channels/cz/MusicBoxHits
- Music Box Sexy — https://iptv-org.github.io/channels/cz/MusicBoxSexy
- Music Information Channel — https://iptv-org.github.io/channels/id/MusicInformationChannel
- Music TV Granada — https://iptv-org.github.io/channels/es/MusicTVGranada
- My Cinema — https://iptv-org.github.io/channels/id/MyCinema
- Óčko Black — https://iptv-org.github.io/channels/cz/OckoBlack
- Óčko Star — https://iptv-org.github.io/channels/cz/OckoStar
- Persiana Vibe — https://iptv-org.github.io/channels/fr/PersianaVibe
- Pro Arena — https://iptv-org.github.io/channels/ro/ProArena
- Red Carpet TV International — https://iptv-org.github.io/channels/pl/RedCarpetTVInternational
- RumbaMix TV — https://iptv-org.github.io/channels/pe/RumbaMixTV
- Sky Folk TV — https://iptv-org.github.io/channels/mk/SkyFolkTV
- TeleHit — https://iptv-org.github.io/channels/mx/TeleHit
- Television Caribbean — https://iptv-org.github.io/channels/kn/TelevisionCaribbean
- TV Direct 13 — https://iptv-org.github.io/channels/cw/TVDirect13
- Urban Mix — https://iptv-org.github.io/channels/ar/UrbanMix
- Urbano TV — https://iptv-org.github.io/channels/cr/UrbanoTV
- V Classic TV — https://iptv-org.github.io/channels/cl/VClassicTV
- Vantage Music — https://iptv-org.github.io/channels/ee/VantageMusic
- Video Mix TV — https://iptv-org.github.io/channels/us/VideoMixTV
- VIVA Russia — https://iptv-org.github.io/channels/ru/VIVARussia
- VM Latino — https://iptv-org.github.io/channels/cr/VMLatino
- Ahlulbayt TV — https://iptv-org.github.io/channels/uk/AhlulbaytTV
- Huda TV — https://iptv-org.github.io/channels/eg/HudaTV
- Takbeer TV — https://iptv-org.github.io/channels/uk/TakbeerTV
- Al Iraqia Sport — https://iptv-org.github.io/channels/iq/AlIraqiaSport
- Canal+ Sport 2 — https://iptv-org.github.io/channels/fr/CanalPlusSport2
- ESPN Premium (Argentina) — https://iptv-org.github.io/channels/ar/ESPNPremium

These are community-maintained channel records; they are used as explicit feed-language evidence, not as a substitute for primary broadcaster confirmation where a record is missing or ambiguous.

## Additional sports-feed language verification

Further channel-specific language checks were made against iptv-org feed records and official/independent listings:

- eSports Max TV — Spanish: https://iptv-org.github.io/channels/ve/eSportsMaxTV
- FITE 24/7 — English: https://iptv-org.github.io/channels/us/FITE247
- FUTV — Spanish: https://iptv-org.github.io/channels/cr/FUTV
- Game+ — English: https://iptv-org.github.io/channels/ca/GamePlus
- Golf+ — French: https://iptv-org.github.io/channels/fr/GolfPlus
- Golf Network — Japanese/English: https://iptv-org.github.io/channels/jp/GolfNetwork
- HBCU-GO Sports — English: https://iptv-org.github.io/channels/us/HBCUGOSports
- L1 Max — Spanish: https://publiciptv.com/channels/l1maxpe ; official L1 Max language details: https://l1max.com/que-es-1190-sports
- Match! Premier — Russian: https://iptv-org.github.io/channels/ru/MatchPremier
- Match4 — Hungarian: https://www.telekom.hu/rolunk/static/sw/file/lakossagi-aszf-2d-m-fuggelek-csatornakiosztasok-20251201-uj.pdf
- Milan TV — Italian: https://iptv-org.github.io/channels/it/MilanTV
- Nitro — German: https://iptv-org.github.io/channels/de/Nitro
- Persiana Fight — Persian: https://iptv-org.github.io/channels/fr/PersianaFight
- Prima Sport 1/2/4 — Romanian: https://www.tvchannellists.com/w/List_of_channels_on_NextGen_%28Digital%29 ; https://www.tvchannellists.com/w/List_of_channels_on_Prima_Play
- Prima Sport Czechia — Czech: https://mavise.obs.coe.int/advanced-search?provider=15894 ; https://www.satfrq.com/EN/Language/Czech
- Red Bull TV — English main EU/MENA feed: https://iptv-org.github.io/channels/at/RedBullTV
- RugbyPass TV — English-only commentary: https://info.rugbypass.tv/faqs
- Sport 2 Ukraine — Ukrainian: https://iptv-org.github.io/channels/ua/Sport2
- Star Sports Select 2 — English: https://iptv-org.github.io/channels/in/StarSportsSelect2
- T Sports 7 — Thai: https://iptv-org.github.io/channels/th/TSports7
- TNT Sports Premium — Spanish: https://iptv-org.github.io/channels/cl/TNTSportsPremium
- viju+ Sport — Russian: https://www.satfrq.com/EN/Language/Russian
- Win+ Futbol — Spanish: https://iptv-org.github.io/channels/co/WinPlusFutbol
- World Billiards — English: https://iptv-org.github.io/channels/pl/WorldBilliards
- Formula 1 AntenaPlay — English: https://invisiblenetwork.ai/live/Formula1AntenaPlay.ro
- Formula 2 AntenaPlay — Romanian: https://teleora.cc/watch/formula-2-antenaplay?c=ro

Country-specific Eurosport feed names were matched to their localized editions: Romania (`ron`), Czechia (`ces`), Hungary (`hun`), and Bulgaria (`bul`). The Formula 1 AntenaPlay row is English, while Formula 2 AntenaPlay is Romanian; the two feeds were not assigned the same language merely because they share a platform.

## Backup channel-number reconciliation

- 633 Backup rows received the existing primary `tvg-chno` for the same exact `tvg-id` / `channel-id` identity, where the primary number was unique.
- 3 Backup rows remain without a number because no unambiguous primary match exists. No new numbers were invented.
- Existing Backup numbers and all primary numbers were preserved.

## Validation after this repair

- Playlist entries: 1,919 (unchanged)
- Stream URLs: unchanged
- Remaining active primary metadata gaps: 47 missing `tvg-country`; 55 missing `tvg-logo`
- Remaining `tvg-language=\"und\"` rows: 180 (unknown/ambiguous languages remain explicitly undetermined)
- Remaining Backup rows without `tvg-chno`: 3

## Deliberately left unresolved

No country is assigned where the evidence identifies a pan-regional feed or does not uniquely establish the channel's originating country. The CRTC source identifies 360TuneBox as originating in Poland; its prior NL tag was corrected to PL. XITE 90s Throwback remains unresolved because the available Canadian carriage evidence establishes distribution, not country of origin or audio language. Four missing logos were repaired using matching repository-local artwork: G Series Drama (stream path `gseriesDrama`), The Graham Norton Show (the dedicated show channel), More Than Sports TV (official channel logo), and Win Sports (shared brand identity for Win Sports 2). The remaining logo gaps require exact artwork matching and local asset verification.


## Follow-up Google research: additional country and language corrections

This follow-up applies the additional source-backed corrections below. Country changes include explicit origin/market corrections where the old value conflicted with the broadcaster's own records; language codes reflect the actual feed, not just the channel's country.

### Country and identity evidence
- Albania Music — Albania (AL): the exact AlbKanaleMusicTV stream is listed as an Albanian service in the iptv-org playlist issue: https://github.com/iptv-org/iptv/issues/48045
- Baraza Music TV — Greece (GR): Baraza's own music service is Greek and offers Greek music channels: https://baraza.tv/
- Graham Norton Germany — Germany (DE): this is the Rakuten Germany feed; the programme remains English-language.
- XITE 90s Throwback — Netherlands (NL): XITE Networks is the Dutch-origin broadcaster; Canadian carriage is distribution evidence, not country of origin: https://newsroom.xite.com/234545-xite-introduces-seven-new-channels-on-samsung-tv-plus-in-canada/
- ESPN Premium — Argentina (AR): ESPN Premium is the Argentina-specific premium sports feed: https://iptv-org.github.io/channels/ar/ESPNPremium
- Lucha Plus — Mexico (MX): Mexican lucha-libre service: https://luchaplus.com/
- More Than Sports TV — Germany (DE): broadcaster/rights listing: https://mavise.obs.coe.int/advanced-search?provider=17965 ; https://morethansports.tv/
- TNT Sports — United Kingdom (GB): UK TNT Sports service: https://www.tntsports.co.uk/ ; https://www.tntsports.co.uk/legal/
- MVMT Culture — United States (US): playlist feed is supplied by The Grappling Network/SportsTribal, a US-origin grappling channel: https://thegrapplingnetwork.com/
- beIN ESP — United States (US): the stream is the US Xumo/Amagi Spanish-language beIN feed (beIN SPORTS XTRA Ñ): https://www.xumo.com/ ; https://www.beinsports.com/en-us
- The Islamic Network (TIN TV) — Trinidad and Tobago (TT): the national telecom regulator lists Darut Tarbiyah The Islamic Network in its television broadcaster register: https://tatt.org.tt/stakeholder/broadcasting/television-broadcasters/
- Hadi TV 1 and Hadi TV Dua — Iraq (IQ): Hadi TV Global Network is based in Iraq; its official channel app identifies Hadi TV 1 as Urdu/English and Dua Channel as Arabic: https://play.google.com/store/apps/details?id=com.dijlah.haditv ; https://apps.apple.com/us/app/hadi-tv-live/id6835442544
- Al Wafa Tarim TV — Indonesia (ID): broadcaster's own site and channel record identify Indonesia, Indonesian and Malay: https://live.alwafatarim.tv/ ; https://iptv-org.pro/channels/id/al-wafa-tarim/

### Language corrections and completions
- IBN TV — English, Urdu and Gujarati; IBN TV Africa — English and Swahili: official owner Al Itrah: https://alitrah.co.tz/initiatives/ibn-tv-dar-es-salaam/ ; https://alitrah.co.tz/initiatives/ibn-tv-africa/
- Izzah TV — Indonesian: official Izzah TV site and app: https://www.izzah.tv/ ; https://play.google.com/store/apps/details?hl=id&id=com.sunflower.izzah
- Noor TV UK — Urdu: https://24sat.com/channel/gb/noor-tv-uk/
- Safeer TV — Arabic and English: https://safeertv.com/about-us/ ; https://channelpeek.com/watch/zy5NUS-safeer-tv
- Takbeer TV — Urdu (corrected from the earlier incorrect Arabic assignment): Ofcom states the channel broadcasts mainly in Urdu: https://www.ofcom.org.uk/siteassets/resources/documents/about-ofcom/bulletins/broadcast-bulletins/2017/issue-332-ofcom-broadcast-on-demand-bulletin.pdf
- Saudi Sunnah — Arabic: official Saudi Sunnah service.
- Velayat TV — Persian: official broadcaster and satellite language listing: https://velayat.tv/aboutus/ ; https://www.satfrq.com/EN/Language/persian
- Fazal TV — English: Pakistan feed record: https://webtv.pk/channel/fazaltv-pk
- Muslim Network TV — English: official broadcaster: https://www.muslimnetwork.tv/about/ ; https://www.muslimnetwork.tv/live-stream/
- The Islamic Network (TIN TV) — English: broadcaster's Trinidad and Tobago channel listing: https://tatt.org.tt/stakeholder/broadcasting/television-broadcasters/
- Hadi TV 1 — English and Urdu; Hadi TV Dua — Arabic: official Hadi TV channel app: https://apps.apple.com/us/app/hadi-tv-live/id6835442544
- Al Wafa Tarim TV — Indonesian and Malay: https://iptv-org.pro/channels/id/al-wafa-tarim/
- ESPN 3 — corrected to Spanish for the Latin American feed; the previous English value was inherited from a different Backup feed and did not describe the primary Latin American channel.
- WPT — English: official World Poker Tour channel identity.

## Follow-up validation

No stream URLs, channel IDs, groups, or entry count are changed. This follow-up corrects the additional country/language fields above while retaining unresolved rows where evidence is insufficient.
