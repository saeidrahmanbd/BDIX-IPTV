# IPTV-Playlist metadata continuation — 2026-11-30

Base: current `main` before this repair.
Scope: metadata-only; no stream URLs, channel IDs, group order, or channel numbers changed.

## Applied exact-ID corrections

- Added verified language overrides for clearly country-identified services (European national channels, Spanish-language Latin music services, Russian/Ukrainian/Indonesian/Turkish feeds, and English-language US/UK services).
- Added US country metadata for EPIX TV and the two US Genie FAST service IDs.
- The same exact-ID rules apply to matching Backup rows through the shared metadata backfill utility.

## Validation constraints

- Only exact `tvg-id` matches are changed.
- No stream URL or channel row is removed or rewritten.
- No EPG ID is added: an EPG match is valid only when the published XMLTV contains that exact channel ID and current/future programme rows.
- No logo is assigned from a merely similar brand or an unrelated local image.

## Still unresolved

The remaining blank logo, country and `und` fields require individual source confirmation or a real matching local image. International/genre groups do not establish a broadcaster's country or spoken language by themselves. The 673 EPG misses require new schedule data, not metadata relabeling. These are explicitly left open rather than populated with fabricated values.

## Changes
- Playlist line 960 (`7080TV.it@SD`): language und→ita
- Playlist line 982 (`Albania Music`): language und→sqi
- Playlist line 1016 (`BBCDrama.uk`): language und→eng
- Playlist line 1042 (`BRIDGERock.ru@SD`): language und→rus
- Playlist line 1076 (`ClassiqueTV.br`): language und→por
- Playlist line 1096 (`CoziTV.us@SD`): language und→eng
- Playlist line 1114 (`DuckDynasty.us@UK`): language und→eng
- Playlist line 1124 (`019de785-3bbb-7b94-89d6-5aaa3a3706aa`): country (blank)→US
- Playlist line 1140 (`film4.uk`): language und→eng
- Playlist line 1162 (`GameShowNetwork.us@East`): language und→eng
- Playlist line 1164 (`US2000012KX`): country (blank)→US
- Playlist line 1166 (`US200001137`): country (blank)→US
- Playlist line 1190 (`HallmarkMystery.us@East`): language und→eng
- Playlist line 1194 (`custom.hbo2`): language und→eng
- Playlist line 1214 (`IslandLuckTV.bs@SD`): language und→eng
- Playlist line 1216 (`JustforLaughsGags.us@SD`): language und→eng
- Playlist line 1218 (`KawanuaTV.id@SD`): language und→ind
- Playlist line 1230 (`KonulMusicTV.tr`): language und→tur
- Playlist line 1244 (`M1.ua@SD`): language und→ukr
- Playlist line 1246 (`M2.ua@SD`): language und→ukr
- Playlist line 1270 (`MiMusicaSalsa.us@SD`): language und→spa
- Playlist line 1288 (`MovieSphere.us`): language und→eng
- Playlist line 1292 (`MovieSphereGold.us`): language und→eng
- Playlist line 1296 (`MTVGlobal.uk@SD`): language und→eng
- Playlist line 1330 (`NOST.us`): language und→eng
- Playlist line 1338 (`Now90s.us`): language und→eng
- Playlist line 1362 (`ParrandaVallenata.co@SD`): language und→spa
- Playlist line 1378 (`PopstarTV`): language und→eng
- Playlist line 1424 (`StarzEncoreAction.intl`): language und→eng
- Playlist line 1426 (`StarChannelLatinAmerica.us`): language und→spa
- Playlist line 1446 (`SupermusicaTV.co@SD`): language und→spa
- Playlist line 1450 (`Tele7music.us`): language und→eng
- Playlist line 1462 (`TheGrahamNortonShow.intl`): language und→eng
- Playlist line 1470 (`Totalmusic80s.uk@HD`): language und→eng
- Playlist line 1484 (`Ani.ru@SD`): language und→rus
- Playlist line 1502 (`UndercoverBossGlobal.us@UK`): language und→eng
- Playlist line 1526 (`VevoLatino.us@SD`): language und→spa
- Playlist line 1532 (`custom.vevoretro`): language und→eng
- Playlist line 1542 (`WildWestTV.us`): language und→eng
- Playlist line 1544 (`Wipeout Xtra Powered by Banijay`): language und→eng
- Playlist line 1548 (`custom.xite90sthrowback`): language und→eng
- Playlist line 1564 (`Muzyka1.ru@International`): language und→rus
- Playlist line 1566 (`MuzykaKino.ru@International`): language und→rus
- Playlist line 1568 (`RUBY.intl`): language und→rus
- Playlist line 3064 (`custom.hbo2`): language und→eng
- Playlist line 3066 (`custom.hbo2`): language und→eng
- Playlist line 3704 (`custom.xite90sthrowback`): language und→eng
