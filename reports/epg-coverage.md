# EPG Coverage & Mapping Report

Generated: **2026-12-28T11:02:34+00:00**

This report audits active unique channel identities in IPTV-Playlist.m3u only. A source mapping is not counted as usable current/future coverage unless it has a valid programme interval and valid non-empty multilingual title data within the generator's -6-hour/+7-day window; English titles rank first, then Bengali, then other valid languages.
The XMLTV guide is published at **epg/epg.xml**. The published guide uses the playlist's tvg-id as the XMLTV channel ID, not the upstream provider's source ID.

## Overall Coverage

- Active unique playlist channel IDs audited: **911**
- IDs with an EPG source mapping: **509/911 (55.9%)**
- IDs with usable current/future source schedules (nonblank multilingual titles (English preferred, then Bengali, then other valid languages)): **427/911 (46.9%)**
- IDs with no EPG source mapping: **402**

## Coverage by Playlist Group

| Group | Active IDs | Mapped IDs | Current/future | No mapping |
|---|---:|---:|---:|---:|
| Bangladesh | 62 | 5 | 2 | 57 |
| Documentaries | 61 | 49 | 38 | 12 |
| Indian Bangla | 37 | 28 | 24 | 9 |
| Indian Entertainment | 169 | 129 | 119 | 40 |
| Indian Movies | 76 | 53 | 45 | 23 |
| Indian Music | 68 | 53 | 48 | 15 |
| International | 156 | 61 | 44 | 95 |
| Kids | 58 | 38 | 32 | 20 |
| Pakistani | 15 | 6 | 2 | 9 |
| Religious | 48 | 10 | 9 | 38 |
| Sports | 161 | 77 | 64 | 84 |

## Source Status

- **NO_PROGRAMMES** — FreeEPG Global-Lite XMLTV (Bangladesh exact-ID discovery) — 355 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN1.xml.gz — 946 channel IDs; 699 IDs with usable current/future programmes; 90732 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN2.xml.gz — 54 channel IDs; 5 IDs with usable current/future programmes; 65 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN4.xml.gz — 557 channel IDs; 525 IDs with usable current/future programmes; 20481 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://www.free-epg.de/api/epg/pk.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **OK** — https://www.open-epg.com/files/pakistan.xml.gz — 14 channel IDs; 13 IDs with usable current/future programmes; 201 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-in.xml.gz — 1245 channel IDs; 1213 IDs with usable current/future programmes; 150126 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epg.lat/files/in.xml.gz — 946 channel IDs; 699 IDs with usable current/future programmes; 90732 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epg.lat/files/us.xml.gz — 4521 channel IDs; 4521 IDs with usable current/future programmes; 444418 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://www.free-epg.de/api/epg/in.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://www.free-epg.de/api/epg/us.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **OK** — https://www.open-epg.com/files/india.xml.gz — 1178 channel IDs; 823 IDs with usable current/future programmes; 58421 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-ar.xml.gz — 284 channel IDs; 283 IDs with usable current/future programmes; 41207 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-bg.xml.gz — 97 channel IDs; 94 IDs with usable current/future programmes; 8909 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-br.xml.gz — 519 channel IDs; 395 IDs with usable current/future programmes; 56406 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-ca.xml.gz — 2473 channel IDs; 2473 IDs with usable current/future programmes; 314444 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-cl.xml.gz — 308 channel IDs; 308 IDs with usable current/future programmes; 46300 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-co.xml.gz — 322 channel IDs; 321 IDs with usable current/future programmes; 47363 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-cz.xml.gz — 648 channel IDs; 606 IDs with usable current/future programmes; 78623 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://iptv-epg.org/files/epg-de.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Compressed file ended before the end-of-stream marker was reached
- **OK** — https://iptv-epg.org/files/epg-es.xml.gz — 669 channel IDs; 665 IDs with usable current/future programmes; 54714 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-fr.xml.gz — 875 channel IDs; 868 IDs with usable current/future programmes; 78678 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-hu.xml.gz — 204 channel IDs; 203 IDs with usable current/future programmes; 34650 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-it.xml.gz — 156 channel IDs; 156 IDs with usable current/future programmes; 26122 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-mx.xml.gz — 968 channel IDs; 963 IDs with usable current/future programmes; 110233 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-nl.xml.gz — 823 channel IDs; 823 IDs with usable current/future programmes; 88731 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pe.xml.gz — 302 channel IDs; 301 IDs with usable current/future programmes; 41785 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pl.xml.gz — 965 channel IDs; 960 IDs with usable current/future programmes; 156333 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pt.xml.gz — 216 channel IDs; 216 IDs with usable current/future programmes; 33699 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://iptv-epg.org/files/epg-ro.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; unclosed token: line 6508, column 90
- **FAILED** — https://iptv-epg.org/files/epg-ru.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Compressed file ended before the end-of-stream marker was reached
- **OK** — https://iptv-epg.org/files/epg-tr.xml.gz — 313 channel IDs; 308 IDs with usable current/future programmes; 36897 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://iptv-epg.org/files/epg-gb.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; HTTP Error 404: Not Found
- **OK** — https://iptv-epg.org/files/epg-at.xml.gz — 1002 channel IDs; 981 IDs with usable current/future programmes; 123146 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-au.xml.gz — 1535 channel IDs; 1516 IDs with usable current/future programmes; 186503 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-cr.xml.gz — 486 channel IDs; 483 IDs with usable current/future programmes; 43920 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pa.xml.gz — 604 channel IDs; 596 IDs with usable current/future programmes; 82760 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-sg.xml.gz — 178 channel IDs; 177 IDs with usable current/future programmes; 23455 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://free-epg.de/api/epg/at.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://free-epg.de/api/epg/cn.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://free-epg.de/api/epg/cr.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://free-epg.de/api/epg/pa.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://free-epg.de/api/epg/sa.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **FAILED** — https://free-epg.de/api/epg/ua.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Not a gzipped file (b'<?')
- **OK** — https://i.mjh.nz/SamsungTVPlus/in.xml — 204 channel IDs; 199 IDs with usable current/future programmes; 2034 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://i.mjh.nz/SamsungTVPlus/us.xml — 593 channel IDs; 592 IDs with usable current/future programmes; 5025 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://i.mjh.nz/SamsungTVPlus/gb.xml — 284 channel IDs; 281 IDs with usable current/future programmes; 2466 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/dishtv.xml — 649 channel IDs; 649 IDs with usable current/future programmes; 35488 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://m3u-edit.com/epg-source.php?file=india_tataplay.xml.gz — 717 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=IN1.xml.gz — 946 channel IDs; 699 IDs with usable current/future programmes; 65593 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=IN4.xml.gz — 557 channel IDs; 523 IDs with usable current/future programmes; 11184 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=BG1.xml.gz — 86 channel IDs; 69 IDs with usable current/future programmes; 4604 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=BEIN1.xml.gz — 80 channel IDs; 78 IDs with usable current/future programmes; 2705 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=FR1.xml.gz — 574 channel IDs; 308 IDs with usable current/future programmes; 21830 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=HU1.xml.gz — 193 channel IDs; 162 IDs with usable current/future programmes; 17402 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=ID1.xml.gz — 211 channel IDs; 184 IDs with usable current/future programmes; 12601 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=LT1.xml.gz — 89 channel IDs; 75 IDs with usable current/future programmes; 5765 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=PLEX1.xml.gz — 703 channel IDs; 703 IDs with usable current/future programmes; 54900 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://m3u-edit.com/epg-source.php?file=UA1.xml.gz — 1219 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=US2.xml.gz — 793 channel IDs; 777 IDs with usable current/future programmes; 42565 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://m3u-edit.com/epg-source.php?file=india_dishtv.in.xml — 394 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml — 758 channel IDs; 732 IDs with usable current/future programmes; 51681 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml — 1329 channel IDs; 1296 IDs with usable current/future programmes; 25953 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/yupptv.xml — 296 channel IDs; 4 IDs with usable current/future programmes; 94 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/zee5.xml — 108 channel IDs; 99 IDs with usable current/future programmes; 8832 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/slingtv.xml — 6 channel IDs; 1 IDs with usable current/future programmes; 23 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://avkb.short.gy/epg.xml.gz — 1437 channel IDs; 662 IDs with usable current/future programmes; 13203 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://avkb.short.gy/jioepg.xml.gz — 1215 channel IDs; 78 IDs with usable current/future programmes; 1404 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://avkb.short.gy/tsepg.xml.gz — 717 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_UK1.xml.gz — 487 channel IDs; 383 IDs with usable current/future programmes; 30192 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://www.open-epg.com/files/unitedkingdom.xml.gz — 780 channel IDs; 417 IDs with usable current/future programmes; 24659 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_US2.xml.gz — 793 channel IDs; 779 IDs with usable current/future programmes; 63390 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-us.xml.gz — 12572 channel IDs; 12204 IDs with usable current/future programmes; 960002 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_AE1.xml.gz — 912 channel IDs; 789 IDs with usable current/future programmes; 63804 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_AU1.xml.gz — 345 channel IDs; 277 IDs with usable current/future programmes; 45170 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CA2.xml.gz — 696 channel IDs; 695 IDs with usable current/future programmes; 68456 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CH1.xml.gz — 751 channel IDs; 723 IDs with usable current/future programmes; 62360 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CZ1.xml.gz — 1100 channel IDs; 740 IDs with usable current/future programmes; 60267 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz — 266 channel IDs; 249 IDs with usable current/future programmes; 21547 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_ES1.xml.gz — 256 channel IDs; 238 IDs with usable current/future programmes; 18307 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_FR1.xml.gz — 574 channel IDs; 308 IDs with usable current/future programmes; 33061 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_HK1.xml.gz — 143 channel IDs; 131 IDs with usable current/future programmes; 10067 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_HU1.xml.gz — 193 channel IDs; 162 IDs with usable current/future programmes; 17399 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IT1.xml.gz — 196 channel IDs; 146 IDs with usable current/future programmes; 15292 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_MY1.xml.gz — 163 channel IDs; 132 IDs with usable current/future programmes; 11243 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_MX1.xml.gz — 175 channel IDs; 159 IDs with usable current/future programmes; 12074 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_NL1.xml.gz — 159 channel IDs; 157 IDs with usable current/future programmes; 16096 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_PL1.xml.gz — 636 channel IDs; 588 IDs with usable current/future programmes; 88875 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_RO1.xml.gz — 370 channel IDs; 353 IDs with usable current/future programmes; 35061 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_SA2.xml.gz — 31 channel IDs; 31 IDs with usable current/future programmes; 4536 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_TR1.xml.gz — 178 channel IDs; 138 IDs with usable current/future programmes; 13543 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_BR1.xml.gz — 266 channel IDs; 237 IDs with usable current/future programmes; 10436 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_BR2.xml.gz — 97 channel IDs; 92 IDs with usable current/future programmes; 8457 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://hum.tv/schedule/ — 1 channel IDs; 1 IDs with usable current/future programmes; 21 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — RTV official daily schedule (Bangladesh) — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Could not obtain a current official RTV schedule over verified HTTPS (rtvbd.tv/schedule.php: HTTPError: Not Found; rtvonline.com: no daily schedule article link; rtvonline.com: no daily schedule article link; rtvonline.c
- **OK** — https://migrate.btvlive.gov.bd/channel/BTV — 1 channel IDs; 1 IDs with usable current/future programmes; 44 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — Maasranga official weekly grid (undated) — 1 channel IDs; 1 IDs with usable current/future programmes; 184 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — ARY Digital official weekly schedule (Pakistan) — 1 channel IDs; 1 IDs with usable current/future programmes; 29 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — M3U4U XMLTV (private Actions secret) — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; details suppressed for private source
- **NO_CHANNELS** — iptv-org/epg (targeted build-time guide) — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window

## Channels Requiring Attention

The table includes every active channel identity without usable current/future guide data, not only Indian channels. NO_GUIDE_HIT means no configured source could be matched; MAPPED_ID_ONLY means an identity was found but no usable schedule was available; MAPPED_NOT_CURRENTLY_FOUND means a retained mapping was not found in the currently configured feeds.

| Group | Channel | Playlist ID | EPG source ID | Status |
|---|---|---|---|---|
| Bangladesh | ATN Bangla UK | ATNBanglaUK.uk | ATNBanglaUK.uk@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Bangladesh | NTV Europe | NTVEurope.bd | NTVEurope.bd@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Bangladesh | RTV | RTV.bd | RTV.bd | MAPPED_NOT_CURRENTLY_FOUND |
| Bangladesh | Ananda TV | AnandaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Asian TV | AsianTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | ATN Bangla | ATNBangla.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ayna TV | AynaTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Bangla TV | BanglaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Banglar Kontho 24 | BanglarKontho24.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Bijoy TV | BijoyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Boishakhi TV | BoishakhiTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | BTV Chattogram | BTVChattogram.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 1 | Channel1.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 52 | Channel52.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 9 | Channel9.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel Europe | ChannelEurope.uk | - | NO_GUIDE_HIT |
| Bangladesh | Channel I | ChannelI.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel S | ChannelS.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Channel S UK | ChannelS.uk@679aa9 | - | NO_GUIDE_HIT |
| Bangladesh | Community TV | CommunityTV.us@SD | - | NO_GUIDE_HIT |
| Bangladesh | DBC News | DBCNews.bd | - | NO_GUIDE_HIT |
| Bangladesh | Deepto TV | DeeptoTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Desh Bangla TV | DeshBanglaTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Desh TV | DeshTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Deshe Bideshe | DesheBideshe.ca | - | NO_GUIDE_HIT |
| Bangladesh | Deshi TV | DeshiTV.ca@SD | - | NO_GUIDE_HIT |
| Bangladesh | Doyel TV | DoyelTV.ca@SD | - | NO_GUIDE_HIT |
| Bangladesh | DTV USA | DTVUSA.us@SD | - | NO_GUIDE_HIT |
| Bangladesh | Ekattor TV | EkattorTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ekhon TV | EkhonTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ekushey TV | EkusheyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | G Series Drama | GSeriesDrama.bd | - | NO_GUIDE_HIT |
| Bangladesh | G TV | GaziTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Global TV | GlobalTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Independent TV | IndependentTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | iON TV UK | IONTV.uk@SD | - | NO_GUIDE_HIT |
| Bangladesh | Jago News 24 | JagoNews24.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jalsha Bangla BD | JalshaBanglaBD.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jamuna TV | JamunaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jonmo Bhumi TV | JonmoBhumiTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Mohona TV | MohonaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Movie Bangla | MovieBangla.bd | - | NO_GUIDE_HIT |
| Bangladesh | Music Bangla | MusicBangla.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | My TV | MyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Nagorik HD | NagorikTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | News 21 Bangla | News21BanglaTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | News 24 | News24.bd | - | NO_GUIDE_HIT |
| Bangladesh | Nexus TV | NexusTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | NRB TV | NRBTV.ca | - | NO_GUIDE_HIT |
| Bangladesh | Probashi TV | ProbashiTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Rajdhani TV | RajdhaniTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | SA TV | SATV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Sangsad TV | SangsadTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Shikor TV Canada | custom.shikortvcanada | - | NO_GUIDE_HIT |
| Bangladesh | Somoy TV | SomoyNewsTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | SRK | SRK.bd | - | NO_GUIDE_HIT |
| Bangladesh | TBN 24 USA | bd.tbn.24.usa.bd | - | NO_GUIDE_HIT |
| Bangladesh | Thikana TV | ThikanaTV.us | - | NO_GUIDE_HIT |
| Bangladesh | Time Television | timetelevision.bd | - | NO_GUIDE_HIT |
| Bangladesh | Vision 24 | vision.24.bd | - | NO_GUIDE_HIT |
| Documentaries | 4K Travel | Travel.us | travel.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | CGTN Documentary | CGTNDocumentary.cn | cgtndocumentary.cn | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | DocuBox | DocuBox.nl@SD | DocuBox.nl@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Documentary+ USA | Documentary.us | Documentary+.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | House of Crime | HouseOfCrime.us | IN4600004HW | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | InFast | INFAST.nl | INBA4900004W9 | USBA300022JX | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | InWild | INWILD.nl | INBA4900007JX | jtv3389 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Love the Planet | LoveThePlanet.us | lovetheplanet.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Nature Time | NatureTime.us | IN2100014K1 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Wheel World | WheelWorld.us | IN460000250 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | World War TV | WorldWarTV.us | WorldWarTV.uk | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Adventure Earth | AdventureEarth.us | - | NO_GUIDE_HIT |
| Documentaries | Alone | Alone.us | - | NO_GUIDE_HIT |
| Documentaries | Autentic History | AutenticHistory.de | - | NO_GUIDE_HIT |
| Documentaries | Discover Pakistan | DiscoverPakistan.pk@SD | - | NO_GUIDE_HIT |
| Documentaries | Discovering China | DiscoveringChina.cn@SD | - | NO_GUIDE_HIT |
| Documentaries | Inside Crime | InsideCrime.us | - | NO_GUIDE_HIT |
| Documentaries | Mystery TV | MysteryTV.us | - | NO_GUIDE_HIT |
| Documentaries | Nat Geo TV | NatGeoTV.us | - | NO_GUIDE_HIT |
| Documentaries | PBS Arts | PBSArts.us | - | NO_GUIDE_HIT |
| Documentaries | TLC | custom.tlc | - | NO_GUIDE_HIT |
| Documentaries | Travel XP Bangla | custom.travelxp.bangla | - | NO_GUIDE_HIT |
| Documentaries | Wild Planet | WildPlanet.us | - | NO_GUIDE_HIT |
| Indian Bangla | Aakaash Aath | AakaashAath.in@SD | AakaashAath.in | ts129 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | Prime TV | custom.tentvprime | PrimeTV.in | 1695 | Prime.TV.in | jtv1695 | ts1278 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | Tara TV | TaraTV.in | 1612 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | ZB Cinema | ZBCinema.in | 3322 | jtv3322 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | B Prime Bangla | BPrimeBangla.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | Bangla Plus | BanglaPlus.in | - | NO_GUIDE_HIT |
| Indian Bangla | Jhankar TV | JhankarTV.ca | - | NO_GUIDE_HIT |
| Indian Bangla | JTV Bangla | JTVBangla.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | JTV Classic | custom.jtvclassic | - | NO_GUIDE_HIT |
| Indian Bangla | Orange Bangla TV | OrangeBanglaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | Sananda | SanandaTV.in | - | NO_GUIDE_HIT |
| Indian Bangla | Sananda TV | custom.sananda-tv | - | NO_GUIDE_HIT |
| Indian Bangla | SNB Cinema | SNBCinema.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Channel Y | ChannelY | 3535 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Comedy Tadka | ComedyTadka.intl | 6939 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | DD Uttarakhand | DDUttarakhand.in@SD | DDUttarakhand.in | ts1213 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Pear TV | PearTV.in@SD | LIVETV_LIVETVCHANNEL_PEARS_TV | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Pravasi Channel | PravasiChannel.in@SD | 7321 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Shemaroo Umang | ShemarooUmang.in@SD | ShemarooUmang.in | 143779 | SHEMAROO.UMANG.in | Shemaroo.Umang.in | jtv2078 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Suriyan TV | SuriyanTV.in@SD | ts1384 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | The Q India | TheQIndia.us@SD | The.Q.India.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Utsav Plus | ducktvPLUS.sk | ducktvPLUS.sk@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Zingabad | Zingabad.in@SD | 7258 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | And Picture | and_picture | - | NO_GUIDE_HIT |
| Indian Entertainment | Apna Punjab TV (Canada) | ApnaPunjabTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Apna Punjab TV (India) | ApnaPunjabTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Asianet Middle East | AsianetMiddleEast.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | City Channel | CityChannelHD.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | City Vision Kannur | CityVisionKannur.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Colors MENA | ColorsMENA.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Drishya TV | DrishyaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Drisya TV | DrisyaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Epic TV Digital | EpicTV.in@Digital | - | NO_GUIDE_HIT |
| Indian Entertainment | Flowers US | Flowers.us | - | NO_GUIDE_HIT |
| Indian Entertainment | Gaunda Punjab TV | GaundaPunjabTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | GTC Punjabi UK | GTCPunjabi.in@UK | - | NO_GUIDE_HIT |
| Indian Entertainment | GTC Punjabi US | GTCPunjabi.in@US | - | NO_GUIDE_HIT |
| Indian Entertainment | Indywood TV | IndywoodTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | K7 Keralam Channel | K7KeralamChannel.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Kairali Arabia | KairaliArabia.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Kasargod Vision | KasargodVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | KCM India | KCM.sg@India | - | NO_GUIDE_HIT |
| Indian Entertainment | KCN Kasargod | KCNKasargod.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Kerala Vision | KeralaVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Maha Punjabi | MahaPunjabi.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Malabar Channel Live | MalabarChannelLive.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Malabar Plus | MalabarPlus.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Malappuram Cable Vision | MalappuramCableVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Nattuvartha | Nattuvartha.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | New Vision | NewVisionHD.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Pardesi TV | PardesiTV.ca | - | NO_GUIDE_HIT |
| Indian Entertainment | Punjabi TV | PunjabiTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Q TV | QTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Rang Rangoli | RangRangoli.in | - | NO_GUIDE_HIT |
| Indian Entertainment | RK TV | RKTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | SADA TV | SADATV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Sony Entertainment | sony_entertainmaint_hd | - | NO_GUIDE_HIT |
| Indian Entertainment | South Vision | SouthVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | TamilVision-TV | TamilVisionTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | UTV Palakkad | UTVPalakkad.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Vii MEDIA | ViiMEDIA.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Wayanad Vision | WayanadVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Wayanad Vision Plus | WayanadVisionPlus.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Bollygold | Bollygold.in@HD | IN4000600Q | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Colour Blind | ColourBlind.intl | 6464 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Ekamra Cinema | EkamraCinema.in | Ekamra.Cinema.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Epic Bhojpuri Digital | EpicBhojpuriDigital.in | jtv3384 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Kalaignar Murasu | KalaignarMurasu.in | KalaignarMurasu.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Manoranjan Prime | ManoranjanPrime.in@SD | 154892 | 10000000075992492 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Thalaa TV | ThalaaTV.in@HD | 6601 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Tolly TV | TollyTV.in | 6613 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Asianet Cinema | AsianetCinema.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Baiscope TV | BaiscopeTV.in | - | NO_GUIDE_HIT |
| Indian Movies | Bollywood | BollywoodHD.in | - | NO_GUIDE_HIT |
| Indian Movies | Bollywood Classic | BollywoodClassic.in | - | NO_GUIDE_HIT |
| Indian Movies | CCTV Kunnamkulam | CCTVKunnamkulam.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Chhaya Chitram Telugu | ChhayaChitramTelugu.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines 2 | Goldmines2.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines Action | GoldminesAction.in | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines Movies 2 | goldmines.movies.2.in | - | NO_GUIDE_HIT |
| Indian Movies | Hindi Movie Classic 24 | new.hindi.movie.classic.24 | - | NO_GUIDE_HIT |
| Indian Movies | India Talkies | IndiaTalkies.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | K Cine | KCine.in | - | NO_GUIDE_HIT |
| Indian Movies | Maha Movie | MahaMovie.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Mango | Mango.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | MH One Movies | MHOneMovies.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | MNTV (Tamil) | MarutamTV.in | - | NO_GUIDE_HIT |
| Indian Movies | Movie Punjab | MoviePunjab.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Rana Cable Movie | custom.ranacables | - | NO_GUIDE_HIT |
| Indian Movies | Shubh Cinema TV | ShubhCinemaTV.in | - | NO_GUIDE_HIT |
| Indian Movies | Soneri Cinema | SoneriCinema.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Swantham | Swantham.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Tharun movies | 54 | - | NO_GUIDE_HIT |
| Indian Movies | Wayanad Vision Movies | WayanadVisionMovies.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Ekamra Musiq | EkamraMusiq.in | Ekamra.Musiq.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | Mastiii | Mastiii.in@SD | Mastiii.in | 143308 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | MH One Music | Mh1Music.in@SD | mh1.(Music).in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | One Paschima | OnePaschima.in@SD | One.Paschima.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | Wah Punjabi | WahPunjabi.in | 6373 | Wah.Punjabi.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | 7X Punjabi | 7XPunjabi.in | - | NO_GUIDE_HIT |
| Indian Music | Andy Haryana | AndyHaryana.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Deewana | DEEWANAHD.in | - | NO_GUIDE_HIT |
| Indian Music | DS9 Music | custom.ds9music | - | NO_GUIDE_HIT |
| Indian Music | Hindi Hits | HindiHits.in | - | NO_GUIDE_HIT |
| Indian Music | KC MUSIC | 190 | - | NO_GUIDE_HIT |
| Indian Music | NewStar | NewStar.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Oli TV | OliTV.in@SD | - | NO_GUIDE_HIT |
| Indian Music | PTC Punjabi Canada | PTCPunjabiCanada.ca | - | NO_GUIDE_HIT |
| Indian Music | PUBLIC TV Folk music | 859 | - | NO_GUIDE_HIT |
| Indian Music | Punjabi Music | PunjabiMusicHD.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Rv tv folk songs | 854 | - | NO_GUIDE_HIT |
| Indian Music | SGCN Music | custom.sgcnmusic | - | NO_GUIDE_HIT |
| Indian Music | SR MUSIC | 201 | - | NO_GUIDE_HIT |
| Indian Music | Vision Beats | VisionBeats.in@SD | - | NO_GUIDE_HIT |
| International | Al Jazeera | AlJazeera.qa | ts190 | jtv494 | MAPPED_NOT_CURRENTLY_FOUND |
| International | AXN Movies | AXNMovies.pt | axnmovies.pt | MAPPED_NOT_CURRENTLY_FOUND |
| International | FashionBox | FashionBox.nl@SD | FashionBox.nl@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | FILMBOX+ Emotion Bulgaria | FILMBOXPlusEmotion.pl | filmboxplusemotion.pl | MAPPED_NOT_CURRENTLY_FOUND |
| International | FILMBOX+ Festival | FILMBOXPlusFestival.pl | filmboxplusfestival.pl | MAPPED_NOT_CURRENTLY_FOUND |
| International | MN+ | MNPlus.mn@SD | 143548 | ts210 | jtv477 | MAPPED_NOT_CURRENTLY_FOUND |
| International | Muz-TV | MuzTV.ru@SD | MuzTV.ru@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | NOST | NOST.us@SD | NOST.us | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ocko Black | OckoBlack.cz@SD | OckoBlack.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ocko Expres | custom.ockoexpres | OckoExpres.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ocko Star | OckoStar.cz@SD | OckoStar.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | Qello Concerts by Stingray | QelloConcertsbyStingray.ca@SD | qelloconcertsbystingray.ca | MAPPED_NOT_CURRENTLY_FOUND |
| International | Starz West | Starz.us@West | Starz.us@West | MAPPED_NOT_CURRENTLY_FOUND |
| International | Stingray Today's Latin Pop | StingrayTodaysLatinPop.ca | USBD3500009Y3 | MAPPED_NOT_CURRENTLY_FOUND |
| International | TeleHit | TeleHit.mx@SD | telehit.mx | MAPPED_NOT_CURRENTLY_FOUND |
| International | Teleritmo | Teleritmo.us | TeleRitmo.us | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ócko | Ocko.cz | Ocko.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | 1Mus | 1Mus | - | NO_GUIDE_HIT |
| International | 30A Music | 30AMusic.us | - | NO_GUIDE_HIT |
| International | 4 Kurd | custom.4kurd | - | NO_GUIDE_HIT |
| International | 4 Music | 4Music.fr@SD | - | NO_GUIDE_HIT |
| International | Afra Film | custom.afra-film-ir-movie | - | NO_GUIDE_HIT |
| International | Afrobeats | Afrobeats.us | - | NO_GUIDE_HIT |
| International | AMC Presents | custom.amcpresents | - | NO_GUIDE_HIT |
| International | Artflix Movie Classics | ARTFLIXMovieClassics.us | - | NO_GUIDE_HIT |
| International | Atomic TV | AtomicTV.ro@SD | - | NO_GUIDE_HIT |
| International | Avang TV | AvangTV.us@SD | - | NO_GUIDE_HIT |
| International | Best Thriller TV | BestThrillerTV.intl | - | NO_GUIDE_HIT |
| International | BIZ Cinema | custom.bizcinema | - | NO_GUIDE_HIT |
| International | California Music Channel | CaliforniaMusicChannel.us@SD | - | NO_GUIDE_HIT |
| International | Cine Nanar | custom.cinenanar | - | NO_GUIDE_HIT |
| International | Cine Western (France) | custom.cinewesternfrance | - | NO_GUIDE_HIT |
| International | Cinema (Russia) | custom.cinemarussia | - | NO_GUIDE_HIT |
| International | CineWow | custom.cinewow | - | NO_GUIDE_HIT |
| International | Claro Musica TV | ClaroMusicaTV.co@SD | - | NO_GUIDE_HIT |
| International | Classique TV | ClassiqueTV.br | - | NO_GUIDE_HIT |
| International | CMC TV | custom.cmctv | - | NO_GUIDE_HIT |
| International | CMC-USA | CMCUSACountryMusicChannel.us@SD | - | NO_GUIDE_HIT |
| International | Cowboy Movie Channel | custom.cowboymoviechannel | - | NO_GUIDE_HIT |
| International | Cumbia Mix | CumbiaMix.ar@HD | - | NO_GUIDE_HIT |
| International | Dance TV | DanceTV.us | - | NO_GUIDE_HIT |
| International | DW News | DWNews.de | - | NO_GUIDE_HIT |
| International | FashionTV Paris L'Original | FashionTVParisLOriginal.fr@SD | - | NO_GUIDE_HIT |
| International | FashionTV Secrets | FashionTVSecrets.fr@HD | - | NO_GUIDE_HIT |
| International | First Music Channel | FirstMusicChannel.by@SD | - | NO_GUIDE_HIT |
| International | FON Music | FONMusic.us | - | NO_GUIDE_HIT |
| International | Global Fashion Channel | GlobalFashionChannel.us@SD | - | NO_GUIDE_HIT |
| International | Grand Cinema | GrandCinema.tr@SD | - | NO_GUIDE_HIT |
| International | Hollywood | custom.hollywoodhd | - | NO_GUIDE_HIT |
| International | Horror TV | HorrorTV.intl | - | NO_GUIDE_HIT |
| International | Impact TV Dance | ImpactTVDance.ro@SD | - | NO_GUIDE_HIT |
| International | Impact TV Manele | ImpactTVManele.ro@SD | - | NO_GUIDE_HIT |
| International | Kiss Kiss Italia TV | ATV | - | NO_GUIDE_HIT |
| International | M1 | M1.ua@SD | - | NO_GUIDE_HIT |
| International | M2 | M2.ua@SD | - | NO_GUIDE_HIT |
| International | M20 Music | M20Music.us | - | NO_GUIDE_HIT |
| International | Madras FM TV | MadrasFMTV.gp@SD | - | NO_GUIDE_HIT |
| International | Mas23 TV | Mas23TV.pa@SD | - | NO_GUIDE_HIT |
| International | Med Muzik | MedMuzik.tr@SD | - | NO_GUIDE_HIT |
| International | Metaleitor TV | MetaleitorTV.us@SD | - | NO_GUIDE_HIT |
| International | Mi Musica Salsa | MiMusicaSalsa.us@SD | - | NO_GUIDE_HIT |
| International | Movie Dome Family | MovieDomeFamily.us | - | NO_GUIDE_HIT |
| International | Movies Action | MoviesAction.sa | - | NO_GUIDE_HIT |
| International | Movies Thriller | MoviesThriller.sa@SD | - | NO_GUIDE_HIT |
| International | Music Information Channel | MusicInformationChannel.id@SD | - | NO_GUIDE_HIT |
| International | Music Reload | custom.musicreload | - | NO_GUIDE_HIT |
| International | Music Time | custom.musictime | - | NO_GUIDE_HIT |
| International | Muz TV Uzbekistan | MuzTVUzbekistan.uz@SD | - | NO_GUIDE_HIT |
| International | My Cinema | My Cinema | - | NO_GUIDE_HIT |
| International | Navahang TV | NavahangTV.fi@SD | - | NO_GUIDE_HIT |
| International | Number 1 Dance | Number1Dance.tr@SD | - | NO_GUIDE_HIT |
| International | Oxygen Music | OxygenMusic.us | - | NO_GUIDE_HIT |
| International | P2M TV | P2MTV.fr@SD | - | NO_GUIDE_HIT |
| International | Persiana Folk | PersianaFolk.fr@HD | - | NO_GUIDE_HIT |
| International | Persiana Kore | PersianaKore.ir | - | NO_GUIDE_HIT |
| International | Persiana Nostalgia | PersianaNostalgia.fr@SD | - | NO_GUIDE_HIT |
| International | Persiana Vibe | PersianaVibe.fr@HD | - | NO_GUIDE_HIT |
| International | PMC Royale | PMCRoyale.ae | - | NO_GUIDE_HIT |
| International | Power Love | PowerLove.tr@SD | - | NO_GUIDE_HIT |
| International | Power Türk Akustik | PowerTurkAkustik.tr@SD | - | NO_GUIDE_HIT |
| International | Power Türk Taptaze | PowerTurkTaptaze.tr@SD | - | NO_GUIDE_HIT |
| International | Qmusic | custom.qmusic | - | NO_GUIDE_HIT |
| International | Radio Bruno TV | custom.radiobrunotv | - | NO_GUIDE_HIT |
| International | RDS Social TV | RDSSocialTV.it | - | NO_GUIDE_HIT |
| International | Rouge TV | RougeTV.ch@SD | - | NO_GUIDE_HIT |
| International | RumbaMix TV | RumbaMixTV.pe@SD | - | NO_GUIDE_HIT |
| International | Shanson TV | ShansonTV.ru | - | NO_GUIDE_HIT |
| International | Sky Folk TV | SkyFolkTV.mk@SD | - | NO_GUIDE_HIT |
| International | Sony Movies | SonyMovies.in | - | NO_GUIDE_HIT |
| International | Sony Movies Latin America | SonyMoviesLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| International | Star Action | StarzEncoreAction.intl | - | NO_GUIDE_HIT |
| International | Supermusica TV | SupermusicaTV.co@SD | - | NO_GUIDE_HIT |
| International | Tele7music | Tele7music.us | - | NO_GUIDE_HIT |
| International | Time Television | TimeTelevision.us | - | NO_GUIDE_HIT |
| International | Totalmusic | Totalmusic.uk | - | NO_GUIDE_HIT |
| International | Totalmusic 80s | Totalmusic80s.uk@HD | - | NO_GUIDE_HIT |
| International | TVS Music Network | TVSMusicNetwork.us@SD | - | NO_GUIDE_HIT |
| International | Universal Cinema | UniversalCinema.us@SD | - | NO_GUIDE_HIT |
| International | Urban Action | UrbanAction.us | - | NO_GUIDE_HIT |
| International | Urban Mix | UrbanMix.latin | - | NO_GUIDE_HIT |
| International | Urbano TV | UrbanoTV.cr@SD | - | NO_GUIDE_HIT |
| International | V Classic TV | VClassicTV.cl@SD | - | NO_GUIDE_HIT |
| International | V2 Beat | custom.v2beat | - | NO_GUIDE_HIT |
| International | Vevo Hip Hop & R&B | GBBD2300001C0 | - | NO_GUIDE_HIT |
| International | Viasat Kino (Romania) | custom.viasatkinoromania | - | NO_GUIDE_HIT |
| International | Video Mix TV | VideoMixTV.us@SD | - | NO_GUIDE_HIT |
| International | VM Latino | VMLatino.cr@SD | - | NO_GUIDE_HIT |
| International | Warner Channel Mexico | WarnerChannel.us@Mexico | - | NO_GUIDE_HIT |
| International | Матур ТВ | custom.maturtv | - | NO_GUIDE_HIT |
| International | Музыка Кино International | MuzykaKino.ru@International | - | NO_GUIDE_HIT |
| International | Первый Музыкальный RU BY | RUBY.intl | - | NO_GUIDE_HIT |
| International | Первый Музыкальный Канал Россия | custom.firstmusicchannelruhd | - | NO_GUIDE_HIT |
| Kids | Duck TV | DuckTV.us | DUCKTV.us | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Gulli Girl | GulliGirl.ru@SD | GulliGirl.ru | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Minimax (Pakistan) | Minimax.pk@SD | Minimax.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Minimax CEE | MinimaxCEE.cz@SD | MinimaxCEE.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Tooncast | Tooncast.us | tooncast.us | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Zoo Moo | ZooMoo.sg | USBC2400019EF | ZooMoo.us2 | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | ADN TV+ | ADNTVPlus.fr | - | NO_GUIDE_HIT |
| Kids | Afarin TV | AfarinTV.iq | - | NO_GUIDE_HIT |
| Kids | Cartoonito Latin America | custom.cartoonitolatinamerica | - | NO_GUIDE_HIT |
| Kids | Clan (RTVE) | custom.clanrtve | - | NO_GUIDE_HIT |
| Kids | Discovery Kids Brazil | custom.discoverykidsbrazil | - | NO_GUIDE_HIT |
| Kids | Discovery Kids Latin America | DiscoveryKidsLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Kids | Disney Jr | DisneyJr.us | - | NO_GUIDE_HIT |
| Kids | EBS Kids | EBSKids.kr@SD | - | NO_GUIDE_HIT |
| Kids | Lego Channel | LegoChannel.us@SD | - | NO_GUIDE_HIT |
| Kids | MBC 3 USA | MBC3USA.us@SD | - | NO_GUIDE_HIT |
| Kids | Moonbug Kids | MoonbugKids.uk | - | NO_GUIDE_HIT |
| Kids | Nick Jr CEE | custom.nickjrcee | - | NO_GUIDE_HIT |
| Kids | Nickelodeon Arabia | custom.nickelodeonarabia | - | NO_GUIDE_HIT |
| Kids | Nickelodeon Latin America | custom.nickelodeonlatinamerica | - | NO_GUIDE_HIT |
| Kids | Nicktoons CEE | custom.nicktoonscee | - | NO_GUIDE_HIT |
| Kids | Powerkids Kartoon Channel | PowerkidsKartoonChannel.us | - | NO_GUIDE_HIT |
| Kids | RiC today | RiCtoday.de@HD | - | NO_GUIDE_HIT |
| Kids | Spacetoon Arabic | SpacetoonArabic.ae@SD | - | NO_GUIDE_HIT |
| Kids | Super Simple Songs | SuperSimpleSongs.us@SD | - | NO_GUIDE_HIT |
| Kids | Toon Goggles Junior | ToonGogglesJunior.us | - | NO_GUIDE_HIT |
| Pakistani | A Plus | APlus.pk | aplus.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Pakistani | HUM Sitaray | HUMSitaray.pk | humsitaray.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Pakistani | KTN TV | custom.ktntv | KTN.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Pakistani | PTV Home | PTVHome.pk@SD | PTVHome.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Pakistani | 8XM | 8XM.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | AVT Khyber | AVTKhyber.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Bol Entertainment | BolEntertainment.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Falak TV | FalakTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Jalwa TV | JalwaTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Joo Music | JooMusic.pk | - | NO_GUIDE_HIT |
| Pakistani | See TV | SeeTV.pk | - | NO_GUIDE_HIT |
| Pakistani | Tag TV | TagTV.pk | - | NO_GUIDE_HIT |
| Pakistani | Waseb TV | WasebTV.pk | - | NO_GUIDE_HIT |
| Religious | ARY QTV | aryqtv.pk | aryqtv.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Religious | Ahlulbayt TV | AhlulbaytTV.uk | - | NO_GUIDE_HIT |
| Religious | Al Istiqama | AlistiqamaTV.om | - | NO_GUIDE_HIT |
| Religious | Al Quran Al Kareem TV | AlQuranAlKareemTV.sa | - | NO_GUIDE_HIT |
| Religious | Al Sunnah Al Nabawiyah | custom.alsunnahalnabawiyah | - | NO_GUIDE_HIT |
| Religious | Al Wafa Tarim TV | AlWafaTarim.ye | - | NO_GUIDE_HIT |
| Religious | Al-Ataba Al-Alawiya Quran TV | custom.alatabaalalawiyaqurantv | - | NO_GUIDE_HIT |
| Religious | Al-Zahra TV Turkic | AlZahraTVTurkic.sa | - | NO_GUIDE_HIT |
| Religious | Amozhgary TV | AmozhgaryTV.iq | - | NO_GUIDE_HIT |
| Religious | Azan TV | custom.azantv | - | NO_GUIDE_HIT |
| Religious | Bahrain Quran | BahrainQuran.bh@SD | - | NO_GUIDE_HIT |
| Religious | Eslah TV | EslahTV.af | - | NO_GUIDE_HIT |
| Religious | FGN Channel | FGNChannel.in | - | NO_GUIDE_HIT |
| Religious | Hadi TV 1 | HadiTV1.pk | - | NO_GUIDE_HIT |
| Religious | Huda TV | HudaTV.eg | - | NO_GUIDE_HIT |
| Religious | Hyder TV | HyderTV.ca@SD | - | NO_GUIDE_HIT |
| Religious | iPlus TV | iPlusTV.in | - | NO_GUIDE_HIT |
| Religious | Iqraa TV | IqraaTV | - | NO_GUIDE_HIT |
| Religious | Islam Channel Bangla | custom.islamchannelbangla | - | NO_GUIDE_HIT |
| Religious | Islamic TV | IslamicTV.bd | - | NO_GUIDE_HIT |
| Religious | Madani Channel Bangla | MadaniChannelBangla.bd@SD | - | NO_GUIDE_HIT |
| Religious | Madani TV | MadaniTV.sa | - | NO_GUIDE_HIT |
| Religious | Makkah Live | MakkahLive.sa | - | NO_GUIDE_HIT |
| Religious | Makkah TV | MakkahTV.sa | - | NO_GUIDE_HIT |
| Religious | Medina Live | MedinaLive.bd | - | NO_GUIDE_HIT |
| Religious | Muslim Network TV | MuslimNetworkTV.us | - | NO_GUIDE_HIT |
| Religious | Paighan TV | PaighanTV.pk@SD | - | NO_GUIDE_HIT |
| Religious | Peace TV Bangla | PeaceTVBangla.ae | - | NO_GUIDE_HIT |
| Religious | Peace TV English | PeaceTVEnglish.ae | - | NO_GUIDE_HIT |
| Religious | Peace TV Urdu | PeaceTVUrdu.ae | - | NO_GUIDE_HIT |
| Religious | Qatar Quran TV | QatarQuranTV.qa | - | NO_GUIDE_HIT |
| Religious | Quran | custom.quran | - | NO_GUIDE_HIT |
| Religious | Quran TV | QuranTV.iq | - | NO_GUIDE_HIT |
| Religious | Salam Bangla | SalamBangla.in | - | NO_GUIDE_HIT |
| Religious | Saudi Quran | saudi_quran | - | NO_GUIDE_HIT |
| Religious | Saudi Sunnah | saudi_sunnah | - | NO_GUIDE_HIT |
| Religious | Sharjah Radio Quran | SharjahRadioQuran.ae | - | NO_GUIDE_HIT |
| Religious | The Islamic Network (TIN TV) | TheIslamicNetwork.us | - | NO_GUIDE_HIT |
| Religious | Velayat TV | VelayatTV.ir | - | NO_GUIDE_HIT |
| Sports | Arena4 | Arena4.hu@SD | arena4.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | CCTV-5+ | CCTV5Plus.cn | 545936 | 545937 | 589939 | 589940 | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Chrono | Chrono.intl | 6592 | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Claro Sports | ClaroSports.mx@SD | clarosports.mx | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | CT Sport | CTSport.cz@SD | CTSport.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Fast&FunBox | FastFunBox.nl@SD | FastFunBox.nl@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | FightBox | FightBox.nl@HD | fightbox.nl | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Game+ | GamePlus.ca@SD | GAMEPLUS.ca | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | L'Equipe | custom.lequipe | L'Equipe.fr | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | PTV Sports | PTVSports.pk@SD | PTVSports.pk | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Sport (Slovakia) | Sport.sk@SD | Sport.sk@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | viju+ Sport | vijuPlusSport.ru@SD | vijuPlusSport.ru@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Win Sports | WinSports.co@SD | winsports.co | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | 2TV Sport | custom.2tvsport | - | NO_GUIDE_HIT |
| Sports | 30A Golf Kingdom | custom.30agolfkingdom | - | NO_GUIDE_HIT |
| Sports | ACE TV Sports | custom.acetv.sports | - | NO_GUIDE_HIT |
| Sports | Al Iraqia Sport | AlIraqiaSport.sports | - | NO_GUIDE_HIT |
| Sports | AntenaPlay Events | AntenaPlayEvents.ro@SD | - | NO_GUIDE_HIT |
| Sports | AS3 Sport TV | AS3SportTV.ve@SD | - | NO_GUIDE_HIT |
| Sports | Astrakhan RU Sport | custom.astrakhanrusport | - | NO_GUIDE_HIT |
| Sports | AYM Sports | M-Sports | - | NO_GUIDE_HIT |
| Sports | Bahrain Sports 1 | BahrainSports1.bh | - | NO_GUIDE_HIT |
| Sports | Bahrain Sports 2 | BahrainSports2.bh@SD | - | NO_GUIDE_HIT |
| Sports | BEIN SPORTS 4 | custom.beinsports4 | - | NO_GUIDE_HIT |
| Sports | BEIN SPORTS 5 | custom.beinsports5 | - | NO_GUIDE_HIT |
| Sports | beIN SPORTS 6 | beINSports6.qa | - | NO_GUIDE_HIT |
| Sports | beIN Sports 7 | BeINSPORTS7 | - | NO_GUIDE_HIT |
| Sports | Bicolor+ Premium | BicolorPlusPremium.pe@SD | - | NO_GUIDE_HIT |
| Sports | Cricbuzz | custom.cricbuzz | - | NO_GUIDE_HIT |
| Sports | DIRECTV Sports | custom.directvsports | - | NO_GUIDE_HIT |
| Sports | ESPN 7 | custom.espn7 | - | NO_GUIDE_HIT |
| Sports | Euro Sport 2 Czechia | Eurosport2.fr@Czechia | - | NO_GUIDE_HIT |
| Sports | Euro Sport 2 Hungary | Eurosport2.fr@Hungary | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 | custom.eurosport1 | - | NO_GUIDE_HIT |
| Sports | Eurosport Czechia | Eurosport4KCzechia.cz@UHD | - | NO_GUIDE_HIT |
| Sports | Five Stars Sports | five.stars.sports.com@five.stars.sports | - | NO_GUIDE_HIT |
| Sports | FloHockey | custom.flohockey | - | NO_GUIDE_HIT |
| Sports | FloRacing | custom.floracing | - | NO_GUIDE_HIT |
| Sports | Fox Sports 501 | Fox.501.uk | - | NO_GUIDE_HIT |
| Sports | Futbol | Futbol.tj@SD | - | NO_GUIDE_HIT |
| Sports | FUTV | FUTV.sports | - | NO_GUIDE_HIT |
| Sports | Goal TV | GoalTV.in | - | NO_GUIDE_HIT |
| Sports | HOOP TV | HOOP TV | - | NO_GUIDE_HIT |
| Sports | InTrouble | InTrouble.nl@SD | - | NO_GUIDE_HIT |
| Sports | Kabaddi 24x7 | Kabaddi24x7.in@SD | - | NO_GUIDE_HIT |
| Sports | L1 Max | L1Max.pe@SD | - | NO_GUIDE_HIT |
| Sports | M Sports | MSports.pk@SD | - | NO_GUIDE_HIT |
| Sports | MadeinBO TV | MadeinBOTV.it@SD | - | NO_GUIDE_HIT |
| Sports | Major League Cricket | major.league.cricket.com | - | NO_GUIDE_HIT |
| Sports | MMA TV | MMA TV | - | NO_GUIDE_HIT |
| Sports | MNB Sport | MNBSport.mn@SD | - | NO_GUIDE_HIT |
| Sports | MRTV Sports | MRTVSports.mm@SD | - | NO_GUIDE_HIT |
| Sports | MTRSPT1 | custom.mtrspt | - | NO_GUIDE_HIT |
| Sports | MVMT Culture | MVMT Culture | - | NO_GUIDE_HIT |
| Sports | NBA AntenaPlay | NBAAntenaPlay.intl | - | NO_GUIDE_HIT |
| Sports | NBC Sports | custom.nbcsports | - | NO_GUIDE_HIT |
| Sports | Oman Sports TV | OmanSportsTV.om | - | NO_GUIDE_HIT |
| Sports | ON Sports | ONSports.vn@HD | - | NO_GUIDE_HIT |
| Sports | ON Sports+ | ONSportsPlus.vn@SD | - | NO_GUIDE_HIT |
| Sports | Prima Sport Czechia | PrimaSportCzechia.cz@SD | - | NO_GUIDE_HIT |
| Sports | RACER International | RACERInternational.pl@FAST | - | NO_GUIDE_HIT |
| Sports | RACING | Hagerty | racing.hagerty.com | - | NO_GUIDE_HIT |
| Sports | Rally TV | custom.rallytv | - | NO_GUIDE_HIT |
| Sports | Realitatea Sportiva | RealitateaSportiva.ro@SD | - | NO_GUIDE_HIT |
| Sports | Red Bull TV UK | custom.redbulltv | - | NO_GUIDE_HIT |
| Sports | RS Sports 2 | RSSports2.sports | - | NO_GUIDE_HIT |
| Sports | Setanta Sport | SetantaSports.intl | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Moldova | custom.setantasportmoldova | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Premium UA | custom.setantasportpremiumua | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Qazaqstan | custom.setantasportqazaqstan | - | NO_GUIDE_HIT |
| Sports | Setanta Sports | custom.setantasports | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 1 | custom.setantasports1 | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 2 | custom.setantasports2 | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 3 | custom.setantasports3 | - | NO_GUIDE_HIT |
| Sports | SKY SPORTS | skysports1.nz | - | NO_GUIDE_HIT |
| Sports | Solo Calcio Italia | SiSoloCalcio.it | - | NO_GUIDE_HIT |
| Sports | Speed Sports 1 | SpeedSports1.racing | - | NO_GUIDE_HIT |
| Sports | Sport TV | custom.sporttv | - | NO_GUIDE_HIT |
| Sports | Sport5 | custom.sport5 | - | NO_GUIDE_HIT |
| Sports | Sportdigital | custom.sportdigital | - | NO_GUIDE_HIT |
| Sports | Sportivnyy | Sportivnyy.ru@SD | - | NO_GUIDE_HIT |
| Sports | SportOutdoor tv | SportOutdoorTV.it | - | NO_GUIDE_HIT |
| Sports | Sports First TV | SportsFirstTV.us | - | NO_GUIDE_HIT |
| Sports | T Sports | TSports.bd | - | NO_GUIDE_HIT |
| Sports | T Sports 7 | TSports7.th@SD | - | NO_GUIDE_HIT |
| Sports | Ten Cricket | custom.tencricket | - | NO_GUIDE_HIT |
| Sports | Ten Sports | TenSports.pk | - | NO_GUIDE_HIT |
| Sports | TR Sport | TRSport.it@SD | - | NO_GUIDE_HIT |
| Sports | Trace Sports Stars | custom.tracesportsstars | - | NO_GUIDE_HIT |
| Sports | TVRI Sport | custom.tvrisport | - | NO_GUIDE_HIT |
| Sports | TVS Sports | TVSSports.us@SD | - | NO_GUIDE_HIT |
| Sports | TYC Sports | custom.tycsports | - | NO_GUIDE_HIT |
| Sports | Türkmenistan Sport | TurkmenistanSport.tm@SD | - | NO_GUIDE_HIT |
| Sports | USA ACCN | custom.usaaccn | - | NO_GUIDE_HIT |
| Sports | W-Sport | WSport.za | - | NO_GUIDE_HIT |
| Sports | X SPORT | custom.xsport | - | NO_GUIDE_HIT |
| Sports | Xtrem Sports | XtremSports.es@SD | - | NO_GUIDE_HIT |

## Published Guide Validation

- XMLTV channel IDs published: **509**
- Active playlist IDs present in the published guide: **509/911 (55.9%)**
- Active playlist IDs with usable current/future programmes: **436/911 (47.9%)**
- Active playlist IDs with usable programmes anywhere in the guide window (-6h/+7d): **436/911 (47.9%)**
- Mapped playlist IDs present in the guide: **509/509 (100.0%)**
- Mapped playlist IDs with usable current/future programmes: **436/509 (85.7%)**
- Mapped playlist IDs with usable programmes anywhere in the guide window: **436/509 (85.7%)**
- Eligible programme rows published in the guide window: **52420**
- Mapped playlist IDs missing from the published XMLTV channel list: **0**
- Missing mapped playlist IDs: none
- Published mapped IDs without usable current/future programmes: **73**
- IDs without usable current/future programmes: ATNBanglaUK.uk, AamarBangla.in, AaryaaTV.in, AlJazeera.qa, Bollygold.in@HD, CTSport.cz@SD, Chrono.intl, ColourBlind.intl, ComedyTadka.intl, DocuBox.nl@SD, EkamraCinema.in, EkamraMusiq.in, EpicBhojpuriDigital.in, FashionBox.nl@SD, FastFunBox.nl@SD, GamePlus.ca@SD, GangaurTV.in@SD, GulliGirl.ru@SD, HouseOfCrime.us, INFAST.nl, INWILD.nl, KTVBangla.in@SD, Kadak, KalaignarMurasu.in, LoveThePlanet.us, MNPlus.mn@SD, ManoranjanPrime.in@SD, Mastiii.in@SD, Minimax.pk@SD, MinimaxCEE.cz@SD, MuzTV.ru@SD, NTCTV.in@SD, NTVEurope.bd, NatureTime.us, Ocko.cz, OckoBlack.cz@SD, OckoStar.cz@SD, OnePaschima.in@SD, Only.Music.in, PTVHome.pk@SD, PearTV.in@SD, PravasiChannel.in@SD, PunjabPlus.in@SD, RTV.bd, SangeetMarathi.in@SD, ShemarooUmang.in@SD, SonarBangla.in@SD, Spondon.in@SD, Sport.sk@SD, Starz.us@West, StingrayTodaySKPOP.us, StingrayTodaysLatinPop.ca, SuriyaTV.in, SuriyanTV.in@SD, TaraTV.in, ThalaaTV.in@HD, TheQIndia.us@SD, TollyTV.in, Tooncast.us, Travel.us (and 13 more)

## Source / Published Schedule Reconciliation

- IDs with usable current/future source schedule data: **427/911 (46.9%)**
- IDs with usable current/future schedules in published XMLTV at report time: **436/911 (47.9%)**
- IDs with usable programmes in the published guide's common -6h/+7d window: **436/911 (47.9%)**
- Current/future source IDs without any usable published programme in that common window: **15**
- Source-scheduled IDs without a usable published programme in the common window: Amar Bangla (`AamarBangla.in`), Aaryaa TV (`AaryaaTV.in`), Gangaur TV (`GangaurTV.in@SD`), KTV Bangla (`KTVBangla.in@SD`), Kadak (`Kadak`), NTC TV (`NTCTV.in@SD`), Only Music (`Only.Music.in`), Punjab Plus (`PunjabPlus.in@SD`), Sangeet Marathi (`SangeetMarathi.in@SD`), Sonar Bangla (`SonarBangla.in@SD`), Spondon (`Spondon.in@SD`), Stingray Today's KPOP (`StingrayTodaySKPOP.us`), Suriya TV (`SuriyaTV.in`), Ultimate TV (`UltimateTV.in@SD`), 24 Hour Free Movies (`custom.24hourfreemovies`)
- IDs with an in-window published programme but no current/future source match at the later scan: **24**
- In-window published IDs not counted source-current/future: A Plus (`APlus.pk`), AXN Movies (`AXNMovies.pt`), Aakaash Aath (`AakaashAath.in@SD`), Arena4 (`Arena4.hu@SD`), CCTV-5+ (`CCTV5Plus.cn`), CGTN Documentary (`CGTNDocumentary.cn`), Channel Y (`ChannelY`), Claro Sports (`ClaroSports.mx@SD`), DD Uttarakhand (`DDUttarakhand.in@SD`), Documentary+ USA (`Documentary.us`), Duck TV (`DuckTV.us`), FILMBOX+ Emotion Bulgaria (`FILMBOXPlusEmotion.pl`), FILMBOX+ Festival (`FILMBOXPlusFestival.pl`), FightBox (`FightBox.nl@HD`), HUM Sitaray (`HUMSitaray.pk`), MH One Music (`Mh1Music.in@SD`), NOST (`NOST.us@SD`), PTV Sports (`PTVSports.pk@SD`), Qello Concerts by Stingray (`QelloConcertsbyStingray.ca@SD`), TeleHit (`TeleHit.mx@SD`), Teleritmo (`Teleritmo.us`), Win Sports (`WinSports.co@SD`), ARY QTV (`aryqtv.pk`), Prime TV (`custom.tentvprime`)
- Source-current/future IDs whose published programme is no longer current by report time: **15**
- Source-current/future IDs no longer current in the published guide: Amar Bangla (`AamarBangla.in`), Aaryaa TV (`AaryaaTV.in`), Gangaur TV (`GangaurTV.in@SD`), KTV Bangla (`KTVBangla.in@SD`), Kadak (`Kadak`), NTC TV (`NTCTV.in@SD`), Only Music (`Only.Music.in`), Punjab Plus (`PunjabPlus.in@SD`), Sangeet Marathi (`SangeetMarathi.in@SD`), Sonar Bangla (`SonarBangla.in@SD`), Spondon (`Spondon.in@SD`), Stingray Today's KPOP (`StingrayTodaySKPOP.us`), Suriya TV (`SuriyaTV.in`), Ultimate TV (`UltimateTV.in@SD`), 24 Hour Free Movies (`custom.24hourfreemovies`)
- Published current/future IDs not counted source-current/future: **24**
- Published current/future IDs not counted source-current/future: A Plus (`APlus.pk`), AXN Movies (`AXNMovies.pt`), Aakaash Aath (`AakaashAath.in@SD`), Arena4 (`Arena4.hu@SD`), CCTV-5+ (`CCTV5Plus.cn`), CGTN Documentary (`CGTNDocumentary.cn`), Channel Y (`ChannelY`), Claro Sports (`ClaroSports.mx@SD`), DD Uttarakhand (`DDUttarakhand.in@SD`), Documentary+ USA (`Documentary.us`), Duck TV (`DuckTV.us`), FILMBOX+ Emotion Bulgaria (`FILMBOXPlusEmotion.pl`), FILMBOX+ Festival (`FILMBOXPlusFestival.pl`), FightBox (`FightBox.nl@HD`), HUM Sitaray (`HUMSitaray.pk`), MH One Music (`Mh1Music.in@SD`), NOST (`NOST.us@SD`), PTV Sports (`PTVSports.pk@SD`), Qello Concerts by Stingray (`QelloConcertsbyStingray.ca@SD`), TeleHit (`TeleHit.mx@SD`), Teleritmo (`Teleritmo.us`), Win Sports (`WinSports.co@SD`), ARY QTV (`aryqtv.pk`), Prime TV (`custom.tentvprime`)


## Playlist EPG Headers

| Playlist | Header status |
|---|---|
| IPTV-Playlist.m3u | OK |

## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **67819ed64e05eb40e565ff612f944bd860327ab81da19c1ee733f5bfeeae9af0**

