# IPTV Playlist Audit
Generated: **2026-11-30T09:16:46.073931+00:00**
Source playlist SHA-256: **202a78d1e810ae3d88aa189518cb51d5f03459f0af63c2c9875532fb22e2b5a7**

Non-destructive audit of channel identity, metadata consistency, duplicate identities, and logo integrity.
Scope note: Metadata conflicts and same-name/different-ID counts below cover canonical primary entries; cross-queue variants are shown separately as review diagnostics.

## Summary

- Playlist entries: **1922**
- Unique channel IDs: **1331**
- IDs with multiple streams: **282**
- Duplicate stream URLs: **3**
- Metadata conflicts: **13**
- Same-name / different-ID collisions: **56**
- Cross-queue same-ID name variants (review): **16**
- Cross-queue normalized-name/different-ID groups (review): **100**
- Cross-country backup collisions: **0**
- IDs with multiple logo references: **6**
- Protected primary-entry changes: **0**
- Logo exceptions requiring repair: **81**
- Missing logos in review queues (review only): **0**
- External logo references (review only): **0**
- Logo references checked: **1922**
- Duplicate primary identities: **15**
- Potential near-duplicate primary name groups (review only): **21**
- Primary channel-number collisions: **0**
- Primary channel-number sequence issues (review only): **94**
- Primary entries missing channel numbers: **375**
- Primary entries missing tvg-country: **140**
- Primary entries missing tvg-language: **338**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Category registry issues: **0**
- Alphabetical ordering issues: **16**
- Suspicious URL credentials/syntax: **0**
- Unverified provider playback routes (review only): **0**
- Signed/tokenized stream URLs: **14**
- Embedded Xtream-style credential paths (redacted): **16**


## Primary Metadata Completeness

Missing country/language values are informational, not a reason to delete, reclassify, or block otherwise valid channel entries. Only trusted exact-ID source metadata should be used to fill these fields.
- Active primary entries missing tvg-country: **140**
- Active primary entries missing tvg-language: **338**

| Group | Missing tvg-country | Missing tvg-language |
|---|---:|---:|
| Bangladesh | 0 | 1 |
| Documentary & Wildlife | 3 | 3 |
| Indian Entertainment | 0 | 6 |
| Indian Movies | 0 | 6 |
| Indian Music | 0 | 10 |
| International | 64 | 181 |
| Kids | 0 | 2 |
| Religious | 4 | 24 |
| Sports | 69 | 105 |

## Review Queue Country Verification

New Channels/New Backups contain only entries verified as BD/IN.

## Category Registry

Canonical registry matches the permanent IPTV category order.

## Cross-Queue Identity Variants

These diagnostics include canonical and review groups. Name/ID differences can be legitimate; this section does not merge identities, remove entries, or print stream URLs.

- Same ID bahrainquran.bh: Bahrain Quran [Religious]; Bahrain Quran TV [Religious]
- Same ID bbctopgearfinland.intl: BBC Top Gear [International]; BBC Top Gear Finland [International]
- Same ID espn.us: ESPN [Backup]; ESPN [Sports]; ESPN 3 [Backup]
- Same ID espn2.us@hd: ESPN 2 (United States) [Sports]; ESPN2 [Sports]
- Same ID hboasia.sg: HBO [International]; HBO Sur ² [International]
- Same ID highway thru hell : powered by banijay: Highway Thru Hell [Documentary & Wildlife]; Highway Thru Hell : Powered by Banijay [Documentary & Wildlife]
- Same ID hkmusictv: Rana Cable Music [Indian Music]; Rana Cables [Indian Movies]
- Same ID m-sports: AYM Sports [Sports]; M Sports [Backup]
- Same ID mplus.sa: DS9 Music [Indian Music]; Drive In Movie Channel [International]; Formula 1 AntenaPlay [Sports]; Formula 2 AntenaPlay [Sports]; Mongolia Music [International]; Music Reload [International]; Music Time [International]; Vantage Music [International]
- Same ID muztv.ru@sd: MUTV [Sports]; Muz-TV [International]
- Same ID mytimemovienetworkeast.us: MyTime Movie Network [International]; MyTime Movie Network Brazil [Backup]; MyTime Movie Network East (US) [International]
- Same ID pop: Mi Musica Popular [International]; Vevo Schlager Pop [International]
- Same ID ptvsports.pk: PTV Sports [Backup]; PTV Sports [Sports]; PTV Sports HD [Sports]
- Same ID sport2.ua@sd: KUWAIT SPORT 2 🇰🇼 [Sports]; Sport 2 (Ukraine) [Sports]
- Same ID turkmenistansport.tm@sd: Turkmenistan Sport [Backup]; Türkmenistan Sport [Backup]; Türkmenistan Sport [Sports]
- Same ID vevo pop: Vevo Pop [Backup]; Vevo Pop Germany [International]

- Same normalized name: 9XM [9xm.in] (Backup); 9XM [9xm.in@sd] (Backup); 9XM [9xm.in@sd] (Indian Music)
- Same normalized name: ACE TV [acetv] (Sports); Ace TV [acetv.us] (International)
- Same normalized name: Amar Bangla [aamarbangla.in] (Indian Bangla); Amar Bangla [amarbangla.bd] (Backup)
- Same normalized name: ARY QTV [aryqtv.pk] (Backup); ARY Q TV [custom.aryqtv] (Religious)
- Same normalized name: Asian TV [asian_tv] (Backup); Asian TV [asiantv.bd] (Backup); Asian TV [asiantv.bd] (Bangladesh)
- Same normalized name: ATN Bangla [atnbangla.bd] (Backup); ATN Bangla [atnbangla.bd] (Bangladesh); ATN Bangla [atnbangla.bd@sd] (Review)
- Same normalized name: B4u Music [b4u_music] (Backup); B4U Music [b4umusic.in] (Backup); B4U Music [b4umusic.in@india] (Backup); B4U Music [b4umusic.in@india] (Indian Music)
- Same normalized name: beIN Sports XTRA [beinsportsextra] (Backup); beIN SPORTS XTRA [beinsportsxtra.us] (Backup); beIN SPORTS XTRA [beinsportsxtra.us] (Sports)
- Same normalized name: BHI Channel [bhi channel] (Backup); BHI Channel [bhi.channel.in] (Indian Bangla)
- Same normalized name: Bijoy TV [bijoy_tv] (Backup); Bijoy TV [bijoytv.bd] (Bangladesh)
- Same normalized name: Biswa Bangla 24 [biswabangla24.us@sd] (Bangladesh); Biswa Bangla 24 [islam bangla] (Backup)
- Same normalized name: Bollywood Masala [bollywoodmasala.in] (Backup); Bollywood Masala [bollywoodmasala.in@sd] (Indian Entertainment)
- Same normalized name: Channel 16 [channel-16] (Backup); Channel 16 [channel16.bd] (Backup); Channel 16 [channel16.bd] (Bangladesh)
- Same normalized name: Channel 9 [channel9.bd] (Backup); Channel 9 [channel9.bd] (Bangladesh); Channel 9 [channel_9] (Backup)
- Same normalized name: Channel S UK [channels.uk] (Backup); Channel S UK [channels.uk@679aa9] (Backup); Channel S UK [channels.uk@679aa9] (Bangladesh)
- Same normalized name: Colors Bangla [colorsbangla.in@hd] (Indian Bangla); Colors Bangla [colorsbangla.in@sd] (Review)
- Same normalized name: COMEDY CENTRAL [019de785-3bd3-70b3-9572-7521f692fc1d] (International); Comedy Central [comedycentral.us] (International)
- Same normalized name: CricBuzz [asports.sports] (Backup); Cricbuzz [custom.cricbuzz] (Sports)
- Same normalized name: Dangal [019de785-3a5f-738e-b2e2-f6110c5e8c09] (Review); Dangal [dangaltv.in@sd] (Backup); Dangal [dangaltv.in@sd] (Indian Entertainment)
- Same normalized name: DBC News [dbcnews.bd] (Backup); DBC News [dbcnews.bd] (Bangladesh); DBC News [dbcnews.bd@sd] (Review)
- Same normalized name: DD Bangla [ddbangla.in] (Backup); DD Bangla [ddbangla.in@sd] (Backup); DD Bangla [ddbangla.in@sd] (Indian Bangla)
- Same normalized name: DD Himachal Pradesh [ddhimachalpradesh.in] (Backup); DD Himachal Pradesh [ddhimachalpradesh.in@sd] (Backup); DD Himachal Pradesh [ddhimachalpradesh.in@sd] (Indian Entertainment)
- Same normalized name: DD Jharkhand [ddjharkhand.in@sd] (Backup); DD Jharkhand [ddjharkhand.in@sd] (Indian Entertainment); DD Jharkhand [ddjharkhand2204.in] (Backup)
- Same normalized name: DD Rajasthan [ddrajasthan.in] (Backup); DD Rajasthan [ddrajasthan.in@sd] (Backup); DD Rajasthan [ddrajasthan.in@sd] (Indian Entertainment)
- Same normalized name: DD Sports [ddsports.in] (Backup); DD Sports [ddsports.in@sd] (Backup); DD Sports [ddsports.in@sd] (Sports)
- Same normalized name: DD Tripura [ddtrippura.in] (Backup); DD Tripura [ddtripura.in@sd] (Indian Bangla)
- Same normalized name: Deen TV [019de785-3c13-703e-b125-6fe000541d15] (Backup); Deen TV [deentv.uk] (Backup); Deen TV [deentv.uk] (Religious)
- Same normalized name: Dhoom Music Bangla [custom.bdix.dhoom-music-bangla] (Indian Bangla); Dhoom Music Bangla [joomusic.in] (Backup)
- Same normalized name: Duronto TV [durontotv.bd] (Backup); Duronto TV [durontotv.bd] (Kids); Duronto TV [durontotv.bd@sd] (Review)
- Same normalized name: Ekhon TV [ekhontv.bd] (Backup); Ekhon TV [ekhontv.bd] (Bangladesh); Ekhon TV [ekhontv.bd@sd] (Review)
- Same normalized name: ESPN 2 [espn2.ar] (Backup); ESPN2 [espn2.us@hd] (Sports)
- Same normalized name: ESPN 3 [custom.espn3] (Sports); ESPN 3 [espn.us] (Backup)
- Same normalized name: ESPN 7 [custom.espn7] (Sports); espn 7 [espn7] (Backup)
- Same normalized name: ETV Cinema [etvcinema.in] (Indian Movies); ETV Cinema [etvcinema.in@hd] (Indian Movies)
- Same normalized name: ETV Comedy [etvcomedy.in] (Indian Entertainment); ETV Comedy [etvcomedy.in@hd] (Indian Entertainment)
- Same normalized name: ETV Music [etvmusic.in] (Indian Music); ETV Music [etvmusic.in@sd] (Indian Music)
- Same normalized name: Eurosport 1 [custom.eurosport1] (Sports); Eurosport 1 [europe sports 1 hd] (Backup)
- Same normalized name: Fuel TV [custom.fueltv] (Backup); Fuel TV [custom.fueltv] (Sports); FUEL TV [fueltv] (Backup)
- Same normalized name: Get.Factual [get.factual] (Backup); Get Factual [getfactual.us] (Documentary & Wildlife)
- Same normalized name: Goldmines Movies [019de785-3a57-7892-b06f-caf61a17d1cb] (Backup); Goldmines Movies [goldminesmovies.in@sd] (Backup); Goldmines Movies [goldminesmovies.in@sd] (Indian Movies)
- Same normalized name: Golf Channel [golf channel] (Backup); Golf Channel [golfchannel.cz@sd] (Sports)
- Same normalized name: G TV [gazitv.bd] (Backup); G TV [gazitv.bd] (Bangladesh); Gazi TV [gazitv.bd@sd] (Review)
- Same normalized name: HBO 2 [019de785-3bb9-7ee4-8c94-b23590436802] (Backup); HBO 2 [custom.hbo.2] (Backup); HBO 2 [custom.hbo2] (International)
- Same normalized name: Horse & Country [custom.horseandcountry] (Sports); Horse & Country [horse & country] (Backup)
- Same normalized name: Hum Masala [hum_masala] (Backup); HUM Masala [hummasala.pk] (Backup); HUM Masala [hummasala.pk] (Pakistani)
- Same normalized name: Hum TV [hum_tv] (Backup); Hum TV [humtv.pk] (Backup); Hum TV [humtv.pk] (Pakistani)
- Same normalized name: Independent TV [independent_tv] (Backup); Independent TV [independenttv.bd] (Backup); Independent TV [independenttv.bd] (Bangladesh)
- Same normalized name: InTrouble [introuble] (Backup); InTrouble [introuble.nl@sd] (Sports)
- Same normalized name: InWild [inwild.nl] (Documentary & Wildlife); INWILD [inwild.nl@sd] (Backup)
- Same normalized name: Iqra Bangla [019de785-3c08-74f1-942b-3613fd2d61cf] (Backup); Iqra Bangla [iqrabangla.uk] (Backup); Iqra Bangla [iqrabangla.uk] (Religious)
- Same normalized name: Islamic TV [islamic_tv] (Backup); Islamic TV [islamictv.bd] (Backup); Islamic TV [islamictv.bd] (Religious)
- Same normalized name: Jamuna TV [jamuna_tv] (Backup); Jamuna TV [jamunatv.bd] (Backup); Jamuna TV [jamunatv.bd] (Bangladesh)
- Same normalized name: Kappa TV [kappatv.in] (Backup); Kappa TV [kappatv.in@alt1] (Backup); Kappa TV [kappatv.in@alt1] (Indian Music)
- Same normalized name: Kronehit [custom.kronehit] (International); Kronehit [kronehithd] (Backup)
- Same normalized name: Maasranga TV [maasrangatv.bd] (Backup); Maasranga TV [maasrangatv.bd] (Bangladesh); Maasranga TV [maasrangatv.bd@sd] (Review)
- Same normalized name: Manoranjan Prime [manoranjanprime.in] (Backup); Manoranjan Prime [manoranjanprime.in@sd] (Backup); Manoranjan Prime [manoranjanprime.in@sd] (Indian Movies)
- Same normalized name: Mohona TV [mohona_tv] (Backup); Mohona TV [mohonatv.bd] (Backup); Mohona TV [mohonatv.bd] (Bangladesh)
- Same normalized name: Motor Vision [motor vision] (Backup); Motorvision [motorvision.de@sd] (Sports)
- Same normalized name: Movie Bangla [movie_bangla] (Backup); Movie Bangla [moviebangla.bd] (Backup); Movie Bangla [moviebangla.bd] (Bangladesh)
- Same normalized name: Movie Dome Family [moviedomefamily] (Backup); Movie Dome Family [moviedomefamily.us] (International)
- Same normalized name: M Sports [m-sports] (Backup); M Sports [msports.pk@sd] (Sports)
- Same normalized name: Music Bangla [musicbangla] (Backup); Music Bangla [musicbangla.bd@sd] (Backup); Music Bangla [musicbangla.bd@sd] (Bangladesh)
- Same normalized name: Music India [musicindia.in] (Backup); Music India [musicindia.in@sd] (Backup); Music India [musicindia.in@sd] (Indian Music)
- Same normalized name: Mystery TV [mystery tv] (Backup); Mystery TV [mysterytv.us] (Documentary & Wildlife)
- Same normalized name: MyTime Movie Network (Brazil) [mytimemovienetwork.br] (Backup); MyTime Movie Network (Brazil) [mytimemovienetwork.br] (International); MyTime Movie Network Brazil [mytimemovienetworkeast.us] (Backup)
- Same normalized name: Nexus TV [nexus_tv] (Backup); Nexus TV [nexustv.bd] (Bangladesh)
- Same normalized name: Now 70s [now70s] (Backup); NOW 70s [now70s.us] (International)
- Same normalized name: Now 80s [now80s] (Backup); NOW 80s [now80s.us] (International)
- Same normalized name: Only Music [only music] (Backup); Only Music [only.music.in] (Indian Music)
- Same normalized name: OuterSphere [outersphere.us] (Documentary & Wildlife); OuterSphere [usbd1200007fe] (Backup)
- Same normalized name: Pardesi TV [pardesitv] (Backup); Pardesi TV [pardesitv.ca] (Indian Entertainment)
- Same normalized name: Peace TV Bangla [peacetvbangla.ae] (Backup); Peace TV Bangla [peacetvbangla.ae] (Religious); Peace TV Bangla [peacetvbangla.in] (Backup)
- Same normalized name: Peace TV English [peacetvenglish.ae] (Backup); Peace TV English [peacetvenglish.ae] (Religious); Peace TV English [peacetvenglish.in] (Backup)
- Same normalized name: Peace TV Urdu [peacetvurdu.ae@sd] (Religious); Peace TV Urdu [peacetvurdu.in] (Backup)
- Same normalized name: PTC PUNJABI GOLD [ptcpunjabigold.in] (Backup); PTC Punjabi Gold [ptcpunjabigold.in@sd] (Backup); PTC Punjabi Gold [ptcpunjabigold.in@sd] (Indian Entertainment)
- Same normalized name: RACER International [racer international] (Backup); RACER International [racerinternational.pl@fast] (Sports)
- Same normalized name: Rajdhani TV [rajdhani_tv] (Backup); Rajdhani TV [rajdhanitv.bd] (Backup); Rajdhani TV [rajdhanitv.bd] (Bangladesh)
- Same normalized name: Real Madrid TV [custom.realmadridtv] (Sports); Real Madrid TV [livefootball] (Backup)
- Same normalized name: R Plus Gold [rplusgold.in@sd] (Backup); R Plus Gold [rplusgold.in@sd] (Indian Bangla); R Plus Gold [rplusgould] (Backup)
- Same normalized name: Sananda TV [custom.sananda-tv] (Indian Bangla); Sananda TV [sanandatv] (Backup)
- Same normalized name: Sana Plus [sanaplus] (Backup); Sana Plus [sanaplus.in@sd] (Backup); Sana Plus [sanaplus.in@sd] (Indian Music)
- Same normalized name: Shemaroo TV [019de785-3b4e-7660-b080-94ffb2a86b05] (Backup); Shemaroo TV [shemarootv.in@sd] (Backup); Shemaroo TV [shemarootv.in@sd] (Indian Entertainment)
- Same normalized name: Sonar Bangla [sonarbangla.in] (Backup); Sonar Bangla [sonarbangla.in@sd] (Indian Bangla)
- Same normalized name: Sony Aath [sony_aath] (Backup); Sony Aath [sonyaath.in@sd] (Backup); Sony Aath [sonyaath.in@sd] (Indian Bangla)
- Same normalized name: Sony Max [sony_max] (Backup); Sony Max [sonymax.in@sd] (Indian Movies)
- Same normalized name: Sony Max HD [sony_max_hd] (Backup); Sony Max HD [sonymax.in@hd] (Indian Movies)
- Same normalized name: Sony Sports Ten 2 [sonysportsten2.in@hd] (Sports); Sony Sports Ten 2 [sonysportsten2.in@sd] (Review)
- Same normalized name: Sparkle Movies [gbaj400042t1] (International); Sparkle Movies [sparkle movies] (Backup)
- Same normalized name: Stingray Remember the 80s [stingrayrememberthe80s.ca] (International); Stingray Remember the 80s [stingrayrememberthe80s.ca@sd] (Backup)
- Same normalized name: Tara TV [custom.taratv] (Backup); Tara TV [taratv.in] (Indian Bangla)
- Same normalized name: The Movie Club +2 [themovieclub.in] (Backup); The Movie Club +2 [themovieclub.in@plus2] (Indian Movies)
- Same normalized name: TNT Sports [custom.tntsports] (Sports); TNT Sports [tntsports.sports] (Backup)
- Same normalized name: TNT Sports Premium [custom.tntsportspremium] (Sports); TNT Sports Premium [tntsportspremium.cl@argentinahd] (Backup)
- Same normalized name: Totalmusic [totalmusic.com] (Backup); Totalmusic [totalmusic.uk] (International)
- Same normalized name: V2 Beat [custom.v2beat] (International); V2Beat [v2beat] (Backup)
- Same normalized name: Vevo 90s & 00s [vevo90s00s] (Backup); Vevo 90s & 00s [vevo90s00s.us] (International)
- Same normalized name: Vevo Pop [vevo pop] (Backup); Vevo Pop [vevopop.us] (International)
- Same normalized name: World War TV [world war tv] (Backup); World War TV [worldwartv.us] (Documentary & Wildlife)
- Same normalized name: XITE 90s Throwback [custom.xite90sthrowback] (International); XITE 90s Throwback [xite 90s throwback] (Backup)
- Same normalized name: Zee Bangla [zeebangla.in@hd] (Backup); Zee Bangla [zeebangla.in@hd] (Indian Bangla); Zee Bangla [zeebangla.in@sd] (Review)

## Duplicate IDs

### .intl (2 streams)
- Матур ТВ — International — https://public.streaming.matur-tv.ru/hls/h264_aac/stream.m3u8
- Первый Музыкальный Канал — International — http://hz1.teleport.cc/HLS/SD.m3u8
### 7smusic.in@sd (3 streams)
- 7S Music — Indian Music — https://cdn.pishow.tv/ott/live/1257/master.m3u8
- 7S Music — Backup — https://fta.ektv.in/live/771/master.m3u8
- 7S Music — Backup — https://mumt03.tangotv.in/Dsly5z3H7SMUSIC/index.m3u8
### 7xpunjabi.in (2 streams)
- 7X Punjabi — Indian Music — https://cdn2.in/7xPunjabihls/live.m3u8
- 7X Punjabi — Backup — https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8
### 8xm.pk@sd (2 streams)
- 8XM — Pakistani — https://vodzong.mjunoon.tv:8087/streamtest/8XM-131/playlist.m3u8
- 8XM — Backup — https://cdn4.mjunoon.tv:8087/streamtest/131M/chunks.m3u8
### 9xjalwa.in (5 streams)
- 9X Jalwa — Indian Music — https://wiselp.wiseplayout.com/9X_Jalwa/master.m3u8
- 9X Jalwa — Backup — https://d3kdywbtdfbp9z.cloudfront.net/v1/manifest/93ce20f0f52760bf38be911ff4c91ed02aa2fd92/dff423e0-3c82-46d6-9ecb-3baa96b5694a/70fca4d1-156e-4c03-baa4-9a4b602e33d5/0.m3u8
- 9X Jalwa — Backup — https://fta.ektv.in/live/161/master.m3u8
- 9X Jalwa — Backup — https://mumt03.tangotv.in/Dsly5z3H9XJALWA/index.m3u8
- 9X Jalwa — Backup — https://tvsen6.aynaott.com/CiPT1VTG8bVekeAZiibd/index.m3u8
### 9xjhakaas.in@sd (3 streams)
- 9X Jhakaas — Indian Music — https://wiselp.wiseplayout.com/9X_Jhakaas/master.m3u8
- 9X Jhakaas — Review — https://amg01281-9xmediapvtltd-9xjhakaas-samsungin-ci2cs.amagi.tv/playlist/amg01281-9xmediapvtltd-9xjhakaas-samsungin/playlist.m3u8
- 9X Jhakaas — Backup — https://cdn.pishow.tv/ott/live/6/master.m3u8
### 9xm.in@sd (5 streams)
- 9XM — Indian Music — https://cc-706183qeo55ez.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-706183qeo55ez/DIYC/PMSL/9X/9XMusic_IN/9XMusic_IN.m3u8
- 9XM — Backup — https://fta.ektv.in/live/155/master.m3u8
- 9XM — Backup — https://streams.tangotv.in/9XM/ORIGIN/index.m3u8
- 9XM — Backup — https://wiselp.wiseplayout.com/9XM/HD1080/HD1080.m3u8
- 9XM — Backup — https://wiselp.wiseplayout.com/9XM/master.m3u8
### 9xtashan.in@sd (7 streams)
- 9X Tashan — Indian Music — https://wiselp.wiseplayout.com/9X_Tashan/master.m3u8
- 9X Tashan — Review — https://amg01281-9xmediapvtltd-9xtashan-samsungin-xz1sd.amagi.tv/playlist/amg01281-9xmediapvtltd-9xtashan-samsungin/playlist.m3u8
- 9X Tashan — Backup — https://fta.ektv.in/live/178/master.m3u8
- 9X Tashan — Backup — https://mumt01.tangotv.in/O5aw8Zn39XTASHAN/index.m3u8
- 9X Tashan — Backup — https://streams.tangotv.in/9XTASHAN/ORIGIN/index.m3u8
- 9X Tashan — Backup — https://tvsen6.aynaott.com/sMqhLN6n/index.m3u8
- 9X Tashan — Backup — https://cdn.pishow.tv/ott/live/1613/master.m3u8
### aakaashaath.in@sd (3 streams)
- Aakaash Aath — Indian Bangla — https://tvsen5.aynaott.com/Wm9Lv2RjZGT6/index.m3u8
- Aakaash Aath — Backup — https://cdn.pishow.tv/ott/live/969/master.m3u8
- Aakaash Aath — Backup — https://mumt03.tangotv.in/Dsly5z3HAAKASHAATH/index.m3u8
### afrobeats.us (2 streams)
- Afrobeats — International — https://stream.ecable.tv/afrobeats/index.m3u8
- Afrobeats — Backup — http://stream.ecable.tv/afrobeats/index.m3u8
### aljazeera.qa (2 streams)
- Al Jazeera — International — https://live-hls-apps-aje-fa.getaj.net/AJE/index.m3u8
- Al Jazeera — Backup — https://j6nfugukcl.gpcdn.net/tile_7/master.m3u8
### alltimemovies.in@sd (2 streams)
- All Time Movies — Indian Movies — https://samitaorigin.tangotv.in/ALLTIMEMOVIES/SAMITAORIGIN/index.m3u8
- All Time Movies — Backup — https://fta.ektv.in/live/54/54_0.m3u8
### alquranalkareemtv.sa (2 streams)
- Al Quran Al Kareem TV — Religious — https://cdn-globecast.akamaized.net/live/eds/saudi_quran/hls_roku/index.m3u8
- Al Quran Al Kareem TV — Backup — http://m.live.net.sa:1935/live/quran/playlist.m3u8
### amarbangladigital.in (2 streams)
- Amar Bangla Digital — Indian Bangla — http://115.187.41.216:8080/hls/amardigital/index.m3u8
- Amar Bangla Digital — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/amardigital.stream/playlist.m3u8
### amritatv.in@sd (3 streams)
- Amrita TV — Indian Entertainment — https://ddash74r36xqp.cloudfront.net/master.m3u8
- Amrita TV — Backup — https://ddash74r36xqp.cloudfront.net/master_2000.m3u8
- Amrita TV — Backup — https://mumt07.tangotv.in/zHjX9OFlAMRITATV/index.m3u8
### anandatv.bd (6 streams)
- Ananda TV — Bangladesh — https://tvsen6.aynaott.com/LeUAm4F1iixYns3s3Non/index.m3u8
- Ananda TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8
- Ananda TV — Backup — http://live-stream.amarbanglatv.in:8080/hls/sanandatv/index.m3u8
- Ananda TV — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/anandatv.stream/live-orgin/anandatv.stream/playlist.m3u8
- Ananda TV — Backup — https://playztv-apps.pages.dev/ananda-tv/index.m3u8
- Ananda TV — Backup — https://tvsen6.aynaott.com/LeUAm4F1iixYns3s3Non/tracks-v1a1/mono.ts.m3u8
### animalplanet.in@sd (2 streams)
- Animal Planet — Documentary & Wildlife — https://vodzong.mjunoon.tv:8087/streamtest/Animal-Planet-158-3/playlist.m3u8
- Animal Planet — Review — http://27.124.71.27/Animal_Planet/index.m3u8
### anjantv.in@sd (3 streams)
- Anjan TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/993/master.m3u8
- Anjan TV — Backup — https://anjan.vstream.online/anjanorg/ngrp:anjan_hdall/playlist.m3u8
- Anjan TV — Backup — https://mumt06.tangotv.in/qYyB8fXVANJANTV/index.m3u8
### asianet.in (2 streams)
- Asianet — Indian Entertainment — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8
- Asianet — Backup — https://listas-m3u8.github.io/iptv/128.19.173.10:8888/ASIANETHD.m3u8
### asianetmiddleeast.in@sd (2 streams)
- Asianet Middle East — Indian Entertainment — https://mumt03.tangotv.in/Dsly5z3HASIANETMIDDLEEAST/index.m3u8
- Asianet Middle East — Backup — https://fta.ektv.in/live/697/master.m3u8
### asiantv.bd (2 streams)
- Asian TV — Bangladesh — https://tvsen6.aynaott.com/pKb5k6NnzxsKpWUs6E8M/tracks-v1a1/mono.ts.m3u8
- Asian TV — Backup — https://tvsen6.aynaott.com/pKb5k6NnzxsKpWUs6E8M/index.m3u8
### asports.pk (5 streams)
- A Sports — Sports — https://playztv-apps.pages.dev/a-sports/index.m3u8
- A Sports — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/17.m3u8
- A Sports — Backup — https://tvsen6.aynaott.com/zv68oqPDu7MZZwmHhRxt/index.m3u8
- A Sports — Backup — https://tvsen7.aynaott.com/asports-bkp/index.m3u8
- A Sports — Backup — https://tvsen6.aynaott.com/zv68oqPDu7MZZwmHhRxt/tracks-v1a1/mono.ts.m3u8
### atnbangla.bd (4 streams)
- ATN Bangla — Bangladesh — https://tvsen5.aynaott.com/atnbangla/index.m3u8
- ATN Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbd-8-org.stream/tracks-v1a1/mono.m3u8
- ATN Bangla — Backup — https://iptvlive.ahmed-bd-org.workers.dev/atn-bangla-1/index.m3u8
- ATN Bangla — Backup — https://tvsen5.aynaott.com/P3y2URgG7LDe/index.m3u8
### atnbanglauk.uk (3 streams)
- ATN Bangla UK — Bangladesh — https://app.ncare.live/live-orgin/atnbanglauk-off.stream/playlist.m3u8
- ATN Bangla UK — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8
- ATN Bangla UK — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8
### atnnews.bd (3 streams)
- ATN News — Bangladesh — https://tvsen6.aynaott.com/da6WMXAk/index.m3u8
- ATN News — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnws-sg.stream/tracks-v1a1/mono.m3u8
- ATN News — Backup — https://iptv-proxy.ahmed-bd-org.workers.dev/atn-news/index.m3u8
### b4ubhojpuri.in@sd (2 streams)
- B4U Bhojpuri — Indian Movies — https://mumt05.tangotv.in/87NeALx2B4UBHOJPURI/index.m3u8
- B4U Bhojpuri — Review — https://cdnb4u.wiseplayout.com/B4U_Bhojpuri/master.m3u8
### b4ukadak.in@sd (7 streams)
- B4U Kadak — Indian Movies — https://cdn.pishow.tv/ott/live/227/master.m3u8
- B4U Kadak — Review — https://amg00877-b4unew-amg00877c4-xiaomi-in-5473.playouts.now.amagi.tv/playlist.m3u8
- B4U Kadak — Backup — http://163.61.226.31:9981/stream/channelid/282021969?profile=pass
- B4U Kadak — Backup — https://fta.ektv.in/live/44/44_0.m3u8
- B4U Kadak — Backup — https://mumt06.tangotv.in/qYyB8fXVB4UKADAK/index.m3u8
- B4U Kadak — Backup — https://streams.tangotv.in/B4UKADAK/ORIGIN/index.m3u8
- B4U Kadak — Backup — https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8
### b4umovies.in@india (7 streams)
- B4U Movies — Indian Movies — https://cdn.pishow.tv/ott/live/419/master.m3u8
- B4U Movies — Review — https://amg00877-b4unew-amg00877c2-xiaomi-in-5489.playouts.now.amagi.tv/playlist.m3u8
- B4U Movies — Backup — http://163.61.226.31:9981/stream/channelid/1547127176?profile=pass
- B4U Movies — Backup — https://fta.ektv.in/live/43/43_0.m3u8
- B4U Movies — Backup — https://mumt06.tangotv.in/qYyB8fXVB4UMOVIES/index.m3u8
- B4U Movies — Backup — https://streams.tangotv.in/B4UMOVIES/ORIGIN/index.m3u8
- B4U Movies — Backup — https://amg01408-amg01408c7-amgplt0747.playout.now3.amagi.tv/b4umo001/playlist.m3u8
### b4umusic.in@india (7 streams)
- B4U Music — Indian Music — https://streams.tangotv.in/B4UMUSIC/ORIGIN/index.m3u8
- B4U Music — Backup — http://103.175.73.12:8080/live/157/master.m3u8
- B4U Music — Backup — http://163.61.226.31:9981/stream/channelid/494430938?profile=pass
- B4U Music — Backup — https://amg01408-amg01408c5-amgplt0747.playout.now3.amagi.tv/b4um001/playlist.m3u8
- B4U Music — Backup — https://cdn.pishow.tv/ott/live/415/master.m3u8
- B4U Music — Backup — https://fta.ektv.in/live/157/master.m3u8
- B4U Music — Backup — https://mumt04.tangotv.in/m18aqlK4B4UMUSIC/index.m3u8
### bahrainquran.bh (2 streams)
- Bahrain Quran — Religious — https://5c7b683162943.streamlock.net/live/ngrp:bahrainquran_all/playlist.m3u8
- Bahrain Quran TV — Religious — https://5c7b683162943.streamlock.net:443/live/ngrp:bahrainquran_all/chunklist_w1461721754_b978000.m3u8
### bahrainsports2.bh@sd (2 streams)
- Bahrain Sports 2 — Sports — https://5c7b683162943.streamlock.net/live/ngrp:bahrainsportstwo_all/playlist.m3u8
- Bahrain Sports 2 — Backup — https://tvsen6.aynaott.com/BahrainSports2/index.m3u8
### balleballe.in@sd (7 streams)
- Balle Balle — Indian Music — https://mcncdndigital.com/balleballetv/index.m3u8
- Balle Balle — Backup — https://cdn.pishow.tv/ott/live/987/master.m3u8
- Balle Balle — Backup — https://fta.ektv.in/live/365/master.m3u8
- Balle Balle — Backup — https://mcncdndigital.com/worldpunjabitv/index.m3u8
- Balle Balle — Backup — https://mumt04.tangotv.in/m18aqlK4BALLEBALLE/index.m3u8
- Balle Balle — Backup — https://streams.tangotv.in/BALLEBALLE/ORIGIN/index.m3u8
- Balle Balle — Backup — https://mcncdndigital.com/balleballetv/tracks-v1a1/mono.ts.m3u8
### banglatv.bd (3 streams)
- Bangla TV — Bangladesh — https://tvsen6.aynaott.com/39ee93nUbCCmm5LsyD4t/index.m3u8
- Bangla TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/bangla-tv-2/index.m3u8
- Bangla TV — Backup — https://tvsen6.aynaott.com/39ee93nUbCCmm5LsyD4t/tracks-v1a1/mono.ts.m3u8
### banglavision.bd (5 streams)
- Bangla Vision — Bangladesh — https://tvsen5.aynaott.com/banglavision/index.m3u8
- Bangla Vision — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/banglav000.stream/tracks-v1a1/mono.m3u8
- Bangla Vision — Backup — https://iptvlive.ahmed-bd-org.workers.dev/banglavision-1/index.m3u8
- Bangla Vision — Backup — https://tvsen5.aynaott.com/tgUzpPc9r6xw/index.m3u8
- Bangla Vision — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/44.m3u8
### bbctopgearfinland.intl (2 streams)
- BBC Top Gear — International — https://aegis-cloudfront-1.tubi.video/33ccaca5-a666-4b28-8578-55a9ab9f06d5/playlist.m3u8
- BBC Top Gear Finland — International — https://amg00793-amg00793c49-rakuten-fi-5848.playouts.now.amagi.tv/playlist.m3u8
### beinsports6.qa (2 streams)
- beIN SPORTS 6 — Sports — http://s.only4.tv/5593/index.m3u8
- beIN SPORTS 6 — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78383.ts
### beinsportsxtra.us (8 streams)
- beIN SPORTS XTRA — Sports — https://bein-esp-xumo.amagi.tv/playlistR1080p.m3u8
- beIN SPORTS XTRA — Backup — https://bein-esp-xumo.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/34.m3u8
- beIN SPORTS XTRA — Backup — https://bein-beinxtrasports-firetv.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://bein-esp-xumo.amagi.tv/playlistR720P.m3u8
- beIN SPORTS XTRA — Backup — https://bein-xtra-bein.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://d9ssxzmclhfo4.cloudfront.net/bein_sports.m3u8
- beIN SPORTS XTRA — Backup — https://amg01334-beinsportsllc-beinxtra-localnow-kcy6r.amagi.tv/playlist.m3u8
### bhojpuricinema.in@sd (6 streams)
- Bhojpuri Cinema — Indian Movies — https://live-bhojpuri.akamaized.net/liveabr/playlist.m3u8
- Bhojpuri Cinema — Backup — https://fta.ektv.in/live/646/master.m3u8
- Bhojpuri Cinema — Backup — https://iptvlive.ahmed-bd-org.workers.dev/bhojpuri-cinema-1/index.m3u8
- Bhojpuri Cinema — Backup — https://live-bhojpuri.akamaized.net/liveabr/pub-iobhojpuqbu6yj/live_720p/chunks.m3u8
- Bhojpuri Cinema — Backup — https://mumt05.tangotv.in/87NeALx2BHOJPURICINEMA/index.m3u8
- Bhojpuri Cinema — Backup — https://streams.tangotv.in/BHOJPURICINEMA/ORIGIN/index.m3u8
### boishakhitv.bd (3 streams)
- Boishakhi TV — Bangladesh — https://tvsen6.aynaott.com/1d3uG9VCgrR9DRtWZM57/index.m3u8
- Boishakhi TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/boishakhi-tv-1/index.m3u8
- Boishakhi TV — Backup — https://tvsen6.aynaott.com/1d3uG9VCgrR9DRtWZM57/tracks-v1a1/mono.ts.m3u8
### channel16.bd (2 streams)
- Channel 16 — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel16bd.stream/tracks-v1a1/mono.m3u8
- Channel 16 — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel16bd.stream/tracks-v1a1/mono.m3u8
### channel24.bd (2 streams)
- Channel 24 — Bangladesh — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/40.m3u8
- Channel 24 — Review — https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8
### channel52.bd (3 streams)
- Channel 52 — Bangladesh — http://str24.l9574.com/503.stream/tracks-v1a1/mono.m3u8
- Channel 52 — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel25usa.stream/tracks-v1a1/mono.m3u8
- Channel 52 — Backup — https://tvsen6.aynaott.com/channel52/index.m3u8
### channel9.bd (4 streams)
- Channel 9 — Bangladesh — https://nkafmbewiff.gpcdn.net/tile_7/1080p.m3u8
- Channel 9 — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel9hd.stream/tracks-v1a1/mono.m3u8
- Channel 9 — Backup — https://nkafmbewiff.gpcdn.net/tile_7/master.m3u8
- Channel 9 — Backup — https://tvsen6.aynaott.com/kajlsd57jnzxyo/index.m3u8
### channeli.bd (6 streams)
- Channel I — Bangladesh — https://tvsen6.aynaott.com/FNHpYvGZ7FkCE10PwTHm/index.m3u8
- Channel I — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/42.m3u8
- Channel I — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channeli-8-org.stream/tracks-v1a1/mono.m3u8
- Channel I — Backup — https://iptvlive.ahmed-bd-org.workers.dev/channel-i-1/index.m3u8
- Channel I — Backup — https://nkafmbewiff.gpcdn.net/tile_5/master.m3u8
- Channel I — Backup — https://tvsen3.b-cdn.net/qUud8Nxs/index.m3u8
### channels.bd (5 streams)
- Channel S — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/channels.stream/live-orgin/channels.stream/playlist.m3u8
- Channel S — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channels.stream/index.m3u8
- Channel S — Backup — https://app.ncare.live/live-orgin/channels.stream/live-orgin/channels.stream/chunks.m3u8
- Channel S — Backup — https://app.ncare.live/live-orgin/channels.stream/playlist.m3u8
- Channel S — Backup — https://iptvlive.ahmed-bd-org.workers.dev/channel-s-1/index.m3u8
### channels.uk@679aa9 (2 streams)
- Channel S UK — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/chsukoff.stream/playlist.m3u8
- Channel S UK — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/chsukoff.stream/live-orgin/chsukoff.stream/chunks.m3u8
### colorscineplex.uk (2 streams)
- Colors Cineplex — Indian Movies — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8
- Colors Cineplex — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/gb/YuppTV/ColorsCineplexUK.m3u8
### colorsrishteyamericas.in (2 streams)
- Colors Rishtey — Indian Entertainment — https://manatv.akamaized.net/090823/smil:ristheyamerica.smil/playlist.m3u8
- Colors Rishtey — Backup — http://163.61.226.31:9981/stream/channelid/297962113?profile=pass
### colorstamil.in@sd (2 streams)
- Colors Tamil — Indian Entertainment — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/playlist.m3u8
- Colors Tamil — Backup — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/chunklist_b2628000.m3u8
### cricketgold.au@sd (4 streams)
- Cricket Gold — Sports — https://d1nj4u39ja4cn0.cloudfront.net/v1/master/9d062541f2ff39b5c0f48b743c6411d25f62fc25/FLS-MuxIP-CricketGold/418.m3u8
- Cricket Gold — Backup — https://d382r3rgbxdixq.cloudfront.net/scheduler/scheduleMaster/418.m3u8
- Cricket Gold — Backup — https://streams2.sofast.tv/scheduler/scheduleMaster/418.m3u8
- Cricket Gold — Backup — https://tvsen6.aynaott.com/M2W2UR49dmeKbZnmdRzN/index.m3u8
### custom.azantv (2 streams)
- Azan TV — Religious — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/azantv.stream/tracks-v1a1/mono.m3u8
- Azan TV — Backup — https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8
### custom.beinsports1 (4 streams)
- beIN SPORTS 1 — Sports — http://27.124.71.27/beIN_Sports_1/index.m3u8
- beIN SPORTS 1 — Backup — http://s.only4.tv/5588/index.m3u8
- beIN SPORTS 1 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/30.m3u8
- beIN SPORTS 1 — Backup — https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlistR1080p.m3u8
### custom.beinsports2 (3 streams)
- beIN SPORTS 2 — Sports — http://27.124.71.27/beIN_Sports_2/index.m3u8
- beIN SPORTS 2 — Backup — http://190.83.9.222:8000/play/ca129
- beIN SPORTS 2 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/31.m3u8
### custom.beinsports3 (2 streams)
- beIN SPORTS 3 — Sports — http://27.124.71.27/beIN_Sports_3/index.m3u8
- beIN SPORTS 3 — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/89342.ts
### custom.beinsportsxtraenespanol (2 streams)
- beIN SPORTS XTRA en Español — Sports — https://dc1644a9jazgj.cloudfront.net/beIN_Sports_Xtra_Espanol.m3u8
- beIN SPORTS XTRA en Español — Backup — https://dc1644a9jazgj.cloudfront.net/beIN_Sports_Xtra_Espanol1080.m3u8
### custom.espn2latinamerica (3 streams)
- ESPN 2 Latin America — Sports — http://181.205.130.194:4000/play/a07i
- ESPN 2 Latin America — Backup — http://191.97.49.82:8001/play/a00m/index.m3u8
- ESPN 2 Latin America — Backup — http://45.167.1.136:8000/play/a06b
### custom.fifa (2 streams)
- FIFA+ — Sports — https://d2w9q46ikgrcwx.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-of5cbk3sav3w5/v1/sysdata_s_p_a_fifa_7/samsungheadend_us/latest/main/hls/playlist.m3u8
- FIFA+ — Backup — https://4397879b.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/UmFrdXRlblRWLWRlX0ZJRkFQbHVzR2VybWFuX0hMUw/playlist.m3u8
### custom.fightnetwork (2 streams)
- Fight Network — Sports — https://amg00966-amg00966c10-amgplt0201.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg00966-amg00966c10-amgplt0201/playlist.m3u8
- Fight Network — Backup — https://amg00966-amg00966c10-amgplt0201.playout.now3.amagi.tv/playlist/amg00966-amg00966c10-amgplt0201/playlist.m3u8
### custom.fueltv (2 streams)
- Fuel TV — Sports — https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8
- Fuel TV — Backup — https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg01074-fueltv-fueltvemeaen-sportstribal/playlist.m3u8
### custom.islamchannelbangla (2 streams)
- Islam Channel Bangla — Religious — https://live-islamtv-bangla.simplestreamcdn.com/out/v1/islamchannel/islamtv-bangla/hls-ts/index.m3u8
- Islam Channel Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamchbangla.stream/tracks-v1a1/mono.m3u8
### custom.sportsgrid (4 streams)
- Sports Grid — Sports — https://tvsen6.aynaott.com/SportsGrid/index.m3u8
- Sports Grid — Backup — https://sportsgrid-tribal.amagi.tv/playlist.m3u8
- Sports Grid — Backup — https://sportsgrid-klowdtv.amagi.tv/playlist.m3u8
- Sports Grid — Backup — https://sportsgrid-tribal.amagi.tv/playlist1080p.m3u8
### dangal2.in@sd (5 streams)
- Dangal 2 — Indian Entertainment — https://live-dangal2.akamaized.net/liveabr/playlist.m3u8
- Dangal 2 — Backup — http://163.61.226.31:9981/stream/channelid/568470441?profile=pass
- Dangal 2 — Backup — https://fta.ektv.in/live/18/master.m3u8
- Dangal 2 — Backup — https://mumt03.tangotv.in/Dsly5z3HDANGAL2/index.m3u8
- Dangal 2 — Backup — https://streams.tangotv.in/DANGAL2/ORIGIN/index.m3u8
### dangaltv.in@sd (7 streams)
- Dangal — Indian Entertainment — https://live-dangal.akamaized.net/liveabr/playlist.m3u8
- Dangal — Backup — http://163.61.226.31:9981/stream/channelid/359795895?profile=pass
- Dangal — Backup — https://cdn.pishow.tv/ott/live/1141/master.m3u8
- Dangal — Backup — https://fta.ektv.in/live/17/master.m3u8
- Dangal — Backup — https://live-dangal.akamaized.net/liveabr/pub-iodang10p4al/live_720p/chunks.m3u8
- Dangal — Backup — https://mumt04.tangotv.in/m18aqlK4DANGAL/index.m3u8
- Dangal — Backup — https://streams.tangotv.in/DANGAL/ORIGIN/index.m3u8
### dbcnews.bd (4 streams)
- DBC News — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/dbcnews.stream/tracks-v1a1/mono.m3u8
- DBC News — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/41.m3u8
- DBC News — Backup — https://iptvlive.ahmed-bd-org.workers.dev/dbc-news-1/index.m3u8
- DBC News — Backup — https://tvsen6.aynaott.com/pF66Tkz0qFwP2aMMqHyt/index.m3u8
### ddarunprabha.in@sd (2 streams)
- DD Arun Prabha — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/308556d9fd1246adb479ef012a39bbfe/index.m3u8
- DD Arun Prabha — Backup — https://cdn.pishow.tv/ott/live/32/master.m3u8
### ddassam.in@sd (2 streams)
- DD Assam — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/d380bf5c167b4319a46cdd8204bc26b2/index.m3u8
- DD Assam — Backup — https://fta.ektv.in/live/672/master.m3u8
### ddbangla.in@sd (4 streams)
- DD Bangla — Indian Bangla — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index.m3u8
- DD Bangla — Backup — https://cdn.pishow.tv/ott/live/37/master.m3u8
- DD Bangla — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8
- DD Bangla — Backup — https://fta.ektv.in/live/197/master.m3u8
### ddbihar.in@sd (2 streams)
- DD Bihar — Indian Entertainment — https://cdn.pishow.tv/ott/live/35/master.m3u8
- DD Bihar — Backup — https://d2lk5u59tns74c.cloudfront.net/out/v1/380b0765f87741a4812bc952ec6fbf21/index.m3u8
### ddchandana.in@sd (2 streams)
- DD Chandana — Indian Entertainment — https://cdn.pishow.tv/ott/live/28/master.m3u8
- DD Chandana — Backup — https://d2lk5u59tns74c.cloudfront.net/out/v1/0c980455d2fb4b69bcc6235745ee6039/index.m3u8
### ddchhattisgarh.in@sd (2 streams)
- DD Chhattisgarh — Indian Entertainment — https://cdn.pishow.tv/ott/live/15/master.m3u8
- DD Chhattisgarh — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/5078083881bc489ea14f4c85e7abe4d6/index.m3u8
### ddgirnar.in@sd (2 streams)
- DD Girnar — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/558fdb9aebb54bb5bbbf0ced03686148/index.m3u8
- DD Girnar — Backup — https://fta.ektv.in/live/368/master.m3u8
### ddgoa.in@sd (2 streams)
- DD Goa — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e5b9db1cc184406bb97159da2f120f91/index.m3u8
- DD Goa — Backup — https://fta.ektv.in/live/367/master.m3u8
### ddharyana.in@sd (2 streams)
- DD Haryana — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/950fc69666474351bde0a32b9600c804/index.m3u8
- DD Haryana — Backup — https://fta.ektv.in/live/580/master.m3u8
### ddhimachalpradesh.in@sd (2 streams)
- DD Himachal Pradesh — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8
- DD Himachal Pradesh — Backup — https://fta.ektv.in/live/575/master.m3u8
### ddjharkhand.in@sd (2 streams)
- DD Jharkhand — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e8c3741f8c154d3185831f4e31777fb2/index.m3u8
- DD Jharkhand — Backup — https://cdn.pishow.tv/ott/live/1617/master.m3u8
### ddkashir.in@sd (2 streams)
- DD Kashir — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/8a59a828e80c49d0958925950cec0204/index.m3u8
- DD Kashir — Backup — https://cdn.pishow.tv/ott/live/16/master.m3u8
### ddmadhyapradesh.in@sd (3 streams)
- DD Madhya Pradesh — Indian Entertainment — https://mumbai-edge.smartplaytv.in/ddmadhyapradesh/index.m3u8
- DD Madhya Pradesh — Backup — https://cdn.pishow.tv/ott/live/31/master.m3u8
- DD Madhya Pradesh — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b5256b391a7c4ae6977535b73fd6f591/index.m3u8
### ddmalayalam.in@sd (2 streams)
- DD Malayalam — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/c313674ffced4c9a90f1bba436df2b9b/index.m3u8
- DD Malayalam — Backup — https://fta.ektv.in/live/680/master.m3u8
### ddnational.in@sd (3 streams)
- DD National — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/40492a64c1db4a1385ba1a397d357d3a/index.m3u8
- DD National — Backup — https://mumbai-edge.smartplaytv.in/DDNational/index.m3u8
- DD National — Backup — https://fta.ektv.in/live/15/master.m3u8
### ddodia.in@sd (3 streams)
- DD Odia — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/ef4ea632b77a480ebd77106968aa99a9/index.m3u8
- DD Odia — Backup — https://mumbai-edge.smartplaytv.in/ddodiya/index.m3u8
- DD Odia — Backup — https://fta.ektv.in/live/384/master.m3u8
### ddpunjabi.in@sd (2 streams)
- DD Punjabi — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/da821c24a59d4e57960497aeaca8fb33/index.m3u8
- DD Punjabi — Backup — http://163.61.226.31:9981/stream/channelid/2094424586?profile=pass
### ddrajasthan.in@sd (2 streams)
- DD Rajasthan — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/5b6bbbf682b741ecbe279f75a4a9a3e6/index.m3u8
- DD Rajasthan — Backup — https://cdn.pishow.tv/ott/live/34/master.m3u8
### ddsahyadri.in@sd (2 streams)
- DD Sahyadri — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/66dcc3ebe182447ba42837e746cf0c7c/index.m3u8
- DD Sahyadri — Backup — https://fta.ektv.in/live/187/master.m3u8
### ddsaptagiri.in@sd (2 streams)
- DD Saptagiri — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/26e915d6d12b4a06822c5e33c088ed56/index.m3u8
- DD Saptagiri — Backup — https://cdn.pishow.tv/ott/live/22/master.m3u8
### ddsports.in@sd (7 streams)
- DD Sports — Sports — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8
- DD Sports — Backup — https://cdn.pishow.tv/ott/live/1161/master.m3u8
- DD Sports — Backup — https://fta.ektv.in/live/280/master.m3u8
- DD Sports — Backup — https://fta.ektv.in/live/64/64_0.m3u8
- DD Sports — Backup — https://mumbai-edge.smartplaytv.in/DDSports/index.m3u8
- DD Sports — Backup — https://mumbai-edge.smartplaytv.in/DDSportsHD/index.m3u8
- DD Sports — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index_3.m3u8
### ddtamil.in@sd (3 streams)
- DD Tamil — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/abf46b14847e45499f4a47f3a9afe93d/index.m3u8
- DD Tamil — Backup — https://cdn.pishow.tv/ott/live/1737/master.m3u8
- DD Tamil — Backup — https://fta.ektv.in/live/679/master.m3u8
### ddurdu.in@sd (2 streams)
- DD Urdu — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/9b91e9007e754db39a8b32c6bfc5b24a/index.m3u8
- DD Urdu — Backup — https://cdn.pishow.tv/ott/live/8/master.m3u8
### dduttarakhand.in@sd (2 streams)
- DD Uttarakhand — Indian Entertainment — https://cdn.pishow.tv/ott/live/17/master.m3u8
- DD Uttarakhand — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a70323c56ac647c2a8c8fc34e4c73912/index.m3u8
### dduttarpradesh.in@sd (2 streams)
- DD Uttar Pradesh — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/70d4f6874fa64032a685e3123520f07d/index.m3u8
- DD Uttar Pradesh — Review — https://cdn.pishow.tv/ott/live/36/master.m3u8
### ddyadagiri.in@sd (3 streams)
- DD Yadagiri — Indian Entertainment — https://cdn.pishow.tv/ott/live/21/master.m3u8
- DD Yadagiri — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/c89fa6d6f5864ac29670d6f91cb7e32a/index.m3u8
- DD Yadagiri — Backup — https://fta.ektv.in/live/678/master.m3u8
### deentv.uk (2 streams)
- Deen TV — Religious — https://cd198.anystream.uk:9092/iqapp/d33ntv/playlist.m3u8
- Deen TV — Backup — https://app.ncare.live/live-orgin/deentv.stream/playlist.m3u8
### deeptotv.bd (4 streams)
- Deepto TV — Bangladesh — https://byphdgllyk.gpcdn.net/hls/deeptotv/index.m3u8
- Deepto TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/47.m3u8
- Deepto TV — Backup — https://nkafmbewiff.gpcdn.net/tile_6/master.m3u8
- Deepto TV — Backup — https://tvsen5.aynaott.com/tK2BNdfsdfsdf/index.m3u8
### deshebideshe.ca (2 streams)
- Deshe Bideshe — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshebideshe.stream/tracks-v1a1/mono.m3u8
- Deshe Bideshe — Backup — https://dbcanada.sonarbanglatv.com/deshebideshe/dbtv/index.m3u8
### deshtv.bd (2 streams)
- Desh TV — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshtv.stream/index.m3u8
- Desh TV — Backup — https://tvsen6.aynaott.com/ryFkXfd1a4CQ7mMdc820/index.m3u8
### desichannel.in (2 streams)
- Desi Channel — Indian Entertainment — https://livestream.unlimitedcdn.com/agm-dc/desi-channel/index.m3u8
- Desi Channel — Backup — https://desichannel.kableone.com/desichannel/master.m3u8
### dhoommusic.in@sd (3 streams)
- Dhoom Music — Indian Bangla — https://fta.ektv.in/live/378/master.m3u8
- Dhoom Music — Backup — https://mumt06.tangotv.in/qYyB8fXVDHOOMMUSIC/index.m3u8
- Dhoom Music — Backup — https://cdn.pishow.tv/ott/live/1456/master.m3u8
### discoverpakistan.pk@sd (2 streams)
- Discover Pakistan — Pakistani — https://livecdn.live247stream.com/discoverpakistan/web/playlist.m3u8
- Discover Pakistan — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/discoverpakistan.stream/playlist.m3u8
### disneychannel.in@hd (2 streams)
- Disney Channel — Kids — http://212.5.144.156:8080/disney/index.m3u8
- Disney Channel — Backup — http://rgkkw.live/live/[REDACTED]/[REDACTED]/19741.ts
### durontotv.bd (3 streams)
- Duronto TV — Kids — https://tvsen5.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.fmp4.m3u8
- Duronto TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/55.m3u8
- Duronto TV — Backup — https://tvsen6.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.m3u8
### e24.in (4 streams)
- E24 — Indian Entertainment — https://amg13643-amg13643c2-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c2-amgplt0016/playlist.m3u8
- E24 — Backup — https://fta.ektv.in/live/159/master.m3u8
- E24 — Backup — https://mumt04.tangotv.in/m18aqlK4E24/index.m3u8
- E24 — Backup — http://103.175.73.12:8080/live/159/159_0.m3u8
### ekattortv.bd (3 streams)
- Ekattor TV — Bangladesh — https://tvsen6.aynaott.com/EWDrV5QskgarZEUBb3pU/index.m3u8
- Ekattor TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/39.m3u8
- Ekattor TV — Backup — https://nkafmbewiff.gpcdn.net/tile_1/master.m3u8
### ekhontv.bd (2 streams)
- Ekhon TV — Bangladesh — https://tvsen6.aynaott.com/fbgZV3X17hwWcyfZ4pdb/index.m3u8
- Ekhon TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/index.m3u8
### ekusheytv.bd (6 streams)
- Ekushey TV — Bangladesh — https://tvsen5.aynaott.com/SyQuXz8sC3TB/index.m3u8
- Ekushey TV — Backup — http://210.4.72.204/hls-live/livepkgr/_definst_/liveevent/livestream3.m3u8
- Ekushey TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ekusheytv-8-org.stream/index.m3u8
- Ekushey TV — Backup — https://ekusheyserver.com/etvlivesn.m3u8
- Ekushey TV — Backup — https://tvsen6.aynaott.com/y4mEVZNAbeNWTbd6Z2Pw/index.m3u8
- Ekushey TV — Backup — http://ekusheyserver.com/etvlivesn.m3u8
### enter10bangla.in (7 streams)
- Enterr10 Bangla — Indian Bangla — https://live-bangla.akamaized.net/liveabr/playlist.m3u8
- Enterr10 Bangla — Backup — https://live-bangla.akamaized.net/liveabr/pub-iobanglakp3sff/live_720p/chunks.m3u8
- Enterr10 Bangla — Backup — https://live-bangla.akamaized.net/liveabr/pub-iobanglakp3sff/live_240p/chunks.m3u8
- Enterr10 Bangla — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/61.m3u8
- Enterr10 Bangla — Backup — https://amg01448-samsungin-enterr10bangla-samsungin-ad-gg.amagi.tv/playlist/amg01448-samsungin-enterr10bangla-samsungin/playlist.m3u8
- Enterr10 Bangla — Backup — https://iptvlive.ahmed-bd-org.workers.dev/enter-10-bangla-1/index.m3u8
- Enterr10 Bangla — Backup — https://mumt07.tangotv.in/zHjX9OFlENTERR10BANGLA/index.m3u8
### entertv.bd (2 streams)
- Enter TV — Review — https://iptvlive.ahmed-bd-org.workers.dev/enter-tv-1/index.m3u8
- Enter TV — Review — https://live1.entertv.com.bd/entertv/tracks-v1a1/mono.m3u8
### epicbharat.in@sd (3 streams)
- Epic Bharat — Indian Entertainment — https://mumt06.tangotv.in/qYyB8fXVEPICTV/index.m3u8
- Epic Bharat — Backup — https://epiconvh.akamaized.net/live/nazara/master.m3u8
- Epic Bharat — Backup — https://fta.ektv.in/live/471/master.m3u8
### epicbhojpuri.in@sd (2 streams)
- Epic Bhojpuri — Indian Movies — https://mumt01.tangotv.in/O5aw8Zn3EPICBHOJPURI/index.m3u8
- Epic Bhojpuri — Backup — https://fta.ektv.in/live/467/master.m3u8
### epicbhojpuridigital.in (2 streams)
- Epic Bhojpuri Digital — Indian Movies — https://cc-8hy4a26pz2uos.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-8hy4a26pz2uos/playlist.m3u8
- Epic Bhojpuri Digital — Backup — https://cc-8hy4a26pz2uos.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-8hy4a26pz2uos/45b71b91-51a1-4cfd-a422-c7f32efbf377/3.m3u8
### epicmusic.in@sd (7 streams)
- Epic Music — Indian Music — https://mumt04.tangotv.in/m18aqlK4EPICMUSIC/index.m3u8
- Epic Music — Backup — https://cc-3cyxq80qusspd.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/d68f6612-3a4e-4ed4-9853-fc41801678d1/2.m3u8
- Epic Music — Backup — https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8
- Epic Music — Backup — https://fta.ektv.in/live/469/master.m3u8
- Epic Music — Backup — https://iptvlive.ahmed-bd-org.workers.dev/epic-music-1/index.m3u8
- Epic Music — Backup — https://jmp2.uk/stvp-IN8000196E
- Epic Music — Backup — https://streams.tangotv.in/EPICMUSIC/ORIGIN/index.m3u8
### espn.us (11 streams)
- ESPN — Sports — http://181.78.197.59:8000/play/a07z/index.m3u8
- ESPN — Backup — http://212.5.144.156:8080/espn/index.m3u8
- ESPN — Backup — http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8
- ESPN — Backup — https://s2.bufaloweb.com/bufalo4/index.m3u8
- ESPN — Backup — https://s2.bufaloweb.com/bufalo5/index.m3u8
- ESPN — Backup — https://s2.bufaloweb.com/bufalo6/index.m3u8
- ESPN — Backup — https://s2.bufaloweb.com/bufalo7/index.m3u8
- ESPN — Backup — https://s2.bufaloweb.com/bufalo8/index.m3u8
- ESPN — Backup — http://205.235.6.29:8000/play/a0zf/index.m3u8
- ESPN — Backup — http://181.205.130.194:4000/play/a07j
- ESPN 3 — Backup — http://181.78.197.59:8000/play/a081/index.m3u8
### espn2.us@hd (2 streams)
- ESPN 2 (United States) — Sports — http://191.97.14.162:8000/play/a016/index.m3u8
- ESPN2 — Sports — http://85.237.89.160:9590/usa-s/ESPN-2-HD/index.m3u8
### etvbeats.in@hd (2 streams)
- ETV Beats — Indian Music — https://jmp2.uk/stvp-IN4900002RV
- ETV Beats — Backup — https://cc-szivnms4rlah6.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szivnms4rlah6/WWBI/Amagi/ETV_Music_IN/playlist.m3u8
### etvjosh.in (2 streams)
- ETV Josh — Indian Entertainment — https://cc-uyh1ow5zouoio.akamaized.net/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8
- ETV Josh — Backup — https://cc-uyh1ow5zouoio.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-uyh1ow5zouoio/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8
### faktmarathi.in@sd (3 streams)
- Fakt Marathi — Indian Entertainment — https://mumt07.tangotv.in/zHjX9OFlFAKTMARATHI/index.m3u8
- Fakt Marathi — Backup — https://cdn.pishow.tv/ott/live/10002/master.m3u8
- Fakt Marathi — Backup — https://fta.ektv.in/live/188/master.m3u8
### fox.sports.com (2 streams)
- FOX Sports — Sports — https://d1jzu95oc8fgt3.cloudfront.net/FOX_Sports.m3u8
- FOX Sports — Backup — https://d1jzu95oc8fgt3.cloudfront.net/FOX_Sports720p.m3u8
### gangaurtv.in@sd (3 streams)
- Gangaur TV — Indian Entertainment — https://pbgangaur.wiseplayout.com/Gangaur/master.m3u8
- Gangaur TV — Backup — https://cdn.pishow.tv/ott/live/1221/master.m3u8
- Gangaur TV — Backup — https://mumt04.tangotv.in/m18aqlK4GANGAURTV/index.m3u8
### gazitv.bd (4 streams)
- G TV — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/gazibdz.stream/live-orgin/gazibdz.stream/playlist.m3u8
- G TV — Backup — https://app.ncare.live/live-orgin/gazibdz.stream/live-orgin/gazibdz.stream/chunks.m3u8
- G TV — Backup — https://app.ncare.live/live-orgin/gazibdz.stream/playlist.m3u8
- G TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/gazibdz.stream/playlist.m3u8
### globaltv.bd (5 streams)
- Global TV — Bangladesh — https://tvsen6.aynaott.com/y0q9eFAuquAtvTxRzUHq/index.m3u8
- Global TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/global_tv_hd.m3u8
- Global TV — Backup — http://190.93.224.42/GLOBAL/index.m3u8
- Global TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/Global-tv.stream/playlist.m3u8
- Global TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/tracks-v1a1/mono.m3u8
### goldmines.in@sd (6 streams)
- Goldmines — Indian Movies — https://streams.tangotv.in/GOLDMINES/ORIGIN/index.m3u8
- Goldmines — Backup — http://163.61.226.31:9981/stream/channelid/863672695?profile=pass
- Goldmines — Backup — https://cdn.pishow.tv/ott/live/1459/master.m3u8
- Goldmines — Backup — https://mumt04.tangotv.in/m18aqlK4GOLDMINES/index.m3u8
- Goldmines — Backup — https://vods2.aynaott.com/hindimovies/tracks-v1a1/mono.ts.m3u8
- Goldmines — Backup — https://tvsen3.aynaott.com/VamXuQH8/index.m3u8
### goldminesaction.in (2 streams)
- Goldmines Action — Indian Movies — https://mumt03.tangotv.in/Dsly5z3HGOLDMINESACTION/index.m3u8
- Goldmines Action — Backup — https://fta.ektv.in/live/584/master.m3u8
### goldminesbollywood.in@sd (4 streams)
- Goldmines Bollywood — Indian Movies — https://streams.tangotv.in/GOLDMINESBOLLYWOOD/ORIGIN/index.m3u8
- Goldmines Bollywood — Review — https://tvsen6.aynaott.com/55xNrLdf/index.m3u8
- Goldmines Bollywood — Backup — http://163.61.226.31:9981/stream/channelid/1436412639?profile=pass
- Goldmines Bollywood — Backup — https://mumt03.tangotv.in/Dsly5z3HGOLDMINESBOLLYWOOD/index.m3u8
### goldminesmovies.in@sd (4 streams)
- Goldmines Movies — Indian Movies — https://streams.tangotv.in/GOLDMINEMOVIES/ORIGIN/index.m3u8
- Goldmines Movies — Backup — http://163.61.226.31:9981/stream/channelid/1393052638?profile=pass
- Goldmines Movies — Backup — https://cdn.pishow.tv/ott/live/1461/master.m3u8
- Goldmines Movies — Backup — https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8
### gtcpunjabi.in@sd (2 streams)
- GTC Punjabi — Indian Entertainment — https://gtc-yupp.vgcdn.net/vglive-sk-254807/index.m3u8
- GTC Punjabi — Backup — https://cdn.ottlive.co.in/gtcpunjabi/index.m3u8
### hboasia.sg (2 streams)
- HBO — International — http://45.228.234.30:16000/play/a008/index.m3u8
- HBO Sur ² — International — http://45.188.229.33:8000/play/a12r/index.m3u8
### highway thru hell : powered by banijay (2 streams)
- Highway Thru Hell — Documentary & Wildlife — https://amg00627-amg00627c15-rakuten-uk-4803.playouts.now.amagi.tv/playlist.m3u8
- Highway Thru Hell : Powered by Banijay — Documentary & Wildlife — https://duplpbng64yvf.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-zep04k6ngk3x6/HighwayThruHell.m3u8
### hindihits.in (3 streams)
- Hindi Hits — Indian Music — https://samitaorigin.tangotv.in/HINDIHITS/SAMITAORIGIN/index.m3u8
- Hindi Hits — Backup — https://mumt01.tangotv.in/O5aw8Zn3HINDIHITS/index.m3u8
- Hindi Hits — Backup — http://146.59.253.52:8080/hindihitshd/index.m3u8
### hkmusictv (2 streams)
- Rana Cables — Indian Movies — https://ranacable.duckdns.org/RanaMovie/tracks-v1a1/mono.m3u8
- Rana Cable Music — Indian Music — https://ranacable.duckdns.org/RanaCableMusic/index.m3u8
### hummasala.pk (2 streams)
- HUM Masala — Pakistani — https://j6nfugukcl.gpcdn.net/tile_1/master.m3u8
- HUM Masala — Backup — http://38.101.217.46/HumMasala/index.m3u8
### humtv.pk (4 streams)
- Hum TV — Pakistani — https://g4wlkwx8l23a-hls-live.5centscdn.com/HUM/271ddf829afeece44d8732757fba1a66.sdp/playlist_dvr.m3u8
- Hum TV — Backup — https://cdn4.mjunoon.tv:8087/streamtest/82M/chunks.m3u8
- Hum TV — Backup — https://g4wlkwx8l23a-hls-live.5centscdn.com/HUM/271ddf829afeece44d8732757fba1a66.sdp/HUM/TV1/chunks_dvr.m3u8
- Hum TV — Backup — https://j6nfugukcl.gpcdn.net/tile_3/master.m3u8
### independenttv.bd (2 streams)
- Independent TV — Bangladesh — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/423.ts
- Independent TV — Backup — https://tvsen6.aynaott.com/Wef2Vj67njeYGDqQNFB9/index.m3u8
### insync.in (3 streams)
- Insync — Indian Music — https://mumt04.tangotv.in/m18aqlK4INSYNC/index.m3u8
- Insync — Backup — https://d1msejlow1t3l4.cloudfront.net/fta/insync/playlist.m3u8
- Insync — Backup — https://fta.ektv.in/live/160/master.m3u8
### iqrabangla.uk (2 streams)
- Iqra Bangla — Religious — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/iqrabanglatvoffice.stream/live-orgin/iqrabanglatvoffice.stream/chunks.m3u8
- Iqra Bangla — Backup — https://cd198.anystream.uk:9092/iqapp/iq53la/chunks.m3u8
### islamictv.bd (3 streams)
- Islamic TV — Religious — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/tracks-v1a1/mono.m3u8
- Islamic TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/index.m3u8
- Islamic TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/index.m3u8
### jagonews24.bd (4 streams)
- Jago News 24 — Bangladesh — https://app.ncare.live/live-orgin/jagonews24.stream/playlist.m3u8
- Jago News 24 — Backup — https://app.ncare.live/live-orgin/jagonews24.stream/live-orgin/jagonews24.stream/chunks.m3u8
- Jago News 24 — Backup — https://iptvlive.ahmed-bd-org.workers.dev/jago-news-24-1/index.m3u8
- Jago News 24 — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/jagonews24.stream/playlist.m3u8
### jalshamovies.in@sd (2 streams)
- Jalsha Movies — Indian Bangla — https://box.bbaria.net:8083/Jalsha_Movie/tracks-v1a1/mono.m3u8
- Jalsha Movies — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/65.m3u8
### jalwatv.pk@sd (2 streams)
- Jalwa TV — Pakistani — https://cdn4.mjunoon.tv:8087/streamtest/135M/chunks.m3u8
- Jalwa TV — Backup — https://vodzong.mjunoon.tv:8087/streamtest/JalwaTV-135/live/135M/chunks.m3u8
### jamunatv.bd (4 streams)
- Jamuna TV — Bangladesh — https://tvsen6.aynaott.com/KGdZEdA7qQ43dmPkgk1j/index.m3u8
- Jamuna TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/37.m3u8
- Jamuna TV — Backup — https://iptv-proxy.ahmed-bd-org.workers.dev/jamuna-tv/index.m3u8
- Jamuna TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/jamuna-tv-1/index.m3u8
### jonack.in@sd (2 streams)
- Jonack — Indian Entertainment — https://cdn.pishow.tv/ott/live/10006/master.m3u8
- Jonack — Backup — https://cdn.smartstream.video/smartstream-us/jonakk/jonakk/playlist.m3u8
### joomusic.pk (2 streams)
- Joo Music — Pakistani — https://livecdn.live247stream.com/joomusic/tv/playlist.m3u8
- Joo Music — Backup — http://livecdn.live247stream.com/joomusic/tv/playlist.m3u8
### kairalitv.in@sd (2 streams)
- Kairali TV — Indian Entertainment — https://streams.tangotv.in/KAIRALI/ORIGIN/index.m3u8
- Kairali TV — Backup — https://mumt01.tangotv.in/O5aw8Zn3KAIRALI/index.m3u8
### kairaliwe.in@sd (3 streams)
- Kairali We — Indian Movies — https://streams.tangotv.in/WETV/ORIGIN/index.m3u8
- Kairali We — Backup — https://cdn.pishow.tv/ott/live/1530/master.m3u8
- Kairali We — Backup — https://mumt01.tangotv.in/O5aw8Zn3WETV/index.m3u8
### kalaignarmurasu.in (2 streams)
- Kalaignar Murasu — Indian Movies — https://yuppmedtaorire.akamaized.net/v1/master/a0d007312bfd99c47f76b77ae26b1ccdaae76cb1/murasu_nim_https/050522/murasu/playlist.m3u8
- Kalaignar Murasu — Backup — https://segment.yuppcdn.net/050522/murasu/playlist.m3u8
### kappatv.in@alt1 (2 streams)
- Kappa TV — Indian Music — https://d1msejlow1t3l4.cloudfront.net/fta/kappatv/playlist.m3u8
- Kappa TV — Backup — https://mumt03.tangotv.in/Dsly5z3HKAPPATV/index.m3u8
### keralavision.in@sd (2 streams)
- Kerala Vision — Indian Entertainment — https://cdn.pishow.tv/ott/live/243/master.m3u8
- Kerala Vision — Backup — https://mumt03.tangotv.in/Dsly5z3HKERALAVISION/index.m3u8
### khushboobangla.in@sd (2 streams)
- Khushboo Bangla — Indian Bangla — https://mumt01.tangotv.in/O5aw8Zn3KHUSHBOOTVBANGLA/index.m3u8
- Khushboo Bangla — Backup — https://cdn.pishow.tv/ott/live/1473/master.m3u8
### ktvbangla.in@sd (2 streams)
- KTV Bangla — Indian Bangla — https://server.livelegitpro.in:9899/tribetv/tribetv/index.m3u8
- KTV Bangla — Backup — https://stream.ottlive.co.in/ktvbangla/index.m3u8
### loltv (2 streams)
- LoL TV — International — https://streams2.sofast.tv/ptnr-yupptv/title-LOL-TV-ENG_yupptv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/fc63d5fd-b50e-4d3e-abdf-697d9b6cbf70/manifest.m3u8
- LOL TV — International — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/fc63d5fd-b50e-4d3e-abdf-697d9b6cbf70/manifest.m3u8
### lovenature.us (2 streams)
- Love Nature — Documentary & Wildlife — https://cdn1.logichost.in/ajmantv/live/playlist.m3u8
- Love Nature — Backup — http://27.124.71.27/Love_Nature/index.m3u8
### m-sports (2 streams)
- AYM Sports — Sports — https://aym-as.otteravision.com/aym/as/as_1080p.m3u8
- M Sports — Backup — https://cdn.rabta.stream/M-Sports/tracks-v1a1/mono.m3u8
### maasrangatv.bd (7 streams)
- Maasranga TV — Bangladesh — https://mtv.sunplex.live/MAASRANGA/index.m3u8
- Maasranga TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/45.m3u8
- Maasranga TV — Backup — https://nkafmbewiff.gpcdn.net/tile_4/master.m3u8
- Maasranga TV — Backup — https://tvsen5.aynaott.com/maasrangatv/index.m3u8
- Maasranga TV — Backup — https://tvsen6.aynaott.com/maasrangatv/index.m3u8
- Maasranga TV — Backup — http://103.118.76.228/MAASRANGA-TVtest/index.m3u8
- Maasranga TV — Backup — https://tvsen5.aynaott.com/tK2BNvT68fHZ/tracks-v1a1/mono.ts.m3u8
### madanichannelbangla.bd@sd (2 streams)
- Madani Channel Bangla — Review — https://streaming.madanichannel.tv/static/streaming-playlists/hls/d3e49b76-ac06-4689-a641-9200445b647f/master.m3u8
- Madani Channel Bangla — Backup — https://tvsen7.aynaott.com/MadaniTV/index.m3u8
### mahaamax.in (3 streams)
- Mahaa Max — Indian Entertainment — https://mumbai-edge.smartplaytv.in/MahaMax/index.m3u8
- Mahaa Max — Backup — https://cdn.pishow.tv/ott/live/1147/master.m3u8
- Mahaa Max — Backup — https://mumt03.tangotv.in/Dsly5z3HMAHAAMAX/index.m3u8
### mahamovie.in@sd (2 streams)
- Maha Movie — Indian Movies — https://cdn.pishow.tv/ott/live/10007/master.m3u8
- Maha Movie — Backup — https://fta.ektv.in/live/48/48_0.m3u8
### makkahtv.sa (3 streams)
- Makkah TV — Religious — https://media2.streambrothers.com:1936/8122/8122/playlist.m3u8
- Makkah TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/makkahtv.stream/tracks-v1a1/mono.m3u8
- Makkah TV — Backup — https://media2.streambrothers.com:1936/8122/8122/chunklist_w1247854077.m3u8
### manoranjangrand.in (3 streams)
- Manoranjan Grand — Indian Entertainment — https://mumt06.tangotv.in/qYyB8fXVMANORANJANGRAND/index.m3u8
- Manoranjan Grand — Backup — https://cdn.pishow.tv/ott/live/1011/master.m3u8
- Manoranjan Grand — Backup — https://streams.tangotv.in/MANORANJANGRAND/ORIGIN/index.m3u8
### manoranjanmovies.in@sd (3 streams)
- Manoranjan Movies — Indian Movies — https://mumt04.tangotv.in/m18aqlK4MANORANJANMOVIES/index.m3u8
- Manoranjan Movies — Backup — http://163.61.226.31:9981/stream/channelid/509213855?profile=pass
- Manoranjan Movies — Backup — https://fta.ektv.in/live/47/47_0.m3u8
### manoranjanprime.in@sd (2 streams)
- Manoranjan Prime — Indian Movies — https://cdn.pishow.tv/ott/live/1474/master.m3u8
- Manoranjan Prime — Backup — https://mumt06.tangotv.in/qYyB8fXVMANORANJANPRIME/index.m3u8
### manoranjantv.in@sd (4 streams)
- Manoranjan TV — Indian Entertainment — https://streams.tangotv.in/MANORANJANTV/ORIGIN/index.m3u8
- Manoranjan TV — Backup — http://163.61.226.31:9981/stream/channelid/889274687?profile=pass
- Manoranjan TV — Backup — https://fta.ektv.in/live/23/master.m3u8
- Manoranjan TV — Backup — https://cdn.pishow.tv/ott/live/1013/master.m3u8
### matribhumitv.bd (2 streams)
- Matribhumi TV — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/matribhumitv.stream/playlist.m3u8
- Matribhumi TV — Backup — https://live.playmax.live/matribhumi/index.m3u8
### mazhavilmanorama.in@sd (8 streams)
- Mazhavil Manorama — Indian Entertainment — https://yuppmedtaorire.akamaized.net/v1/master/a0d007312bfd99c47f76b77ae26b1ccdaae76cb1/mazhavilmanorama_nim_https/050522/mazhavilmanorama/playlist.m3u8
- Mazhavil Manorama — Backup — https://cdn.pishow.tv/ott/live/1479/master.m3u8
- Mazhavil Manorama — Backup — https://fta.ektv.in/live/245/master.m3u8
- Mazhavil Manorama — Backup — https://mmtv-vglivessai.akamaized.net/v1/master/673630b269b766886555eebfddd4f27f3de3ab50/f8a0827f-030f-4a0d-b7e5-338996c09a5b/index.m3u8
- Mazhavil Manorama — Backup — https://mumt03.tangotv.in/Dsly5z3HMAZHAVILMANORAMAINT/index.m3u8
- Mazhavil Manorama — Backup — https://mumt07.tangotv.in/zHjX9OFlMAZHAVILMANORAMAHD/index.m3u8
- Mazhavil Manorama — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/MazhavilManoramaInternational.m3u8
- Mazhavil Manorama — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/ad6c59acd03b4b5a9928e32d7fee66db/index.m3u8
### medinalive.bd (3 streams)
- Medina Live — Religious — https://cdn-globecast.akamaized.net/live/eds/saudi_sunnah/hls_roku/index.m3u8
- Medina Live — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/madina.stream/playlist.m3u8
- Medina Live — Backup — http://m.live.net.sa:1935/live/sunnah/playlist.m3u8
### metv.bd (2 streams)
- ME TV — Bangladesh — https://iptvbd.live/metv1080/1080.m3u8
- ME TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/me-tv-1/index.m3u8
### mhone.in@sd (2 streams)
- MH One — Indian Music — https://samitaorigin.tangotv.in/MHONE/SAMITAORIGIN/index.m3u8
- MH One — Backup — https://fta.ektv.in/live/353/master.m3u8
### mhonedilse.in@sd (3 streams)
- MH One Dil Se — Indian Music — https://mumt01.tangotv.in/O5aw8Zn3MHONEDILSE/index.m3u8
- MH One Dil Se — Backup — https://fta.ektv.in/live/351/master.m3u8
- MH One Dil Se — Backup — https://streams.tangotv.in/MHONEDILSE/ORIGIN/index.m3u8
### mhonemovies.in@sd (2 streams)
- MH One Movies — Indian Movies — https://mumt03.tangotv.in/Dsly5z3HMHONEMOVIE/index.m3u8
- MH One Movies — Backup — https://fta.ektv.in/live/639/master.m3u8
### mksix.in (2 streams)
- MK Six — Indian Entertainment — https://mumt06.tangotv.in/qYyB8fXVMKSIX/index.m3u8
- MK Six — Backup — https://cdn.pishow.tv/ott/live/1253/master.m3u8
### mmatvcom.ru@sd (2 streams)
- MMA TV com 格斗 — Sports — https://streams2.sofast.tv/vglive-sk-462904/playlist.m3u8
- MMA-TV.com — Backup — https://stream8.cinerama.uz/1226/tracks-v1a1/mono.m3u8
### mohonatv.bd (3 streams)
- Mohona TV — Bangladesh — https://tvsen6.aynaott.com/AkyX5dunzju4cpo26dr7/tracks-v1a1/mono.ts.m3u8
- Mohona TV — Backup — https://playztv-apps.pages.dev/mohona-tv/index.m3u8
- Mohona TV — Backup — https://tvsen6.aynaott.com/AkyX5dunzju4cpo26dr7/index.m3u8
### montvbangla.in (2 streams)
- Mon Bangla — Indian Bangla — http://115.187.41.216:8080/hls/montvbangla/index.m3u8
- Mon Bangla — Backup — http://115.187.41.216:8080/hls/montvbangla/2_1/index.m3u8
### moviebangla.bd (3 streams)
- Movie Bangla — Bangladesh — http://alvetv.com/moviebanglatv/8080/index.m3u8
- Movie Bangla — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/moviebanglalink2.stream/tracks-v1a1/mono.m3u8
- Movie Bangla — Backup — https://iptvlive.ahmed-bd-org.workers.dev/movie-bangla-1/index.m3u8
### moviepunjab.in@sd (2 streams)
- Movie Punjab — Indian Movies — https://samitaorigin.tangotv.in/MOVIEPUNJAB/SAMITAORIGIN/index.m3u8
- Movie Punjab — Backup — https://mumt01.tangotv.in/O5aw8Zn3MOVIEPUNJAB/index.m3u8
### mplus.sa (8 streams)
- DS9 Music — Indian Music — https://mumbai-edge.smartplaytv.in/Ds9music/index.m3u8
- Drive In Movie Channel — International — https://sofast-yupptv.vgcdn.net/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5056383-20ac-488f-b299-6577f66881ff/manifest.m3u8?ads.channel=6594&ads.content_custom_1_param=FAST&ads.user=2&ads.content_custom_3_param=YuppFastIndia&ads.network_name=yuppfast&ads.app_store_url=&ads.app_bundle=&ads.content_livestream=1&ads.content_genre=MOVIES&ads.channel_name=DriveInMovieChannel&ads.language=ENG&ads.user=0
- Mongolia Music — International — https://cdn4.skygo.mn/live/disk1/Khugjim/HLSv3-FTA/Khugjim.m3u8
- Music Reload — International — http://web.onair-radio.eu:1935/video/video/chunklist_w1235825277.m3u8
- Music Time — International — https://2nbyjj2by53k-hls-live.5centscdn.com/783_push_403/9dd8b07c957bd058ddcf9fd698c3406b.sdp/playlist.m3u8
- Vantage Music — International — https://hls.vantagetv.ee/vmusic_stream/main_stream.m3u8
- Formula 1 AntenaPlay — Sports — https://stream1.antenaplay.ro/promo/formula-1-qatar-27-2911/chunklist.m3u8
- Formula 2 AntenaPlay — Sports — https://stream1.antenaplay.ro/promo/formula-2-qatar-27-2911/chunklist.m3u8
### musicbangla.bd@sd (2 streams)
- Music Bangla — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/tracks-v1a1/mono.m3u8
- Music Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/playlist.m3u8
### musicindia.in@sd (4 streams)
- Music India — Indian Music — https://streams.tangotv.in/MUSICINDIA/ORIGIN/index.m3u8
- Music India — Backup — https://cdn.pishow.tv/ott/live/226/master.m3u8
- Music India — Backup — https://fta.ektv.in/live/158/master.m3u8
- Music India — Backup — https://mumt05.tangotv.in/87NeALx2MUSICINDIA/index.m3u8
### muztv.ru@sd (2 streams)
- Muz-TV — International — http://31.148.5.241/kanal_20/index.m3u8
- MUTV — Sports — https://fastly.live.brightcove.com/6374054671112/eu-west-1/6058004203001/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJob3N0IjoiYXplMnp5LmVncmVzcy55ODN1ZWIiLCJhY2NvdW50X2lkIjoiNjA1ODAwNDIwMzAwMSIsImVobiI6ImZhc3RseS5saXZlLmJyaWdodGNvdmUuY29tIiwiaXNzIjoiYmxpdmUtcGxheWJhY2stc291cmNlLWFwaSIsInN1YiI6InBhdGhtYXB0b2tlbiIsImF1ZCI6WyI2MDU4MDA0MjAzMDAxIl0sImp0aSI6IjYzNzQwNTQ2NzExMTIifQ.3FmuTna3DAmY7xlhK5fk6LMrosrtrR5VsU2QOgYO5y4/playlist-hls.m3u8
### mytimemovienetwork.br (2 streams)
- MyTime Movie Network (Brazil) — International — https://appletree-mytime-samsungbrazil.amagi.tv/playlist.m3u8
- MyTime Movie Network (Brazil) — Backup — https://appletree-mytimeuk-rakuten.amagi.tv/playlist.m3u8
### mytimemovienetworkeast.us (3 streams)
- MyTime Movie Network — International — https://appletree-mytime-samsungmexico.amagi.tv/playlist.m3u8
- MyTime Movie Network East (US) — International — https://appletree-mytimeau-samsung.amagi.tv/playlist.m3u8
- MyTime Movie Network Brazil — Backup — https://appletree-mytime-samsungbrazil.amagi.tv/playlist360p.m3u8
### mytv.bd (3 streams)
- My TV — Bangladesh — https://tvsen6.aynaott.com/XMpHaEf0ANBhv8w6NWR7/index.m3u8
- My TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/mytv-up-off.stream/index.m3u8
- My TV — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/mytv-up-off.stream/live-orgin/mytv-up-off.stream/playlist.m3u8
### nagoriktv.bd (3 streams)
- Nagorik TV — Bangladesh — https://box.bbaria.net:8083/Nagorik_TV/video.m3u8
- Nagorik TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/48.m3u8
- Nagorik TV — Backup — https://box.bbaria.net/Nagorik_TV/tracks-v1a1/mono.m3u8
### news24.bd (3 streams)
- News 24 — Bangladesh — https://tvsen6.aynaott.com/cdgr3tw6WoG7JyRnLbi0/index.m3u8
- News 24 — Backup — https://amg13643-amg13643c1-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c1-amgplt0016/playlist.m3u8
- News 24 — Backup — https://iptvlive.ahmed-bd-org.workers.dev/news-24-hd-1/index.m3u8
### nhbollyflix.in (4 streams)
- NH BollyFlix — Indian Movies — https://cc-r5hupcym5oehh.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/SBUM/RunnTV/BollyFlix_IN/BollyFlix_IN.m3u8
- NH BollyFlix — Backup — https://cc-r5hupcym5oehh.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/d47d1910-8862-4b83-a8a6-00ac11307859/0.m3u8
- NH BollyFlix — Backup — https://cc-r5hupcym5oehh.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/ece6e311-8eb0-4fdf-8378-d337cba07ec2/0.m3u8
- NH BollyFlix — Backup — https://jmp2.uk/stvp-IN46000140Q
### nhbollyraga.in (3 streams)
- NH BollyRaga — Indian Music — https://cc-up9j649x4thrj.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-up9j649x4thrj/SBUM/RunnTV/BollyRaga_IN/BollyRaga_IN.m3u8
- NH BollyRaga — Backup — https://cc-up9j649x4thrj.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-up9j649x4thrj/f935ee75-bf1b-4bf6-a30c-1f096a0083c5/0.m3u8
- NH BollyRaga — Backup — https://jmp2.uk/stvp-IN460001373
### nhlnetwork.us (2 streams)
- NHL Network — Sports — https://nhl-firetv.amagi.tv/playlist.m3u8
- NHL Network — Backup — https://aegis-cloudfront-1.tubi.video/1f4cbb33-cb23-40ab-b54b-2965cc551b32/playlist.m3u8
### nrbtv.ca (2 streams)
- NRB TV — Bangladesh — https://app.ncare.live/live-orgin/nrb-eu.stream/playlist.m3u8
- NRB TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/nrb-eu.stream/playlist.m3u8
### ntv.bd (5 streams)
- NTV — Bangladesh — https://tvsen5.aynaott.com/xV4jEKf3D9zc/index.m3u8
- NTV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/43.m3u8
- NTV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/ntv-1/index.m3u8
- NTV — Backup — https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8
- NTV — Backup — https://tvsen5.aynaott.com/xV4jEKf3D9zc/tracks-v1a1/mono.ts.m3u8
### ntveurope.bd (2 streams)
- NTV Europe — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/playlist.m3u8
- NTV Europe — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/live-orgin/ntvuk00332211.stream/chunks.m3u8
### olitv.in@sd (2 streams)
- Oli TV — Indian Music — https://live.olidigital.in/olitv/olitv/index.m3u8
- Oli TV — Backup — https://hlslive.olidigital.in/olitv/olitv/index.m3u8
### oscarmoviesbhojpuri.in@sd (3 streams)
- Oscar Movies Bhojpuri — Indian Movies — https://mumt05.tangotv.in/87NeALx2OSCARMOVIESBHOJPURI/index.m3u8
- Oscar Movies Bhojpuri — Backup — https://cdn.pishow.tv/ott/live/233/master.m3u8
- Oscar Movies Bhojpuri — Backup — https://fta.ektv.in/live/348/master.m3u8
### pasandtv.in@sd (2 streams)
- Pasand TV — Indian Entertainment — https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8
- Pasand TV — Backup — https://mumt01.tangotv.in/O5aw8Zn3PASANDTV/index.m3u8
### peacetvbangla.ae (4 streams)
- Peace TV Bangla — Religious — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/peacetvban.stream/index.m3u8
- Peace TV Bangla — Backup — https://dzkyvlfyge.erbvr.com/PeaceTvBangla/index.m3u8
- Peace TV Bangla — Backup — https://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v3a1/mono.m3u8
- Peace TV Bangla — Backup — http://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v3a1/mono.m3u8
### peacetvenglish.ae (2 streams)
- Peace TV English — Religious — https://dzkyvlfyge.erbvr.com/PeaceTvEnglish/index.m3u8
- Peace TV English — Backup — http://dzkyvlfyge.erbvr.com/PeaceTvEnglish/tracks-v3a1/mono.m3u8
### peartv.in@sd (2 streams)
- Pear TV — Indian Entertainment — https://mumt01.tangotv.in/O5aw8Zn3PEARTV/index.m3u8
- Pear TV — Backup — https://fta.ektv.in/live/695/master.m3u8
### pitaara.in@sd (8 streams)
- Pitaara — Indian Movies — https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8
- Pitaara — Backup — https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index_5.m3u8
- Pitaara — Backup — https://d3i5c1nmken8bh.cloudfront.net/Live/Pitaara_TV_SCTE/playlist.m3u8
- Pitaara — Backup — https://fta.ektv.in/live/352/master.m3u8
- Pitaara — Backup — https://mumt04.tangotv.in/m18aqlK4PITAARA/index.m3u8
- Pitaara — Backup — https://pitaara-lg.vgcdn.net/v1/vglive-sk-326599/playlist.m3u8
- Pitaara — Backup — https://streams.tangotv.in/PITAARA/ORIGIN/index.m3u8
- Pitaara — Backup — https://vg-pitaaratvlive.akamaized.net/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/vglive-sk-583798/playlist.m3u8
### pitaaracomedy.in@sd (4 streams)
- Pitaara Comedy — Indian Entertainment — https://vglivessai.akamaized.net/ptnr-lgtv/title-Pitaara_Comedy_LG/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/5a5410c0-1b79-4adc-9243-0139b249798b/playlist.m3u8
- Pitaara Comedy — Backup — https://janya-pitaaralive.akamaized.net/ptnr-monitoring/v1/vglive-sk-217489/live/PitaaraComedy_15/chunks.m3u8
- Pitaara Comedy — Backup — https://pitaara-lg.vgcdn.net/v1/vglive-sk-217489/playlist.m3u8
- Pitaara Comedy — Backup — https://vg-pitaaratvyupp.akamaized.net/ptnr-yupptv/title-Pitaara_Comedy/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/vglive-sk-343626/playlist.m3u8
### plex.tv.action.hollywood.movies.plex (2 streams)
- Action Hollywood Movies — International — https://cdn-apse1-prod.tsv2.amagi.tv/linear/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8
- Action Hollywood Movies — Backup — https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8
### pocketfilms.in (2 streams)
- Pocket Films — Indian Movies — https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/e02a0ce5-6c42-4cca-bb53-e5cfecff74a9/0.m3u8
- Pocket Films — Backup — https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/6408f97591ee7861ab0d4839eefdbbee/0.m3u8
### polimertv.in@sd (3 streams)
- Polimer TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/1241/master.m3u8
- Polimer TV — Backup — https://mumt04.tangotv.in/m18aqlK4POLIMERTV/index.m3u8
- Polimer TV — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/PolimerTV.m3u8
### pop (2 streams)
- Mi Musica Popular — International — http://190.60.32.178:8178/play/a07e/index.m3u8
- Vevo Schlager Pop — International — https://amg00056-amg00056c15-rakuten-it-3241.playouts.now.amagi.tv/playlist.m3u8
### probashitv.bd (2 streams)
- Probashi TV — Bangladesh — http://158.69.24.53:8080/probashi_tv/index.m3u8
- Probashi TV — Backup — http://158.69.24.53:8080/probashi_tv/tracks-v1a1/mono.m3u8
### ptcchakde.in@sd (2 streams)
- PTC Chakde — Indian Music — https://cdn.pishow.tv/ott/live/449/master.m3u8
- PTC Chakde — Backup — https://mumt06.tangotv.in/qYyB8fXVPTCCHAKDE/index.m3u8
### ptcmusic.in@sd (4 streams)
- PTC Music — Indian Music — https://d2lk5u59tns74c.cloudfront.net/out/v1/f913cf893c594f73b114216e74a2efbc/index.m3u8
- PTC Music — Backup — https://fta.ektv.in/live/181/master.m3u8
- PTC Music — Backup — https://iptvlive.ahmed-bd-org.workers.dev/ptc-music-1/index.m3u8
- PTC Music — Backup — https://mumt04.tangotv.in/m18aqlK4PTCMUSIC/index.m3u8
### ptcpunjabi.in@sd (4 streams)
- PTC Punjabi — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/3e22a9c278db4e3eb779afd42e41b0a6/index.m3u8
- PTC Punjabi — Backup — https://cdn.pishow.tv/ott/live/1604/master.m3u8
- PTC Punjabi — Backup — https://mumt04.tangotv.in/m18aqlK4PTCPUNJABI/index.m3u8
- PTC Punjabi — Backup — https://streams.tangotv.in/PTCPUNJABI/ORIGIN/index.m3u8
### ptcpunjabigold.in@sd (3 streams)
- PTC Punjabi Gold — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8
- PTC Punjabi Gold — Backup — https://mumt04.tangotv.in/m18aqlK4PTCPUNJABIGOLD/index.m3u8
- PTC Punjabi Gold — Backup — https://streams.tangotv.in/PTCPUNJABIGOLD/ORIGIN/index.m3u8
### ptvsports.pk (4 streams)
- PTV Sports — Sports — https://tvsen5.aynaott.com/kP9vX2mZ7qL5wN3t/index.m3u8
- PTV Sports HD — Sports — https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102651&u=[REDACTED]&ip=52.157.32.49
- PTV Sports — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/21.m3u8
- PTV Sports — Backup — https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8
### publicmovies.in@sd (2 streams)
- Public Movies — Indian Movies — https://mumt04.tangotv.in/m18aqlK4PUBLICMOVIES/index.m3u8
- Public Movies — Backup — https://fta.ektv.in/live/239/master.m3u8
### publicmusic.in@sd (3 streams)
- Public Music — Indian Music — https://mumt04.tangotv.in/m18aqlK4PUBLICMUSIC/index.m3u8
- Public Music — Backup — https://cdn.pishow.tv/ott/live/441/master.m3u8
- Public Music — Backup — https://fta.ektv.in/live/240/master.m3u8
### pularitv.in@sd (2 streams)
- Pulari TV — Indian Entertainment — https://mumbai-edge.smartplaytv.in/PulariTV/index.m3u8
- Pulari TV — Backup — https://royalstarindia.co.in/pularitv_hls/pularitv.m3u8
### punjabihits.in (3 streams)
- Punjabi Hits — Indian Music — https://stream.ottlive.co.in/punjabihits/index.m3u8
- Punjabi Hits — Backup — https://legitpro.co.in/punjabihits/punjabihits/index.m3u8
- Punjabi Hits — Backup — https://livingindiaottlive.akamaized.net/punjabihits/index.m3u8
### punjabishorts.in (2 streams)
- Punjabi Shorts — Indian Entertainment — https://vglivessai.akamaized.net/ptnr-yupptv/title-Punjabi_Shorts/in/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/27c3fd7a-b01f-4b00-ac03-557ac77acd47/index.m3u8
- Punjabi Shorts — Backup — https://gtc.ottlive.co.in/punjabshort/index.m3u8
### punjabitv.in@sd (2 streams)
- Punjabi TV — Indian Music — https://samitaorigin.tangotv.in/PUNJABITV/SAMITAORIGIN/index.m3u8
- Punjabi TV — Backup — https://mumt07.tangotv.in/zHjX9OFlPUNJABITV/index.m3u8
### qtv.in (4 streams)
- Q TV — Indian Entertainment — https://fta.ektv.in/live/25/master.m3u8
- Q TV — Backup — http://163.61.226.31:9981/stream/channelid/359164420?profile=pass
- Q TV — Backup — https://mumt05.tangotv.in/87NeALx2THEQ/index.m3u8
- Q TV — Backup — https://samitaorigin.tangotv.in/THEQ/SAMITAORIGIN/index.m3u8
### qurantv.iq (2 streams)
- Quran TV — Religious — https://live.kwikmotion.com/sharjahtvquranlive/shqurantv.smil/sharjahtvquranpublish/shqurantv_source/chunks.m3u8
- Quran TV — Backup — https://live.kwikmotion.com/sharjahtvquranlive/shqurantv.smil/playlist.m3u8
### rajdhanitv.bd (2 streams)
- Rajdhani TV — Bangladesh — https://stream.shariarsuvo.com/hls5/rajdhanicable.m3u8
- Rajdhani TV — Backup — https://stream.shariarsuvo.com/hls6/rajdhaniweb.m3u8
### rajmusixkannada.in@sd (2 streams)
- Raj Musix Kannada — Indian Music — https://mumt01.tangotv.in/O5aw8Zn3RAJMUSIXKANDA/index.m3u8
- Raj Musix Kannada — Backup — https://samitaorigin.tangotv.in/RAJMUSIXKANDA/SAMITAORIGIN/index.m3u8
### rajmusixmalayalam.in@sd (2 streams)
- Raj Musix Malayalam — Indian Music — https://cdn.pishow.tv/ott/live/1073/master.m3u8
- Raj Musix Malayalam — Backup — https://mumt04.tangotv.in/m18aqlK4RAJMUSIXMALAYALAM/index.m3u8
### rajmusixtelugu.in@sd (2 streams)
- Raj Musix Telugu — Indian Music — https://cdn.pishow.tv/ott/live/1213/master.m3u8
- Raj Musix Telugu — Backup — https://mumt07.tangotv.in/zHjX9OFlRAJMUSIXTELUGU/index.m3u8
### ramdhenu.in@sd (2 streams)
- Ramdhenu — Indian Music — https://mumt01.tangotv.in/O5aw8Zn3RAMDHENU/mpegts
- Ramdhenu — Backup — https://mumt01.tangotv.in/O5aw8Zn3RAMDHENU/index.m3u8
### rdssocialtv.it (2 streams)
- RDS Social TV — International — https://stream.rdstv.radio/out/v1/ec85f72b87f04555aa41d616d5be41dc/index.m3u8
- RDS Social TV — Backup — https://tvsen6.aynaott.com/RDSSocialTV/index.m3u8
### rengoni.in@sd (4 streams)
- Rengoni — Indian Entertainment — https://d1msejlow1t3l4.cloudfront.net/fta/rengonitv/playlist.m3u8
- Rengoni — Backup — https://fta.ektv.in/live/709/master.m3u8
- Rengoni — Backup — https://mumt05.tangotv.in/87NeALx2RENGONI/index.m3u8
- Rengoni — Backup — https://streams.tangotv.in/RENGONI/ORIGIN/index.m3u8
### retromusictv.cz (2 streams)
- Retro Music TV — International — https://stream.mediawork.cz/retrotv/smil:retrotv2.smil/playlist.m3u8
- Retro Music TV — Backup — http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8
### rongeentv.in@sd (7 streams)
- Rongeen TV — Indian Bangla — https://server.thelegitpro.in/rongeentv/rongeentv/index.m3u8
- Rongeen TV — Backup — https://fta.ektv.in/live/202/master.m3u8
- Rongeen TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/rongeen-tv-1/index.m3u8
- Rongeen TV — Backup — https://mumbai-edge.smartplaytv.in/RongeenTV/index.m3u8
- Rongeen TV — Backup — https://mumt05.tangotv.in/87NeALx2RONGEENTV/index.m3u8
- Rongeen TV — Backup — https://stream.ottlive.co.in/rongeentv/index.m3u8
- Rongeen TV — Backup — https://server.thelegitpro.in/rongeentv/rongeentv/tracks-v1a1/mono.m3u8
### rplusgold.in@sd (5 streams)
- R Plus Gold — Indian Bangla — https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/cf883da3-f9f5-4c70-b0ef-b3ac2e2ad1e3/index.m3u8
- R Plus Gold — Backup — https://cdn.pishow.tv/ott/live/1231/master.m3u8
- R Plus Gold — Backup — https://stream.ottlive.co.in/rplusgold/index.m3u8
- R Plus Gold — Backup — https://thelegitpro.in/pntv/rplusnews24x7/tracks-v1a1/mono.m3u8
- R Plus Gold — Backup — https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/cf883da3-f9f5-4c70-b0ef-b3ac2e2ad1e3/5552ef1c-ee8a-4743-8321-08b260d3b1f3/0.m3u8
### rtv.bd (5 streams)
- RTV — Bangladesh — https://j6nfugukcl.gpcdn.net/tile_6/master.m3u8
- RTV — Review — https://tvsen5.aynaott.com/RtvHD/index.m3u8
- RTV — Review — https://tvsen5.aynaott.com/ba47dHpDk3Se/index.m3u8
- RTV — Review — https://tvsen6.aynaott.com/rtv/tracks-v1a1/mono.ts.m3u8
- RTV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8
### rupasibangla.in@sd (4 streams)
- Ruposhi Bangla — Indian Bangla — https://mumt05.tangotv.in/87NeALx2RUPASIBANGLA/index.m3u8
- Ruposhi Bangla — Review — https://cdn.pishow.tv/ott/live/1039/master.m3u8
- Ruposhi Bangla — Backup — http://103.175.73.12:8080/live/664/664_0.m3u8
- Ruposhi Bangla — Backup — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:rupashibangla.smil/playlist.m3u8
### safaritv.in@sd (2 streams)
- Safari TV — Documentary & Wildlife — https://mumt04.tangotv.in/m18aqlK4SAFARITV/index.m3u8
- Safari TV — Backup — https://fta.ektv.in/live/410/master.m3u8
### sanandatv.in (3 streams)
- Sananda — Indian Bangla — http://27.124.71.27/Sun_Bangla/index.m3u8
- Sananda — Backup — http://115.187.41.216:8080/hls/sanandatv/index.m3u8
- Sananda — Backup — https://iptvlive.ahmed-bd-org.workers.dev/sananda-tv-1/index.m3u8
### sanaplus.in@sd (2 streams)
- Sana Plus — Indian Music — https://mumbai-edge.smartplaytv.in/SanaPlusHD/index.m3u8
- Sana Plus — Backup — https://galaxyott.live/hls/sanaplus.m3u8
### sangeetbangla.in@sd (5 streams)
- Sangeet Bangla — Indian Bangla — https://mumt05.tangotv.in/87NeALx2SANGEETBANGLA/index.m3u8
- Sangeet Bangla — Review — https://tvsen6.aynaott.com/hT5jHczt/index.m3u8
- Sangeet Bangla — Backup — http://103.175.73.12:8080/live/379/379_0.m3u8
- Sangeet Bangla — Backup — https://cdn.pishow.tv/ott/live/1143/master.m3u8
- Sangeet Bangla — Backup — https://fta.ektv.in/live/379/master.m3u8
### sangeetbhojpuri.in@sd (3 streams)
- Sangeet Bhojpuri — Indian Music — https://cdn.pishow.tv/ott/live/1293/master.m3u8
- Sangeet Bhojpuri — Backup — https://fta.ektv.in/live/349/master.m3u8
- Sangeet Bhojpuri — Backup — https://mumt01.tangotv.in/O5aw8Zn3SANGEETBHOJPURI/index.m3u8
### sangeetmarathi.in@sd (3 streams)
- Sangeet Marathi — Indian Music — https://cdn.pishow.tv/ott/live/1229/master.m3u8
- Sangeet Marathi — Backup — https://fta.ektv.in/live/712/master.m3u8
- Sangeet Marathi — Backup — https://mumt07.tangotv.in/zHjX9OFlSANGEETMARATHI/index.m3u8
### satv.bd (5 streams)
- SA TV — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/satvoff5666.stream/playlist.m3u8
- SA TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/sa-tv-1/index.m3u8
- SA TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/sa-tv-2/index.m3u8
- SA TV — Backup — https://nkafmbewiff.gpcdn.net/tile_3/master.m3u8
- SA TV — Backup — https://tvsen6.aynaott.com/rELXiuUXqbgzPb06Npom/index.m3u8
### shansontv.ru (2 streams)
- Shanson TV — International — https://streaming.thestream.cyou/live/7009.m3u8
- Shanson TV — Backup — http://hls-shansontv.cdnvideo.ru/shansontv/shansontv-sd.smil/playlist.m3u8
### shemaroojosh.in@sd (3 streams)
- Shemaroo Josh — Indian Movies — https://cdn.pishow.tv/ott/live/337/master.m3u8
- Shemaroo Josh — Backup — https://fta.ektv.in/live/21/master.m3u8
- Shemaroo Josh — Backup — https://mumt04.tangotv.in/m18aqlK4SHEMAROOJOSH/index.m3u8
### shemarootv.in@sd (5 streams)
- Shemaroo TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/230/master.m3u8
- Shemaroo TV — Backup — https://airtelapp.shemaroo.com/shemarootv/smil:shemarootvadp.smil/playlist.m3u8
- Shemaroo TV — Backup — https://fta.ektv.in/live/274/master.m3u8
- Shemaroo TV — Backup — https://mumt06.tangotv.in/qYyB8fXVSHEMAROOTV/index.m3u8
- Shemaroo TV — Backup — https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8
### shemarooumang.in@sd (4 streams)
- Shemaroo Umang — Indian Entertainment — https://airtelapp.shemaroo.com/shemarooumang/smil:shemarooumangadp.smil/playlist.m3u8
- Shemaroo Umang — Backup — https://fta.ektv.in/live/258/master.m3u8
- Shemaroo Umang — Backup — https://mumt04.tangotv.in/m18aqlK4SHEMAROOUMANG/index.m3u8
- Shemaroo Umang — Backup — https://streams.tangotv.in/SHEMAROOUMANG/ORIGIN/index.m3u8
### shubhcinematv.in (4 streams)
- Shubh Cinema TV — Indian Movies — https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8
- Shubh Cinema TV — Backup — https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index_8.m3u8
- Shubh Cinema TV — Backup — https://fta.ektv.in/live/49/49_0.m3u8
- Shubh Cinema TV — Backup — https://mumt03.tangotv.in/Dsly5z3HSHUBHCINEMA/index.m3u8
### somoynewstv.bd (4 streams)
- Somoy TV — Bangladesh — https://tvsen6.aynaott.com/4XcqdovJzbbC9WdJA9gk/index.m3u8
- Somoy TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/38.m3u8
- Somoy TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/somoy-tv-2/index.m3u8
- Somoy TV — Backup — https://tvsen5.aynaott.com/somoytv/tracks-v1a1/mono.m3u8
### sonyaath.in@sd (2 streams)
- Sony Aath — Indian Bangla — http://27.124.71.27/Sony_Aath/index.m3u8
- Sony Aath — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/62.m3u8
### sonykalhindi.us (2 streams)
- Sony KAL — Indian Entertainment — https://wurlsonypicturestv.global.transmit.live/hls/68deeb1c0238cda82df543dd/v1/spt_sonykal_1/lg_us/latest/main/hls/playlist.m3u8
- Sony KAL — Backup — https://e77bef9b.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/TEctY2FfU29ueUtBTF9ITFM/playlist.m3u8
### sonysportsten3hindi.in@sd (2 streams)
- Sony Sports Ten 3 — Sports — https://r2.amml.in/sony-ten-3-hd/live.m3u8
- Sony Sports Ten 3 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/14.m3u8
### southstation.in (2 streams)
- South Station — Indian Movies — https://cc-yw7ztecy8do3q.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-yw7ztecy8do3q/SS_IN.m3u8
- South Station — Backup — https://jmp2.uk/stvp-IN3800008CX
### spondon.in@sd (2 streams)
- Spondon — Indian Entertainment — https://mumt05.tangotv.in/87NeALx2SPONDON/index.m3u8
- Spondon — Backup — https://indianews-yupptv.vgcdn.net/vglive-sk-926943/index.m3u8
### sport1.cz@sd (2 streams)
- Sport1 (Czech Republic) — Sports — http://88.212.7.14/live/sport1_cz_avc_25p/playlist.m3u8
- Sport1 (Czech Republic) — Backup — http://212.102.38.45/live/test_sport1_25p/playlist.m3u8
### sport2.cz@sd (2 streams)
- Sport2 (Czech Republic) — Sports — http://88.212.7.14/live/sport2_cz_avc_25p/playlist.m3u8
- Sport2 (Czech Republic) — Backup — http://212.102.38.45/live/test_sport_2/playlist.m3u8
### sport2.ua@sd (2 streams)
- KUWAIT SPORT 2 🇰🇼 — Sports — https://kwtsplta.cdn.mangomolo.com/spl/smil:spl.stream.smil/index.m3u8
- Sport 2 (Ukraine) — Sports — http://141.94.193.53:80/Sport_2_HD/index.m3u8
### sportsfishingtv.us (2 streams)
- Sports Fishing TV — Sports — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/eea68b79-bfe2-451e-a227-d637a5b9548a/manifest.m3u8
- Sports Fishing TV — Backup — https://amg00585-amg00585c12-sportstribal-emea-5521.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00585-sportstribaltvfast-sportsfishing-sportstribalemea/playlist.m3u8
### srk.bd (2 streams)
- SRK — Bangladesh — https://srknowapp.ncare.live/srktvhlswodrm/srktv.stream/playlist.m3u8
- SRK — Backup — https://srktv.net/srktvhls/cdnlive_srktv.m3u8
### starjalsha.in@hd (3 streams)
- Star Jalsha — Indian Bangla — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8
- Star Jalsha — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/58.m3u8
- Star Jalsha — Backup — https://catchup.yuppcdn.net/amazonv2/36/preview/starjalsha/master/chunklist.m3u8
### starplus.in@hd (2 streams)
- Star Plus — Indian Entertainment — http://38.96.178.205/STARPLUS/index.m3u8
- Star Plus — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/53.m3u8
### starsports2.in (3 streams)
- Star Sports 2 — Sports — https://tvsen7.aynaott.com/ssport2hd/index.m3u8
- Star Sports 2 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/6.m3u8
- Star Sports 2 — Backup — https://tvsen7.aynaott.com/ssport2hd/tracks-v1a1/mono.m3u8
### starsportsselect1.in@sd (2 streams)
- Star Sports Select 1 — Sports — http://103.114.11.37:8081/Star-select-1/index.m3u8?token=[REDACTED]
- Star Sports Select 1 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/7.m3u8
### starsportsselect2.in@sd (2 streams)
- Star Sports Select 2 — Sports — http://103.114.11.37:8081/Star-select-2/index.m3u8?token=[REDACTED]
- Star Sports Select 2 — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/8.m3u8
### studiooneplus.in@sd (2 streams)
- Studio One+ — Indian Movies — https://cdn.pishow.tv/ott/live/276/master.m3u8
- Studio One+ — Backup — https://mumt04.tangotv.in/m18aqlK4STUDIOONEPLUS/index.m3u8
### studioyuva.in (2 streams)
- Studio Yuva — Indian Entertainment — https://mumt01.tangotv.in/O5aw8Zn3STUDIOYUVA/index.m3u8
- Studio Yuva — Backup — https://d2gvyg6lvauoko.cloudfront.net/230226/studioyuva/playlist.m3u8?hdnts=[REDACTED]
### suriyantv.in@sd (2 streams)
- Suriyan TV — Indian Entertainment — https://stream.ottlive.co.in/suriyantvtamil/index.m3u8
- Suriyan TV — Backup — https://hlslive.olidigital.in/suriyantv/suriyantv/index.m3u8
### swervesports.us@sd (2 streams)
- Swerve Sports — Sports — https://linear-253.frequency.stream/dist/stirr/253/hls/master/playlist.m3u8
- Swerve Sports — Backup — https://a-cdn.klowdtv.com/live3/swervewomenssports_720p/playlist.m3u8
### tabbarhits.in (3 streams)
- Tabbar Hits — Indian Music — https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e11b0319-52e8-4190-ab03-3931cc68eac9/index.m3u8
- Tabbar Hits — Backup — https://livingindiaottlive.akamaized.net/tabbarhits/index.m3u8
- Tabbar Hits — Backup — https://server.thelegitpro.in/tabbarhits/tabbarhits/index.m3u8
### thalaatv.in@hd (2 streams)
- Thalaa TV — Indian Movies — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/2069c593-3c07-4d62-9d44-746be5c3a5d6/manifest.m3u8
- Thalaa TV — Backup — https://streams2.sofast.tv/ptnr-khabriya/title-THALAA-TV-TAM_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/c9d5c8a0-8c52-47bc-954d-e64a11314de2/manifest.m3u8
### themovieclub.in@hd (2 streams)
- The Movie Club — Indian Movies — https://sis-global.prod.samsungtv.plus/v1/tvpprd/sc-mp2ar4ca425xo.m3u8
- The Movie Club — Backup — https://mumbai-edge.smartplaytv.in/TheMovieClub/index.m3u8
### thikanatv.us (3 streams)
- Thikana TV — Bangladesh — https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8
- Thikana TV — Backup — https://5dd3981940faa.streamlock.net:443/thikanatv/thikanatv/playlist.m3u8
- Thikana TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/thikanatv.stream/tracks-v1a1/mono.m3u8
### tollytv.in (2 streams)
- Tolly TV — Indian Movies — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/13b5735d-52c3-4be0-853d-e0ec0127e708/manifest.m3u8
- Tolly TV — Backup — https://streams2.sofast.tv/ptnr-khabriya/title-TOLLY-TV-TEL_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/9bb55dff-7a74-43aa-bcf7-ea537e8b9e92/manifest.m3u8
### tracesportstars.fr@hd (3 streams)
- Trace Sport Stars — Sports — https://trace-sportstars-samsungnz.amagi.tv/playlist.m3u8
- Trace Sport Stars — Backup — https://lightning-tracesport-samsungau.amagi.tv/playlist.m3u8
- Trace Sport Stars — Backup — https://tracesportstars-klowdtv.amagi.tv/playlist.m3u8
### traceurban.fr@hd (2 streams)
- Trace Urban — International — https://lightning-traceurban-samsungau.amagi.tv/playlist.m3u8
- Trace Urban — Backup — http://lightning-traceurban-samsungau.amagi.tv/playlist.m3u8
### tsports.bd (4 streams)
- T Sports — Sports — https://tvsen5.aynaott.com/TnMn5kZz8/index.m3u8
- T Sports — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/10.m3u8
- T Sports — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/11.m3u8
- T Sports — Backup — http://27.124.71.27/T-Sports/index.m3u8
### turkmenistansport.tm@sd (4 streams)
- Türkmenistan Sport — Sports — https://alpha.tv.online.tm/hls/ch004.m3u8
- Turkmenistan Sport — Backup — http://217.174.225.146/legacyhls/ch004_720/index.m3u8
- Turkmenistan Sport — Backup — https://alpha.tv.online.tm/legacyhls/ch004_720/index.m3u8
- Türkmenistan Sport — Backup — http://217.174.225.146/hls/ch004_720/index.m3u8
### tvone.uk (2 streams)
- TV One UK — Religious — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/tvoneuksni.stream/tracks-v1a1/mono.m3u8
- TV One UK — Backup — https://app.ncare.live/live-orgin/tvoneuksni.stream/playlist.m3u8
### ultimatetv.in@sd (2 streams)
- Ultimate TV — Indian Music — https://stream.ottlive.co.in/utvtamil/index.m3u8
- Ultimate TV — Backup — https://mumbai-edge.smartplaytv.in/utv/index.m3u8
### utvpalakkad.in@sd (2 streams)
- UTV Palakkad — Indian Entertainment — https://em4qj6nedyvg-hls-live.wmncdn.net/utv/ab2de115318ae40bdd434e193a2f2e7f.sdp/playlist.m3u8
- UTV Palakkad — Backup — https://em4qj6nedyvg-hls-live.wmncdn.net/liveunit/89b1e919eed04e59383cf820d644c20e.sdp/playlist.m3u8
### vaanaviltv.in@sd (2 streams)
- Vaanavil TV — Indian Entertainment — https://6n3yope4d9ok-hls-live.5centscdn.com/vaanavil/TV.stream/playlist.m3u8
- Vaanavil TV — Backup — https://mumt01.tangotv.in/O5aw8Zn3VAANAVILTV/index.m3u8
### vanithatv.in@sd (2 streams)
- Vanitha TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/393/master.m3u8
- Vanitha TV — Backup — https://mumt01.tangotv.in/O5aw8Zn3VANITHA/index.m3u8
### vasanthtv.in@sd (2 streams)
- Vasanth TV — Indian Entertainment — https://mumt04.tangotv.in/m18aqlK4VASANTHTV/index.m3u8
- Vasanth TV — Backup — https://fta.ektv.in/live/228/master.m3u8
### vendhartv.in@sd (4 streams)
- Vendhar TV — Indian Entertainment — https://mumt04.tangotv.in/m18aqlK4VENDHARTV/index.m3u8
- Vendhar TV — Backup — https://cdn.pishow.tv/ott/live/1271/master.m3u8
- Vendhar TV — Backup — https://fta.ektv.in/live/223/master.m3u8
- Vendhar TV — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/VendharTV.m3u8
### vevo pop (2 streams)
- Vevo Pop Germany — International — https://amg00056-amg00056c7-rakuten-de-3245.playouts.now.amagi.tv/playlist.m3u8
- Vevo Pop — Backup — https://amg00056-amg00056c10-rakuten-es-3242.playouts.now.amagi.tv/playlist.m3u8
### winsport.sports (2 streams)
- WIN+ SPORT — Sports — http://190.60.32.178:8178/play/a0fk/index.m3u8
- Win+ Sport — Sports — http://190.60.37.154:45000/play/a00q/index.m3u8
### winsports.co@sd (4 streams)
- Win Sports — Sports — http://181.78.71.71:18000/play/a03p/index.m3u8
- Win Sports — Backup — http://181.78.211.244:8005/play/a0am/index.m3u8
- Win Sports — Backup — http://181.78.8.199:8000/play/a0cc/index.m3u8
- Win Sports — Backup — http://138.121.15.230:9002/WIN-SPORT/index.m3u8
### worldoffreesports.de@sd (2 streams)
- World of Freesports — Sports — https://mainstreammedia-worldoffreesportsintl-rakuten.amagi.tv/hls/amagi_hls_data_rakutenAA-mainstreammediafreesportsintl-rakuten/CDN/master.m3u8
- World of Freesports — Backup — https://mainstreammedia-worldoffreesportsintl-rakuten.amagi.tv/playlist.m3u8
### yrfmusic.in (3 streams)
- YRF Music — Indian Music — https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8
- YRF Music — Backup — https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8
- YRF Music — Backup — https://vidaa.kableone.com/hls/live/2111218/YrfMusic/1.m3u8
### zeeaction.in (4 streams)
- Zee Action — Indian Movies — https://drk6xq0vhn.gpcdn.net/hls/zee_action_y1kb7mn3xd8vr5w_720/index.m3u8
- Zee Action — Backup — http://103.175.73.12:8080/live/270/270_0.m3u8
- Zee Action — Backup — https://drk6xq0vhn.gpcdn.net/hls/zee_action_y1kb7mn3xd8vr5w.m3u8
- Zee Action — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/967.ts
### zeeanmol.in (2 streams)
- Zee Anmol — Indian Entertainment — https://drk6xq0vhn.gpcdn.net/hls/zee_anmol_h8tq4lm2rv6wz1p.m3u8
- Zee Anmol — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/203.ts
### zeebangla.in@hd (7 streams)
- Zee Bangla — Indian Bangla — https://tvsen6.aynaott.com/ZeeBangla/index.m3u8
- Zee Bangla — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/59.m3u8
- Zee Bangla — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/98881.ts
- Zee Bangla — Backup — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8
- Zee Bangla — Backup — https://iptvlive.ahmed-bd-org.workers.dev/zee-bangla-hd-2/index.m3u8
- Zee Bangla — Backup — https://raw.githubusercontent.com/ahan443/vibe-tv/refs/heads/main/ZeeBanglaHD.m3u8
- Zee Bangla — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeBanglaHD.m3u8
### zeetv.in@sd (3 streams)
- Zee TV — Indian Entertainment — https://d47ddb99.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/U2Ftc3VuZy1kZV9aZWVUVkhEVUtHZXJtYW55X0hMUw/playlist.m3u8
- Zee TV — Backup — http://41.205.93.154/ZEE-TV/index.m3u8
- Zee TV — Backup — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/52.m3u8
### zoom.in (5 streams)
- Zoom — Indian Music — https://d2esfk1pb9cdob.cloudfront.net/master.m3u8
- Zoom — Backup — https://dai.google.com/linear/hls/event/JCAm25qkRXiKcK1AJMlvKQ/master.m3u8
- Zoom — Backup — https://mumbai-edge.smartplaytv.in/Zoom/index.m3u8
- Zoom — Backup — https://d2esfk1pb9cdob.cloudfront.net/chunklist_1.m3u8
- Zoom — Backup — http://138.121.15.230:9002/ZOOM/index.m3u8

## Duplicate Primary Identities

- **.intl** — Матур ТВ [International] — https://public.streaming.matur-tv.ru/hls/h264_aac/stream.m3u8; Первый Музыкальный Канал [International] — http://hz1.teleport.cc/HLS/SD.m3u8
- **bahrainquran.bh** — Bahrain Quran [Religious] — https://5c7b683162943.streamlock.net/live/ngrp:bahrainquran_all/playlist.m3u8; Bahrain Quran TV [Religious] — https://5c7b683162943.streamlock.net:443/live/ngrp:bahrainquran_all/chunklist_w1461721754_b978000.m3u8
- **bbctopgearfinland.intl** — BBC Top Gear [International] — https://aegis-cloudfront-1.tubi.video/33ccaca5-a666-4b28-8578-55a9ab9f06d5/playlist.m3u8; BBC Top Gear Finland [International] — https://amg00793-amg00793c49-rakuten-fi-5848.playouts.now.amagi.tv/playlist.m3u8
- **espn2.us@hd** — ESPN 2 (United States) [Sports] — http://191.97.14.162:8000/play/a016/index.m3u8; ESPN2 [Sports] — http://85.237.89.160:9590/usa-s/ESPN-2-HD/index.m3u8
- **hboasia.sg** — HBO [International] — http://45.228.234.30:16000/play/a008/index.m3u8; HBO Sur ² [International] — http://45.188.229.33:8000/play/a12r/index.m3u8
- **highway thru hell : powered by banijay** — Highway Thru Hell [Documentary & Wildlife] — https://amg00627-amg00627c15-rakuten-uk-4803.playouts.now.amagi.tv/playlist.m3u8; Highway Thru Hell : Powered by Banijay [Documentary & Wildlife] — https://duplpbng64yvf.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-zep04k6ngk3x6/HighwayThruHell.m3u8
- **hkmusictv** — Rana Cables [Indian Movies] — https://ranacable.duckdns.org/RanaMovie/tracks-v1a1/mono.m3u8; Rana Cable Music [Indian Music] — https://ranacable.duckdns.org/RanaCableMusic/index.m3u8
- **loltv** — LoL TV [International] — https://streams2.sofast.tv/ptnr-yupptv/title-LOL-TV-ENG_yupptv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/fc63d5fd-b50e-4d3e-abdf-697d9b6cbf70/manifest.m3u8; LOL TV [International] — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/fc63d5fd-b50e-4d3e-abdf-697d9b6cbf70/manifest.m3u8
- **mplus.sa** — DS9 Music [Indian Music] — https://mumbai-edge.smartplaytv.in/Ds9music/index.m3u8; Drive In Movie Channel [International] — https://sofast-yupptv.vgcdn.net/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5056383-20ac-488f-b299-6577f66881ff/manifest.m3u8?ads.channel=6594&ads.content_custom_1_param=FAST&ads.user=2&ads.content_custom_3_param=YuppFastIndia&ads.network_name=yuppfast&ads.app_store_url=&ads.app_bundle=&ads.content_livestream=1&ads.content_genre=MOVIES&ads.channel_name=DriveInMovieChannel&ads.language=ENG&ads.user=0; Mongolia Music [International] — https://cdn4.skygo.mn/live/disk1/Khugjim/HLSv3-FTA/Khugjim.m3u8; Music Reload [International] — http://web.onair-radio.eu:1935/video/video/chunklist_w1235825277.m3u8; Music Time [International] — https://2nbyjj2by53k-hls-live.5centscdn.com/783_push_403/9dd8b07c957bd058ddcf9fd698c3406b.sdp/playlist.m3u8; Vantage Music [International] — https://hls.vantagetv.ee/vmusic_stream/main_stream.m3u8; Formula 1 AntenaPlay [Sports] — https://stream1.antenaplay.ro/promo/formula-1-qatar-27-2911/chunklist.m3u8; Formula 2 AntenaPlay [Sports] — https://stream1.antenaplay.ro/promo/formula-2-qatar-27-2911/chunklist.m3u8
- **muztv.ru@sd** — Muz-TV [International] — http://31.148.5.241/kanal_20/index.m3u8; MUTV [Sports] — https://fastly.live.brightcove.com/6374054671112/eu-west-1/6058004203001/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJob3N0IjoiYXplMnp5LmVncmVzcy55ODN1ZWIiLCJhY2NvdW50X2lkIjoiNjA1ODAwNDIwMzAwMSIsImVobiI6ImZhc3RseS5saXZlLmJyaWdodGNvdmUuY29tIiwiaXNzIjoiYmxpdmUtcGxheWJhY2stc291cmNlLWFwaSIsInN1YiI6InBhdGhtYXB0b2tlbiIsImF1ZCI6WyI2MDU4MDA0MjAzMDAxIl0sImp0aSI6IjYzNzQwNTQ2NzExMTIifQ.3FmuTna3DAmY7xlhK5fk6LMrosrtrR5VsU2QOgYO5y4/playlist-hls.m3u8
- **mytimemovienetworkeast.us** — MyTime Movie Network [International] — https://appletree-mytime-samsungmexico.amagi.tv/playlist.m3u8; MyTime Movie Network East (US) [International] — https://appletree-mytimeau-samsung.amagi.tv/playlist.m3u8
- **pop** — Mi Musica Popular [International] — http://190.60.32.178:8178/play/a07e/index.m3u8; Vevo Schlager Pop [International] — https://amg00056-amg00056c15-rakuten-it-3241.playouts.now.amagi.tv/playlist.m3u8
- **ptvsports.pk** — PTV Sports [Sports] — https://tvsen5.aynaott.com/kP9vX2mZ7qL5wN3t/index.m3u8; PTV Sports HD [Sports] — https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102651&u=[REDACTED]&ip=52.157.32.49
- **sport2.ua@sd** — KUWAIT SPORT 2 🇰🇼 [Sports] — https://kwtsplta.cdn.mangomolo.com/spl/smil:spl.stream.smil/index.m3u8; Sport 2 (Ukraine) [Sports] — http://141.94.193.53:80/Sport_2_HD/index.m3u8
- **winsport.sports** — WIN+ SPORT [Sports] — http://190.60.32.178:8178/play/a0fk/index.m3u8; Win+ Sport [Sports] — http://190.60.37.154:45000/play/a00q/index.m3u8

## Potential Near-Duplicate Primary Names (Review Only)

- A Plus [aplus.pk] (Pakistani); A-Plus TV [aplustv.pk@sd] (Pakistani)
- Apna Punjab TV (Canada) [apnapunjabtv.ca@sd] (Indian Entertainment); Apna Punjab TV (India) [apnapunjabtv.in@sd] (Indian Entertainment)
- Bangla TV [banglatv.bd] (Bangladesh); Bangla TV HD [bangla_tv_hd] (Bangladesh)
- ESPN Premium [custom.espnpremium] (Sports); ESPN Premium (Argentina) HD [espnpremium.ar@hd] (Sports)
- Channel Fight [channel.fight.com] (Sports); Fight TV [fighttv.combat] (Sports)
- Golf + [golfplus.fr@sd] (Sports); Golf Channel [golfchannel.cz@sd] (Sports)
- Kronehit [custom.kronehit] (International); Kronehit TV [custom.kronehittv] (International)
- MBC [mbcbollywood.ae] (International); MBC TV [mbctv.in@sd] (Indian Entertainment)
- MyTime Movie Network [mytimemovienetworkeast.us] (International); MyTime Movie Network (Brazil) [mytimemovienetwork.br] (International)
- ON Sports HD [onsports.vn@hd] (Sports); ON Sports+ [onsportsplus.vn@sd] (Sports)
- Quran [custom.quran] (Religious); Quran TV [qurantv.iq] (Religious)
- Sananda [sanandatv.in] (Indian Bangla); Sananda TV [custom.sananda-tv] (Indian Bangla)
- Saudi Quran [saudi_quran] (Religious); Saudi Quran TV [saudiqurantv.sa] (Religious)
- Sony Entertainment HD [sony_entertainmaint_hd] (Indian Entertainment); Sony Entertainment TV [sonyentertainmenttelevision.in@hd] (Indian Entertainment)
- Sony Max [sonymax.in@sd] (Indian Movies); Sony Max HD [sonymax.in@hd] (Indian Movies)
- Sport (Slovakia) [sport.sk@sd] (Sports); Sport TV [custom.sporttv] (Sports)
- Sport 1 (Hungary) [custom.sport1hungary] (Sports); Sport1 (Czech Republic) [sport1.cz@sd] (Sports)
- Sport 2 (Hungary) [custom.sport2hungary] (Sports); Sport 2 (Ukraine) [sport2.ua@sd] (Sports); Sport2 (Czech Republic) [sport2.cz@sd] (Sports)
- SRK [srk.bd] (Bangladesh); SRK TV [srktv.bd] (Bangladesh)
- Star Plus [starplus.in@hd] (Indian Entertainment); Star Plus HD [starplus.in] (Indian Entertainment)
- Star Sports Select 2 [starsportsselect2.in@sd] (Sports); Star Sports Select 2 HD [starsportsselect1.in] (Sports)

These are review suggestions only. The audit does not merge identities, change channel order, or remove streams.

## Primary Channel-Number Collisions

None.

## Primary Channel-Number Sequence (Review Only)

- **Doyel TV** — expected channel number a number above 36, found 31
- **Sangeet Bangla** — expected channel number a number above 823, found 92
- **Tara TV** — expected channel number a number above 824, found 97
- **Asianet Movies** — expected channel number a number above 723, found 104
- **Ary Digital** — expected channel number a number above 729, found 391
- **aur LIFE** — expected channel number a number above 740, found 392
- **AVT Khyber** — expected channel number a number above 392, found 100
- **Falak TV** — expected channel number a number above 741, found 395
- **Green Entertainment** — expected channel number a number above 801, found 396
- **KTN TV** — expected channel number a number above 401, found 241
- **See TV** — expected channel number a number above 817, found 402
- **Sindh TV** — expected channel number a number above 818, found 403
- **Waseb TV** — expected channel number a number above 819, found 405
- **Action Hollywood Movies** — expected channel number a number above 847, found 408
- **BBC World** — expected channel number a number above 850, found 413
- **Cine Canal** — expected channel number a number above 851, found 312
- **Classic Movies** — expected channel number a number above 821, found 418
- **CMC TV** — expected channel number a number above 825, found 419
- **CNN** — expected channel number a number above 826, found 420
- **DW News** — expected channel number a number above 853, found 424
- **FashionBox** — expected channel number a number above 854, found 425
- **FMH Movies** — expected channel number a number above 855, found 828
- **FON Music** — expected channel number a number above 828, found 429
- **HBO 2** — expected channel number a number above 829, found 435
- **Hi-Yah!** — expected channel number a number above 435, found 382
- **Kronehit** — expected channel number a number above 859, found 463
- **Kronehit TV** — expected channel number a number above 463, found 437
- **MBC** — expected channel number a number above 830, found 440
- **MovieSphere AU** — expected channel number a number above 831, found 445
- **MyTime Movie (UK)** — expected channel number a number above 860, found 447
- **NOW 70s** — expected channel number a number above 861, found 450
- **Ocko Expres** — expected channel number a number above 865, found 453
- **POP World TV** — expected channel number a number above 868, found 455
- **Qello Concerts by Stingray** — expected channel number a number above 871, found 456
- **Shanson TV** — expected channel number a number above 491, found 460
- **Sparkle Movies** — expected channel number a number above 833, found 462
- **Stingray Classic Rock** — expected channel number a number above 834, found 464
- **Teleritmo** — expected channel number a number above 873, found 471
- **Totalmusic** — expected channel number a number above 875, found 472
- **V2 Beat** — expected channel number a number above 841, found 478
- **Vevo 70s & 80s** — expected channel number a number above 876, found 479
- **XITE** — expected channel number a number above 607, found 483
- **XITE Hits** — expected channel number a number above 710, found 484
- **XITE Summer** — expected channel number a number above 877, found 487
- **Autentic Adventure Earth** — expected channel number a number above 827, found 492
- **Azan TV** — expected channel number a number above 711, found 584
- **Deen TV** — expected channel number a number above 879, found 586
- **Hyder TV** — expected channel number a number above 713, found 589
- **Quran TV** — expected channel number a number above 715, found 603
- **A Sports** — expected channel number a number above 717, found 606

## Malformed EXTINF Entries

None.

## Ordering

Category block order: OK.
- **Bangladesh** — **31 — Doyel TV** appears after **36 — Deshi TV Bangla**
- **Indian Entertainment** — **Citi Channel Online** appears after **Zingabad**
- **International** — **30A Music** appears after **247 Box TV**
- **International** — **4 Kurd** appears after **360TuneBox**
- **International** — **Ocko Black** appears after **Ócko**
- **International** — **Tele7music** appears after **Tele Zoukla**
- **International** — **V2 Beat** appears after **V Classic TV**
- **Documentary & Wildlife** — **WeatherSpy (India)** appears after **World War TV**
- **Sports** — **ESPN2** appears after **ESPN S2**
- **Sports** — **L1 Max** appears after **L'Equipe**
- **Sports** — **M4 Sport** appears after **M Sports**
- **Sports** — **Match4** appears after **Match! Ultra**
- **Sports** — **Racing Australia** appears after **RACING | Hagerty**
- **Sports** — **Sport 1 (Hungary)** appears after **Sport (Slovakia)**
- **Sports** — **Sport1 (Czech Republic)** appears after **Sport TV**
- **Sports** — **viju+ Sport** appears after **Vía X Sport**
Backup/Review/New Channels/New Backups internal order is preserved for manual review and is intentionally not auto-enforced.

## Suspicious URLs

None.

## Unverified Provider Playback Routes (Review Only)

Opaque provider-specific playback paths remain unchanged and require manual source verification.

None.

## Signed / Tokenized Stream URLs

- **Colors Bangla Cinema** — Indian Bangla — http://103.114.11.37:8081/Colors-bangla-cinema/tracks-v1a1/mono.m3u8?token=[REDACTED]
- **ETV Cinema** — Indian Movies — https://yupplivegcpusa.yuppcdn.net/100823/smil:etvcinema.smil/playlist.m3u8?hdnts=[REDACTED]
- **Boogle Bollywood** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:bogglebollywood.smil/playlist.m3u8?hdnts=[REDACTED]
- **Songdew TV** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:songdewtv.smil/playlist.m3u8?hdnts=[REDACTED]
- **Wah Punjabi** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:wahpunjabi.smil/playlist.m3u8?hdnts=[REDACTED]
- **Colors Super** — Indian Entertainment — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=[REDACTED]
- **Zee Kannada** — Indian Entertainment — https://yuppnimresmum.akamaized.net/28072023/smil:zeekannadahd.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Hindi** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidzhindi.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Tamil** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidztam.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Telugu** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidztelgu.smil/playlist.m3u8?hdnts=[REDACTED]
- **Star Sports 1** — Sports — http://103.114.11.37:8081/Star-sports-1/index.m3u8?token=[REDACTED]
- **Star Sports Select 1** — Sports — http://103.114.11.37:8081/Star-select-1/index.m3u8?token=[REDACTED]
- **Star Sports Select 2** — Sports — http://103.114.11.37:8081/Star-select-2/index.m3u8?token=[REDACTED]
- **Studio Yuva** — Backup — https://d2gvyg6lvauoko.cloudfront.net/230226/studioyuva/playlist.m3u8?hdnts=[REDACTED]

## Embedded Xtream-Style Credential Paths (redacted)

- **Independent TV** — Bangladesh — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/423.ts
- **BEIN SPORTS 4** — Sports — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78381.ts
- **BEIN SPORTS 5** — Sports — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78382.ts
- **beIN Sports 7** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/652316.ts
- **Fox Sports 501 HD** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/4748.ts
- **SKY SPORTS 4K** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/581307.ts
- **Sony Sports Ten 3 HD Hindi** — Sports — http://rgkkw.live:8080/live/[REDACTED]/[REDACTED]/98863.ts
- **Star Sports Select 2 HD** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/148801.ts
- **Ten Sports HD** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/98.ts
- **beIN SPORTS 3** — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/89342.ts
- **beIN SPORTS 6** — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78383.ts
- **CricBuzz** — Backup — http://rgkkw.live/live/[REDACTED]/[REDACTED]/2494.ts
- **Disney Channel** — Backup — http://rgkkw.live/live/[REDACTED]/[REDACTED]/19741.ts
- **Zee Action** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/967.ts
- **Zee Anmol** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/203.ts
- **Zee Bangla** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/98881.ts

## Logo Integrity

- Healthy/local references: **1841**
- External references (review only): **0**

## Logo Exceptions Requiring Repair

Active playlist entries with missing or invalid logo references. These rows are listed for diagnosis; the audit never invents or substitutes artwork.

- **Rana Cable TV** [ranacabletv.in] — Indian Bangla — missing — (missing logo reference)
- **Colour Blind** [colourblind.intl] — Indian Movies — missing — (missing logo reference)
- **G series** [019de785-3995-7e6d-9338-21fd1417ccee] — Indian Movies — missing — (missing logo reference)
- **Rana Cables** [hkmusictv] — Indian Movies — missing — (missing logo reference)
- **Dhinchaak** [019de785-3b69-786a-a331-847da93e5d3d] — Indian Music — missing — (missing logo reference)
- **Oye Music** [oyemusic.in] — Indian Music — missing — (missing logo reference)
- **Rana Cable Music** [hkmusictv] — Indian Music — missing — (missing logo reference)
- **TheQ** [019de785-3b53-76ae-be98-097222da30c8] — Indian Music — missing — (missing logo reference)
- **And Picture** [and_picture] — Indian Entertainment — missing — (missing logo reference)
- **Comedy Tadka** [comedytadka.intl] — Indian Entertainment — missing — (missing logo reference)
- **Hum Sitarey** [hum_sitarey] — Pakistani — missing — (missing logo reference)
- **BBC Top Gear** [bbctopgearfinland.intl] — International — missing — (missing logo reference)
- **BBC Top Gear Finland** [bbctopgearfinland.intl] — International — missing — (missing logo reference)
- **Best Thriller TV** [bestthrillertv.intl] — International — missing — (missing logo reference)
- **Bravo** [bravo.intl] — International — missing — (missing logo reference)
- **Channel 5 (Singapore)** [channel5.sg@sd] — International — missing — (missing logo reference)
- **Cinemax East** [cinemaxeast] — International — missing — (missing logo reference)
- **Cinevault Murder and Mayhem** [cinevaultmurder.us] — International — missing — (missing logo reference)
- **EN | FX2** [fx2] — International — missing — (missing logo reference)
- **Family Feud** [familyfeud.intl] — International — missing — (missing logo reference)
- **Four in a Bed** [fourinabed.intl] — International — missing — (missing logo reference)
- **Genie K-Drama** [us2000012kx] — International — missing — (missing logo reference)
- **Genie K-Movie** [us200001137] — International — missing — (missing logo reference)
- **Graham Norton Germany** [grahamnortongermany.intl] — International — missing — (missing logo reference)
- **Horror TV** [horrortv.intl] — International — missing — (missing logo reference)
- **Hot Ones** [hot ones] — International — missing — (missing logo reference)
- **Kung Fu+** [kungfuplus.intl] — International — missing — (missing logo reference)
- **Love 2 Hate TV** [love2hatetv.intl] — International — missing — (missing logo reference)
- **Outer Vision TV** [outervisiontv.intl] — International — missing — (missing logo reference)
- **Persiana Vibe** [persianavibe.fr@hd] — International — missing — (missing logo reference)
- **Popflix** [gbaj400045p5] — International — missing — (missing logo reference)
- **Rakuten TV Viki** [rakutentvvikieurope.intl] — International — missing — (missing logo reference)
- **Sci-Fi World** [scifiworld.intl] — International — missing — (missing logo reference)
- **Silent Witness & New Tricks** [silentwitness.uk] — International — missing — (missing logo reference)
- **Space Series** [spaceseries.intl] — International — missing — (missing logo reference)
- **Tensions TV** [tensionstv.intl] — International — missing — (missing logo reference)
- **Unchained TV** [unchainedtv.intl] — International — missing — (missing logo reference)
- **Urban Action** [urbanaction.us] — International — missing — (missing logo reference)
- **Wild West TV** [wildwesttv.us] — International — missing — (missing logo reference)
- **Wipeout Xtra Powered by Banijay** [wipeout xtra powered by banijay] — International — missing — (missing logo reference)
- **Матур ТВ** [.intl] — International — missing — (missing logo reference)
- **Первый Музыкальный RU BY** [ruby.intl] — International — missing — (missing logo reference)
- **Первый Музыкальный Канал** [.intl] — International — missing — (missing logo reference)
- **Первый Музыкальный Канал Россия HD** [hd.intl] — International — missing — (missing logo reference)
- **Highway Thru Hell** [highway thru hell : powered by banijay] — Documentary & Wildlife — missing — (missing logo reference)
- **Highway Thru Hell : Powered by Banijay** [highway thru hell : powered by banijay] — Documentary & Wildlife — missing — (missing logo reference)
- **RiC.today** [rictoday.de@hd] — Kids — missing — (missing logo reference)
- **Al Wafa Tarim TV** [alwafatarim.ye] — Religious — missing — (missing logo reference)
- **Al-Ataba Al-Alawiya Quran TV** [alatabaquran.iq] — Religious — missing — (missing logo reference)
- **Hadi TV Dua** [haditvdua.pk] — Religious — missing — (missing logo reference)
- **Muslim Network TV** [muslimnetworktv.us] — Religious — missing — (missing logo reference)
- **Qatar Quran TV** [qatarqurantv.qa] — Religious — missing — (missing logo reference)
- **The Islamic Network (TIN TV)** [theislamicnetwork.us] — Religious — missing — (missing logo reference)
- **Velayat TV** [velayattv.ir] — Religious — missing — (missing logo reference)
- **Bein ESP** [beinesp.intl] — Sports — missing — (missing logo reference)
- **Chrono** [chrono.intl] — Sports — missing — (missing logo reference)
- **Cornhole TV** [cornhole tv] — Sports — missing — (missing logo reference)
- **Cowboy TV** [cowboytv] — Sports — missing — (missing logo reference)
- **DSports 1** [dsports1.sports] — Sports — missing — (missing logo reference)
- **FrankenPlus** [frankenplus.intl] — Sports — missing — (missing logo reference)
- **Lucha Plus** [lucha plus] — Sports — missing — (missing logo reference)
- **MORE THEN SPORTS TV** [more then sports tv] — Sports — missing — (missing logo reference)
- **MVMT Culture** [mvmt culture] — Sports — missing — (missing logo reference)
- **Nascar** [nascar.intl] — Sports — missing — (missing logo reference)
- **Pickle TV** [pickle tv] — Sports — missing — (missing logo reference)
- **Racing Australia** [racingaustralia.intl] — Sports — missing — (missing logo reference)
- **RS Sports 2** [rssports2.sports] — Sports — missing — (missing logo reference)
- **RugbyPass TV** [rugbypass tv] — Sports — missing — (missing logo reference)
- **Sky Sport LaLiga** [custom.skysportlaliga] — Sports — missing — (missing logo reference)
- **Sky Sports GT** [custom.skysportsgt] — Sports — missing — (missing logo reference)
- **SportOutdoor.tv** [sportoutdoortv.it] — Sports — missing — (missing logo reference)
- **Tennis TV Classics** [tennis tv classics] — Sports — missing — (missing logo reference)
- **Win Sports 2** [winsports2.sports] — Sports — missing — (missing logo reference)
- **WIN+ SPORT** [winsport.sports] — Sports — missing — (missing logo reference)
- **Win+ Sport** [winsport.sports] — Sports — missing — (missing logo reference)
- **WPT** [wpt.intl] — Sports — missing — (missing logo reference)
- **Vision Punjab** [visionpunjab.in] — Review — missing — (missing logo reference)
- **Salam Bangla** [salambangla.in] — Review — missing — (missing logo reference)
- **ESPN 2** [espn2.ar] — Backup — missing — (missing logo reference)
- **ESPN 6** [espn6.sports] — Backup — missing — (missing logo reference)
- **Setanta Sports+ 2** [setantasport.sports] — Backup — missing — (missing logo reference)

## Missing Logos in Discovery Queues

These candidates have no verified local logo available yet; no external or placeholder logo has been assigned.

None.
- missing: **81**
- broken-local: **0**
- unsupported-format: **0**
- invalid-dimensions: **0**
- corrupt-image: **0**
- unvalidated-image: **0**
- other: **0**

## External Logo Review

None.

## Protected Primary Entries

No protected primary-entry changes detected.
