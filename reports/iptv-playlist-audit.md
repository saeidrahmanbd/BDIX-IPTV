# IPTV Playlist Audit
Generated: **2026-12-07T09:56:28.247436+00:00**
Source playlist SHA-256: **6cc12ff14cc8a5e5dc46afc1c432c6b70149a6fa4a1ab9755f9f7b08be9f560c**

Non-destructive audit of channel identity, metadata consistency, duplicate identities, and logo integrity.
Scope note: Metadata conflicts and same-name/different-ID counts below cover canonical primary entries; cross-queue variants are shown separately as review diagnostics.

## Summary

- Playlist entries: **1646**
- Unique channel IDs: **1086**
- IDs with multiple streams: **285**
- Duplicate stream URLs: **1**
- Metadata conflicts: **0**
- Same-name / different-ID collisions: **7**
- Cross-queue same-ID name variants (review): **2**
- Cross-queue normalized-name/different-ID groups (review): **21**
- Cross-country backup collisions: **0**
- IDs with multiple logo references: **2**
- Protected primary-entry changes: **0**
- Logo exceptions requiring repair: **4**
- Missing logos in review queues (review only): **25**
- External logo references (review only): **0**
- Logo references checked: **1646**
- Duplicate primary identities: **0**
- Potential near-duplicate primary name groups (review only): **9**
- Primary channel-number collisions: **0**
- Primary channel-number sequence issues (review only): **51**
- Primary entries missing channel numbers: **0**
- Primary entries missing tvg-country: **0**
- Primary entries missing tvg-language: **0**
- Malformed EXTINF entries: **0**
- Category block-order issues: **0**
- Category registry issues: **0**
- Alphabetical ordering issues: **0**
- Suspicious URL credentials/syntax: **0**
- Unverified provider playback routes (review only): **0**
- Signed/tokenized stream URLs: **9**
- Static route-selector parameters (not auth tokens): **1**
- Embedded Xtream-style credential paths (redacted): **20**
- Sensitive routes quarantined in Review: **1**


## Duplicate Stream URL Conflicts

- `11eedd12696f1cfe` — Pitaara [Indian Movies] (Pitaara.in@SD); Pitaara Movies [Indian Movies] (PitaaraMovies.in@SD)

## Primary Metadata Completeness

Missing country/language values are informational, not a reason to delete, reclassify, or block otherwise valid channel entries. Only trusted exact-ID source metadata should be used to fill these fields.
- Active primary entries missing tvg-country: **0**
- Active primary entries missing tvg-language: **0**

| Group | Missing tvg-country | Missing tvg-language |
|---|---:|---:|

## Review Queue Country Verification

New Channels/New Backups contain only entries verified as BD/IN.

## Category Registry

Canonical registry matches the permanent IPTV category order.

## Cross-Queue Identity Variants

These diagnostics include canonical and review groups. Name/ID differences can be legitimate; this section does not merge identities, remove entries, or print stream URLs.

- Same ID espn.us: ESPN [Backup]; ESPN [Sports]; ESPN 4 [Backup]; ESPN 5 [Backup]; ESPN 6 [Backup]
- Same ID olitv.in@sd: Oli TV [Indian Music]; Oli TV (India) (1080p) [New Backups]

- Same normalized name: ATN Bangla [atnbangla.bd] (Backup); ATN Bangla [atnbangla.bd] (Bangladesh); ATN Bangla [atnbangla.bd@sd] (Review)
- Same normalized name: Colors Bangla [colorsbangla.in@hd] (Indian Bangla); Colors Bangla [colorsbangla.in@hd] (Review); Colors Bangla [colorsbangla.in@sd] (Review)
- Same normalized name: DBC News [dbcnews.bd] (Backup); DBC News [dbcnews.bd] (Bangladesh); DBC News [dbcnews.bd] (Review); DBC News [dbcnews.bd@sd] (Review)
- Same normalized name: Discovery [custom.discovery] (Backup); Discovery [custom.discoveryhd] (Documentaries)
- Same normalized name: Duronto TV [durontotv.bd] (Backup); Duronto TV [durontotv.bd] (Kids); Duronto TV [durontotv.bd] (Review); Duronto TV [durontotv.bd@sd] (Review)
- Same normalized name: Ekhon TV [ekhontv.bd] (Backup); Ekhon TV [ekhontv.bd] (Bangladesh); Ekhon TV [ekhontv.bd@sd] (Review)
- Same normalized name: ESPN 4 [custom.espn4latinamerica] (Backup); ESPN 4 [custom.espn4latinamerica] (Sports); ESPN 4 [espn.us] (Backup)
- Same normalized name: ESPN 5 [custom.espn5latinamerica] (Backup); ESPN 5 [custom.espn5latinamerica] (Sports); ESPN 5 [espn.us] (Backup)
- Same normalized name: ESPN 6 [custom.espn6latinamerica] (Backup); ESPN 6 [custom.espn6latinamerica] (Sports); ESPN 6 [espn.us] (Backup)
- Same normalized name: FGN Channel [fgnchannel.in] (Religious); FGN Channel (360p) [fgnchannel.in@sd] (New Backups)
- Same normalized name: G Series Drama [019de785-3995-7e6d-9338-21fd1417ccee] (Backup); G Series Drama [gseriesdrama.bd] (Bangladesh)
- Same normalized name: G TV [gazitv.bd] (Backup); G TV [gazitv.bd] (Bangladesh); Gazi TV [gazitv.bd@sd] (Review)
- Same normalized name: Maasranga TV [maasrangatv.bd] (Backup); Maasranga TV [maasrangatv.bd] (Bangladesh); Maasranga TV [maasrangatv.bd] (Review); Maasranga TV [maasrangatv.bd@sd] (Review)
- Same normalized name: Matribhumi TV [custom.matribhumitv] (Backup); Matribhumi TV [matribhumitv.bd] (Backup); Matribhumi TV [matribhumitv.bd] (Bangladesh)
- Same normalized name: ON Sports [onsports.vn@hd] (Sports); ON Sports+ [onsportsplus.vn@sd] (Sports)
- Same normalized name: RTV [rtv.bd] (Backup); RTV [rtv.bd] (Bangladesh); RTV [rtv.bd@sd] (Review)
- Same normalized name: Sony Entertainment [sony_entertainmaint_hd] (Backup); Sony Entertainment [sony_entertainmaint_hd] (Indian Entertainment); Sony Entertainment [sonyentertainmenttelevision.in@hd] (Backup)
- Same normalized name: Sony Max [sonymax.in@hd] (Review); Sony Max [sonymax.in@sd] (Backup); Sony Max [sonymax.in@sd] (Indian Movies)
- Same normalized name: Sony Sports Ten 3 [sonysportsten3.in] (Review); Sony Sports Ten 3 [sonysportsten3hindi.in@sd] (Review)
- Same normalized name: Star Plus [starplus.in] (Backup); Star Plus [starplus.in] (Indian Entertainment); Star Plus [starplus.in@hd] (Review)
- Same normalized name: Zee Bangla [zeebangla.in@hd] (Backup); Zee Bangla [zeebangla.in@hd] (Indian Bangla); Zee Bangla [zeebangla.in@hd] (Review); Zee Bangla [zeebangla.in@sd] (Review)

## Duplicate IDs

### 7smusic.in@sd (3 streams)
- 7S Music — Indian Music — https://cdn.pishow.tv/ott/live/1257/master.m3u8
- 7S Music — Backup — https://fta.ektv.in/live/771/master.m3u8
- 7S Music — Backup — https://mumt03.tangotv.in/Dsly5z3H7SMUSIC/index.m3u8
### 7xpunjabi.in (2 streams)
- 7X Punjabi — Indian Music — https://cdn2.in/7xPunjabihls/live.m3u8
- 7X Punjabi — Backup — https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8
### 8xm.pk@sd (2 streams)
- 8XM — Pakistani — https://vodzong.mjunoon.tv:8087/streamtest/8XM-131/playlist.m3u8
- 8XM — Review — https://cdn4.mjunoon.tv:8087/streamtest/131M/chunks.m3u8
### 9xjalwa.in (5 streams)
- 9X Jalwa — Indian Music — https://wiselp.wiseplayout.com/9X_Jalwa/master.m3u8
- 9X Jalwa — Backup — https://d3kdywbtdfbp9z.cloudfront.net/v1/manifest/93ce20f0f52760bf38be911ff4c91ed02aa2fd92/dff423e0-3c82-46d6-9ecb-3baa96b5694a/70fca4d1-156e-4c03-baa4-9a4b602e33d5/0.m3u8
- 9X Jalwa — Backup — https://fta.ektv.in/live/161/master.m3u8
- 9X Jalwa — Backup — https://mumt03.tangotv.in/Dsly5z3H9XJALWA/index.m3u8
- 9X Jalwa — Backup — https://tvsen6.aynaott.com/CiPT1VTG8bVekeAZiibd/index.m3u8
### 9xjhakaas.in@sd (3 streams)
- 9X Jhakaas — Indian Music — https://wiselp.wiseplayout.com/9X_Jhakaas/master.m3u8
- 9X Jhakaas — Backup — https://cdn.pishow.tv/ott/live/6/master.m3u8
- 9X Jhakaas — Review — https://amg01281-9xmediapvtltd-9xjhakaas-samsungin-ci2cs.amagi.tv/playlist/amg01281-9xmediapvtltd-9xjhakaas-samsungin/playlist.m3u8
### 9xm.in@sd (6 streams)
- 9XM — Indian Music — https://cc-706183qeo55ez.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-706183qeo55ez/DIYC/PMSL/9X/9XMusic_IN/9XMusic_IN.m3u8
- 9XM — Backup — http://103.175.73.12:8080/live/155/155_0.m3u8
- 9XM — Backup — https://fta.ektv.in/live/155/master.m3u8
- 9XM — Backup — https://streams.tangotv.in/9XM/ORIGIN/index.m3u8
- 9XM — Backup — https://wiselp.wiseplayout.com/9XM/HD1080/HD1080.m3u8
- 9XM — Backup — https://wiselp.wiseplayout.com/9XM/master.m3u8
### 9xtashan.in@sd (7 streams)
- 9X Tashan — Indian Music — https://wiselp.wiseplayout.com/9X_Tashan/master.m3u8
- 9X Tashan — Backup — https://cdn.pishow.tv/ott/live/1613/master.m3u8
- 9X Tashan — Backup — https://fta.ektv.in/live/178/master.m3u8
- 9X Tashan — Backup — https://mumt01.tangotv.in/O5aw8Zn39XTASHAN/index.m3u8
- 9X Tashan — Backup — https://streams.tangotv.in/9XTASHAN/ORIGIN/index.m3u8
- 9X Tashan — Backup — https://tvsen6.aynaott.com/sMqhLN6n/index.m3u8
- 9X Tashan — Review — https://amg01281-9xmediapvtltd-9xtashan-samsungin-xz1sd.amagi.tv/playlist/amg01281-9xmediapvtltd-9xtashan-samsungin/playlist.m3u8
### aakaashaath.in@sd (3 streams)
- Aakaash Aath — Indian Bangla — https://tvsen5.aynaott.com/Wm9Lv2RjZGT6/index.m3u8
- Aakaash Aath — Backup — https://mumt03.tangotv.in/Dsly5z3HAAKASHAATH/index.m3u8
- Aakaash Aath — Backup — https://cdn.pishow.tv/ott/live/969/master.m3u8
### aljazeera.qa (2 streams)
- Al Jazeera — International — https://live-hls-apps-aje-fa.getaj.net/AJE/index.m3u8
- Al Jazeera — Backup — https://j6nfugukcl.gpcdn.net/tile_7/master.m3u8
### alltimemovies.in@sd (2 streams)
- All Time Movies — Indian Movies — https://samitaorigin.tangotv.in/ALLTIMEMOVIES/SAMITAORIGIN/index.m3u8
- All Time Movies — Backup — https://fta.ektv.in/live/54/54_0.m3u8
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
### animalplanet.in@sd (3 streams)
- Animal Planet — Documentaries — https://vodzong.mjunoon.tv:8087/streamtest/Animal-Planet-158-3/playlist.m3u8
- Animal Planet — Backup — https://tvsen3.aynaott.com/wpa56Uk3/index.m3u8
- Animal Planet — Backup — http://27.124.71.27/Animal_Planet/index.m3u8
### anjantv.in@sd (3 streams)
- Anjan TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/993/master.m3u8
- Anjan TV — Backup — https://anjan.vstream.online/anjanorg/ngrp:anjan_hdall/playlist.m3u8
- Anjan TV — Backup — https://mumt06.tangotv.in/qYyB8fXVANJANTV/index.m3u8
### aryqtv.pk (2 streams)
- ARY QTV — Religious — https://aryqtvm.aryzap.com/v1/0183ea2a0eec0b8ed5941a38bc76/0183ea2a4e470b8ed5aa4d793457/ARYQTVH264_1080p.m3u8
- ARY QTV — Backup — https://aryqtvm.aryzap.com/v1/0183ea2a0eec0b8ed5941a38bc76/0183ea2a4e470b8ed5aa4d793457/ARYQTVH264_720p.m3u8
### asianet.in (2 streams)
- Asianet — Indian Entertainment — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8
- Asianet — Backup — https://listas-m3u8.github.io/iptv/128.19.173.10:8888/ASIANETHD.m3u8
### asianetmiddleeast.in@sd (2 streams)
- Asianet Middle East — Indian Entertainment — https://mumt03.tangotv.in/Dsly5z3HASIANETMIDDLEEAST/index.m3u8
- Asianet Middle East — Backup — https://fta.ektv.in/live/697/master.m3u8
### asiantv.bd (3 streams)
- Asian TV — Bangladesh — https://tvsen6.aynaott.com/pKb5k6NnzxsKpWUs6E8M/tracks-v1a1/mono.ts.m3u8
- Asian TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/asian_tv.m3u8
- Asian TV — Backup — https://tvsen6.aynaott.com/pKb5k6NnzxsKpWUs6E8M/index.m3u8
### asports.pk (4 streams)
- A Sports — Sports — https://tvsen7.aynaott.com/asports-bkp/index.m3u8
- A Sports — Backup — https://playztv-apps.pages.dev/a-sports/index.m3u8
- A Sports — Backup — https://tvsen6.aynaott.com/zv68oqPDu7MZZwmHhRxt/index.m3u8
- A Sports — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/17.m3u8
### atnbangla.bd (3 streams)
- ATN Bangla — Bangladesh — https://tvsen5.aynaott.com/atnbangla/index.m3u8
- ATN Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbd-8-org.stream/tracks-v1a1/mono.m3u8
- ATN Bangla — Backup — https://tvsen5.aynaott.com/P3y2URgG7LDe/index.m3u8
### atnbanglauk.uk (3 streams)
- ATN Bangla UK — Bangladesh — https://app.ncare.live/live-orgin/atnbanglauk-off.stream/playlist.m3u8
- ATN Bangla UK — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8
- ATN Bangla UK — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8
### atnnews.bd (3 streams)
- ATN News — Bangladesh — https://tvsen6.aynaott.com/da6WMXAk/index.m3u8
- ATN News — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnws-sg.stream/tracks-v1a1/mono.m3u8
- ATN News — Backup — https://iptv-proxy.ahmed-bd-org.workers.dev/atn-news/index.m3u8
### b4ubhojpuri.in@sd (3 streams)
- B4U Bhojpuri — Indian Movies — https://mumt05.tangotv.in/87NeALx2B4UBHOJPURI/index.m3u8
- B4U Bhojpuri — Backup — https://fta.ektv.in/live/174/master.m3u8
- B4U Bhojpuri — Review — https://cdnb4u.wiseplayout.com/B4U_Bhojpuri/master.m3u8
### b4ukadak.in@sd (6 streams)
- B4U Kadak — Indian Entertainment — https://cdn.pishow.tv/ott/live/227/master.m3u8
- B4U Kadak — Backup — https://fta.ektv.in/live/44/44_0.m3u8
- B4U Kadak — Backup — https://mumt06.tangotv.in/qYyB8fXVB4UKADAK/index.m3u8
- B4U Kadak — Backup — https://streams.tangotv.in/B4UKADAK/ORIGIN/index.m3u8
- B4U Kadak — Backup — http://103.175.73.12:8080/live/44/44_0.m3u8
- B4U Kadak — Review — https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8
### b4umovies.in@india (5 streams)
- B4U Movies — Indian Movies — https://cdn.pishow.tv/ott/live/419/master.m3u8
- B4U Movies — Backup — https://fta.ektv.in/live/43/43_0.m3u8
- B4U Movies — Backup — https://mumt06.tangotv.in/qYyB8fXVB4UMOVIES/index.m3u8
- B4U Movies — Backup — https://streams.tangotv.in/B4UMOVIES/ORIGIN/index.m3u8
- B4U Movies — Review — https://amg01408-amg01408c7-amgplt0747.playout.now3.amagi.tv/b4umo001/playlist.m3u8
### b4umusic.in@india (9 streams)
- B4U Music — Indian Music — https://streams.tangotv.in/B4UMUSIC/ORIGIN/index.m3u8
- B4U Music — Backup — http://103.175.73.12:8080/live/157/157_0.m3u8
- B4U Music — Backup — http://103.175.73.12:8080/live/157/master.m3u8
- B4U Music — Backup — https://cdn.pishow.tv/ott/live/415/master.m3u8
- B4U Music — Backup — https://drk6xq0vhn.gpcdn.net/hls/b4u_music.m3u8
- B4U Music — Backup — https://fta.ektv.in/live/157/master.m3u8
- B4U Music — Backup — https://mumt04.tangotv.in/m18aqlK4B4UMUSIC/index.m3u8
- B4U Music — Review — https://amg01408-amg01408c5-amgplt0747.playout.now3.amagi.tv/b4um001/playlist.m3u8
- B4U Music (576p) — Review — http://66.102.126.10:8000/play/a01e/index.m3u8
### balleballe.in@sd (6 streams)
- Balle Balle — Indian Music — https://mcncdndigital.com/balleballetv/index.m3u8
- Balle Balle — Backup — https://cdn.pishow.tv/ott/live/987/master.m3u8
- Balle Balle — Backup — https://fta.ektv.in/live/365/master.m3u8
- Balle Balle — Backup — https://mcncdndigital.com/worldpunjabitv/index.m3u8
- Balle Balle — Backup — https://mumt04.tangotv.in/m18aqlK4BALLEBALLE/index.m3u8
- Balle Balle — Backup — https://streams.tangotv.in/BALLEBALLE/ORIGIN/index.m3u8
### banglatv.bd (3 streams)
- Bangla TV — Bangladesh — https://tvsen6.aynaott.com/39ee93nUbCCmm5LsyD4t/index.m3u8
- Bangla TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/bangla_tv_hd.m3u8
- Bangla TV — Backup — https://tvsen6.aynaott.com/39ee93nUbCCmm5LsyD4t/tracks-v1a1/mono.ts.m3u8
### banglavision.bd (4 streams)
- Bangla Vision — Bangladesh — https://tvsen5.aynaott.com/banglavision/index.m3u8
- Bangla Vision — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/banglav000.stream/tracks-v1a1/mono.m3u8
- Bangla Vision — Backup — https://tvsen5.aynaott.com/tgUzpPc9r6xw/index.m3u8
- Bangla Vision — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/44.m3u8
### beinsports6.qa (2 streams)
- beIN SPORTS 6 — Sports — http://s.only4.tv/5593/index.m3u8
- beIN SPORTS 6 — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78383.ts
### beinsportsxtra.us (6 streams)
- beIN SPORTS XTRA — Sports — https://bein-esp-xumo.amagi.tv/playlistR1080p.m3u8
- beIN SPORTS XTRA — Backup — https://amg01334-beinsportsllc-beinxtra-localnow-kcy6r.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://bein-beinxtrasports-firetv.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://bein-esp-xumo.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://bein-xtra-bein.amagi.tv/playlist.m3u8
- beIN SPORTS XTRA — Backup — https://d9ssxzmclhfo4.cloudfront.net/bein_sports.m3u8
### bhi.channel.in (2 streams)
- BHI Channel — Indian Bangla — https://server.livelegitpro.in/bhichannel/bhichannel/index.m3u8
- BHI Channel — Backup — https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8
### bhojpuricinema.in@sd (6 streams)
- Bhojpuri Cinema — Indian Movies — https://live-bhojpuri.akamaized.net/liveabr/playlist.m3u8
- Bhojpuri Cinema — Backup — https://fta.ektv.in/live/646/master.m3u8
- Bhojpuri Cinema — Backup — https://live-bhojpuri.akamaized.net/liveabr/pub-iobhojpuqbu6yj/live_720p/chunks.m3u8
- Bhojpuri Cinema — Backup — https://mumt05.tangotv.in/87NeALx2BHOJPURICINEMA/index.m3u8
- Bhojpuri Cinema — Backup — https://streams.tangotv.in/BHOJPURICINEMA/ORIGIN/index.m3u8
- Bhojpuri Cinema (1080p) — New Backups — https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8
### bijoytv.bd (2 streams)
- Bijoy TV — Bangladesh — https://tvsen6.aynaott.com/N8Xbo5vdwVU6sF43RsW0/index.m3u8
- Bijoy TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/bijoy_tv.m3u8
### biswabangla24.us@sd (2 streams)
- Biswa Bangla 24 — Review — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/biswabanglatv.stream/playlist.m3u8
- Biswa Bangla 24 — Review — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/biswabanglatv.stream/playlist.m3u8
### boishakhitv.bd (4 streams)
- Boishakhi TV — Bangladesh — https://tvsen6.aynaott.com/1d3uG9VCgrR9DRtWZM57/index.m3u8
- Boishakhi TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/boishakhi-tv-1/index.m3u8
- Boishakhi TV — Backup — https://tvsen6.aynaott.com/1d3uG9VCgrR9DRtWZM57/tracks-v1a1/mono.ts.m3u8
- Boishakhi TV — Backup — https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8
### bollywoodmasala.in@sd (2 streams)
- Bollywood Masala — Indian Entertainment — https://lamhas.net/bollywoodmasala/index.m3u8
- Bollywood Masala — Backup — https://sofast-lg.vgcdn.net/sofastplayout/751631cf-7a0d-356e-676e-b84cfec03391_0_HLS/manifest.m3u8
### channel1.bd (2 streams)
- Channel 1 — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel1bd.stream/playlist.m3u8
- Channel 1 — Backup — https://2nd.sm-monirul.top/@sm_iptv_bd/live.php?id=channel_1&sm=.m3u8
### channel16.bd (2 streams)
- Channel 16 — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel16bd.stream/tracks-v1a1/mono.m3u8
- Channel 16 — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel16bd.stream/tracks-v1a1/mono.m3u8
### channel24.bd (2 streams)
- Channel 24 — Review — https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8
- Channel 24 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/40.m3u8
### channel52.bd (3 streams)
- Channel 52 — Review — https://tvsen6.aynaott.com/channel52/index.m3u8
- Channel 52 — Review — http://str24.l9574.com/503.stream/tracks-v1a1/mono.m3u8
- Channel 52 — Review — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel25usa.stream/tracks-v1a1/mono.m3u8
### channel9.bd (5 streams)
- Channel 9 — Bangladesh — https://nkafmbewiff.gpcdn.net/tile_7/1080p.m3u8
- Channel 9 — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channel9hd.stream/tracks-v1a1/mono.m3u8
- Channel 9 — Backup — https://drk6xq0vhn.gpcdn.net/hls/channel_9.m3u8
- Channel 9 — Backup — https://nkafmbewiff.gpcdn.net/tile_7/master.m3u8
- Channel 9 — Backup — https://tvsen6.aynaott.com/kajlsd57jnzxyo/index.m3u8
### channeli.bd (5 streams)
- Channel I — Bangladesh — https://tvsen6.aynaott.com/FNHpYvGZ7FkCE10PwTHm/index.m3u8
- Channel I — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channeli-8-org.stream/tracks-v1a1/mono.m3u8
- Channel I — Backup — https://nkafmbewiff.gpcdn.net/tile_5/master.m3u8
- Channel I — Backup — https://tvsen3.b-cdn.net/qUud8Nxs/index.m3u8
- Channel I — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/42.m3u8
### channels.bd@sd (4 streams)
- Channel S — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/channels.stream/live-orgin/channels.stream/playlist.m3u8
- Channel S — Backup — https://app.ncare.live/live-orgin/channels.stream/playlist.m3u8
- Channel S — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channels.stream/index.m3u8
- Channel S — Backup — https://iptvlive.ahmed-bd-org.workers.dev/channel-s-1/index.m3u8
### channels.uk@679aa9 (3 streams)
- Channel S UK — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/chsukoff.stream/playlist.m3u8
- Channel S UK — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/chsukoff.stream/live-orgin/chsukoff.stream/chunks.m3u8
- Channel S UK — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/chsukoff.stream/playlist.m3u8
### colorsbangla.in@hd (2 streams)
- Colors Bangla — Indian Bangla — http://premiumtvs.space:80/live/[REDACTED]/[REDACTED]/98882.ts
- Colors Bangla — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/60.m3u8
### colorscineplex.uk (2 streams)
- Colors Cineplex — Indian Movies — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8
- Colors Cineplex — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/gb/YuppTV/ColorsCineplexUK.m3u8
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
- beIN SPORTS 1 — Backup — https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlistR1080p.m3u8
- beIN SPORTS 1 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/30.m3u8
### custom.beinsports2 (3 streams)
- beIN SPORTS 2 — Sports — http://27.124.71.27/beIN_Sports_2/index.m3u8
- beIN SPORTS 2 — Backup — http://190.83.9.222:8000/play/ca129
- beIN SPORTS 2 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/31.m3u8
### custom.beinsports3 (2 streams)
- beIN SPORTS 3 — Sports — http://27.124.71.27/beIN_Sports_3/index.m3u8
- beIN SPORTS 3 — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/89342.ts
### custom.cricbuzz (2 streams)
- Cricbuzz — Sports — http://rgkkw.live/live/[REDACTED]/[REDACTED]/2494.ts
- Cricbuzz — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/22.m3u8
### custom.espn3 (2 streams)
- ESPN 3 — Sports — http://45.167.1.136:8000/play/a02k
- ESPN 3 — Backup — http://181.78.197.59:8000/play/a081/index.m3u8
### custom.espn4latinamerica (2 streams)
- ESPN 4 — Sports — http://45.167.1.136:8000/play/a02l
- ESPN 4 — Backup — http://181.78.49.113:9999/play/a07e/index.m3u8
### custom.espn5latinamerica (3 streams)
- ESPN 5 — Sports — http://45.167.1.136:8000/play/a04g
- ESPN 5 — Backup — http://181.205.130.194:4000/play/a0fs
- ESPN 5 — Backup — http://181.78.49.113:9999/play/a07f/index.m3u8
### custom.espn6latinamerica (4 streams)
- ESPN 6 — Sports — http://45.167.1.136:8000/play/a06d
- ESPN 6 — Backup — http://181.205.130.194:4000/play/a0eh
- ESPN 6 — Backup — http://38.226.49.253:8000/play/a05p/index.m3u8
- ESPN 6 — Backup — http://45.228.234.30:16000/play/a00r/index.m3u8
### custom.espn7 (2 streams)
- ESPN 7 — Sports — http://205.235.6.29:8000/play/a0zv/index.m3u8
- ESPN 7 — Backup — http://38.199.5.160:8000/play/a07w/index.m3u8
### custom.fifa (2 streams)
- FIFA+ — Sports — https://d2w9q46ikgrcwx.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-of5cbk3sav3w5/v1/sysdata_s_p_a_fifa_7/samsungheadend_us/latest/main/hls/playlist.m3u8
- FIFA+ — Backup — https://4397879b.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/UmFrdXRlblRWLWRlX0ZJRkFQbHVzR2VybWFuX0hMUw/playlist.m3u8
### custom.fueltv (2 streams)
- Fuel TV — Sports — https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8
- Fuel TV — Backup — https://amg01074-fueltv-fueltvemeaen-sportstribal-n7krp.amagi.tv/ts-eu-w1-n2/playlist/amg01074-fueltv-fueltvemeaen-sportstribal/playlist.m3u8
### custom.hbo2 (3 streams)
- HBO 2 — International — http://190.108.91.206:9050/play/a035/index.m3u8
- HBO 2 — Backup — http://45.228.234.30:16000/play/a009/index.m3u8
- HBO 2 — Backup — https://tvsen3.aynaott.com/u3NjUrny/index.m3u8
### custom.islamchannelbangla (2 streams)
- Islam Channel Bangla — Religious — https://live-islamtv-bangla.simplestreamcdn.com/out/v1/islamchannel/islamtv-bangla/hls-ts/index.m3u8
- Islam Channel Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamchbangla.stream/tracks-v1a1/mono.m3u8
### custom.setantasports2 (2 streams)
- Setanta Sports 2 — Sports — http://ott.watch/stream/D3FX33QMIH1/235.m3u8
- Setanta Sports 2 — Backup — http://85.117.61.84/setanta2/index.m3u8
### custom.tencricket (2 streams)
- Ten Cricket — Sports — https://drk6xq0vhn.gpcdn.net/hls/ten_cricket_hd.m3u8
- Ten Cricket — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/19.m3u8
### custom.v2beat (2 streams)
- V2 Beat — International — https://de1se01.v2beat.live/playlist.m3u8
- V2 Beat — Backup — https://abr.de1se01.v2beat.live/live/live6/chunks.m3u8
### dangal2.in@sd (5 streams)
- Dangal 2 — Indian Entertainment — https://live-dangal2.akamaized.net/liveabr/playlist.m3u8
- Dangal 2 — Backup — https://fta.ektv.in/live/18/master.m3u8
- Dangal 2 — Backup — https://mumt03.tangotv.in/Dsly5z3HDANGAL2/index.m3u8
- Dangal 2 — Backup — https://streams.tangotv.in/DANGAL2/ORIGIN/index.m3u8
- Dangal 2 — Backup — http://103.175.73.12:8080/live/18/18_0.m3u8
### dangaltv.in@sd (7 streams)
- Dangal — Indian Entertainment — https://live-dangal.akamaized.net/liveabr/playlist.m3u8
- Dangal — Backup — https://cdn.pishow.tv/ott/live/1141/master.m3u8
- Dangal — Backup — https://fta.ektv.in/live/17/master.m3u8
- Dangal — Backup — https://live-dangal.akamaized.net/liveabr/pub-iodang10p4al/live_720p/chunks.m3u8
- Dangal — Backup — https://mumt04.tangotv.in/m18aqlK4DANGAL/index.m3u8
- Dangal — Backup — https://streams.tangotv.in/DANGAL/ORIGIN/index.m3u8
- Dangal — Review — https://tvsen3.aynaott.com/qPNg4LJK/index.m3u8
### dbcnews.bd (3 streams)
- DBC News — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/dbcnews.stream/tracks-v1a1/mono.m3u8
- DBC News — Backup — https://tvsen6.aynaott.com/pF66Tkz0qFwP2aMMqHyt/index.m3u8
- DBC News — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/41.m3u8
### ddarunprabha.in@sd (2 streams)
- DD Arun Prabha — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/308556d9fd1246adb479ef012a39bbfe/index.m3u8
- DD Arun Prabha — Backup — https://cdn.pishow.tv/ott/live/32/master.m3u8
### ddassam.in@sd (2 streams)
- DD Assam — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/d380bf5c167b4319a46cdd8204bc26b2/index.m3u8
- DD Assam — Backup — https://fta.ektv.in/live/672/master.m3u8
### ddbangla.in@sd (5 streams)
- DD Bangla — Indian Bangla — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index.m3u8
- DD Bangla — Backup — https://cdn.pishow.tv/ott/live/37/master.m3u8
- DD Bangla — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8
- DD Bangla — Backup — https://fta.ektv.in/live/197/master.m3u8
- DD Bangla — Backup — http://103.175.73.12:8080/live/197/197_0.m3u8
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
- DD Girnar — Review — https://fta.ektv.in/live/368/master.m3u8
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
### ddnational.in@sd (4 streams)
- DD National — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/40492a64c1db4a1385ba1a397d357d3a/index.m3u8
- DD National — Backup — https://fta.ektv.in/live/15/master.m3u8
- DD National — Backup — https://mumbai-edge.smartplaytv.in/DDNational/index.m3u8
- DD National — Backup — https://cdn.pishow.tv/ott/live/11/master.m3u8
### ddodia.in@sd (3 streams)
- DD Odia — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/ef4ea632b77a480ebd77106968aa99a9/index.m3u8
- DD Odia — Backup — https://fta.ektv.in/live/384/master.m3u8
- DD Odia — Backup — https://mumbai-edge.smartplaytv.in/ddodiya/index.m3u8
### ddrajasthan.in@sd (2 streams)
- DD Rajasthan — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/5b6bbbf682b741ecbe279f75a4a9a3e6/index.m3u8
- DD Rajasthan — Backup — https://cdn.pishow.tv/ott/live/34/master.m3u8
### ddsahyadri.in@sd (2 streams)
- DD Sahyadri — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/66dcc3ebe182447ba42837e746cf0c7c/index.m3u8
- DD Sahyadri — Backup — https://fta.ektv.in/live/187/master.m3u8
### ddsaptagiri.in@sd (2 streams)
- DD Saptagiri — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/26e915d6d12b4a06822c5e33c088ed56/index.m3u8
- DD Saptagiri — Backup — https://cdn.pishow.tv/ott/live/22/master.m3u8
### ddsports.in@sd (3 streams)
- DD Sports — Sports — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8
- DD Sports — Backup — https://cdn.pishow.tv/ott/live/13/master.m3u8
- DD Sports — Backup — https://cdn.pishow.tv/ott/live/1161/master.m3u8
### ddtamil.in@sd (3 streams)
- DD Tamil — Indian Entertainment — https://d2lk5u59tns74c.cloudfront.net/out/v1/abf46b14847e45499f4a47f3a9afe93d/index.m3u8
- DD Tamil — Backup — https://cdn.pishow.tv/ott/live/1737/master.m3u8
- DD Tamil — Backup — https://fta.ektv.in/live/679/master.m3u8
### ddtripura.in@sd (2 streams)
- DD Tripura — Indian Bangla — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8
- DD Tripura — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index_3.m3u8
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
- DD Yadagiri — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/c89fa6d6f5864ac29670d6f91cb7e32a/index.m3u8
- DD Yadagiri — Backup — https://fta.ektv.in/live/678/master.m3u8
- DD Yadagiri — Review — https://cdn.pishow.tv/ott/live/21/master.m3u8
### deentv.uk (3 streams)
- Deen TV — Religious — https://cd198.anystream.uk:9092/iqapp/d33ntv/playlist.m3u8
- Deen TV — Backup — https://app.ncare.live/live-orgin/deentv.stream/playlist.m3u8
- Deen TV — Backup — https://tvsen3.aynaott.com/TJcnZW3U/index.m3u8
### deeptotv.bd (4 streams)
- Deepto TV — Bangladesh — https://byphdgllyk.gpcdn.net/hls/deeptotv/index.m3u8
- Deepto TV — Backup — https://nkafmbewiff.gpcdn.net/tile_6/master.m3u8
- Deepto TV — Backup — https://tvsen5.aynaott.com/tK2BNdfsdfsdf/index.m3u8
- Deepto TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/47.m3u8
### deshbanglatv.bd@sd (2 streams)
- Desh Bangla TV — Bangladesh — https://play-gencdn.easypecker.com/gencdn/glaxytv/index.m3u8
- Desh Bangla TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshbanglatv.stream/tracks-v1a1/mono.m3u8
### deshebideshe.ca (2 streams)
- Deshe Bideshe — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshebideshe.stream/tracks-v1a1/mono.m3u8
- Deshe Bideshe — Backup — https://dbcanada.sonarbanglatv.com/deshebideshe/dbtv/index.m3u8
### deshtv.bd (2 streams)
- Desh TV — Bangladesh — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshtv.stream/index.m3u8
- Desh TV — Backup — https://tvsen6.aynaott.com/ryFkXfd1a4CQ7mMdc820/index.m3u8
### desichannel.in (2 streams)
- Desi Channel — Indian Entertainment — https://livestream.unlimitedcdn.com/agm-dc/desi-channel/index.m3u8
- Desi Channel — Backup — https://desichannel.kableone.com/desichannel/master.m3u8
### dhoommusic.in@sd (5 streams)
- Dhoom Music — Indian Bangla — https://fta.ektv.in/live/378/master.m3u8
- Dhoom Music — Backup — http://103.175.73.12:8080/live/378/378_0.m3u8
- Dhoom Music — Backup — https://cdn.devm3u.top/server5/dhoom.m3u8
- Dhoom Music — Backup — https://mumt06.tangotv.in/qYyB8fXVDHOOMMUSIC/index.m3u8
- Dhoom Music — Backup — https://cdn.pishow.tv/ott/live/1456/master.m3u8
### discoverpakistan.pk@sd (2 streams)
- Discover Pakistan — Documentaries — https://livecdn.live247stream.com/discoverpakistan/web/playlist.m3u8
- Discover Pakistan — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/discoverpakistan.stream/playlist.m3u8
### dtvusa.us@sd (2 streams)
- DTV USA — Bangladesh — https://cdn.dtvusa.com/dtv/index.m3u8
- DTV USA — Backup — https://cdn.dtvusa.com/dtv/tracks-v1a1/mono.m3u8
### durontotv.bd (3 streams)
- Duronto TV — Kids — https://tvsen5.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.fmp4.m3u8
- Duronto TV — Backup — https://tvsen6.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.m3u8
- Duronto TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/55.m3u8
### e24.in (4 streams)
- E24 — Indian Entertainment — https://amg13643-amg13643c2-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c2-amgplt0016/playlist.m3u8
- E24 — Backup — http://103.175.73.12:8080/live/159/159_0.m3u8
- E24 — Backup — https://fta.ektv.in/live/159/master.m3u8
- E24 — Backup — https://mumt04.tangotv.in/m18aqlK4E24/index.m3u8
### ekattortv.bd (4 streams)
- Ekattor TV — Bangladesh — https://tvsen6.aynaott.com/EWDrV5QskgarZEUBb3pU/index.m3u8
- Ekattor TV — Backup — https://nkafmbewiff.gpcdn.net/tile_1/master.m3u8
- Ekattor TV — Backup — https://playztv-apps.pages.dev/ekattor-tv/index.m3u8
- Ekattor TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/39.m3u8
### ekhontv.bd (2 streams)
- Ekhon TV — Bangladesh — https://tvsen6.aynaott.com/fbgZV3X17hwWcyfZ4pdb/index.m3u8
- Ekhon TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/index.m3u8
### ekusheytv.bd (5 streams)
- Ekushey TV — Bangladesh — https://tvsen5.aynaott.com/SyQuXz8sC3TB/index.m3u8
- Ekushey TV — Backup — http://210.4.72.204/hls-live/livepkgr/_definst_/liveevent/livestream3.m3u8
- Ekushey TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ekusheytv-8-org.stream/index.m3u8
- Ekushey TV — Backup — https://ekusheyserver.com/etvlivesn.m3u8
- Ekushey TV — Backup — https://tvsen6.aynaott.com/y4mEVZNAbeNWTbd6Z2Pw/index.m3u8
### enter10bangla.in (5 streams)
- Enterr10 Bangla — Indian Bangla — https://live-bangla.akamaized.net/liveabr/playlist.m3u8
- Enterr10 Bangla — Backup — https://amg01448-samsungin-enterr10bangla-samsungin-ad-gg.amagi.tv/playlist/amg01448-samsungin-enterr10bangla-samsungin/playlist.m3u8
- Enterr10 Bangla — Backup — https://live-bangla.akamaized.net/liveabr/pub-iobanglakp3sff/live_720p/chunks.m3u8
- Enterr10 Bangla — Backup — https://mumt07.tangotv.in/zHjX9OFlENTERR10BANGLA/index.m3u8
- Enterr10 Bangla — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/61.m3u8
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
### epicmusic.in@sd (5 streams)
- Epic Music — Indian Music — https://mumt04.tangotv.in/m18aqlK4EPICMUSIC/index.m3u8
- Epic Music — Backup — https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8
- Epic Music — Backup — https://fta.ektv.in/live/469/master.m3u8
- Epic Music — Backup — https://jmp2.uk/stvp-IN8000196E
- Epic Music — Backup — https://streams.tangotv.in/EPICMUSIC/ORIGIN/index.m3u8
### espn.us (8 streams)
- ESPN — Sports — http://181.78.197.59:8000/play/a07z/index.m3u8
- ESPN — Backup — http://181.205.130.194:4000/play/a07j
- ESPN — Backup — http://205.235.6.29:8000/play/a0zf/index.m3u8
- ESPN — Backup — http://212.5.144.156:8080/espn/index.m3u8
- ESPN — Backup — http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8
- ESPN 4 — Backup — https://s2.bufaloweb.com/bufalo6/index.m3u8
- ESPN 5 — Backup — https://s2.bufaloweb.com/bufalo7/index.m3u8
- ESPN 6 — Backup — https://s2.bufaloweb.com/bufalo8/index.m3u8
### etvbeats.in@hd (2 streams)
- ETV Beats — Indian Music — https://jmp2.uk/stvp-IN4900002RV
- ETV Beats — Backup — https://cc-szivnms4rlah6.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szivnms4rlah6/WWBI/Amagi/ETV_Music_IN/playlist.m3u8
### etvcinema.in (2 streams)
- ETV Cinema — Indian Movies — https://yupplivegcpusa.yuppcdn.net/100823/smil:etvcinema.smil/playlist.m3u8?hdnts=[REDACTED]
- ETV Cinema — Backup — https://d1z9okhs5q5o80.cloudfront.net/e8903f8e970841deb594cc7c7f11bc8a/etv6N316.m3u8
### etvcomedy.in (2 streams)
- ETV Comedy — Indian Entertainment — https://cc-wie8j8y69d2uy.akamaized.net/WWBI/Amagi/ETV_Comedy_IN/playlist.m3u8
- ETV Comedy — Backup — https://cc-wie8j8y69d2uy.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wie8j8y69d2uy/WWBI/Amagi/ETV_Comedy_IN/playlist.m3u8
### etvjosh.in (2 streams)
- ETV Josh — Indian Entertainment — https://cc-uyh1ow5zouoio.akamaized.net/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8
- ETV Josh — Backup — https://cc-uyh1ow5zouoio.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-uyh1ow5zouoio/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8
### etvmusic.in (2 streams)
- ETV Music — Indian Music — https://cc-szivnms4rlah6.akamaized.net/WWBI/Amagi/ETV_Music_IN/playlist.m3u8
- ETV Music — Backup — https://d3q3jhzdhmsx48.cloudfront.net/78e9244a64104ef48987207cea0cf20b/index.m3u8
### faktmarathi.in@sd (3 streams)
- Fakt Marathi — Indian Entertainment — https://mumt07.tangotv.in/zHjX9OFlFAKTMARATHI/index.m3u8
- Fakt Marathi — Backup — https://cdn.pishow.tv/ott/live/10002/master.m3u8
- Fakt Marathi — Backup — https://fta.ektv.in/live/188/master.m3u8
### firstmusicchannel.by@sd (2 streams)
- First Music Channel — International — http://rtmp.one.by:1300
- First Music Channel — Backup — http://hz1.teleport.cc/HLS/SD.m3u8
### gangaurtv.in@sd (3 streams)
- Gangaur TV — Indian Entertainment — https://pbgangaur.wiseplayout.com/Gangaur/master.m3u8
- Gangaur TV — Backup — https://cdn.pishow.tv/ott/live/1221/master.m3u8
- Gangaur TV — Backup — https://mumt04.tangotv.in/m18aqlK4GANGAURTV/index.m3u8
### gazitv.bd (4 streams)
- G TV — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/gazibdz.stream/live-orgin/gazibdz.stream/playlist.m3u8
- G TV — Backup — https://app.ncare.live/live-orgin/gazibdz.stream/playlist.m3u8
- G TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/gazibdz.stream/playlist.m3u8
- G TV — Backup — https://app.ncare.live/live-orgin/gazibdz.stream/live-orgin/gazibdz.stream/chunks.m3u8
### getfactual.us (2 streams)
- Get Factual — Documentaries — https://d1nhni5l2n8hjt.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-rzh07me7cf8x7/gf.m3u8
- Get Factual — Backup — https://d1nhni5l2n8hjt.cloudfront.net/gf.m3u8
### globaltv.bd (4 streams)
- Global TV — Bangladesh — https://tvsen6.aynaott.com/y0q9eFAuquAtvTxRzUHq/index.m3u8
- Global TV — Backup — http://190.93.224.42/GLOBAL/index.m3u8
- Global TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/Global-tv.stream/playlist.m3u8
- Global TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/global_tv_hd.m3u8
### goldmines.in@sd (5 streams)
- Goldmines — Indian Movies — https://streams.tangotv.in/GOLDMINES/ORIGIN/index.m3u8
- Goldmines — Backup — https://cdn.pishow.tv/ott/live/1459/master.m3u8
- Goldmines — Backup — https://mumt04.tangotv.in/m18aqlK4GOLDMINES/index.m3u8
- Goldmines — Backup — https://vods2.aynaott.com/hindimovies/tracks-v1a1/mono.ts.m3u8
- Goldmines — Review — https://tvsen3.aynaott.com/VamXuQH8/index.m3u8
### goldminesaction.in (2 streams)
- Goldmines Action — Indian Movies — https://mumt03.tangotv.in/Dsly5z3HGOLDMINESACTION/index.m3u8
- Goldmines Action — Backup — https://fta.ektv.in/live/584/master.m3u8
### goldminesbollywood.in@sd (4 streams)
- Goldmines Bollywood — Indian Movies — https://streams.tangotv.in/GOLDMINESBOLLYWOOD/ORIGIN/index.m3u8
- Goldmines Bollywood — Backup — https://mumt03.tangotv.in/Dsly5z3HGOLDMINESBOLLYWOOD/index.m3u8
- Goldmines Bollywood — Backup — http://103.175.73.12:8080/live/52/52_0.m3u8
- Goldmines Bollywood — Backup — https://tvsen6.aynaott.com/55xNrLdf/index.m3u8
### goldminesmovies.in@sd (5 streams)
- Goldmines Movies — Indian Movies — https://streams.tangotv.in/GOLDMINEMOVIES/ORIGIN/index.m3u8
- Goldmines Movies — Backup — https://cdn.pishow.tv/ott/live/1461/master.m3u8
- Goldmines Movies — Backup — https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8
- Goldmines Movies — Backup — http://103.175.73.12:8080/live/51/51_0.m3u8
- Goldmines Movies — Review — https://tvsen3.aynaott.com/5CGfPvGp/index.m3u8
### greatromance.uk (2 streams)
- GREAT! Romance — International — https://amg01753-narrativeentert-greatchristmas-samsunguk-8atls.amagi.tv/playlist/amg01753-narrativeentert-greatchristmas-samsunguk/playlist.m3u8
- GREAT! Romance — Backup — https://amg01753-narrativeentert-greatchristmas-samsunguk-8atls.amagi.tv/ts-eu-w1-n2/playlist/amg01753-narrativeentert-greatchristmas-samsunguk/playlist.m3u8
### gtcpunjabi.in@sd (2 streams)
- GTC Punjabi — Indian Entertainment — https://gtc-yupp.vgcdn.net/vglive-sk-254807/index.m3u8
- GTC Punjabi — Backup — https://cdn.ottlive.co.in/gtcpunjabi/index.m3u8
### hindihits.in (3 streams)
- Hindi Hits — Indian Music — https://samitaorigin.tangotv.in/HINDIHITS/SAMITAORIGIN/index.m3u8
- Hindi Hits — Backup — http://146.59.253.52:8080/hindihitshd/index.m3u8
- Hindi Hits — Review — https://mumt01.tangotv.in/O5aw8Zn3HINDIHITS/index.m3u8
### humsitaray.pk (2 streams)
- HUM Sitaray — Pakistani — https://j6nfugukcl.gpcdn.net/tile_2/master.m3u8
- HUM Sitaray — Backup — https://drk6xq0vhn.gpcdn.net/hls/hum_sitaray.m3u8
### humtv.pk (5 streams)
- Hum TV — Pakistani — https://g4wlkwx8l23a-hls-live.5centscdn.com/HUM/271ddf829afeece44d8732757fba1a66.sdp/playlist_dvr.m3u8
- Hum TV — Backup — https://cdn4.mjunoon.tv:8087/streamtest/82M/chunks.m3u8
- Hum TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/hum_tv.m3u8
- Hum TV — Backup — https://g4wlkwx8l23a-hls-live.5centscdn.com/HUM/271ddf829afeece44d8732757fba1a66.sdp/HUM/TV1/chunks_dvr.m3u8
- Hum TV — Backup — https://j6nfugukcl.gpcdn.net/tile_3/master.m3u8
### independenttv.bd (3 streams)
- Independent TV — Bangladesh — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/423.ts
- Independent TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/independent_tv.m3u8
- Independent TV — Backup — https://tvsen6.aynaott.com/Wef2Vj67njeYGDqQNFB9/index.m3u8
### insync.in (3 streams)
- Insync — Indian Music — https://mumt04.tangotv.in/m18aqlK4INSYNC/index.m3u8
- Insync — Backup — https://d1msejlow1t3l4.cloudfront.net/fta/insync/playlist.m3u8
- Insync — Backup — https://fta.ektv.in/live/160/master.m3u8
### iqrabangla.uk (3 streams)
- Iqra Bangla — Religious — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/iqrabanglatvoffice.stream/live-orgin/iqrabanglatvoffice.stream/chunks.m3u8
- Iqra Bangla — Backup — https://cd198.anystream.uk:9092/iqapp/iq53la/chunks.m3u8
- Iqra Bangla — Backup — https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8
### islamictv.bd (3 streams)
- Islamic TV — Religious — https://drk6xq0vhn.gpcdn.net/hls/islamic_tv.m3u8
- Islamic TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/index.m3u8
- Islamic TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/index.m3u8
### jagonews24.bd (4 streams)
- Jago News 24 — Bangladesh — https://app.ncare.live/live-orgin/jagonews24.stream/playlist.m3u8
- Jago News 24 — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/jagonews24.stream/playlist.m3u8
- Jago News 24 — Backup — https://app.ncare.live/live-orgin/jagonews24.stream/live-orgin/jagonews24.stream/chunks.m3u8
- Jago News 24 — Backup — https://iptvlive.ahmed-bd-org.workers.dev/jago-news-24-1/index.m3u8
### jalshamovies.in@sd (4 streams)
- Jalsha Movies — Indian Bangla — https://box.bbaria.net:8083/Jalsha_Movie/tracks-v1a1/mono.m3u8
- Jalsha Movies — Backup — https://box.bbaria.net:8083/Jalsha_Movie/index.m3u8
- Jalsha Movies — Backup — https://box.bbaria.net:8083/Jalsha_Movie/index.m3u8#skym3u.dev
- Jalsha Movies — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/65.m3u8
### jalwatv.pk@sd (2 streams)
- Jalwa TV — Pakistani — https://cdn4.mjunoon.tv:8087/streamtest/135M/chunks.m3u8
- Jalwa TV — Backup — https://vodzong.mjunoon.tv:8087/streamtest/JalwaTV-135/live/135M/chunks.m3u8
### jamunatv.bd (6 streams)
- Jamuna TV — Bangladesh — https://tvsen6.aynaott.com/KGdZEdA7qQ43dmPkgk1j/index.m3u8
- Jamuna TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/jamuna_tv.m3u8
- Jamuna TV — Backup — https://iptv-proxy.ahmed-bd-org.workers.dev/jamuna-tv/index.m3u8
- Jamuna TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/jamuna-tv-1/index.m3u8
- Jamuna TV — Backup — https://playztv-apps.pages.dev/jamuna-tv/index.m3u8
- Jamuna TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/37.m3u8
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
### kappatv.in@alt1 (3 streams)
- Kappa TV — Indian Music — https://d1msejlow1t3l4.cloudfront.net/fta/kappatv/playlist.m3u8
- Kappa TV — Backup — https://cdn.pishow.tv/ott/live/1123/master.m3u8
- Kappa TV — Backup — https://mumt03.tangotv.in/Dsly5z3HKAPPATV/index.m3u8
### kartoonchannel.us (2 streams)
- Kartoon Channel! — Kids — https://d2z0ysa6dgxhlc.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-ajxyy4yaic6nq/kchan.m3u8
- Kartoon Channel! — Backup — https://amg01076-lightningintern-kartoonchannel-samsungnz-t8blu.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-kartoonchannel-samsungnz/playlist.m3u8
### keralavision.in@sd (2 streams)
- Kerala Vision — Indian Entertainment — https://cdn.pishow.tv/ott/live/243/master.m3u8
- Kerala Vision — Backup — https://mumt03.tangotv.in/Dsly5z3HKERALAVISION/index.m3u8
### khushboobangla.in@sd (2 streams)
- Khushboo Bangla — Indian Bangla — https://mumt01.tangotv.in/O5aw8Zn3KHUSHBOOTVBANGLA/index.m3u8
- Khushboo Bangla — Review — https://cdn.pishow.tv/ott/live/1473/master.m3u8
### ktvbangla.in@sd (2 streams)
- KTV Bangla — Indian Bangla — https://server.livelegitpro.in:9899/tribetv/tribetv/index.m3u8
- KTV Bangla — Backup — https://stream.ottlive.co.in/ktvbangla/index.m3u8
### lovenature.us (2 streams)
- Love Nature — Documentaries — https://cdn1.logichost.in/ajmantv/live/playlist.m3u8
- Love Nature — Backup — https://mumbai-edge.smartplaytv.in/LoveNature/index.m3u8
### maasrangatv.bd (6 streams)
- Maasranga TV — Bangladesh — https://mtv.sunplex.live/MAASRANGA/index.m3u8
- Maasranga TV — Backup — http://103.118.76.228/MAASRANGA-TVtest/index.m3u8
- Maasranga TV — Backup — https://nkafmbewiff.gpcdn.net/tile_4/master.m3u8
- Maasranga TV — Backup — https://tvsen5.aynaott.com/maasrangatv/index.m3u8
- Maasranga TV — Backup — https://tvsen6.aynaott.com/maasrangatv/index.m3u8
- Maasranga TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/45.m3u8
### madanichannelbangla.bd@sd (2 streams)
- Madani Channel Bangla — Religious — https://tvsen7.aynaott.com/MadaniTV/index.m3u8
- Madani Channel Bangla — Review — https://streaming.madanichannel.tv/static/streaming-playlists/hls/d3e49b76-ac06-4689-a641-9200445b647f/master.m3u8
### mahaamax.in (3 streams)
- Mahaa Max — Indian Entertainment — https://mumbai-edge.smartplaytv.in/MahaMax/index.m3u8
- Mahaa Max — Backup — https://cdn.pishow.tv/ott/live/1147/master.m3u8
- Mahaa Max — Backup — https://mumt03.tangotv.in/Dsly5z3HMAHAAMAX/index.m3u8
### mahamovie.in@sd (2 streams)
- Maha Movie — Indian Movies — https://cdn.pishow.tv/ott/live/10007/master.m3u8
- Maha Movie — Backup — https://fta.ektv.in/live/48/48_0.m3u8
### makkahtv.sa (2 streams)
- Makkah TV — Religious — https://media2.streambrothers.com:1936/8122/8122/playlist.m3u8
- Makkah TV — Backup — https://media2.streambrothers.com:1936/8122/8122/chunklist_w1247854077.m3u8
### manoranjangrand.in (4 streams)
- Manoranjan Grand — Indian Entertainment — https://mumt06.tangotv.in/qYyB8fXVMANORANJANGRAND/index.m3u8
- Manoranjan Grand — Backup — https://streams.tangotv.in/MANORANJANGRAND/ORIGIN/index.m3u8
- Manoranjan Grand — Backup — http://103.175.73.12:8080/live/19/19_0.m3u8
- Manoranjan Grand — Review — https://cdn.pishow.tv/ott/live/1011/master.m3u8
### manoranjanmovies.in@sd (3 streams)
- Manoranjan Movies — Indian Movies — https://mumt04.tangotv.in/m18aqlK4MANORANJANMOVIES/index.m3u8
- Manoranjan Movies — Backup — https://fta.ektv.in/live/47/47_0.m3u8
- Manoranjan Movies — Backup — http://103.175.73.12:8080/live/23/23_0.m3u8
### manoranjanprime.in@sd (3 streams)
- Manoranjan Prime — Indian Movies — https://cdn.pishow.tv/ott/live/1474/master.m3u8
- Manoranjan Prime — Backup — http://103.175.73.12:8080/live/345/345_0.m3u8
- Manoranjan Prime — Backup — https://mumt06.tangotv.in/qYyB8fXVMANORANJANPRIME/index.m3u8
### manoranjantv.in@sd (3 streams)
- Manoranjan TV — Indian Entertainment — https://fta.ektv.in/live/23/master.m3u8
- Manoranjan TV — Backup — https://cdn.pishow.tv/ott/live/1013/master.m3u8
- Manoranjan TV — Backup — https://streams.tangotv.in/MANORANJANTV/ORIGIN/index.m3u8
### matribhumitv.bd (2 streams)
- Matribhumi TV — Bangladesh — https://live.playmax.live/matribhumi/index.m3u8
- Matribhumi TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/matribhumitv.stream/playlist.m3u8
### mazhavilmanorama.in@sd (7 streams)
- Mazhavil Manorama — Indian Entertainment — https://yuppmedtaorire.akamaized.net/v1/master/a0d007312bfd99c47f76b77ae26b1ccdaae76cb1/mazhavilmanorama_nim_https/050522/mazhavilmanorama/playlist.m3u8
- Mazhavil Manorama — Backup — https://cdn.pishow.tv/ott/live/1479/master.m3u8
- Mazhavil Manorama — Backup — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/ad6c59acd03b4b5a9928e32d7fee66db/index.m3u8
- Mazhavil Manorama — Backup — https://fta.ektv.in/live/245/master.m3u8
- Mazhavil Manorama — Backup — https://mmtv-vglivessai.akamaized.net/v1/master/673630b269b766886555eebfddd4f27f3de3ab50/f8a0827f-030f-4a0d-b7e5-338996c09a5b/index.m3u8
- Mazhavil Manorama — Backup — https://mumt03.tangotv.in/Dsly5z3HMAZHAVILMANORAMAINT/index.m3u8
- Mazhavil Manorama — Backup — https://mumt07.tangotv.in/zHjX9OFlMAZHAVILMANORAMAHD/index.m3u8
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
### mimusicasalsa.us@sd (2 streams)
- Mi Musica Salsa — International — http://38.134.250.110:8000/play/a02m/index.m3u8
- Mi Musica Salsa — Backup — http://181.78.12.119:16123/play/ch55/index.m3u8
### mksix.in (2 streams)
- MK Six — Indian Entertainment — https://mumt06.tangotv.in/qYyB8fXVMKSIX/index.m3u8
- MK Six — Backup — https://cdn.pishow.tv/ott/live/1253/master.m3u8
### mohonatv.bd (4 streams)
- Mohona TV — Bangladesh — https://tvsen6.aynaott.com/AkyX5dunzju4cpo26dr7/tracks-v1a1/mono.ts.m3u8
- Mohona TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/mohona_tv.m3u8
- Mohona TV — Backup — https://playztv-apps.pages.dev/mohona-tv/index.m3u8
- Mohona TV — Backup — https://tvsen6.aynaott.com/AkyX5dunzju4cpo26dr7/index.m3u8
### montvbangla.in (2 streams)
- Mon Bangla — Indian Bangla — http://115.187.41.216:8080/hls/montvbangla/index.m3u8
- Mon Bangla — Backup — http://115.187.41.216:8080/hls/montvbangla/2_1/index.m3u8
### moonbugkids.uk (2 streams)
- Moonbug Kids — Kids — https://moonbug-rokuus.amagi.tv/playlist.m3u8
- Moonbug Kids — Backup — https://tvsen6.aynaott.com/MoonbugKids/index.m3u8
### moviebangla.bd (4 streams)
- Movie Bangla — Bangladesh — http://alvetv.com/moviebanglatv/8080/index.m3u8
- Movie Bangla — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/moviebanglalink2.stream/tracks-v1a1/mono.m3u8
- Movie Bangla — Backup — https://drk6xq0vhn.gpcdn.net/hls/movie_bangla.m3u8
- Movie Bangla — Backup — https://iptvlive.ahmed-bd-org.workers.dev/movie-bangla-1/index.m3u8
### moviedomefamily.us (2 streams)
- Movie Dome Family — International — https://amg00771-kochfilmsgerman-moviedomefamily-tcl-tpicw.amagi.tv/playlist/amg00771-kochfilmsgerman-moviedomefamily-tcl/playlist.m3u8
- Movie Dome Family — Backup — https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg00771-kochfilmsgerman-moviedomefamily-tcl/playlist.m3u8
### moviepunjab.in@sd (2 streams)
- Movie Punjab — Indian Movies — https://samitaorigin.tangotv.in/MOVIEPUNJAB/SAMITAORIGIN/index.m3u8
- Movie Punjab — Backup — https://mumt01.tangotv.in/O5aw8Zn3MOVIEPUNJAB/index.m3u8
### musicbangla.bd@sd (3 streams)
- Music Bangla — Bangladesh — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/tracks-v1a1/mono.m3u8
- Music Bangla — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/playlist.m3u8
- Music Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/playlist.m3u8
### musicindia.in@sd (5 streams)
- Music India — Indian Music — https://streams.tangotv.in/MUSICINDIA/ORIGIN/index.m3u8
- Music India — Backup — http://103.175.73.12:8080/live/158/158_0.m3u8
- Music India — Backup — https://cdn.pishow.tv/ott/live/226/master.m3u8
- Music India — Backup — https://fta.ektv.in/live/158/master.m3u8
- Music India — Backup — https://mumt05.tangotv.in/87NeALx2MUSICINDIA/index.m3u8
### mytv.bd (3 streams)
- My TV — Bangladesh — https://tvsen6.aynaott.com/XMpHaEf0ANBhv8w6NWR7/index.m3u8
- My TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/mytv-up-off.stream/index.m3u8
- My TV — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/mytv-up-off.stream/live-orgin/mytv-up-off.stream/playlist.m3u8
### nagoriktv.bd (3 streams)
- Nagorik TV — Bangladesh — https://box.bbaria.net:8083/Nagorik_TV/video.m3u8
- Nagorik TV — Backup — https://box.bbaria.net/Nagorik_TV/tracks-v1a1/mono.m3u8
- Nagorik TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/48.m3u8
### news24.bd (3 streams)
- News 24 — Bangladesh — https://tvsen6.aynaott.com/cdgr3tw6WoG7JyRnLbi0/index.m3u8
- News 24 — Backup — https://amg13643-amg13643c1-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c1-amgplt0016/playlist.m3u8
- News 24 — Backup — https://iptvlive.ahmed-bd-org.workers.dev/news-24-hd-1/index.m3u8
### nexustv.bd (3 streams)
- Nexus TV — Bangladesh — https://tvsen6.aynaott.com/Epm7WrFa/index.m3u8
- Nexus TV — Backup — https://drk6xq0vhn.gpcdn.net/hls/nexus_tv.m3u8
- Nexus TV — Backup — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/411.ts
### nhbollyflix.in (4 streams)
- NH BollyFlix — Indian Movies — https://cc-r5hupcym5oehh.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/SBUM/RunnTV/BollyFlix_IN/BollyFlix_IN.m3u8
- NH BollyFlix — Backup — https://cc-r5hupcym5oehh.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/d47d1910-8862-4b83-a8a6-00ac11307859/0.m3u8
- NH BollyFlix — Backup — https://cc-r5hupcym5oehh.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-r5hupcym5oehh/ece6e311-8eb0-4fdf-8378-d337cba07ec2/0.m3u8
- NH BollyFlix — Backup — https://jmp2.uk/stvp-IN46000140Q
### nhbollyraga.in (3 streams)
- NH BollyRaga — Indian Music — https://cc-up9j649x4thrj.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-up9j649x4thrj/SBUM/RunnTV/BollyRaga_IN/BollyRaga_IN.m3u8
- NH BollyRaga — Backup — https://cc-up9j649x4thrj.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-up9j649x4thrj/f935ee75-bf1b-4bf6-a30c-1f096a0083c5/0.m3u8
- NH BollyRaga — Backup — https://jmp2.uk/stvp-IN460001373
### nrbtv.ca (2 streams)
- NRB TV — Bangladesh — https://app.ncare.live/live-orgin/nrb-eu.stream/playlist.m3u8
- NRB TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/nrb-eu.stream/playlist.m3u8
### ntv.bd (4 streams)
- NTV — Bangladesh — https://tvsen5.aynaott.com/xV4jEKf3D9zc/index.m3u8
- NTV — Backup — https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8
- NTV — Backup — https://tvsen5.aynaott.com/xV4jEKf3D9zc/tracks-v1a1/mono.ts.m3u8
- NTV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/43.m3u8
### ntveurope.bd (2 streams)
- NTV Europe — Bangladesh — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/playlist.m3u8
- NTV Europe — Backup — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/live-orgin/ntvuk00332211.stream/chunks.m3u8
### olitv.in@sd (2 streams)
- Oli TV — Indian Music — https://live.olidigital.in/olitv/olitv/index.m3u8
- Oli TV (India) (1080p) — New Backups — https://hlslive.olidigital.in/olitv/olitv/index.m3u8
### only.music.in (2 streams)
- Only Music — Indian Music — https://livestream.unlimitedcdn.com/onlymusic/index.m3u8
- Only Music — Review — https://mumbai-edge.smartplaytv.in/OnlyMusic/index.m3u8
### oscarmoviesbhojpuri.in@sd (3 streams)
- Oscar Movies Bhojpuri — Indian Movies — https://mumt05.tangotv.in/87NeALx2OSCARMOVIESBHOJPURI/index.m3u8
- Oscar Movies Bhojpuri — Backup — https://cdn.pishow.tv/ott/live/233/master.m3u8
- Oscar Movies Bhojpuri — Backup — https://fta.ektv.in/live/348/master.m3u8
### pardesitv.ca (2 streams)
- Pardesi TV — Indian Entertainment — http://stream.pardesitv.online/pardesi/index.m3u8
- Pardesi TV — Backup — http://stream.pardesitv.online/pardesi/tracks-v1a1/mono.m3u8
### pasandtv.in@sd (2 streams)
- Pasand TV — Indian Entertainment — https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8
- Pasand TV — Backup — https://mumt01.tangotv.in/O5aw8Zn3PASANDTV/index.m3u8
### peacetvbangla.ae (3 streams)
- Peace TV Bangla — Religious — https://dzkyvlfyge.erbvr.com/PeaceTvBangla/index.m3u8
- Peace TV Bangla — Backup — https://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v2a1/mono.m3u8
- Peace TV Bangla — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/peacetvban.stream/index.m3u8
### peacetvenglish.ae (3 streams)
- Peace TV English — Religious — https://dzkyvlfyge.erbvr.com/PeaceTvEnglish/tracks-v4a1/mono.m3u8
- Peace TV English — Backup — https://dzkyvlfyge.erbvr.com/PeaceTvEnglish/index.m3u8
- Peace TV English — Backup — http://dzkyvlfyge.erbvr.com/PeaceTvEnglish/tracks-v3a1/mono.m3u8
### peacetvurdu.ae (2 streams)
- Peace TV Urdu — Religious — https://dzkyvlfyge.erbvr.com/PeaceTvUrdu/tracks-v4a1/mono.m3u8
- Peace TV Urdu — Backup — https://dzkyvlfyge.erbvr.com/PeaceTvUrdu/index.m3u8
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
### powerturkakustik.tr@sd (2 streams)
- Power Türk Akustik — International — https://livetv.powerapp.com.tr/pturkakustik/akustik.smil/playlist.m3u8
- Power Türk Akustik — Backup — https://listen.powerapp.com.tr/pturkakustik/akustik.smil/playlist.m3u8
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
### ptcpunjabigold.in@sd (4 streams)
- PTC Punjabi Gold — Indian Entertainment — https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8
- PTC Punjabi Gold — Backup — https://fta.ektv.in/live/176/master.m3u8
- PTC Punjabi Gold — Backup — https://mumt04.tangotv.in/m18aqlK4PTCPUNJABIGOLD/index.m3u8
- PTC Punjabi Gold — Backup — https://streams.tangotv.in/PTCPUNJABIGOLD/ORIGIN/index.m3u8
### ptvsports.pk@sd (7 streams)
- PTV Sports — Sports — https://tvsen5.aynaott.com/kP9vX2mZ7qL5wN3t/index.m3u8
- PTV Sports — Backup — http://103.16.24.4:8083/4.m3u8
- PTV Sports — Backup — https://live.msnetworks.net/ptv-sports/master.m3u8
- PTV Sports — Backup — https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8
- PTV Sports — Backup — https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102651&u=[REDACTED]&ip=52.157.32.49
- PTV Sports — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/21.m3u8
- PTV Sports (1080p) — Review — http://103.250.28.74:8000/play/a019/index.m3u8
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
- Punjabi TV — Review — https://samitaorigin.tangotv.in/PUNJABITV/SAMITAORIGIN/index.m3u8
- Punjabi TV — Review — https://mumt07.tangotv.in/zHjX9OFlPUNJABITV/index.m3u8
### qtv.in (3 streams)
- Q TV — Indian Entertainment — https://fta.ektv.in/live/25/master.m3u8
- Q TV — Backup — https://mumt05.tangotv.in/87NeALx2THEQ/index.m3u8
- Q TV — Backup — https://samitaorigin.tangotv.in/THEQ/SAMITAORIGIN/index.m3u8
### qurantv.iq (2 streams)
- Quran TV — Religious — https://live.kwikmotion.com/sharjahtvquranlive/shqurantv.smil/sharjahtvquranpublish/shqurantv_source/chunks.m3u8
- Quran TV — Backup — https://live.kwikmotion.com/sharjahtvquranlive/shqurantv.smil/playlist.m3u8
### racerinternational.pl@fast (2 streams)
- RACER International — Sports — https://amg00378-mavtv-amg00378c2-rakuten-us-1048.playouts.now.amagi.tv/playlist/amg00378-mavtvfast-motorsportsnetwork-rakutenus/playlist.m3u8
- RACER International — Backup — https://amg00378-mavtv-amg00378c3-sportstribal-emea-1325.playouts.now.amagi.tv/playlist/amg00378-mavtvfast-motorsportsnetworkint-sportstribalemea/playlist.m3u8
### rajdhanitv.bd (3 streams)
- Rajdhani TV — Bangladesh — https://drk6xq0vhn.gpcdn.net/hls/rajdhani_tv.m3u8
- Rajdhani TV — Backup — https://stream.shariarsuvo.com/hls6/rajdhaniweb.m3u8
- Rajdhani TV — Backup — https://stream.shariarsuvo.com/hls5/rajdhanicable.m3u8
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
### realwild.uk (2 streams)
- Real Wild — Documentaries — https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg00426-littledotstudio-realwild-tcl/playlist.m3u8
- Real Wild — Backup — https://amg00426-littledotstudio-realwild-tcl-fzsi1.amagi.tv/playlist/amg00426-littledotstudio-realwild-tcl/playlist.m3u8
### rengoni.in@sd (4 streams)
- Rengoni — Indian Entertainment — https://d1msejlow1t3l4.cloudfront.net/fta/rengonitv/playlist.m3u8
- Rengoni — Backup — https://fta.ektv.in/live/709/master.m3u8
- Rengoni — Backup — https://mumt05.tangotv.in/87NeALx2RENGONI/index.m3u8
- Rengoni — Backup — https://streams.tangotv.in/RENGONI/ORIGIN/index.m3u8
### retromusictv.cz (2 streams)
- Retro Music TV — International — https://stream.mediawork.cz/retrotv/smil:retrotv2.smil/playlist.m3u8
- Retro Music TV — Backup — http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8
### rongeentv.in@sd (6 streams)
- Rongeen TV — Kids — https://server.thelegitpro.in/rongeentv/rongeentv/index.m3u8
- Rongeen TV — Backup — https://fta.ektv.in/live/202/master.m3u8
- Rongeen TV — Backup — https://mumbai-edge.smartplaytv.in/RongeenTV/index.m3u8
- Rongeen TV — Backup — https://mumt05.tangotv.in/87NeALx2RONGEENTV/index.m3u8
- Rongeen TV — Backup — https://stream.ottlive.co.in/rongeentv/index.m3u8
- Rongeen TV — Backup — https://server.thelegitpro.in/rongeentv/rongeentv/tracks-v1a1/mono.m3u8
### rplusgold.in@sd (6 streams)
- R Plus Gold — Indian Bangla — https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/cf883da3-f9f5-4c70-b0ef-b3ac2e2ad1e3/index.m3u8
- R Plus Gold — Backup — http://103.175.73.12:8080/live/198/198_0.m3u8
- R Plus Gold — Backup — https://cdn.pishow.tv/ott/live/1231/master.m3u8
- R Plus Gold — Backup — https://stream.ottlive.co.in/rplusgold/index.m3u8
- R Plus Gold — Backup — https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/cf883da3-f9f5-4c70-b0ef-b3ac2e2ad1e3/5552ef1c-ee8a-4743-8321-08b260d3b1f3/0.m3u8
- R Plus Gold — Backup — https://thelegitpro.in/pntv/rplusnews24x7/tracks-v1a1/mono.m3u8
### rtv.bd (5 streams)
- RTV — Bangladesh — https://j6nfugukcl.gpcdn.net/tile_6/master.m3u8
- RTV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8
- RTV — Backup — https://tvsen5.aynaott.com/ba47dHpDk3Se/index.m3u8
- RTV — Backup — https://tvsen5.aynaott.com/RtvHD/index.m3u8
- RTV — Backup — https://tvsen6.aynaott.com/rtv/index.m3u8
### rupasibangla.in@sd (4 streams)
- Ruposhi Bangla — Indian Bangla — https://mumt05.tangotv.in/87NeALx2RUPASIBANGLA/index.m3u8
- Ruposhi Bangla — Backup — http://103.175.73.12:8080/live/664/664_0.m3u8
- Ruposhi Bangla — Backup — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:rupashibangla.smil/playlist.m3u8
- Ruposhi Bangla — Backup — https://cdn.pishow.tv/ott/live/1039/master.m3u8
### safaritv.in@sd (2 streams)
- Safari TV — Documentaries — https://mumt04.tangotv.in/m18aqlK4SAFARITV/index.m3u8
- Safari TV (576p) — New Backups — https://fta.ektv.in/live/410/master.m3u8
### sanandatv.in (3 streams)
- Sananda — Indian Bangla — http://27.124.71.27/Sun_Bangla/index.m3u8
- Sananda — Backup — http://115.187.41.216:8080/hls/sanandatv/index.m3u8
- Sananda — Backup — https://live-stream.utkalbongo.com/utkalbongo/stream9/hls/sanandanewslive.m3u8
### sanaplus.in@sd (3 streams)
- Sana Plus — Indian Music — https://mumbai-edge.smartplaytv.in/SanaPlusHD/index.m3u8
- Sana Plus — Backup — https://galaxyott.live/hls/sanaplus.m3u8
- Sana Plus — Backup — https://stream.ottlive.co.in/sanaplus/index.m3u8
### sangeetbangla.in@sd (5 streams)
- Sangeet Bangla — Indian Bangla — https://mumt05.tangotv.in/87NeALx2SANGEETBANGLA/index.m3u8
- Sangeet Bangla — Backup — http://103.175.73.12:8080/live/379/379_0.m3u8
- Sangeet Bangla — Backup — https://cdn.pishow.tv/ott/live/1143/master.m3u8
- Sangeet Bangla — Backup — https://fta.ektv.in/live/379/master.m3u8
- Sangeet Bangla — Review — https://tvsen6.aynaott.com/hT5jHczt/index.m3u8
### sangeetbhojpuri.in@sd (3 streams)
- Sangeet Bhojpuri — Indian Music — https://cdn.pishow.tv/ott/live/1293/master.m3u8
- Sangeet Bhojpuri — Backup — https://fta.ektv.in/live/349/master.m3u8
- Sangeet Bhojpuri — Backup — https://mumt01.tangotv.in/O5aw8Zn3SANGEETBHOJPURI/index.m3u8
### sangeetmarathi.in@sd (3 streams)
- Sangeet Marathi — Indian Music — https://cdn.pishow.tv/ott/live/1229/master.m3u8
- Sangeet Marathi — Backup — https://fta.ektv.in/live/712/master.m3u8
- Sangeet Marathi — Backup — https://mumt07.tangotv.in/zHjX9OFlSANGEETMARATHI/index.m3u8
### satv.bd (4 streams)
- SA TV — Bangladesh — https://nkafmbewiff.gpcdn.net/tile_3/master.m3u8
- SA TV — Backup — http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/satvoff5666.stream/playlist.m3u8
- SA TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/sa-tv-1/index.m3u8
- SA TV — Backup — https://tvsen6.aynaott.com/rELXiuUXqbgzPb06Npom/index.m3u8
### shansontv.ru (2 streams)
- Shanson TV — International — https://streaming.thestream.cyou/live/7009.m3u8
- Shanson TV — Backup — http://hls-shansontv.cdnvideo.ru/shansontv/shansontv-sd.smil/playlist.m3u8
### sharjahradioquran.ae (2 streams)
- Sharjah Radio Quran — Religious — https://live.kwikmotion.com/smcquranlive/quranradiolive/playlist.m3u8
- Sharjah Radio Quran — Backup — http://66.45.232.131:9994/;stream.mp3
### shemaroojosh.in@sd (3 streams)
- Shemaroo Josh — Indian Movies — https://cdn.pishow.tv/ott/live/337/master.m3u8
- Shemaroo Josh — Backup — https://fta.ektv.in/live/21/master.m3u8
- Shemaroo Josh — Backup — https://mumt04.tangotv.in/m18aqlK4SHEMAROOJOSH/index.m3u8
### shemarootv.in@sd (6 streams)
- Shemaroo TV — Indian Entertainment — https://cdn.pishow.tv/ott/live/230/master.m3u8
- Shemaroo TV — Backup — https://airtelapp.shemaroo.com/shemarootv/smil:shemarootvadp.smil/playlist.m3u8
- Shemaroo TV — Backup — https://fta.ektv.in/live/274/master.m3u8
- Shemaroo TV — Backup — https://mumt06.tangotv.in/qYyB8fXVSHEMAROOTV/index.m3u8
- Shemaroo TV — Backup — https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8
- Shemaroo TV — Backup — http://103.175.73.12:8080/live/274/274_0.m3u8
### shemarooumang.in@sd (5 streams)
- Shemaroo Umang — Indian Entertainment — https://airtelapp.shemaroo.com/shemarooumang/smil:shemarooumangadp.smil/playlist.m3u8
- Shemaroo Umang — Backup — https://fta.ektv.in/live/258/master.m3u8
- Shemaroo Umang — Backup — https://mumt04.tangotv.in/m18aqlK4SHEMAROOUMANG/index.m3u8
- Shemaroo Umang — Backup — https://streams.tangotv.in/SHEMAROOUMANG/ORIGIN/index.m3u8
- Shemaroo Umang — Backup — http://103.175.73.12:8080/live/258/258_0.m3u8
### shubhcinematv.in (4 streams)
- Shubh Cinema TV — Indian Movies — https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8
- Shubh Cinema TV — Backup — https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index_8.m3u8
- Shubh Cinema TV — Backup — https://fta.ektv.in/live/49/49_0.m3u8
- Shubh Cinema TV — Backup — https://mumt03.tangotv.in/Dsly5z3HSHUBHCINEMA/index.m3u8
### somoynewstv.bd (4 streams)
- Somoy TV — Bangladesh — https://tvsen6.aynaott.com/4XcqdovJzbbC9WdJA9gk/index.m3u8
- Somoy TV — Backup — https://iptvlive.ahmed-bd-org.workers.dev/somoy-tv-2/index.m3u8
- Somoy TV — Backup — https://tvsen5.aynaott.com/somoytv/tracks-v1a1/mono.m3u8
- Somoy TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/38.m3u8
### sonarbangla.in@sd (2 streams)
- Sonar Bangla — Indian Bangla — https://samitaorigin.tangotv.in/SONARBANGLA/SAMITAORIGIN/index.m3u8
- Sonar Bangla — Backup — https://mumt04.tangotv.in/m18aqlK4SONARBANGLA/index.m3u8
### sony_entertainmaint_hd (2 streams)
- Sony Entertainment — Indian Entertainment — https://drk6xq0vhn.gpcdn.net/hls/sony_ent_hd_k7nm9px2qw4vz8a.m3u8
- Sony Entertainment — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/144.ts
### sonyaath.in@sd (3 streams)
- Sony Aath — Indian Bangla — http://27.124.71.27/Sony_Aath/index.m3u8
- Sony Aath — Backup — https://drk6xq0vhn.gpcdn.net/hls/sony_c1kn7tv9qm3lx5w.m3u8
- Sony Aath — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/62.m3u8
### sonykalhindi.us (2 streams)
- Sony KAL — Indian Entertainment — https://wurlsonypicturestv.global.transmit.live/hls/68deeb1c0238cda82df543dd/v1/spt_sonykal_1/lg_us/latest/main/hls/playlist.m3u8
- Sony KAL — Backup — https://e77bef9b.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/TEctY2FfU29ueUtBTF9ITFM/playlist.m3u8
### sonymax.in@sd (4 streams)
- Sony Max — Indian Movies — https://drk6xq0vhn.gpcdn.net/hls/set_max_m4fb8dz2wp6kr9s_720/index.m3u8
- Sony Max — Backup — https://drk6xq0vhn.gpcdn.net/hls/set_max_m4fb8dz2wp6kr9s.m3u8
- Sony Max — Backup — https://drk6xq0vhn.gpcdn.net/hls/set_max_hd_x9yw3tq7lm1rv5k.m3u8
- Sony Max — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/151.ts
### sonysportsten1.in@hd (2 streams)
- Sony Sports Ten 1 — Sports — https://drk6xq0vhn.gpcdn.net/hls/sony_ten_1_j5wk9mr2xp7tq3v.m3u8
- Sony Sports Ten 1 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/12.m3u8
### sonysportsten2.in@hd (2 streams)
- Sony Sports Ten 2 — Sports — https://drk6xq0vhn.gpcdn.net/hls/sony_ten_2_r6bv1yn8pk4wm9q.m3u8
- Sony Sports Ten 2 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/13.m3u8
### sonysportsten3hindi.in@sd (2 streams)
- Sony Sports Ten 3 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/14.m3u8
- Sony Sports Ten 3 — Review — https://r2.amml.in/sony-ten-3-hd/live.m3u8
### sonysportsten5.in@sd (2 streams)
- Sony Sports Ten 5 — Sports — https://drk6xq0vhn.gpcdn.net/hls/sony_ten_5_n3tm7xp2lv9fd8z.m3u8
- Sony Sports Ten 5 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/15.m3u8
### southstation.in (2 streams)
- South Station — Indian Movies — https://cc-yw7ztecy8do3q.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-yw7ztecy8do3q/SS_IN.m3u8
- South Station — Backup — https://jmp2.uk/stvp-IN3800008CX
### spondon.in@sd (2 streams)
- Spondon — Indian Entertainment — https://mumt05.tangotv.in/87NeALx2SPONDON/index.m3u8
- Spondon — Backup — https://indianews-yupptv.vgcdn.net/vglive-sk-926943/index.m3u8
### srk.bd (2 streams)
- SRK — Bangladesh — https://srknowapp.ncare.live/srktvhlswodrm/srktv.stream/playlist.m3u8
- SRK — Backup — https://srktv.net/srktvhls/cdnlive_srktv.m3u8
### starjalsha.in@hd (3 streams)
- Star Jalsha — Indian Bangla — https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8
- Star Jalsha — Backup — https://catchup.yuppcdn.net/amazonv2/36/preview/starjalsha/master/chunklist.m3u8
- Star Jalsha — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/58.m3u8
### starmovies.in@hd (2 streams)
- Star Movies — International — http://rgkkw.live/live/[REDACTED]/[REDACTED]/98842.ts
- Star Movies — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/54.m3u8
### starplus.in (2 streams)
- Star Plus — Indian Entertainment — https://d1rc86nwwc9fag.cloudfront.net/260723/starplusuk_2500/chunks.m3u8
- Star Plus — Backup — http://38.96.178.205/STARPLUS/index.m3u8
### starsports2.in (2 streams)
- Star Sports 2 — Sports — https://tvsen7.aynaott.com/ssport2hd/index.m3u8
- Star Sports 2 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/6.m3u8
### starsportsselect2.in@sd (2 streams)
- Star Sports Select 2 — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/148801.ts
- Star Sports Select 2 — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/8.m3u8
### suriyantv.in@sd (2 streams)
- Suriyan TV — Indian Entertainment — https://stream.ottlive.co.in/suriyantvtamil/index.m3u8
- Suriyan TV — Backup — https://hlslive.olidigital.in/suriyantv/suriyantv/index.m3u8
### tabbarhits.in (3 streams)
- Tabbar Hits — Indian Music — https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e11b0319-52e8-4190-ab03-3931cc68eac9/index.m3u8
- Tabbar Hits — Backup — https://livingindiaottlive.akamaized.net/tabbarhits/index.m3u8
- Tabbar Hits — Backup — https://server.thelegitpro.in/tabbarhits/tabbarhits/index.m3u8
### taratv.in (2 streams)
- Tara TV — Indian Bangla — https://legitpro.co.in/taratv/taratv/tracks-v1a1/mono.m3u8
- Tara TV — Backup — https://legitpro.co.in/taratv/taratv/index.m3u8
### tensports.pk (3 streams)
- Ten Sports — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/98.ts
- Ten Sports — Backup — https://live.incableinternet.com/ten-sports/master.m3u8
- Ten Sports — Backup — https://live.msnetworks.net/ten-sports/master.m3u8
### thalaatv.in@hd (2 streams)
- Thalaa TV — Indian Movies — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/2069c593-3c07-4d62-9d44-746be5c3a5d6/manifest.m3u8
- Thalaa TV — Backup — https://streams2.sofast.tv/ptnr-khabriya/title-THALAA-TV-TAM_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/c9d5c8a0-8c52-47bc-954d-e64a11314de2/manifest.m3u8
### themovieclub.in@hd (2 streams)
- The Movie Club — Indian Movies — https://sis-global.prod.samsungtv.plus/v1/tvpprd/sc-mp2ar4ca425xo.m3u8
- The Movie Club (1080p) — New Backups — https://mumbai-edge.smartplaytv.in/TheMovieClub/index.m3u8
### thikanatv.us (3 streams)
- Thikana TV — Bangladesh — https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8
- Thikana TV — Backup — https://5dd3981940faa.streamlock.net:443/thikanatv/thikanatv/playlist.m3u8
- Thikana TV — Backup — https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/thikanatv.stream/tracks-v1a1/mono.m3u8
### tollytv.in (2 streams)
- Tolly TV — Indian Movies — https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/13b5735d-52c3-4be0-853d-e0ec0127e708/manifest.m3u8
- Tolly TV — Backup — https://streams2.sofast.tv/ptnr-khabriya/title-TOLLY-TV-TEL_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/9bb55dff-7a74-43aa-bcf7-ea537e8b9e92/manifest.m3u8
### totalmusic.uk (2 streams)
- Totalmusic — International — https://cdn.global.elektamedia.com/live/c7eds/Totalmusic/SA_LIVE_hls_enc/master.m3u8
- Totalmusic — Backup — https://cdn.40mediagroup.com/live/c7eds/Totalmusic/SA_LIVE_hls_enc/master.m3u8
### tsports.bd (4 streams)
- T Sports — Sports — https://tvsen5.aynaott.com/TnMn5kZz8/index.m3u8
- T Sports — Backup — http://27.124.71.27/T-Sports/index.m3u8
- T Sports — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/10.m3u8
- T Sports — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/11.m3u8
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
### vendhartv.in@sd (3 streams)
- Vendhar TV — Indian Entertainment — https://mumt04.tangotv.in/m18aqlK4VENDHARTV/index.m3u8
- Vendhar TV — Backup — https://cdn.pishow.tv/ott/live/1271/master.m3u8
- Vendhar TV — Backup — https://fta.ektv.in/live/223/master.m3u8
### yrfmusic.in (3 streams)
- YRF Music — Indian Music — https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8
- YRF Music — Backup — https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8
- YRF Music — Backup — https://vidaa.kableone.com/hls/live/2111218/YrfMusic/1.m3u8
### zeeaction.in (4 streams)
- Zee Action — Indian Movies — https://drk6xq0vhn.gpcdn.net/hls/zee_action_y1kb7mn3xd8vr5w_720/index.m3u8
- Zee Action — Backup — http://103.175.73.12:8080/live/270/270_0.m3u8
- Zee Action — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/967.ts
- Zee Action — Backup — https://drk6xq0vhn.gpcdn.net/hls/zee_action_y1kb7mn3xd8vr5w.m3u8
### zeeanmol.in (2 streams)
- Zee Anmol — Indian Entertainment — https://drk6xq0vhn.gpcdn.net/hls/zee_anmol_h8tq4lm2rv6wz1p.m3u8
- Zee Anmol — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/203.ts
### zeebangla.in@hd (6 streams)
- Zee Bangla — Indian Bangla — https://tvsen6.aynaott.com/ZeeBangla/index.m3u8
- Zee Bangla — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/98881.ts
- Zee Bangla — Backup — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8
- Zee Bangla — Backup — https://raw.githubusercontent.com/ahan443/vibe-tv/refs/heads/main/ZeeBanglaHD.m3u8
- Zee Bangla — Backup — https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeBanglaHD.m3u8
- Zee Bangla — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/59.m3u8
### zeetv.in@sd (3 streams)
- Zee TV — Indian Entertainment — https://d47ddb99.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/U2Ftc3VuZy1kZV9aZWVUVkhEVUtHZXJtYW55X0hMUw/playlist.m3u8
- Zee TV — Backup — http://41.205.93.154/ZEE-TV/index.m3u8
- Zee TV — Review — http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/52.m3u8
### zoom.in (5 streams)
- Zoom — Indian Music — https://d2esfk1pb9cdob.cloudfront.net/master.m3u8
- Zoom — Backup — http://138.121.15.230:9002/ZOOM/index.m3u8
- Zoom — Backup — https://d2esfk1pb9cdob.cloudfront.net/chunklist_1.m3u8
- Zoom — Backup — https://dai.google.com/linear/hls/event/JCAm25qkRXiKcK1AJMlvKQ/master.m3u8
- Zoom — Backup — https://mumbai-edge.smartplaytv.in/Zoom/index.m3u8

## Duplicate Primary Identities

None.

## Potential Near-Duplicate Primary Names (Review Only)

- Apna Punjab TV (Canada) [apnapunjabtv.ca@sd] (Indian Entertainment); Apna Punjab TV (India) [apnapunjabtv.in@sd] (Indian Entertainment)
- MBC [mbcbollywood.ae] (International); MBC TV [mbctv.in@sd] (Indian Entertainment)
- MyTime Movie Network [mytimemovienetworkeast.us@sd] (International); MyTime Movie Network (Brazil) [mytimemovienetwork.br] (International)
- ON Sports [onsports.vn@hd] (Sports); ON Sports+ [onsportsplus.vn@sd] (Sports)
- Quran [custom.quran] (Religious); Quran TV [qurantv.iq] (Religious)
- Sananda [sanandatv.in] (Indian Bangla); Sananda TV [custom.sananda-tv] (Indian Bangla)
- Sport (Slovakia) [sport.sk@sd] (Sports); Sport TV [custom.sporttv] (Sports)
- Sport 1 [sport1.intl] (Sports); Sport 1 (Hungary) [custom.sport1hungary] (Sports); Sport1 (Czech Republic) [sport1.cz@sd] (Sports)
- Sport 2 [sport2.intl] (Sports); Sport 2 (Hungary) [custom.sport2hungary] (Sports); Sport 2 (Ukraine) [sport2.ua@sd] (Sports); Sport2 (Czech Republic) [sport2.cz@sd] (Sports)

These are review suggestions only. The audit does not merge identities, change channel order, or remove streams.

## Primary Channel-Number Collisions

None.

## Primary Channel-Number Sequence (Review Only)

- **Ananda TV** — expected channel number a number above 1014, found 2
- **Bangla TV** — expected channel number a number above 1003, found 8
- **Channel S UK** — expected channel number a number above 996, found 21
- **Desh TV** — expected channel number a number above 997, found 26
- **Jago News 24** — expected channel number a number above 984, found 40
- **Maasranga TV** — expected channel number a number above 1004, found 43
- **Shikor TV Canada** — expected channel number a number above 998, found 61
- **TBN 24 USA** — expected channel number a number above 1013, found 65
- **DD Bangla** — expected channel number a number above 1005, found 75
- **Sangeet Bangla** — expected channel number a number above 1015, found 92
- **Colors Cineplex** — expected channel number a number above 985, found 116
- **Thalaa TV** — expected channel number a number above 987, found 167
- **NH BollyRaga** — expected channel number a number above 1016, found 205
- **DD Bihar** — expected channel number a number above 1007, found 275
- **Manoranjan Grand** — expected channel number a number above 1017, found 334
- **RK TV** — expected channel number a number above 364, found 64
- **Utsav Plus** — expected channel number a number above 989, found 394
- **ACC Digital Network** — expected channel number a number above 1008, found 429
- **ACI Sport TV** — expected channel number a number above 1009, found 431
- **Arena4** — expected channel number a number above 1011, found 434
- **AYM Sports** — expected channel number a number above 1012, found 437
- **beIN SPORTS 1** — expected channel number a number above 1018, found 440
- **ESPN 3** — expected channel number a number above 474, found 469
- **L'Equipe** — expected channel number a number above 508, found 507
- **M Sports** — expected channel number a number above 510, found 509
- **Match! Premier** — expected channel number a number above 516, found 514
- **Sport1 (Czech Republic)** — expected channel number a number above 999, found 579
- **Sport 1 (Hungary)** — expected channel number a number above 579, found 574
- **Sport2 (Czech Republic)** — expected channel number a number above 1000, found 580
- **Sport 2 (Hungary)** — expected channel number a number above 580, found 575
- **Sport (Slovakia)** — expected channel number a number above 581, found 573
- **Vía X Sport** — expected channel number a number above 613, found 611
- **30A Music** — expected channel number a number above 626, found 623
- **GREAT! Movies** — expected channel number a number above 990, found 668
- **Magic TV** — expected channel number a number above 991, found 688
- **MBC** — expected channel number a number above 689, found 143
- **Mi Musica Reggaeton** — expected channel number a number above 1019, found 692
- **Movies Thriller** — expected channel number a number above 1020, found 699
- **Ócko** — expected channel number a number above 731, found 727
- **Sony Movies** — expected channel number a number above 752, found 161
- **Stingray Classic Rock** — expected channel number a number above 1006, found 755
- **TVS Music Network** — expected channel number a number above 1021, found 775
- **V Classic TV** — expected channel number a number above 781, found 780
- **VIVA Russia** — expected channel number a number above 1022, found 792
- **History & Warfare Now** — expected channel number a number above 833, found 829
- **Rongeen TV** — expected channel number a number above 917, found 89
- **Hadi TV 1** — expected channel number a number above 992, found 951
- **Iqra Bangla** — expected channel number a number above 993, found 957
- **Qatar Quran TV** — expected channel number a number above 1002, found 973
- **Saudi Quran** — expected channel number a number above 1023, found 977

## Malformed EXTINF Entries

None.

## Ordering

Category block order: OK.
Primary-category alphabetical/channel-number order: OK.
Backup/Review/New Channels/New Backups internal order is preserved for manual review and is intentionally not auto-enforced.

## Suspicious URLs

None.

## Unverified Provider Playback Routes (Review Only)

Opaque provider-specific playback paths remain unchanged and require manual source verification.

None.

## Signed / Tokenized Stream URLs

- **ETV Cinema** — Indian Movies — https://yupplivegcpusa.yuppcdn.net/100823/smil:etvcinema.smil/playlist.m3u8?hdnts=[REDACTED]
- **Boogle Bollywood** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:bogglebollywood.smil/playlist.m3u8?hdnts=[REDACTED]
- **Songdew TV** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:songdewtv.smil/playlist.m3u8?hdnts=[REDACTED]
- **Wah Punjabi** — Indian Music — https://yuppnimrestreammum.akamaized.net/181224/smil:wahpunjabi.smil/playlist.m3u8?hdnts=[REDACTED]
- **Colors Super** — Indian Entertainment — https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=[REDACTED]
- **Zee Kannada** — Indian Entertainment — https://yuppnimresmum.akamaized.net/28072023/smil:zeekannadahd.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Hindi** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidzhindi.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Tamil** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidztam.smil/playlist.m3u8?hdnts=[REDACTED]
- **WOW Kidz Telugu** — Kids — https://yuppparoriglin.akamaized.net/181224/smil:wowkidztelgu.smil/playlist.m3u8?hdnts=[REDACTED]

## Static Route Selector Parameters

The exact token=scn query marker is a static route selector, not a per-user authentication token.

- **Colors Bangla Cinema** — Review — token=scn

## Embedded Xtream-Style Credential Paths (redacted)

- **Independent TV** — Bangladesh — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/423.ts
- **Colors Bangla** — Indian Bangla — http://premiumtvs.space:80/live/[REDACTED]/[REDACTED]/98882.ts
- **BEIN SPORTS 4** — Sports — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78381.ts
- **BEIN SPORTS 5** — Sports — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78382.ts
- **beIN Sports 7** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/652316.ts
- **Cricbuzz** — Sports — http://rgkkw.live/live/[REDACTED]/[REDACTED]/2494.ts
- **Fox Sports 501** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/4748.ts
- **SKY SPORTS** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/581307.ts
- **Star Sports Select 2** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/148801.ts
- **Ten Sports** — Sports — https://rgkkw.live/live/[REDACTED]/[REDACTED]/98.ts
- **Star Movies** — International — http://rgkkw.live/live/[REDACTED]/[REDACTED]/98842.ts
- **beIN SPORTS 3** — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/89342.ts
- **beIN SPORTS 6** — Backup — http://foxbleu-cdn.com/live/[REDACTED]/[REDACTED]/78383.ts
- **Nexus TV** — Backup — http://premiumtvs.space/live/[REDACTED]/[REDACTED]/411.ts
- **Sony Entertainment** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/144.ts
- **Sony Max** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/151.ts
- **Zee Action** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/967.ts
- **Zee Anmol** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/203.ts
- **Zee Bangla** — Backup — http://rgkkw.live:80/live/[REDACTED]/[REDACTED]/98881.ts
- **Sony Sports Ten 3** — Review — http://rgkkw.live:8080/live/[REDACTED]/[REDACTED]/98863.ts

## Logo Integrity

- Healthy/local references: **1617**
- External references (review only): **0**

## Logo Exceptions Requiring Repair

Active playlist entries with missing or invalid logo references. These rows are listed for diagnosis; the audit never invents or substitutes artwork.

- **Heritage+** [custom.heritage] — Documentaries — missing — (missing logo reference)
- **B4U Music (576p)** [b4umusic.in@india] — Review — missing — (missing logo reference)
- **PTV Sports (1080p)** [ptvsports.pk@sd] — Review — missing — (missing logo reference)
- **Quran TV (Pakistan) (576p)** [qurantv.pk@sd] — Review — missing — (missing logo reference)

## Missing Logos in Discovery Queues

These candidates have no verified local logo available yet; no external or placeholder logo has been assigned.

- **NAN TV (720p)** [nantv.bd@sd]
- **Channel WIN (720p)** [channelwin.in@sd]
- **Citi Channel Online (720p)** [citichannelonline.in@sd]
- **Epic Kids Digital (1080p)** [epickids.in@digital]
- **Filmazia (576p)** [filmazia.pk@sd]
- **History TV18 HD (1080p) [Geo-blocked]** [historytv18.in@hd]
- **Kasargod Vision (576p) [Not 24/7]** [kasargodvision.in@sd]
- **Kids Zone (720p)** [kidszone.pk@sd]
- **Madani Channel English (720p)** [madanichannelenglish.pk@sd]
- **Madani Channel Urdu (720p)** [madanichannelurdu.pk@sd]
- **Malabar Channel Live (720p)** [malabarchannellive.in@sd]
- **Malappuram Cable Vision (1080p)** [malappuramcablevision.in@sd]
- **N Vision (1080p)** [nvision.in@sd]
- **One Golf (720p)** [onegolf.pk@sd]
- **Pickleball Now (720p) [Geo-blocked]** [pickleballnow.in@sd]
- **The Jungle Book (1080p)** [thejunglebook.in@sd]
- **Zee Horror Nights (1080p)** [zeehorrornights.in@hd]
- **Zodiak TV (1080p)** [zodiaktv.in@sd]
- **Balle Balle HD (1080p)** [balleballe.in@hd]
- **Bhojpuri Cinema (1080p)** [bhojpuricinema.in@sd]
- **FGN Channel (360p)** [fgnchannel.in@sd]
- **Minimax (Pakistan) (360p)** [minimax.pk@sd]
- **Oli TV (India) (1080p)** [olitv.in@sd]
- **Safari TV (576p)** [safaritv.in@sd]
- **The Movie Club (1080p)** [themovieclub.in@hd]
- missing: **29**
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
