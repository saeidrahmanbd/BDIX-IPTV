# EPG Coverage & Mapping Report

Generated: **2026-12-03T13:10:43+00:00**

This report audits active unique channel identities across the two maintained playlists configured in the automated EPG pipeline. A source mapping is not counted as usable current/future coverage unless it has a valid programme interval and valid non-empty multilingual title data within the generator's -6-hour/+7-day window; English titles rank first, then Bengali, then other valid languages.
The XMLTV guide is published at **epg/epg.xml**. The published guide uses the playlist's tvg-id as the XMLTV channel ID, not the upstream provider's source ID.

## Overall Coverage

- Active unique playlist channel IDs audited: **2674**
- IDs with an EPG source mapping: **1026/2674 (38.4%)**
- IDs with usable current/future source schedules (nonblank multilingual titles (English preferred, then Bengali, then other valid languages)): **871/2674 (32.6%)**
- IDs with no EPG source mapping: **1648**

## Coverage by Playlist Group

| Group | Active IDs | Mapped IDs | Current/future | No mapping |
|---|---:|---:|---:|---:|
| Adult | 392 | 14 | 14 | 378 |
| Argentina | 10 | 0 | 0 | 10 |
| Australia | 5 | 3 | 3 | 2 |
| Austria | 7 | 0 | 0 | 7 |
| Bangladesh | 77 | 5 | 4 | 72 |
| Brazil | 13 | 9 | 8 | 4 |
| Bulgaria | 21 | 6 | 4 | 15 |
| Canada | 30 | 19 | 15 | 11 |
| Chile | 11 | 0 | 0 | 11 |
| China | 7 | 3 | 3 | 4 |
| Colombia | 7 | 0 | 0 | 7 |
| Costa Rica | 9 | 0 | 0 | 9 |
| Czech Republic | 21 | 12 | 11 | 9 |
| Documentaries | 57 | 43 | 34 | 14 |
| Documentary & Wildlife | 97 | 57 | 35 | 40 |
| Dominican Republic | 15 | 1 | 1 | 14 |
| Estonia | 5 | 0 | 0 | 5 |
| France | 19 | 13 | 11 | 6 |
| Germany | 73 | 18 | 12 | 55 |
| Greece | 8 | 2 | 2 | 6 |
| Hungary | 17 | 7 | 6 | 10 |
| Indian Bangla | 44 | 34 | 29 | 10 |
| Indian Entertainment | 259 | 191 | 176 | 68 |
| Indian Movies | 84 | 59 | 52 | 25 |
| Indian Music | 80 | 63 | 58 | 17 |
| Indonesia | 2 | 0 | 0 | 2 |
| International | 275 | 77 | 63 | 198 |
| Iran | 20 | 0 | 0 | 20 |
| Iraq | 2 | 0 | 0 | 2 |
| Italy | 20 | 10 | 10 | 10 |
| Kids | 140 | 74 | 52 | 66 |
| Lebanon | 6 | 1 | 0 | 5 |
| Mexico | 14 | 7 | 4 | 7 |
| Netherlands | 11 | 5 | 5 | 6 |
| North Macedonia | 5 | 0 | 0 | 5 |
| Pakistani | 28 | 2 | 2 | 26 |
| Panama | 5 | 0 | 0 | 5 |
| Paraguay | 5 | 0 | 0 | 5 |
| Peru | 7 | 0 | 0 | 7 |
| Poland | 26 | 14 | 10 | 12 |
| Portugal | 6 | 2 | 1 | 4 |
| Religious | 58 | 9 | 9 | 49 |
| Romania | 29 | 9 | 6 | 20 |
| Russia | 46 | 11 | 9 | 35 |
| Saudi Arabia | 10 | 0 | 0 | 10 |
| Singapore | 5 | 0 | 0 | 5 |
| Slovakia | 3 | 2 | 2 | 1 |
| Spain | 17 | 4 | 3 | 13 |
| Sports | 299 | 138 | 120 | 161 |
| Sweden | 49 | 12 | 12 | 37 |
| Türkiye | 5 | 0 | 0 | 5 |
| Ukraine | 12 | 4 | 4 | 8 |
| United Arab Emirates | 5 | 2 | 1 | 3 |
| United Kingdom | 27 | 13 | 13 | 14 |
| United States | 152 | 71 | 67 | 81 |
| Uzbekistan | 3 | 0 | 0 | 3 |
| Venezuela | 4 | 0 | 0 | 4 |
| Vietnam | 10 | 0 | 0 | 10 |

## Source Status

- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN1.xml.gz — 946 channel IDs; 699 IDs with usable current/future programmes; 87917 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN2.xml.gz — 54 channel IDs; 5 IDs with usable current/future programmes; 44 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IN4.xml.gz — 557 channel IDs; 519 IDs with usable current/future programmes; 18825 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://www.free-epg.de/api/epg/pk.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; HTTP Error 503: Service Unavailable
- **OK** — https://iptv-epg.org/files/epg-in.xml.gz — 411 channel IDs; 263 IDs with usable current/future programmes; 50659 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epg.lat/files/in.xml.gz — 946 channel IDs; 699 IDs with usable current/future programmes; 87917 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epg.lat/files/us.xml.gz — 4471 channel IDs; 4471 IDs with usable current/future programmes; 411516 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://www.free-epg.de/api/epg/in.xml.gz — 939 channel IDs; 757 IDs with usable current/future programmes; 60011 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://www.free-epg.de/api/epg/us.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; HTTP Error 503: Service Unavailable
- **OK** — https://www.open-epg.com/files/india.xml.gz — 1178 channel IDs; 805 IDs with usable current/future programmes; 40785 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://iptv-epg.org/files/epg-ar.xml.gz — 183 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-bg.xml.gz — 116 channel IDs; 98 IDs with usable current/future programmes; 14032 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-br.xml.gz — 182 channel IDs; 133 IDs with usable current/future programmes; 23334 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-ca.xml.gz — 741 channel IDs; 736 IDs with usable current/future programmes; 104766 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://iptv-epg.org/files/epg-cl.xml.gz — 181 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://iptv-epg.org/files/epg-co.xml.gz — 179 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-cz.xml.gz — 258 channel IDs; 219 IDs with usable current/future programmes; 49180 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-de.xml.gz — 437 channel IDs; 380 IDs with usable current/future programmes; 64003 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-es.xml.gz — 295 channel IDs; 246 IDs with usable current/future programmes; 30402 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-fr.xml.gz — 485 channel IDs; 377 IDs with usable current/future programmes; 39590 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-gr.xml.gz — 151 channel IDs; 137 IDs with usable current/future programmes; 12664 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-hu.xml.gz — 152 channel IDs; 131 IDs with usable current/future programmes; 28494 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-it.xml.gz — 306 channel IDs; 263 IDs with usable current/future programmes; 32857 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-mx.xml.gz — 174 channel IDs; 136 IDs with usable current/future programmes; 16433 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-nl.xml.gz — 167 channel IDs; 137 IDs with usable current/future programmes; 34666 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://iptv-epg.org/files/epg-pe.xml.gz — 125 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pl.xml.gz — 443 channel IDs; 398 IDs with usable current/future programmes; 85014 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pt.xml.gz — 195 channel IDs; 148 IDs with usable current/future programmes; 28996 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-ro.xml.gz — 282 channel IDs; 256 IDs with usable current/future programmes; 41148 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-ru.xml.gz — 223 channel IDs; 198 IDs with usable current/future programmes; 42849 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-rs.xml.gz — 265 channel IDs; 239 IDs with usable current/future programmes; 25715 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-se.xml.gz — 95 channel IDs; 80 IDs with usable current/future programmes; 15459 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-tr.xml.gz — 107 channel IDs; 80 IDs with usable current/future programmes; 18696 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-gb.xml.gz — 924 channel IDs; 865 IDs with usable current/future programmes; 87038 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-at.xml.gz — 286 channel IDs; 261 IDs with usable current/future programmes; 41250 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-au.xml.gz — 485 channel IDs; 481 IDs with usable current/future programmes; 45394 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-cr.xml.gz — 84 channel IDs; 76 IDs with usable current/future programmes; 8518 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-pa.xml.gz — 121 channel IDs; 111 IDs with usable current/future programmes; 7738 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-py.xml.gz — 79 channel IDs; 70 IDs with usable current/future programmes; 8383 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-sg.xml.gz — 207 channel IDs; 151 IDs with usable current/future programmes; 26203 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://free-epg.de/api/epg/at.xml.gz — 286 channel IDs; 261 IDs with usable current/future programmes; 41250 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://free-epg.de/api/epg/cn.xml.gz — 702 channel IDs; 657 IDs with usable current/future programmes; 21360 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://free-epg.de/api/epg/cr.xml.gz — 84 channel IDs; 76 IDs with usable current/future programmes; 8518 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://free-epg.de/api/epg/ec.xml.gz — 104 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — https://free-epg.de/api/epg/ee.xml.gz — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; HTTP Error 503: Service Unavailable
- **OK** — https://free-epg.de/api/epg/pa.xml.gz — 121 channel IDs; 111 IDs with usable current/future programmes; 7738 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://free-epg.de/api/epg/sa.xml.gz — 138 channel IDs; 18 IDs with usable current/future programmes; 810 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://free-epg.de/api/epg/ua.xml.gz — 231 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://i.mjh.nz/SamsungTVPlus/in.xml — 205 channel IDs; 199 IDs with usable current/future programmes; 2053 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://i.mjh.nz/SamsungTVPlus/us.xml — 593 channel IDs; 592 IDs with usable current/future programmes; 5016 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://i.mjh.nz/SamsungTVPlus/gb.xml — 282 channel IDs; 281 IDs with usable current/future programmes; 2404 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/dishtv.xml — 700 channel IDs; 630 IDs with usable current/future programmes; 53650 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://m3u-edit.com/epg-source.php?file=india_tataplay.xml.gz — 717 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=IN1.xml.gz — 946 channel IDs; 698 IDs with usable current/future programmes; 62612 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=IN4.xml.gz — 557 channel IDs; 494 IDs with usable current/future programmes; 9133 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=BG1.xml.gz — 86 channel IDs; 66 IDs with usable current/future programmes; 4075 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=BEIN1.xml.gz — 80 channel IDs; 78 IDs with usable current/future programmes; 2305 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=FR1.xml.gz — 574 channel IDs; 410 IDs with usable current/future programmes; 21926 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=HU1.xml.gz — 193 channel IDs; 156 IDs with usable current/future programmes; 13875 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=ID1.xml.gz — 283 channel IDs; 158 IDs with usable current/future programmes; 9334 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=LT1.xml.gz — 89 channel IDs; 75 IDs with usable current/future programmes; 5685 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=PLEX1.xml.gz — 703 channel IDs; 703 IDs with usable current/future programmes; 53235 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=UA1.xml.gz — 1219 channel IDs; 196 IDs with usable current/future programmes; 10250 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://m3u-edit.com/epg-source.php?file=US2.xml.gz — 792 channel IDs; 775 IDs with usable current/future programmes; 40840 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://m3u-edit.com/epg-source.php?file=india_dishtv.in.xml — 394 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml — 760 channel IDs; 723 IDs with usable current/future programmes; 57175 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml — 1501 channel IDs; 1322 IDs with usable current/future programmes; 64800 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/yupptv.xml — 285 channel IDs; 2 IDs with usable current/future programmes; 99 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/zee5.xml — 123 channel IDs; 105 IDs with usable current/future programmes; 17067 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_CURRENT_FUTURE** — https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/slingtv.xml — 6 channel IDs; 0 IDs with usable current/future programmes; 26 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://avkb.short.gy/epg.xml.gz — 1437 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://avkb.short.gy/jioepg.xml.gz — 1171 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **NO_PROGRAMMES** — https://avkb.short.gy/tsepg.xml.gz — 717 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_UK1.xml.gz — 487 channel IDs; 383 IDs with usable current/future programmes; 28989 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://www.open-epg.com/files/unitedkingdom.xml.gz — 566 channel IDs; 520 IDs with usable current/future programmes; 27005 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_US2.xml.gz — 792 channel IDs; 775 IDs with usable current/future programmes; 61305 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://iptv-epg.org/files/epg-us.xml.gz — 12594 channel IDs; 12070 IDs with usable current/future programmes; 920639 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_AE1.xml.gz — 912 channel IDs; 804 IDs with usable current/future programmes; 85466 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_AU1.xml.gz — 345 channel IDs; 279 IDs with usable current/future programmes; 43453 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CA2.xml.gz — 696 channel IDs; 695 IDs with usable current/future programmes; 66610 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CH1.xml.gz — 751 channel IDs; 729 IDs with usable current/future programmes; 60850 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_CZ1.xml.gz — 1087 channel IDs; 526 IDs with usable current/future programmes; 26133 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz — 266 channel IDs; 250 IDs with usable current/future programmes; 20988 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_DO1.xml.gz — 56 channel IDs; 3 IDs with usable current/future programmes; 43 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_ES1.xml.gz — 256 channel IDs; 240 IDs with usable current/future programmes; 17472 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_FR1.xml.gz — 574 channel IDs; 410 IDs with usable current/future programmes; 33938 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_GR1.xml.gz — 323 channel IDs; 305 IDs with usable current/future programmes; 20078 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_HK1.xml.gz — 143 channel IDs; 132 IDs with usable current/future programmes; 13513 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_HU1.xml.gz — 193 channel IDs; 156 IDs with usable current/future programmes; 13873 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_IT1.xml.gz — 195 channel IDs; 149 IDs with usable current/future programmes; 14307 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_MY1.xml.gz — 163 channel IDs; 131 IDs with usable current/future programmes; 11043 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_MX1.xml.gz — 175 channel IDs; 143 IDs with usable current/future programmes; 4642 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_NL1.xml.gz — 159 channel IDs; 158 IDs with usable current/future programmes; 21617 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_PL1.xml.gz — 636 channel IDs; 587 IDs with usable current/future programmes; 84578 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_RO1.xml.gz — 370 channel IDs; 352 IDs with usable current/future programmes; 24871 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_SA2.xml.gz — 31 channel IDs; 30 IDs with usable current/future programmes; 3104 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_TR1.xml.gz — 178 channel IDs; 140 IDs with usable current/future programmes; 13290 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_BR1.xml.gz — 266 channel IDs; 203 IDs with usable current/future programmes; 15152 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://epgshare01.online/epgshare01/epg_ripper_BR2.xml.gz — 97 channel IDs; 91 IDs with usable current/future programmes; 7992 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — https://hum.tv/schedule/ — 1 channel IDs; 1 IDs with usable current/future programmes; 21 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — RTV official daily schedule (Bangladesh) — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; Could not obtain a current official RTV schedule over verified HTTPS (rtvbd.tv/schedule.php: URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain (_ssl.c:1011
- **OK** — https://migrate.btvlive.gov.bd/channel/BTV — 1 channel IDs; 1 IDs with usable current/future programmes; 65 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — Maasranga official weekly grid (undated) — 1 channel IDs; 1 IDs with usable current/future programmes; 185 eligible programme rows with valid non-empty titles in any language in the guide window
- **OK** — ARY Digital official weekly schedule (Pakistan) — 1 channel IDs; 1 IDs with usable current/future programmes; 28 eligible programme rows with valid non-empty titles in any language in the guide window
- **FAILED** — M3U4U XMLTV (private Actions secret) — 0 channel IDs; 0 IDs with usable current/future programmes; 0 eligible programme rows with valid non-empty titles in any language in the guide window; details suppressed for private source
- **OK** — iptv-org/epg (targeted build-time guide) — 258 channel IDs; 210 IDs with usable current/future programmes; 10999 eligible programme rows with valid non-empty titles in any language in the guide window

## Channels Requiring Attention

The table includes every active channel identity without usable current/future guide data, not only Indian channels. NO_GUIDE_HIT means no configured source could be matched; MAPPED_ID_ONLY means an identity was found but no usable schedule was available; MAPPED_NOT_CURRENTLY_FOUND means a retained mapping was not found in the currently configured feeds.

| Group | Channel | Playlist ID | EPG source ID | Status |
|---|---|---|---|---|
| Adult | Abella Danger | custom.24-7-xxx-abella-danger | - | NO_GUIDE_HIT |
| Adult | AJ Applegate | custom.24-7-xxx-aj-applegate | - | NO_GUIDE_HIT |
| Adult | Alba 2 | custom.alba-2 | - | NO_GUIDE_HIT |
| Adult | Alba 3 | custom.alba-3 | - | NO_GUIDE_HIT |
| Adult | Alba 4 | custom.alba-4 | - | NO_GUIDE_HIT |
| Adult | Alexis Texas | custom.24-7-xxx-alexis-texas | - | NO_GUIDE_HIT |
| Adult | Alura Jenson | custom.24-7-xxx-alura-jenson | - | NO_GUIDE_HIT |
| Adult | Amateur | custom.24-7-xxx-amateur | - | NO_GUIDE_HIT |
| Adult | Anal | custom.adultiptv-net-anal | - | NO_GUIDE_HIT |
| Adult | Anal | custom.xxx-anal | - | NO_GUIDE_HIT |
| Adult | Anal Mom | custom.xxx-anal-mom | - | NO_GUIDE_HIT |
| Adult | Anal Teen Angels | custom.xxx-anal-teen-angels | - | NO_GUIDE_HIT |
| Adult | Angel Smalls | custom.24-7-xxx-angel-smalls | - | NO_GUIDE_HIT |
| Adult | Angela White | custom.24-7-xxx-angela-white | - | NO_GUIDE_HIT |
| Adult | AsiaN | AsiaN.kr | - | NO_GUIDE_HIT |
| Adult | Ass Parade | custom.24-7-xxx-ass-parade | - | NO_GUIDE_HIT |
| Adult | Ava Devine | custom.24-7-xxx-ava-devine | - | NO_GUIDE_HIT |
| Adult | Babes TV | BabesTV.us | - | NO_GUIDE_HIT |
| Adult | Babes TV Russia | custom.babes-tv-russia | - | NO_GUIDE_HIT |
| Adult | Bang Bus | custom.xxx-bang-bus | - | NO_GUIDE_HIT |
| Adult | Bangbus | custom.24-7-xxx-bangbus | - | NO_GUIDE_HIT |
| Adult | BBC Big Ass | custom.24-7-xxx-bbc-big-ass | - | NO_GUIDE_HIT |
| Adult | BBW | custom.24-7-xxx-bbw | - | NO_GUIDE_HIT |
| Adult | BDSM | custom.24-7-xxx-bdsm | - | NO_GUIDE_HIT |
| Adult | Big Ass | custom.24-7-xxx-big-ass | - | NO_GUIDE_HIT |
| Adult | Big Ass | custom.adultiptv-net-big-ass | - | NO_GUIDE_HIT |
| Adult | Big Ass | custom.xxx-big-ass | - | NO_GUIDE_HIT |
| Adult | Big Dick | custom.adultiptv-net-big-dick | - | NO_GUIDE_HIT |
| Adult | Big Dick | custom.xxx-big-dick | - | NO_GUIDE_HIT |
| Adult | Big Tits | custom.24-7-xxx-big-tits | - | NO_GUIDE_HIT |
| Adult | Big Tits | custom.adultiptv-net-big-tits | - | NO_GUIDE_HIT |
| Adult | Big Tits | custom.xxx-big-tits | - | NO_GUIDE_HIT |
| Adult | Blonde | custom.adultiptv-net-blonde | - | NO_GUIDE_HIT |
| Adult | Blonde | custom.blonde | - | NO_GUIDE_HIT |
| Adult | Blonde | custom.xxx-blonde | - | NO_GUIDE_HIT |
| Adult | Blowjob | custom.adultiptv-net-blowjob | - | NO_GUIDE_HIT |
| Adult | Blowjob | custom.xxx-blowjob | - | NO_GUIDE_HIT |
| Adult | Brand New Amateurs | custom.xxx-brand-new-amateurs | - | NO_GUIDE_HIT |
| Adult | Brazzers Extra | custom.xxx-brazzers-extra | - | NO_GUIDE_HIT |
| Adult | Brazzers Rated | custom.24-7-xxx-brazzers-rated | - | NO_GUIDE_HIT |
| Adult | Brazzers Rated 2 | custom.24-7-xxx-brazzers-rated-2 | - | NO_GUIDE_HIT |
| Adult | Brazzzers 1 | custom.24-7-xxx-brazzzers-1 | - | NO_GUIDE_HIT |
| Adult | Brazzzers 2 | custom.24-7-xxx-brazzzers-2 | - | NO_GUIDE_HIT |
| Adult | Brazzzers 3 | custom.24-7-xxx-brazzzers-3 | - | NO_GUIDE_HIT |
| Adult | Bridgette B | custom.24-7-xxx-bridgette-b | - | NO_GUIDE_HIT |
| Adult | Brunette | custom.adultiptv-net-brunette | - | NO_GUIDE_HIT |
| Adult | Brunette | custom.brunette | - | NO_GUIDE_HIT |
| Adult | Brunette | custom.xxx-brunette | - | NO_GUIDE_HIT |
| Adult | Casting Couch | custom.24-7-xxx-casting-couch | - | NO_GUIDE_HIT |
| Adult | Cathy Heaven | custom.24-7-xxx-cathy-heaven | - | NO_GUIDE_HIT |
| Adult | Cherie Deville | custom.24-7-xxx-cherie-deville | - | NO_GUIDE_HIT |
| Adult | Compilation | custom.adultiptv-net-compilation | - | NO_GUIDE_HIT |
| Adult | Compilation | custom.xxx-compilation | - | NO_GUIDE_HIT |
| Adult | Cuckold | custom.adultiptv-net-cuckold | - | NO_GUIDE_HIT |
| Adult | Cuckold | custom.cuckold | - | NO_GUIDE_HIT |
| Adult | Cuckold | custom.xxx-cuckold | - | NO_GUIDE_HIT |
| Adult | Cum Perfection | custom.xxx-cum-perfection | - | NO_GUIDE_HIT |
| Adult | Day With A Pornstar | custom.xxx-day-with-a-pornstar | - | NO_GUIDE_HIT |
| Adult | Dee Williams | custom.24-7-xxx-dee-williams | - | NO_GUIDE_HIT |
| Adult | Dorcel Club | custom.xxx-dorcel-club | - | NO_GUIDE_HIT |
| Adult | Ebony | custom.24-7-xxx-ebony | - | NO_GUIDE_HIT |
| Adult | Elsa Jean | custom.24-7-xxx-elsa-jean | - | NO_GUIDE_HIT |
| Adult | Erox XXX | custom.xxx-erox-xxx-hd | - | NO_GUIDE_HIT |
| Adult | Euro Girls On Girls | custom.xxx-euro-girls-on-girls | - | NO_GUIDE_HIT |
| Adult | Evil Angel | custom.24-7-xxx-evil-angel | - | NO_GUIDE_HIT |
| Adult | Evil Angel | custom.xxx-evil-angel-hd | - | NO_GUIDE_HIT |
| Adult | Evolved Fights | custom.xxx-evolved-fights | - | NO_GUIDE_HIT |
| Adult | Exxxotica TV | custom.exxxotica-tv | - | NO_GUIDE_HIT |
| Adult | Fake Taxi 1 | custom.24-7-xxx-fake-taxi-1 | - | NO_GUIDE_HIT |
| Adult | Fake Taxi 3 | custom.24-7-xxx-fake-taxi-3 | - | NO_GUIDE_HIT |
| Adult | Fap TV 6 | custom.fap-tv-6 | - | NO_GUIDE_HIT |
| Adult | Fetish | custom.adultiptv-net-fetish | - | NO_GUIDE_HIT |
| Adult | Fetish | custom.xxx-fetish | - | NO_GUIDE_HIT |
| Adult | Gangbang | custom.adultiptv-net-gangbang | - | NO_GUIDE_HIT |
| Adult | Gangbang | custom.xxx-gangbang | - | NO_GUIDE_HIT |
| Adult | Gay | custom.adultiptv-net-gay | - | NO_GUIDE_HIT |
| Adult | Gay 2 | custom.24-7-xxx-gay-2 | - | NO_GUIDE_HIT |
| Adult | Gay 3 | custom.24-7-xxx-gay-3 | - | NO_GUIDE_HIT |
| Adult | Gay Latin | custom.24-7-xxx-gay-latin | - | NO_GUIDE_HIT |
| Adult | Glory Hole | custom.xxx-glory-hole | - | NO_GUIDE_HIT |
| Adult | Gloryhole | custom.24-7-xxx-gloryhole | - | NO_GUIDE_HIT |
| Adult | Group | custom.24-7-xxx-group | - | NO_GUIDE_HIT |
| Adult | Group 2 | custom.24-7-xxx-group-2 | - | NO_GUIDE_HIT |
| Adult | Hardcore | custom.24-7-xxx-hardcore | - | NO_GUIDE_HIT |
| Adult | Hardcore | custom.adultiptv-net-hardcore | - | NO_GUIDE_HIT |
| Adult | Hardcore | custom.xxx-hardcore | - | NO_GUIDE_HIT |
| Adult | Hilary Scott | custom.24-7-xxx-hilary-scott | - | NO_GUIDE_HIT |
| Adult | Holly Hendrix | custom.24-7-xxx-holly-hendrix | - | NO_GUIDE_HIT |
| Adult | Hookup Hotshot | custom.xxx-hookup-hotshot | - | NO_GUIDE_HIT |
| Adult | Hot Guys Fuck | custom.xxx-hot-guys-fuck | - | NO_GUIDE_HIT |
| Adult | Interracial | custom.adultiptv-net-interracial | - | NO_GUIDE_HIT |
| Adult | Interracial | custom.xxx-interracial | - | NO_GUIDE_HIT |
| Adult | Jada Stevens | custom.24-7-xxx-jada-stevens | - | NO_GUIDE_HIT |
| Adult | Jasmine Jae | custom.24-7-xxx-jasmine-jae | - | NO_GUIDE_HIT |
| Adult | Karma RX | custom.24-7-xxx-karma-rx | - | NO_GUIDE_HIT |
| Adult | Kelly Divine | custom.24-7-xxx-kelly-divine | - | NO_GUIDE_HIT |
| Adult | Kelsie Monroe | custom.24-7-xxx-kelsie-monroe | - | NO_GUIDE_HIT |
| Adult | Kenzie Reeves | custom.24-7-xxx-kenzie-reeves | - | NO_GUIDE_HIT |
| Adult | Latina | Latina.pe | - | NO_GUIDE_HIT |
| Adult | Latina | custom.adultiptv-net-latina | - | NO_GUIDE_HIT |
| Adult | Latina | custom.xxx-latina | - | NO_GUIDE_HIT |
| Adult | Lesbian | custom.adultiptv-net-lesbian | - | NO_GUIDE_HIT |
| Adult | Lesbian | custom.xxx-lesbian | - | NO_GUIDE_HIT |
| Adult | Lisa Ann | custom.24-7-xxx-lisa-ann | - | NO_GUIDE_HIT |
| Adult | Live Cams | custom.adultiptv-net-live-cams | - | NO_GUIDE_HIT |
| Adult | Live Cams | custom.live-cams | - | NO_GUIDE_HIT |
| Adult | Live Cams | custom.xxx-live-cams | - | NO_GUIDE_HIT |
| Adult | London Keyes | custom.24-7-xxx-london-keyes | - | NO_GUIDE_HIT |
| Adult | Luna Star | custom.24-7-xxx-luna-star | - | NO_GUIDE_HIT |
| Adult | m3u.Com Anal | custom.adultm3u-com-anal | - | NO_GUIDE_HIT |
| Adult | m3u.Com Asian | custom.adultm3u-com-asian | - | NO_GUIDE_HIT |
| Adult | m3u.Com Big Ass | custom.adultm3u-com-big-ass | - | NO_GUIDE_HIT |
| Adult | m3u.Com Big Dick | custom.adultm3u-com-big-dick | - | NO_GUIDE_HIT |
| Adult | m3u.Com Big Tits | custom.adultm3u-com-big-tits | - | NO_GUIDE_HIT |
| Adult | m3u.Com Blonde | custom.adultm3u-com-blonde | - | NO_GUIDE_HIT |
| Adult | m3u.Com Blowjob | custom.adultm3u-com-blowjob | - | NO_GUIDE_HIT |
| Adult | m3u.Com Brunette | custom.adultm3u-com-brunette | - | NO_GUIDE_HIT |
| Adult | m3u.Com Compilation | custom.adultm3u-com-compilation | - | NO_GUIDE_HIT |
| Adult | m3u.Com Cuckold | custom.adultm3u-com-cuckold | - | NO_GUIDE_HIT |
| Adult | m3u.Com Fetish | custom.adultm3u-com-fetish | - | NO_GUIDE_HIT |
| Adult | m3u.Com Gangbang | custom.adultm3u-com-gangbang | - | NO_GUIDE_HIT |
| Adult | m3u.Com Hardcore | custom.adultm3u-com-hardcore | - | NO_GUIDE_HIT |
| Adult | m3u.Com Interracial | custom.adultm3u-com-interracial | - | NO_GUIDE_HIT |
| Adult | m3u.Com Latina | custom.adultm3u-com-latina | - | NO_GUIDE_HIT |
| Adult | m3u.Com Lesbian | custom.adultm3u-com-lesbian | - | NO_GUIDE_HIT |
| Adult | m3u.Com Live Cams | custom.adultm3u-com-live-cams | - | NO_GUIDE_HIT |
| Adult | m3u.Com Pornstar | custom.adultm3u-com-pornstar | - | NO_GUIDE_HIT |
| Adult | m3u.Com Pov | custom.adultm3u-com-pov | - | NO_GUIDE_HIT |
| Adult | m3u.Com Rough | custom.adultm3u-com-rough | - | NO_GUIDE_HIT |
| Adult | m3u.Com Russian | custom.adultm3u-com-russian | - | NO_GUIDE_HIT |
| Adult | m3u.Com Threesome | custom.adultm3u-com-threesome | - | NO_GUIDE_HIT |
| Adult | Mature | custom.24-7-xxx-mature | - | NO_GUIDE_HIT |
| Adult | Mctv Big Dick | custom.xxx-mctv-big-dick | - | NO_GUIDE_HIT |
| Adult | Mctv Big Tits | custom.xxx-mctv-big-tits | - | NO_GUIDE_HIT |
| Adult | Mctv Pornstar | custom.xxx-mctv-pornstar | - | NO_GUIDE_HIT |
| Adult | Mctv Rough | custom.xxx-mctv-rough | - | NO_GUIDE_HIT |
| Adult | Mia Khalifa | custom.24-7-xxx-mia-khalifa | - | NO_GUIDE_HIT |
| Adult | Mia Khalifa | custom.xxx-mia-khalifa | - | NO_GUIDE_HIT |
| Adult | MILF | custom.adultiptv-net-milf | - | NO_GUIDE_HIT |
| Adult | Milf | custom.adultm3u-com-milf | - | NO_GUIDE_HIT |
| Adult | Milf | custom.xxx-milf | - | NO_GUIDE_HIT |
| Adult | Milfs | custom.24-7-xxx-milfs | - | NO_GUIDE_HIT |
| Adult | Milfs Stepmom | custom.24-7-xxx-milfs-stepmom | - | NO_GUIDE_HIT |
| Adult | Mom Lovers | custom.24-7-xxx-mom-lovers | - | NO_GUIDE_HIT |
| Adult | My Daughter's Hot Friend | custom.xxx-my-daughter-s-hot-friend | - | NO_GUIDE_HIT |
| Adult | My Dirty Maid | custom.24-7-xxx-my-dirty-maid | - | NO_GUIDE_HIT |
| Adult | My FIrst Sex Teacher | custom.24-7-xxx-my-first-sex-teacher | - | NO_GUIDE_HIT |
| Adult | My Friends Hot Mom | custom.24-7-xxx-my-friends-hot-mom | - | NO_GUIDE_HIT |
| Adult | MyCam TV Anal | MyCamTVAnal.cy | - | NO_GUIDE_HIT |
| Adult | MyCam TV Blowjob | MyCamTVBlowjob.cy | - | NO_GUIDE_HIT |
| Adult | MyCam TV MILF | MyCamTVMILF.cy | - | NO_GUIDE_HIT |
| Adult | Mycamtv Arab Girls | custom.mycamtv-arab-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Asian Girls | custom.mycamtv-asian-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Big Ass Girls | custom.mycamtv-big-ass-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Blonde Girls | custom.mycamtv-blonde-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Brunette Girls | custom.mycamtv-brunette-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Ebony Girls | custom.mycamtv-ebony-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Girls Squirt | custom.mycamtv-girls-squirt | - | NO_GUIDE_HIT |
| Adult | Mycamtv Latina Girls | custom.mycamtv-latina-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Mature | custom.mycamtv-mature | - | NO_GUIDE_HIT |
| Adult | Mycamtv Medium Girls | custom.mycamtv-medium-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv Skinny Girls | custom.mycamtv-skinny-girls | - | NO_GUIDE_HIT |
| Adult | Mycamtv White Girls | custom.mycamtv-white-girls | - | NO_GUIDE_HIT |
| Adult | Naughty America | custom.xxx-naughty-america | - | NO_GUIDE_HIT |
| Adult | Nicole Doshi | custom.24-7-xxx-nicole-doshi | - | NO_GUIDE_HIT |
| Adult | Nicolette Shea | custom.24-7-xxx-nicolette-shea | - | NO_GUIDE_HIT |
| Adult | Nina Elle | custom.24-7-xxx-nina-elle | - | NO_GUIDE_HIT |
| Adult | O LA LA | custom.xxx-o-la-la | - | NO_GUIDE_HIT |
| Adult | Only Fans Jade Bunny | custom.24-7-xxx-only-fans-jade-bunny | - | NO_GUIDE_HIT |
| Adult | Penthouse After Midnight | PenthouseAfterMidnight.us | - | NO_GUIDE_HIT |
| Adult | Penthouse Black | PenthouseBlack.us | - | NO_GUIDE_HIT |
| Adult | Penthouse Naughty Nights | PenthouseNaughtyNights.us | - | NO_GUIDE_HIT |
| Adult | Penthouse Passion | PenthousePassion.us | - | NO_GUIDE_HIT |
| Adult | Penthouse Reality TV | PenthouseRealityTV.us | - | NO_GUIDE_HIT |
| Adult | Penthouse TV | custom.penthouse-tv | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 1 | custom.pink-erotic-1 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 2 | custom.xxx-pink-erotic-2 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 3 | custom.xxx-pink-erotic-3 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 4 | custom.xxx-pink-erotic-4 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 5 | custom.pink-erotic-5 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 5 | custom.xxx-pink-erotic-5 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 6 | custom.xxx-pink-erotic-6 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 7 | custom.xxx-pink-erotic-7 | - | NO_GUIDE_HIT |
| Adult | Pink Erotic 8 | custom.xxx-pink-erotic-8 | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: BAEB | custom.pornbox-4k-baeb | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: BBC PIE | custom.pornbox-4k-bbc-pie | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: CUM | custom.pornbox-4k-cum-4k | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: GIRL CUM | custom.pornbox-4k-girl-cum | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: JAYS POV | custom.pornbox-4k-jays-pov | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: LUBED PORN | custom.pornbox-4k-lubed-porn | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: NANNY SPY | custom.pornbox-4k-nanny-spy | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: SPANK MONSTER | custom.pornbox-4k-spank-monster | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: SPY FAM | custom.pornbox-4k-spy-fam | - | NO_GUIDE_HIT |
| Adult | PORNBOX 4K: TINY | custom.pornbox-4k-tiny-4k | - | NO_GUIDE_HIT |
| Adult | PORNBOX GAY: BEEFCAKE HUNTER | custom.pornbox-gay-beefcake-hunter | - | NO_GUIDE_HIT |
| Adult | PORNBOX GAY: BOY FUN | custom.pornbox-gay-boy-fun | - | NO_GUIDE_HIT |
| Adult | PORNBOX GAY: MAN | custom.pornbox-gay-man | - | NO_GUIDE_HIT |
| Adult | PORNBOX: 1111 CUSTOMS | custom.pornbox-1111-customs | - | NO_GUIDE_HIT |
| Adult | PORNBOX: ADULT TIME | custom.pornbox-adult-time | - | NO_GUIDE_HIT |
| Adult | PORNBOX: ALEX LEGEND | custom.pornbox-alex-legend | - | NO_GUIDE_HIT |
| Adult | PORNBOX: ALL GROUP SEX | custom.pornbox-all-group-sex | - | NO_GUIDE_HIT |
| Adult | PORNBOX: AMATEUR EURO | custom.pornbox-amateur-euro | - | NO_GUIDE_HIT |
| Adult | PORNBOX: ASIAN FOOTJOB | custom.pornbox-asian-footjob | - | NO_GUIDE_HIT |
| Adult | PORNBOX: ATK GIRLFRIENDS | custom.pornbox-atk-girlfriends | - | NO_GUIDE_HIT |
| Adult | PORNBOX: AV TAXI | custom.pornbox-av-taxi | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BABES | custom.pornbox-babes | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BANG BROS NETWORK | custom.pornbox-bang-bros-network | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BIG BOOTY CITY | custom.pornbox-big-booty-city | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BLACKED | custom.pornbox-blacked | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BLOW ME POV | custom.pornbox-blow-me-pov | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BOX OF PORN | custom.pornbox-box-of-porn | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BRATTY SIS | custom.pornbox-bratty-sis | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BRAZZERS | custom.pornbox-brazzers | - | NO_GUIDE_HIT |
| Adult | PORNBOX: BUMS BUS | custom.pornbox-bums-bus | - | NO_GUIDE_HIT |
| Adult | PORNBOX: CASTING COUCH | custom.pornbox-casting-couch | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DAGFS | custom.pornbox-dagfs | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DDF BUSTY | custom.pornbox-ddf-busty | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DEEPER | custom.pornbox-deeper | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DIGITAL PLAYGROUND | custom.pornbox-digital-playground | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DOG HOUSE | custom.pornbox-dog-house | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DOGFART NETWORK | custom.pornbox-dogfart-network | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DORCEL CLUB | custom.pornbox-dorcel-club | - | NO_GUIDE_HIT |
| Adult | PORNBOX: DREAMROOM | custom.pornbox-dreamroom | - | NO_GUIDE_HIT |
| Adult | PORNBOX: EXOTIC | custom.pornbox-exotic | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FAKE HOSTEL | custom.pornbox-fake-hostel | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FAKE TAXI | custom.pornbox-fake-taxi | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FAMILY STROKES | custom.pornbox-family-strokes | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FAMILY SWAP XXX | custom.pornbox-family-swap-xxx | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FAPADOO | custom.pornbox-fapadoo | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FILTHY KINGS | custom.pornbox-filthy-kings | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FIRST ANAL QUEST | custom.pornbox-first-anal-quest | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FIRST CLASS POV | custom.pornbox-first-class-pov | - | NO_GUIDE_HIT |
| Adult | PORNBOX: FIT 18 | custom.pornbox-fit-18 | - | NO_GUIDE_HIT |
| Adult | PORNBOX: GANGBANG CREAMPIE | custom.pornbox-gangbang-creampie | - | NO_GUIDE_HIT |
| Adult | PORNBOX: GOTMYLF | custom.pornbox-gotmylf | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HENTAINED | custom.pornbox-hentained | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HER LIMIT | custom.pornbox-her-limit | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HOLED | custom.pornbox-holed | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HORNY DREAM BABEZ | custom.pornbox-horny-dream-babez | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HORNY HOSTEL | custom.pornbox-horny-hostel | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HOT WIFE XXX | custom.pornbox-hot-wife-xxx | - | NO_GUIDE_HIT |
| Adult | PORNBOX: HUSSIE PASS | custom.pornbox-hussie-pass | - | NO_GUIDE_HIT |
| Adult | PORNBOX: INTERRACIAL PASS | custom.pornbox-interracial-pass | - | NO_GUIDE_HIT |
| Adult | PORNBOX: JOI BABES | custom.pornbox-joi-babes | - | NO_GUIDE_HIT |
| Adult | PORNBOX: KINKY FAMILY | custom.pornbox-kinky-family | - | NO_GUIDE_HIT |
| Adult | PORNBOX: KINKY INLAWS | custom.pornbox-kinky-inlaws | - | NO_GUIDE_HIT |
| Adult | PORNBOX: KINKY SPA | custom.pornbox-kinky-spa | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LETHAL TEENS | custom.pornbox-lethal-teens | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LETS DOE IT | custom.pornbox-lets-doe-it | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LIFE SELECTOR | custom.pornbox-life-selector | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LOVE HER FEET | custom.pornbox-love-her-feet | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LOVE HOME PORN | custom.pornbox-love-home-porn | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LUBED | custom.pornbox-lubed | - | NO_GUIDE_HIT |
| Adult | PORNBOX: LW PRODUCTIONS | custom.pornbox-lw-productions | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MAMACITAZ | custom.pornbox-mamacitaz | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MANO JOB | custom.pornbox-mano-job | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MASSAGE ROOMS | custom.pornbox-massage-rooms | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MAX J | custom.pornbox-max-j | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MOFOS | custom.pornbox-mofos | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MOM TEACH SEX | custom.pornbox-mom-teach-sex | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MOM XXX | custom.pornbox-mom-xxx | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MY 18 TEENS | custom.pornbox-my-18-teens | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MY DIRTY HOBBY | custom.pornbox-my-dirty-hobby | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MY FAMILY PIES | custom.pornbox-my-family-pies | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MY LIFE IN MIAMI | custom.pornbox-my-life-in-miami | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MY PERVY FAMILY | custom.pornbox-my-pervy-family | - | NO_GUIDE_HIT |
| Adult | PORNBOX: MYLF | custom.pornbox-mylf | - | NO_GUIDE_HIT |
| Adult | PORNBOX: NEW SENSATIONS | custom.pornbox-new-sensations | - | NO_GUIDE_HIT |
| Adult | PORNBOX: NF BUSTY | custom.pornbox-nf-busty | - | NO_GUIDE_HIT |
| Adult | PORNBOX: NUBILE FILMS | custom.pornbox-nubile-films | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PASSION | custom.pornbox-passion | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PERV CITY | custom.pornbox-perv-city | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PERV MOM | custom.pornbox-perv-mom | - | NO_GUIDE_HIT |
| Adult | PORNBOX: POOKSI | custom.pornbox-pooksi | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PORN WORLD HARDCORE | custom.pornbox-porn-world-hardcore | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PORNHOCHIC | custom.pornbox-pornhochic | - | NO_GUIDE_HIT |
| Adult | PORNBOX: POV MASTERS | custom.pornbox-pov-masters | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PRIVATE | custom.pornbox-private | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PRIVATE SOCIETY | custom.pornbox-private-society | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PUBA | custom.pornbox-puba | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PUBLIC AGENT | custom.pornbox-public-agent | - | NO_GUIDE_HIT |
| Adult | PORNBOX: PURE MATURE | custom.pornbox-pure-mature | - | NO_GUIDE_HIT |
| Adult | PORNBOX: RAW ATTACK | custom.pornbox-raw-attack | - | NO_GUIDE_HIT |
| Adult | PORNBOX: REALITY JUNKIES | custom.pornbox-reality-junkies | - | NO_GUIDE_HIT |
| Adult | PORNBOX: REALITY KINGS | custom.pornbox-reality-kings | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SHAGGING MOMS | custom.pornbox-shagging-moms | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SHE IS NERDY | custom.pornbox-she-is-nerdy | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SLIM | custom.pornbox-slim | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SOFIE MARIE XXX | custom.pornbox-sofie-marie-xxx | - | NO_GUIDE_HIT |
| Adult | PORNBOX: STROKIES | custom.pornbox-strokies | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SUGAR BABES TV | custom.pornbox-sugar-babes-tv | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SWEET SINNER | custom.pornbox-sweet-sinner | - | NO_GUIDE_HIT |
| Adult | PORNBOX: SWEETHEART PORN | custom.pornbox-sweetheart-porn | - | NO_GUIDE_HIT |
| Adult | PORNBOX: THE WHITE BOXXX | custom.pornbox-the-white-boxxx | - | NO_GUIDE_HIT |
| Adult | PORNBOX: TRUE AMATEURS | custom.pornbox-true-amateurs | - | NO_GUIDE_HIT |
| Adult | PORNBOX: TWISTY | custom.pornbox-twisty | - | NO_GUIDE_HIT |
| Adult | Pornstar | custom.adultiptv-net-pornstar | - | NO_GUIDE_HIT |
| Adult | Pornstar | custom.xxx-pornstar | - | NO_GUIDE_HIT |
| Adult | POV | custom.adultiptv-net-pov | - | NO_GUIDE_HIT |
| Adult | POV | custom.xxx-pov | - | NO_GUIDE_HIT |
| Adult | Princess Cum | custom.xxx-princess-cum | - | NO_GUIDE_HIT |
| Adult | Pure Babes | PureBabes.us | - | NO_GUIDE_HIT |
| Adult | Pure Taboo | custom.24-7-xxx-pure-taboo | - | NO_GUIDE_HIT |
| Adult | Rated | custom.24-7-xxx-rated | - | NO_GUIDE_HIT |
| Adult | Rated 3 | custom.24-7-xxx-rated-3 | - | NO_GUIDE_HIT |
| Adult | Real Wife Stories | custom.xxx-real-wife-stories | - | NO_GUIDE_HIT |
| Adult | Riley Reid | custom.24-7-xxx-riley-reid | - | NO_GUIDE_HIT |
| Adult | Rough | custom.adultiptv-net-rough | - | NO_GUIDE_HIT |
| Adult | Rough | custom.xxx-rough | - | NO_GUIDE_HIT |
| Adult | Russian | custom.adultiptv-net-russian | - | NO_GUIDE_HIT |
| Adult | Russian | custom.xxx-russian | - | NO_GUIDE_HIT |
| Adult | Russian Night | custom.xxx-russian-night | - | NO_GUIDE_HIT |
| Adult | Sexto Sento | custom.xxx-sexto-sento | - | NO_GUIDE_HIT |
| Adult | ShopLyfter | custom.24-7-xxx-shoplyfter | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ABELLA DANGER | custom.stars-exclusive-abella-danger | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ADRIANA CHECHIK | custom.stars-exclusive-adriana-chechik | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ALINA LOPEZ | custom.stars-exclusive-alina-lopez | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ANGELA WHITE | custom.stars-exclusive-angela-white | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ARIANA MARIE | custom.stars-exclusive-ariana-marie | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: AUGUST AMES | custom.stars-exclusive-august-ames | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: AUTUMN FALLS | custom.stars-exclusive-autumn-falls | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: BLAKE BLOSSOM | custom.stars-exclusive-blake-blossom | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: BRANDI LOVE | custom.stars-exclusive-brandi-love | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: DANI DANIELS | custom.stars-exclusive-dani-daniels | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: ELSA JEAN | custom.stars-exclusive-elsa-jean | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: EMILY WILLIS | custom.stars-exclusive-emily-willis | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: EVA LOVIA | custom.stars-exclusive-eva-lovia | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: GINA VALENTINA | custom.stars-exclusive-gina-valentina | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: JESSA RHODES | custom.stars-exclusive-jessa-rhodes | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: LANA RHOADES | custom.stars-exclusive-lana-rhoades | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: LENA PAUL | custom.stars-exclusive-lena-paul | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: LISA ANN | custom.stars-exclusive-lisa-ann | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: MADISON IVY | custom.stars-exclusive-madison-ivy | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: MIA MALKOVA | custom.stars-exclusive-mia-malkova | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: NICOLE ANISTON | custom.stars-exclusive-nicole-aniston | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: RILEY REID | custom.stars-exclusive-riley-reid | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: UMA JOLIE | custom.stars-exclusive-uma-jolie | - | NO_GUIDE_HIT |
| Adult | STARS EXCLUSIVE: VALENTINA NAPPI | custom.stars-exclusive-valentina-nappi | - | NO_GUIDE_HIT |
| Adult | Strap on | custom.24-7-xxx-strap-on | - | NO_GUIDE_HIT |
| Adult | Swallowed | custom.24-7-xxx-swallowed | - | NO_GUIDE_HIT |
| Adult | Teen | custom.adultiptv-net-teen | - | NO_GUIDE_HIT |
| Adult | Teen Red TV | custom.xxx-teen-red-tv | - | NO_GUIDE_HIT |
| Adult | Threesome | custom.adultiptv-net-threesome | - | NO_GUIDE_HIT |
| Adult | Threesome | custom.xxx-threesome | - | NO_GUIDE_HIT |
| Adult | Tiny | custom.xxx-tiny-4k | - | NO_GUIDE_HIT |
| Adult | True Anal | custom.24-7-xxx-true-anal | - | NO_GUIDE_HIT |
| Adult | True Anal | custom.xxx-true-anal | - | NO_GUIDE_HIT |
| Adult | Uniform | custom.24-7-xxx-uniform | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: BIGTITTYGOTHEGG | custom.verified-amateurs-bigtittygothegg | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: CARLACUTE | custom.verified-amateurs-carlacute | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: CHERRY GRACE | custom.verified-amateurs-cherry-grace | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: CHESSIE RAE | custom.verified-amateurs-chessie-rae | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: DIANA DANIELS | custom.verified-amateurs-diana-daniels | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: ELLA KOJIRO | custom.verified-amateurs-ella-kojiro | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: KRISS KISS | custom.verified-amateurs-kriss-kiss | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: LEAH MEOW | custom.verified-amateurs-leah-meow | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: LUXURYGIRL | custom.verified-amateurs-luxurygirl | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: MIKANIKA69 | custom.verified-amateurs-mikanika69 | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: MINI DIVA | custom.verified-amateurs-mini-diva | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: MOLLYREDWOLF | custom.verified-amateurs-mollyredwolf | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: NOFACEGIRL | custom.verified-amateurs-nofacegirl | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: NOTSOAMATEUR | custom.verified-amateurs-notsoamateur | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: NYNA FERRAGNI | custom.verified-amateurs-nyna-ferragni | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: PAMSNUSNU | custom.verified-amateurs-pamsnusnu | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: PURPLE BITCH | custom.verified-amateurs-purple-bitch | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: REISLIN | custom.verified-amateurs-reislin | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: SECRETCRUSH | custom.verified-amateurs-secretcrush | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: SHAIDEN ROUGE | custom.verified-amateurs-shaiden-rouge | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: SOLAZOLA | custom.verified-amateurs-solazola | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: TESSA WINTERS | custom.verified-amateurs-tessa-winters | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: TINNA ANGEL | custom.verified-amateurs-tinna-angel | - | NO_GUIDE_HIT |
| Adult | VERIFIED AMATEURS: YINYLEON | custom.verified-amateurs-yinyleon | - | NO_GUIDE_HIT |
| Adult | Veronica Avluv | custom.24-7-xxx-veronica-avluv | - | NO_GUIDE_HIT |
| Adult | Violet Myers | custom.24-7-xxx-violet-myers | - | NO_GUIDE_HIT |
| Adult | Vivid TV Europe | VividTVEurope.uk | - | NO_GUIDE_HIT |
| Adult | Vixen | custom.vixen | - | NO_GUIDE_HIT |
| Adult | Wank It Now | custom.xxx-wank-it-now | - | NO_GUIDE_HIT |
| Adult | Xy Max | custom.xxx-xy-max | - | NO_GUIDE_HIT |
| Argentina | AlternaTV [ ] | AlternaTV.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Azahares Radiovisual Multimedia | AzaharesRadiovisualMultimedia.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Chamame TV | ChamameTV.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Cosmos Tv | CosmosTv.ar@HD | - | NO_GUIDE_HIT |
| Argentina | La 100 | La100.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Primired [ ] | Primired.ar@HD | - | NO_GUIDE_HIT |
| Argentina | Retroclub | custom.retroclub-ar-music | - | NO_GUIDE_HIT |
| Argentina | Xtrema Accion | XtremaAccion.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Xtrema Cine Clasico | XtremaCineClasico.ar@SD | - | NO_GUIDE_HIT |
| Argentina | Xtrema Terror | XtremaTerror.ar@SD | - | NO_GUIDE_HIT |
| Australia | INTV Australia | INTVAustralia.au@SD | - | NO_GUIDE_HIT |
| Australia | Racing Victoria | RacingAustralia.intl | - | NO_GUIDE_HIT |
| Austria | Antenne Kaernten | AntenneKaernten.at@SD | - | NO_GUIDE_HIT |
| Austria | Antenne Steiermark | AntenneSteiermark.at@SD | - | NO_GUIDE_HIT |
| Austria | Red Bull TV AU | RedBullTV.at@AU | - | NO_GUIDE_HIT |
| Austria | Red Bull TV BR | RedBullTV.at@BR | - | NO_GUIDE_HIT |
| Austria | Red Bull TV DE | RedBullTV.at@DE | - | NO_GUIDE_HIT |
| Austria | Red Bull TV ES | RedBullTV.at@ES | - | NO_GUIDE_HIT |
| Austria | Red Bull TV US | RedBullTV.at@US | - | NO_GUIDE_HIT |
| Bangladesh | RTV | RTV.bd | RTV.bd | MAPPED_NOT_CURRENTLY_FOUND |
| Bangladesh | Amar Bangla | amarbangla.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ananda TV | AnandaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Asian TV | AsianTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | ATN Bangla | ATNBangla.bd | - | NO_GUIDE_HIT |
| Bangladesh | ATN News | ATNNews.bd | - | NO_GUIDE_HIT |
| Bangladesh | ATV USA | ATVUSA.us@SD | - | NO_GUIDE_HIT |
| Bangladesh | Bangla TV | BanglaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Bangla Vision | BanglaVision.bd | - | NO_GUIDE_HIT |
| Bangladesh | Banglar Kontho 24 | BanglarKontho24.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Bijoy TV | BijoyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Biswa Bangla 24 | BiswaBangla24.us@SD | - | NO_GUIDE_HIT |
| Bangladesh | Boishakhi TV | BoishakhiTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | BTV Chattogram | BTVChattogram.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 1 | Channel1.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 16 | Channel16.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 24 | Channel24.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 52 | Channel52.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel 9 | Channel9.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel Europe | ChannelEurope.uk | - | NO_GUIDE_HIT |
| Bangladesh | Channel I | ChannelI.bd | - | NO_GUIDE_HIT |
| Bangladesh | Channel S | ChannelS.bd | - | NO_GUIDE_HIT |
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
| Bangladesh | Duronto TV | DurontoTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Ekattor TV | EkattorTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ekhon TV | EkhonTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Ekushey TV | EkusheyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Enter TV | EnterTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | G Series Drama | GSeriesDrama.bd | - | NO_GUIDE_HIT |
| Bangladesh | G TV | GaziTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | GAZI TV | GaziTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | Global TV | GlobalTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Independent TV | IndependentTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | JA TV | JATV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jago News 24 | JagoNews24.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jalsha Bangla BD | JalshaBanglaBD.bd | - | NO_GUIDE_HIT |
| Bangladesh | Jamuna TV | JamunaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Matribhumi TV | MatribhumiTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | ME TV | METV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Mohona TV | MohonaTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Movie Bangla | MovieBangla.bd | - | NO_GUIDE_HIT |
| Bangladesh | MUSIC BANGLA | MUSICBANGLA | - | NO_GUIDE_HIT |
| Bangladesh | Music Bangla | MusicBangla.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | My TV | MyTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Nagorik TV | NagorikTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | News 24 | News24.bd | - | NO_GUIDE_HIT |
| Bangladesh | Nexus TV | NexusTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Nexus TV | NexusTV.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | NRB | custom.bdix.nrb-hd | - | NO_GUIDE_HIT |
| Bangladesh | NRB TV | NRBTV.ca | - | NO_GUIDE_HIT |
| Bangladesh | NTV | NTV-IN | - | NO_GUIDE_HIT |
| Bangladesh | NTV | NTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Probashi TV | ProbashiTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Rajdhani TV | RajdhaniTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | SA TV | SATV.bd | - | NO_GUIDE_HIT |
| Bangladesh | Shikor TV Canada | custom.shikortvcanada | - | NO_GUIDE_HIT |
| Bangladesh | Somoy TV | SomoyNewsTV.bd | - | NO_GUIDE_HIT |
| Bangladesh | SRK | SRK.bd | - | NO_GUIDE_HIT |
| Bangladesh | Star News | StarNews.bd@SD | - | NO_GUIDE_HIT |
| Bangladesh | TBN 24 USA | bd.tbn.24.usa.bd | - | NO_GUIDE_HIT |
| Bangladesh | TBN24 | TBN24.us | - | NO_GUIDE_HIT |
| Bangladesh | Thikana TV | ThikanaTV.us | - | NO_GUIDE_HIT |
| Bangladesh | Time Television | TimeTelevision.us | - | NO_GUIDE_HIT |
| Bangladesh | Vision 24 | vision.24.bd | - | NO_GUIDE_HIT |
| Brazil | AXN (Brazil) | AXN.br@SD | AXN.br | MAPPED_NOT_CURRENTLY_FOUND |
| Brazil | +MaisUm | PlusMaisUm.br@HD | - | NO_GUIDE_HIT |
| Brazil | Classique TV | ClassiqueTV.br@SD | - | NO_GUIDE_HIT |
| Brazil | Lamore Rock Show WebTV | LamoreRockShowWebTV.br@SD | - | NO_GUIDE_HIT |
| Brazil | Rádio Temas de Novelas | custom.radio-temas-de-novelas-br-music | - | NO_GUIDE_HIT |
| Bulgaria | Diema | Diema.bg@SD | Diema.bg | MAPPED_NOT_CURRENTLY_FOUND |
| Bulgaria | Magic TV (Bulgaria) | MagicTV.bg@SD | MagicTV.bg | MAPPED_NOT_CURRENTLY_FOUND |
| Bulgaria | Arena Life | cinebox.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | BOX TV | BOXTV.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | bTV Lady | bTVLady.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | CineStar 1 Bulgaria | CineStar1Bulgaria.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | CineStar Action Bulgaria | CineStarActionBulgaria.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | City TV (Bulgaria) | CityTV.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | DSTV (Bulgaria) | DSTV.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | FILMBOX+ Emotion Bulgaria | FILMBOXPlusEmotion.pl@Bulgaria | - | NO_GUIDE_HIT |
| Bulgaria | FILMBOX+ Love & Crime Bulgaria | FILMBOXPlusLoveCrime.pl@Bulgaria | - | NO_GUIDE_HIT |
| Bulgaria | FILMBOX+ One Bulgaria | FILMBOXPlusOne.pl@Bulgaria | - | NO_GUIDE_HIT |
| Bulgaria | Hit Mix Music | HitMixMusic.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | Movie Star | MovieStar.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | Tiankov Folk | TiankovFolk.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | Tiankov Orient Folk | TiankovOrientFolk.bg@SD | - | NO_GUIDE_HIT |
| Bulgaria | TV1000 | TV1000.bg@SD | - | NO_GUIDE_HIT |
| Canada | Stingray Cozy Cafe | custom.stingray-cozy-cafe-ca-music | jtv3481 | MAPPED_NOT_CURRENTLY_FOUND |
| Canada | Stingray Euro Hits | custom.stingray-euro-hits-ca-music | US4700002UF | MAPPED_NOT_CURRENTLY_FOUND |
| Canada | Stingray Romance Latino | StingrayRomanceLatino.ca@SD | USBD3500017CE | MAPPED_NOT_CURRENTLY_FOUND |
| Canada | Stingray Today's Latin Pop | StingrayTodaysLatinPop.ca@SD | USBD3500009Y3 | MAPPED_NOT_CURRENTLY_FOUND |
| Canada | Canada One | CanadaOne.ca | - | NO_GUIDE_HIT |
| Canada | Eawaz TV | EawazTV.ca@SD | - | NO_GUIDE_HIT |
| Canada | Pamir TV | PamirTV.ca@SD | - | NO_GUIDE_HIT |
| Canada | Stingray Adult Pop | custom.stingray-adult-pop-ca-music | - | NO_GUIDE_HIT |
| Canada | Stingray Cityscapes | custom.stingray-cityscapes-ca-music | - | NO_GUIDE_HIT |
| Canada | Stingray Everything '80s | StingrayEverything80s.ca@SD | - | NO_GUIDE_HIT |
| Canada | Stingray Holiday Hits | StingrayHolidayHits.ca@SD | - | NO_GUIDE_HIT |
| Canada | Stingray iConcerts | StingrayiConcerts.ca@HD | - | NO_GUIDE_HIT |
| Canada | Stingray Movies Music | custom.stingray-movies-music-ca | - | NO_GUIDE_HIT |
| Canada | Stingray Rock Alternative | StingrayRockAlternative.ca | - | NO_GUIDE_HIT |
| Canada | Stingray Urban Beat | custom.stingray-urban-beat-ca-music | - | NO_GUIDE_HIT |
| Chile | 13 Festival | 13Festival.cl@SD | - | NO_GUIDE_HIT |
| Chile | Genial TV | GenialTV.cl@SD | - | NO_GUIDE_HIT |
| Chile | La Clave | LaClave.cl@SD | - | NO_GUIDE_HIT |
| Chile | La Granja TV | LaGranjaTV.cl@SD | - | NO_GUIDE_HIT |
| Chile | Pauta | Pauta.cl@SD | - | NO_GUIDE_HIT |
| Chile | Retromusica Television | RetromusicaTelevision.cl@SD | - | NO_GUIDE_HIT |
| Chile | Ritoque TV | RitoqueTV.cl@SD | - | NO_GUIDE_HIT |
| Chile | Sabor TV | SaborTV.cl@SD | - | NO_GUIDE_HIT |
| Chile | Sensacion Costa | SensacionCosta.cl@SD | - | NO_GUIDE_HIT |
| Chile | Solo Bailalo | SoloBailalo.cl@SD | - | NO_GUIDE_HIT |
| Chile | TCM Latin America Chile | TCMLatinAmerica.us@Chile | - | NO_GUIDE_HIT |
| China | CCTV-Storm Music | CCTVStormMusic.cn@HD | - | NO_GUIDE_HIT |
| China | CCTV-Storm Theater | CCTVStormTheater.cn@HD | - | NO_GUIDE_HIT |
| China | CCTV-The First Theater | CCTVTheFirstTheater.cn@HD | - | NO_GUIDE_HIT |
| China | Harbin Movie Channel | HarbinMovieChannel.cn@SD | - | NO_GUIDE_HIT |
| Colombia | Canal Cine Dios | custom.canal-cine-dios-co-movie | - | NO_GUIDE_HIT |
| Colombia | La Kalle | custom.la-kalle-co-music | - | NO_GUIDE_HIT |
| Colombia | MCI Television | custom.mci-television-co-movie | - | NO_GUIDE_HIT |
| Colombia | Radiola TV | RadiolaTV.co@SD | - | NO_GUIDE_HIT |
| Colombia | Ranchenato TV | RanchenatoTV.co@SD | - | NO_GUIDE_HIT |
| Colombia | Reyali | Reyali.co@SD | - | NO_GUIDE_HIT |
| Colombia | Rumba TV | RumbaTV.co@SD | - | NO_GUIDE_HIT |
| Costa Rica | 88 Stereo | 88Stereo.cr@SD | - | NO_GUIDE_HIT |
| Costa Rica | Conexión Positiva Televisión | custom.conexion-positiva-television-cr-music | - | NO_GUIDE_HIT |
| Costa Rica | IQ Channel | IQChannel.cr@SD | - | NO_GUIDE_HIT |
| Costa Rica | Oldies Hits | custom.oldies-hits-cr-music | - | NO_GUIDE_HIT |
| Costa Rica | SOY Plancha TV | SOYPlanchaTV.cr@SD | - | NO_GUIDE_HIT |
| Costa Rica | Urbano TV | UrbanoTV.cr@SD | - | NO_GUIDE_HIT |
| Costa Rica | Video Tour Channel | custom.video-tour-channel-cr-music | - | NO_GUIDE_HIT |
| Costa Rica | Vintage Music | VintageMusic.cr@SD | - | NO_GUIDE_HIT |
| Costa Rica | VM Latino | VMLatino.cr@SD | - | NO_GUIDE_HIT |
| Czech Republic | HBO (Czech Republic) | HBO.cz@SD | HBO.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Czech Republic | AXN Black (United States) Czech Republic | AXNBlack.us@CzechRepublic | - | NO_GUIDE_HIT |
| Czech Republic | AXN CEE Czech Republic | AXNCEE.es@CzechRepublic | - | NO_GUIDE_HIT |
| Czech Republic | FILMBOX+ Comedy Czechia | FILMBOXPlusComedy.pl@Czechia | - | NO_GUIDE_HIT |
| Czech Republic | FILMBOX+ Emotion Czechia | FILMBOXPlusEmotion.pl@Czechia | - | NO_GUIDE_HIT |
| Czech Republic | FILMBOX+ Hits Czechia | FILMBOXPlusHits.pl@Czechia | - | NO_GUIDE_HIT |
| Czech Republic | FILMBOX+ One Czechia | FILMBOXPlusOne.pl@Czechia | - | NO_GUIDE_HIT |
| Czech Republic | Ocko Gold | OckoGold.cz@SD | - | NO_GUIDE_HIT |
| Czech Republic | Slager Muzika | SlagerMuzika.cz@SD | - | NO_GUIDE_HIT |
| Czech Republic | Slager Original | SlagerOriginal.cz@SD | - | NO_GUIDE_HIT |
| Documentaries | 4K Travel | Travel.us | 4K.TRAVEL.TV.distro | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Documentary+ USA | Documentary.us | Documentary+.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Escape TV | 672a67138e0fe64b11195701 | 6944 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | House of Crime | HouseOfCrime.us | IN4600004HW | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | InFast | INFAST.nl | INBA4900004W9 | USBA300022JX | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | InWild | INWILD.nl | INBA4900007JX | jtv3389 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Life+Style | LifeStyle.us | IN2400001L0 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Nature Time | NatureTime.us | IN2100014K1 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Wheel World | WheelWorld.us | IN460000250 | MAPPED_NOT_CURRENTLY_FOUND |
| Documentaries | Adventure Earth | AdventureEarth.us | - | NO_GUIDE_HIT |
| Documentaries | Alone | Alone.us | - | NO_GUIDE_HIT |
| Documentaries | Autentic Adventure Earth | AutenticAdventureEarth.us | - | NO_GUIDE_HIT |
| Documentaries | Autentic History | AutenticHistory.de | - | NO_GUIDE_HIT |
| Documentaries | CGTN Documentary | CGTNDocumentary.cn | - | NO_GUIDE_HIT |
| Documentaries | Deadly Women | custom.deadlywomen | - | NO_GUIDE_HIT |
| Documentaries | Inside Crime | InsideCrime.us | - | NO_GUIDE_HIT |
| Documentaries | Love the Planet | LoveThePlanet.us | - | NO_GUIDE_HIT |
| Documentaries | Mystery TV | MysteryTV.us | - | NO_GUIDE_HIT |
| Documentaries | Nat Geo TV | NatGeoTV.us | - | NO_GUIDE_HIT |
| Documentaries | PBS Arts | PBSArts.us | - | NO_GUIDE_HIT |
| Documentaries | The Pet Collective India | ThePetCollective.us@India | - | NO_GUIDE_HIT |
| Documentaries | Watch Mojo | WatchMojo.us | - | NO_GUIDE_HIT |
| Documentaries | Wild Planet | WildPlanet.us | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Animal Planet (Czech Republic) | AnimalPlanet.cz@SD | ANIMALPLANET.cz | Animal.Planet.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Animal Planet (Hungary) | AnimalPlanet.hu@SD | AnimalPlanet.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Discovery Channel (Czech Republic) | DiscoveryChannel.cz@SD | DISCOVERYCHANNEL.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Discovery Channel (Hungary) | DiscoveryChannel.hu@SD | DiscoveryChannel.hu | Discovery.Channel.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Discovery Channel (Italy) | DiscoveryChannel.it@SD | Discovery.Channel.it | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Discovery Turbo (United States) | DiscoveryTurbo.us@SD | DiscoveryTurbo.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Food Network (Czech Republic) | FoodNetwork.cz@SD | FOODNETWORK.cz | Food.Network.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | History (Hungary) | History.hu@SD | HISTORY.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | History (Poland) | History.pl@SD | HISTORY.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Investigation Discovery (Hungary) | InvestigationDiscovery.hu@SD | InvestigationDiscovery.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic (Czech Republic) | NationalGeographic.cz@SD | NATIONALGEOGRAPHIC.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic (Hungary) | NationalGeographic.hu@SD | NationalGeographic.hu | National.Geographic.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic (Mexico) | NationalGeographic.mx@SD | NationalGeographic.mx | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic (Poland) | NationalGeographic.pl@SD | NationalGeographic.pl | National.Geographic.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic Wild (Czech Republic) | NationalGeographicWild.cz@SD | National.Geographic.Wild.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | National Geographic Wild (Hungary) | NationalGeographicWild.hu@SD | NationalGeographicWild.hu | National.Geographic.Wild.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Spektrum (Czech Republic) | Spektrum.cz@SD | SPEKTRUM.cz | Spektrum.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Spektrum (Hungary) | Spektrum.hu@SD | Spektrum.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Travel Channel | TravelChannel.us@SD | TravelChannel.us | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Viasat Explore (Czech Republic) | ViasatExplore.cz@SD | ViasatExplore.cz | Viasat.Explore.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Viasat History (Czech Republic) | ViasatHistory.cz@SD | VIASATHISTORY.cz | Viasat.History.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | Viasat Nature (Czech Republic) | ViasatNature.cz@SD | VIASATNATURE.cz | Viasat.Nature.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Documentary & Wildlife | 4K Travel | custom.bdix.4k-travel-us | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Asharq Discovery | AsharqDiscovery.sa@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Asharq Documentary | AsharqDocumentary.sa@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Atlas | Atlas.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Autentic History | AutenticHistory.de@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | BBC Earth Czechia | BBCEarth.uk@Czechia | - | NO_GUIDE_HIT |
| Documentary & Wildlife | BBC Earth Hungary | BBCEarth.uk@Hungary | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Bon Voyage | BonVoyage.us | - | NO_GUIDE_HIT |
| Documentary & Wildlife | CCTV-Weapon & Technology | CCTVWeaponTechnology.cn@HD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | CGTN Documentary | custom.cgtn-docment | - | NO_GUIDE_HIT |
| Documentary & Wildlife | China Travel | ChinaTravel.cn@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | ClickTV Chile | ClickTVChile.cl@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovering China | DiscoveringChina.cn@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery Channel Latin America | DiscoveryChannelLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery Science Latin America | DiscoveryScienceLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery Theater Latin America | DiscoveryTheaterLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery Turbo (Italy) | DiscoveryTurbo.it@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery Turbo Latin America | DiscoveryTurboLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Discovery World | DiscoveryWorld.us@LatinAmerica | - | NO_GUIDE_HIT |
| Documentary & Wildlife | DUST | custom.dust-us-movie | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Escape TV | EscapeTV.us | - | NO_GUIDE_HIT |
| Documentary & Wildlife | FilmRise Forensic Files [ ] | FilmRiseForensicFiles.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | History 2 Latin America | History2LatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Documentary & Wildlife | History Asia | HistoryAsia.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | History Latin America | HistoryLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Investigation Discovery (Czech Republic) | InvestigationDiscovery.cz@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | INWILD | INWILD.nl@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Italiana | Italiana.it@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Love Nature en Espanol | LoveNatureenEspanol.us@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Love The Planet | LoveThePlanet.es@EN | - | NO_GUIDE_HIT |
| Documentary & Wildlife | MWD Documentary | MWDDocumentary.mm@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Nano | Nano.ru@HD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | NatureTime AU | NatureTime.ca@AU | - | NO_GUIDE_HIT |
| Documentary & Wildlife | O'zbekiston Tarixi | OzbekistonTarixi.uz@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Persiana Docs | PersianaDocs.fr@HD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Persiana Travel | PersianaTravel.fr@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | RT Documentary Russian | RTDocumentary.ru@Russian | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Smotrim 100% Fakty | Smotrim100Fakty.ru@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | Viasat Nature (Ukraine) | ViasatNature.ua@SD | - | NO_GUIDE_HIT |
| Documentary & Wildlife | WaterBear | WaterBear.ch@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Bonches Latinos TV | BonchesLatinosTV.do | - | NO_GUIDE_HIT |
| Dominican Republic | Boreal | Boreal.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | CDN Deportes | CDNDeportes.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Colimdo TV | ColimdoTV.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Ecovision | Ecovision.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Fuego TV | FuegoTV.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Maimon TV Canal 3 | MaimonTVCanal3.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Makao TV | MakaoTV.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Mega Cine TV | MegaCineTV.do@HD | - | NO_GUIDE_HIT |
| Dominican Republic | Siembra TV (Dominican Republic) | SiembraTV.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Tele Dominicana TV | TeleDominicanaTV.do@SD | - | NO_GUIDE_HIT |
| Dominican Republic | Tiguerito TV | TigueritoTV.do@HD | - | NO_GUIDE_HIT |
| Dominican Republic | Topical Moon RD | TopicalMoonRD.do@HD | - | NO_GUIDE_HIT |
| Dominican Republic | TV Exitos | TVExitos.do@SD | - | NO_GUIDE_HIT |
| Estonia | Best of Dance TV | BestofDanceTV.ee@SD | - | NO_GUIDE_HIT |
| Estonia | DanceTV Algorhythm | DanceTVAlgorhythm.ee@SD | - | NO_GUIDE_HIT |
| Estonia | DanceTV House Floor | DanceTVHouseFloor.ee@SD | - | NO_GUIDE_HIT |
| Estonia | DanceTV Techno Warehouse | DanceTVTechnoWarehouse.ee@SD | - | NO_GUIDE_HIT |
| Estonia | Vantage Rock | VantageRock.ee@HD | - | NO_GUIDE_HIT |
| France | M6 Music | M6Music.fr@SD | M6Music.fr | MAPPED_NOT_CURRENTLY_FOUND |
| France | TF1 Series Films | TF1SeriesFilms.fr@SD | TF1Series-Films.fr | MAPPED_NOT_CURRENTLY_FOUND |
| France | 4Kurd | 4Kurd.fr@SD | - | NO_GUIDE_HIT |
| France | P2M TV | P2MTV.fr@SD | - | NO_GUIDE_HIT |
| France | Persiana Cinema | PersianaCinema.fr@SD | - | NO_GUIDE_HIT |
| France | Persiana SetMix | custom.persiana-setmix-fr-music | - | NO_GUIDE_HIT |
| France | Qwest TV Jazz & Beyond | QwestTVJazzBeyond.fr@SD | - | NO_GUIDE_HIT |
| France | ScreamIN | ScreamIN.fr@SD | - | NO_GUIDE_HIT |
| Germany | Deluxe Lounge | DeluxeLounge.de@SD | DeluxeLounge.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | Folx Music Television | FolxMusicTelevision.de@SD | FOLXMUSICTELEVISION.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | Lausitzwelle | Lausitzwelle.de@SD | LAUSITZWELLE.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | MTV (Germany) | MTV.de@SD | MTV.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | One Music Television | OneMusicTelevision.de@SD | ONEMUSICTELEVISION.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | Zwei Music Television | ZweiMusicTelevision.de@SD | ZWEIMUSICTELEVISION.de | MAPPED_NOT_CURRENTLY_FOUND |
| Germany | Adria Music Television | AdriaMusicTelevision.de@SD | - | NO_GUIDE_HIT |
| Germany | Bibel TV Musik | BibelTVMusik.de@SD | - | NO_GUIDE_HIT |
| Germany | Cine 666 by Pluto TV | Cine666byPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Action by Pluto TV | CineActionbyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine by Pluto TV | CinebyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Catastrophe by Pluto TV | CineCatastrophebyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine d'Asie by Pluto TV | CinedAsiebyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Horreur by Pluto TV | CineHorreurbyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Retro by Pluto TV | CineRetrobyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Romance by Pluto TV | CineRomancebyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Sci-Fi by Pluto TV | CineSciFibyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Thrillers by Pluto TV | CineThrillersbyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | Cine Western by Pluto TV | CineWesternbyPlutoTV.de@FR | - | NO_GUIDE_HIT |
| Germany | DASDING 90.8 | DASDING908.de@SD | - | NO_GUIDE_HIT |
| Germany | Deluxe Dance | DeluxeDance.de@SD | - | NO_GUIDE_HIT |
| Germany | Finest TV [ ] | FinestTV.de@SD | - | NO_GUIDE_HIT |
| Germany | Graham Norton Germany | GrahamNortonGermany.intl | - | NO_GUIDE_HIT |
| Germany | Medium (Germany) | Medium.de@ES | - | NO_GUIDE_HIT |
| Germany | One Adria | OneAdria.de@SD | - | NO_GUIDE_HIT |
| Germany | Pluto TV 90's Classics | PlutoTV90sClassics.de@FR | - | NO_GUIDE_HIT |
| Germany | Pluto TV Alberto Sordi | PlutoTVAlbertoSordi.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Bud & Terence (Germany) | PlutoTVBudTerence.de@DACH | - | NO_GUIDE_HIT |
| Germany | Pluto TV Catastrofes | PlutoTVCatastrofes.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Christmas tutto l'anno | PlutoTVChristmastuttolanno.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cine Comedia (Germany) | PlutoTVCineComedia.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cine de autor | PlutoTVCinedeautor.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cine Romantico | PlutoTVCineRomantico.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cinema Italiano | PlutoTVCinemaItaliano.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cinema Orientale | PlutoTVCinemaOrientale.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Comedias Romanticas | PlutoTVComediasRomanticas.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Comedies Cultes | PlutoTVComediesCultes.de@FR | - | NO_GUIDE_HIT |
| Germany | Pluto TV Cult Films (Germany) | PlutoTVCultFilms.de@GB | - | NO_GUIDE_HIT |
| Germany | Pluto TV Family Movie Club | PlutoTVFamilyMovieClub.de@GB | - | NO_GUIDE_HIT |
| Germany | Pluto TV Fantasy & Horror | PlutoTVFantasyHorror.de@GB | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film (Germany) | PlutoTVFilm.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film Azione | PlutoTVFilmAzione.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film Commedia | PlutoTVFilmCommedia.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film Romantici | PlutoTVFilmRomantici.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film Storici | PlutoTVFilmStorici.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Film Thriller | PlutoTVFilmThriller.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Haialarm | PlutoTVHaialarm.de@DACH | - | NO_GUIDE_HIT |
| Germany | Pluto TV Invasion Alien | PlutoTVInvasionAlien.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Legami Letali | PlutoTVLegamiLetali.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Movies GB | PlutoTVMovies.de@GB | - | NO_GUIDE_HIT |
| Germany | Pluto TV Notti di Passione | PlutoTVNottidiPassione.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Psycho | PlutoTVPsycho.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Serie Sci-Fi | PlutoTVSerieSciFi.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Toto | PlutoTVToto.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Western ES | PlutoTVWestern.de@ES | - | NO_GUIDE_HIT |
| Germany | Pluto TV Western IT | PlutoTVWestern.de@IT | - | NO_GUIDE_HIT |
| Germany | Pluto TV Westerns (Germany) | PlutoTVWesterns.de@GB | - | NO_GUIDE_HIT |
| Germany | Pluto TV Zombies | PlutoTVZombies.de@ES | - | NO_GUIDE_HIT |
| Germany | SensaCine TV x Pluto | SensaCineTVxPluto.de@ES | - | NO_GUIDE_HIT |
| Germany | TV Bozsike Hamburg | TVBozsikeHamburgHD.de@HD | - | NO_GUIDE_HIT |
| Germany | World of Freesports | WorldofFreesports.de@SD | - | NO_GUIDE_HIT |
| Greece | Baraza TV | BarazaTV.gr@SD | - | NO_GUIDE_HIT |
| Greece | Baraza TV Deep House | BarazaTVDeepHouse.gr@SD | - | NO_GUIDE_HIT |
| Greece | Baraza TV Relaxing | BarazaTVRelaxing.gr@SD | - | NO_GUIDE_HIT |
| Greece | Messatida TV | MessatidaTV.gr@SD | - | NO_GUIDE_HIT |
| Greece | NRG 91 | NRG91.gr@SD | - | NO_GUIDE_HIT |
| Greece | Play TV (Greece) | PlayTV.gr@SD | - | NO_GUIDE_HIT |
| Hungary | Slager TV | SlagerTV.hu@SD | SlagerTV.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Hungary | AMC Europe Hungary | AMCEurope.uk@Hungary | - | NO_GUIDE_HIT |
| Hungary | AXN Black (United States) Hungary | AXNBlack.us@Hungary | - | NO_GUIDE_HIT |
| Hungary | AXN CEE | AXNCEE.es@Hungary | - | NO_GUIDE_HIT |
| Hungary | Cinemax 2 Central Europe | Cinemax2CentralEurope.hu@SD | - | NO_GUIDE_HIT |
| Hungary | Cinemax Central Europe | CinemaxCentralEurope.hu@SD | - | NO_GUIDE_HIT |
| Hungary | Film Cafe | FilmCafe.hu@Hungary | - | NO_GUIDE_HIT |
| Hungary | Film+ (Hungary) | FilmPlus.hu@SD | - | NO_GUIDE_HIT |
| Hungary | FILMBOX+ Emotion Hungary | FILMBOXPlusEmotion.pl@Hungary | - | NO_GUIDE_HIT |
| Hungary | FILMBOX+ Hits Hungary | FILMBOXPlusHits.pl@Hungary | - | NO_GUIDE_HIT |
| Hungary | Oxygen Music | OxygenMusic.hu@HD | - | NO_GUIDE_HIT |
| Indian Bangla | Bangla Jago | BanglaJago.in@SD | 3019 | Bangla.Jago.in | jtv3019 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | Bangla Jago TV | BanglaJagoTV.in | 3019 | Bangla.Jago.in | jtv3019 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | Prime TV | custom.tentvprime | PrimeTV.in | 1695 | Prime.TV.in | jtv1695 | ts1278 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | Tara TV | TaraTV.in | Tara.TV.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | ZB Cinema | ZBCinema.in | 3322 | jtv3322 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Bangla | B Prime Bangla | BPrimeBangla.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | Bangla Plus | BanglaPlus.in | - | NO_GUIDE_HIT |
| Indian Bangla | Jhankar TV | JhankarTV.ca | - | NO_GUIDE_HIT |
| Indian Bangla | JTV Bangla | JTVBangla.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | JTV Classic | JTVClassic.in | - | NO_GUIDE_HIT |
| Indian Bangla | Orange Bangla TV | OrangeBanglaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Bangla | Rana Cable Movie | custom.ranacables | - | NO_GUIDE_HIT |
| Indian Bangla | Sananda | SanandaTV.in | - | NO_GUIDE_HIT |
| Indian Bangla | Sananda TV | custom.sananda-tv | - | NO_GUIDE_HIT |
| Indian Bangla | SNB Cinema | SNBCinema.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Ananda Barta | AnandaBarta.in@SD | 1796 | Ananda.Barta.in | jtv1796 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Comedy Tadka | ComedyTadka.intl | 6939 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Ekamra Bharat Odia | EkamraBharatOdia.in@SD | EkamraBharatOdia.in | ts1196 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Friends TV | FriendsTV.in@SD | Friends.TV.in | jtv2354 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Global Punjab | GlobalPunjab.in | 2019 | Global.Punjab.in | jtv2019 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Metro TV (India) | MetroTV.in@SD | jtv3406 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Namma Bangalore | NammaBangalore.in@SD | 3237 | Namma.Bangalore.in | jtv3237 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Parvasi TV | ParvasiTV.in@HD | 4908 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Pear TV | PearTV.in@SD | LIVETV_LIVETVCHANNEL_PEARS_TV | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Sarv Dharm Sangam | SarvDharmSangam.in@SD | 6926 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Shemaroo Umang | ShemarooUmang.in@SD | ShemarooUmang.in | 143779 | SHEMAROO.UMANG.in | Shemaroo.Umang.in | jtv2078 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Suriyan TV | SuriyanTV.in@SD | ts1384 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | The Q India | TheQIndia.us@SD | The.Q.India.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Utsav Plus | ducktvPLUS.sk | ducktvPLUS.sk@SD | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | Zingabad | Zingabad.in@SD | 7258 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Entertainment | And Picture | and_picture | - | NO_GUIDE_HIT |
| Indian Entertainment | Apna Punjab TV (Canada) | ApnaPunjabTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Apna Punjab TV (India) | ApnaPunjabTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Asianet Middle East | AsianetMiddleEast.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | BT TV | BTTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | C Malayalam TV | CMalayalamTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | CC NET | CCNET.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | CCV | CCV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Citi Channel Online | CitiChannelOnline.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | City Channel | CityChannelHD.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | City Vision Kannur | CityVisionKannur.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Colors MENA | ColorsMENA.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Colors MENA | ColorsMENA.in@HD | - | NO_GUIDE_HIT |
| Indian Entertainment | Colors Rishtey Americas | ColorsRishteyAmericas.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Drishya TV | DrishyaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Drisya TV | DrisyaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Epic TV Digital | EpicTV.in@Digital | - | NO_GUIDE_HIT |
| Indian Entertainment | Flowers US | Flowers.us | - | NO_GUIDE_HIT |
| Indian Entertainment | Gaunda Punjab TV | GaundaPunjabTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | GNT | GNT.in | - | NO_GUIDE_HIT |
| Indian Entertainment | GTC Punjabi UK | GTCPunjabi.in@UK | - | NO_GUIDE_HIT |
| Indian Entertainment | GTC Punjabi US | GTCPunjabi.in@US | - | NO_GUIDE_HIT |
| Indian Entertainment | iPlus TV | iPlusTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | JTBS Classic | JTBSClassic.in@Main | - | NO_GUIDE_HIT |
| Indian Entertainment | K7 Keralam Channel | K7KeralamChannel.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Kairali Arabia | KairaliArabia.in | - | NO_GUIDE_HIT |
| Indian Entertainment | KCM India | KCM.sg@India | - | NO_GUIDE_HIT |
| Indian Entertainment | KCN Kasargod | KCNKasargod.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Kerala Today TV | KeralaTodayTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Kerala Vision | KeralaVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Maha Punjabi | MahaPunjabi.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Malabar Plus | MalabarPlus.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Mango Mobile TV | MangoMobileTV.in@HD | - | NO_GUIDE_HIT |
| Indian Entertainment | Marutam TV | MarutamTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Mei Alai TV | MeiAlaiTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Mh 1 Prime | Mh1Prime.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | MH One Prime | Mh1Prime.in | - | NO_GUIDE_HIT |
| Indian Entertainment | MNTV (Tamil) | MarutamTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | N Vision | NVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Nattuvartha | Nattuvartha.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Network Payyanur | NetworkPayyanur.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | New Vision | NewVisionHD.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | NewStar | NewStar.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | NKR TV Kannada | NKRTVKannada.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | NM Media Channel | NMMediaChannelHD.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Pankh | Pankh.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Pardesi TV | PardesiTV.ca | - | NO_GUIDE_HIT |
| Indian Entertainment | Periyar Vision | PeriyarVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Powran Media [ ] | PowranMedia.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Pravasi Channel | PravasiChannel.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Pulari TV | PulariTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Q TV | QTV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | Rang Rangoli | RangRangoli.in | - | NO_GUIDE_HIT |
| Indian Entertainment | SADA TV | SADATV.in | - | NO_GUIDE_HIT |
| Indian Entertainment | SADA TV | SADATV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Sony Entertainment | sony_entertainmaint_hd | - | NO_GUIDE_HIT |
| Indian Entertainment | South Vision | SouthVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Swantham | Swantham.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Tamilan TV | TamilanTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | TamilVision-TV | TamilVisionTV.ca@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Thanima | Thanima.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Thendral TV | ThendralTV.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | TV BRICS English | TVBRICSEnglish.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | UTV Palakkad | UTVPalakkad.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Vii MEDIA | ViiMEDIA.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Wayanad Vision | WayanadVision.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Wayanad Vision Plus | WayanadVisionPlus.in@SD | - | NO_GUIDE_HIT |
| Indian Entertainment | Zodiak TV | ZodiakTV.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Colour Blind | ColourBlind.intl | 6464 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Ekamra Cinema | EkamraCinema.in | Ekamra.Cinema.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Manoranjan Prime | ManoranjanPrime.in@SD | 154892 | 10000000075992492 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Public Movies | PublicMovies.in@SD | PublicMovies.in@SD | 143686 | 1633 | 577132 | LIVETV_LIVETVCHANNEL_PUBLIC_MOVIES | PUBLIC.MOVIES.in | Public.Movies.in | jtv1633 | ts661 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Thalaa TV | ThalaaTV.in@HD | 6601 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Tolly TV | TollyTV.in | 6613 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Tolly TV | TollyTV.in@HD | 6613 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Movies | Asianet Cinema | AsianetCinema.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | B4U Bhojpuri Plus | B4UBhojpuri.in@Plus | - | NO_GUIDE_HIT |
| Indian Movies | Baiscope TV | BaiscopeTV.in | - | NO_GUIDE_HIT |
| Indian Movies | Bollywood Classic | BollywoodClassic.in | - | NO_GUIDE_HIT |
| Indian Movies | Bollywood OLD | mov.bollywood.old.in | - | NO_GUIDE_HIT |
| Indian Movies | Chhaya Chitram Telugu | ChhayaChitramTelugu.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Epic Bhojpuri Digital | EpicBhojpuri.in@Digital | - | NO_GUIDE_HIT |
| Indian Movies | G series | 019de785-3995-7e6d-9338-21fd1417ccee | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines 2 | Goldmines2.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines Action | GoldminesAction.in | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines Action | GoldminesAction.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Goldmines Movies 2 | goldmines.movies.2.in | - | NO_GUIDE_HIT |
| Indian Movies | Hindi Movie Classic 24 | new.hindi.movie.classic.24 | - | NO_GUIDE_HIT |
| Indian Movies | India Talkies | IndiaTalkies.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Indywood TV | IndywoodTV.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | JTV Classic | custom.jtvclassic | - | NO_GUIDE_HIT |
| Indian Movies | K Cine | KCine.in | - | NO_GUIDE_HIT |
| Indian Movies | Maha Movie | MahaMovie.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Malabar Channel | MalabarChannelLive.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Mango | Mango.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | MH One Movies | MHOneMovies.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Movie Punjab | MoviePunjab.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Shubh Cinema TV | ShubhCinemaTV.in | - | NO_GUIDE_HIT |
| Indian Movies | Soneri Cinema | SoneriCinema.in@SD | - | NO_GUIDE_HIT |
| Indian Movies | Wayanad Vision Movies | WayanadVisionMovies.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Ekamra Musiq | EkamraMusiq.in | Ekamra.Musiq.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | Mastiii | Mastiii.in@SD | Mastiii.in | 143308 | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | One Paschima | OnePaschima.in@SD | One.Paschima.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | Steelbird Music | SteelbirdMusic.in@SD | Steelbird.Music.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | Wah Punjabi | WahPunjabi.in | 6373 | Wah.Punjabi.in | MAPPED_NOT_CURRENTLY_FOUND |
| Indian Music | 7X Punjabi | 7XPunjabi.in | - | NO_GUIDE_HIT |
| Indian Music | Andy Haryana | AndyHaryana.in@SD | - | NO_GUIDE_HIT |
| Indian Music | BritAsiaTV | BritAsiaTV | - | NO_GUIDE_HIT |
| Indian Music | Channel Y | ChannelY | - | NO_GUIDE_HIT |
| Indian Music | DS9 Music | custom.ds9music | - | NO_GUIDE_HIT |
| Indian Music | Hindi Hits | HindiHits.in | - | NO_GUIDE_HIT |
| Indian Music | Hindi Hits | HindiHits.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Kalika TV | KalikaTV.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Oli TV | OliTV.in@SD | - | NO_GUIDE_HIT |
| Indian Music | PTC Punjabi Canada | PTCPunjabiCanada.ca | - | NO_GUIDE_HIT |
| Indian Music | Punjabi Music | PunjabiMusicHD.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Punjabi TV | PunjabiTV.in@SD | - | NO_GUIDE_HIT |
| Indian Music | Rana Cable Music | custom.ranacablemusic | - | NO_GUIDE_HIT |
| Indian Music | SGCN Music | custom.sgcnmusic | - | NO_GUIDE_HIT |
| Indian Music | SRK TV | SRKTV.bd | - | NO_GUIDE_HIT |
| Indian Music | Totalmusic 2000s | Totalmusic2000s.uk | - | NO_GUIDE_HIT |
| Indian Music | Vision Beats | VisionBeats.in@SD | - | NO_GUIDE_HIT |
| Indonesia | Kawanua TV | KawanuaTV.id@SD | - | NO_GUIDE_HIT |
| Indonesia | Lingkar TV | LingkarTV.id@SD | - | NO_GUIDE_HIT |
| International | Al Jazeera | AlJazeera.qa | ts190 | jtv494 | MAPPED_NOT_CURRENTLY_FOUND |
| International | Drive In Movie Channel | custom.driveinmoviechannel | 6594 | MAPPED_NOT_CURRENTLY_FOUND |
| International | IDJTV | IDJTV.rs@SD | IDJTV.rs | MAPPED_NOT_CURRENTLY_FOUND |
| International | Kung Fu+ | KungFuPlus.intl | 6614 | MAPPED_NOT_CURRENTLY_FOUND |
| International | MAX TV | custom.max-tv-az-music | Max.ca2 | MAPPED_NOT_CURRENTLY_FOUND |
| International | MN+ | MNPlus.mn@SD | 143548 | ts210 | jtv477 | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ocko Expres | custom.ockoexpres | OckoExpres.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | Outer Vision TV | OuterVisionTV.intl | 6622 | MAPPED_NOT_CURRENTLY_FOUND |
| International | Sci-Fi World | SciFiWorld.intl | 6599 | MAPPED_NOT_CURRENTLY_FOUND |
| International | Stingray Euro Hits | StingrayEuroHits.us | US4700002UF | MAPPED_NOT_CURRENTLY_FOUND |
| International | Stingray Today's Latin Pop | StingrayTodaysLatinPop.ca | USBD3500009Y3 | MAPPED_NOT_CURRENTLY_FOUND |
| International | TeleHit | TeleHit.mx@SD | Telehit.mx | MAPPED_NOT_CURRENTLY_FOUND |
| International | Teleritmo | Teleritmo.us | TeleRitmo.us | MAPPED_NOT_CURRENTLY_FOUND |
| International | Ócko | Ocko.cz | Ocko.cz@SD | MAPPED_NOT_CURRENTLY_FOUND |
| International | 1Mus | 1Mus | - | NO_GUIDE_HIT |
| International | 2TV | 2TV.lt@SD | - | NO_GUIDE_HIT |
| International | 30A Music | 30AMusic.us | - | NO_GUIDE_HIT |
| International | 4 Music | 4Music.fr@SD | - | NO_GUIDE_HIT |
| International | A2i Music | A2iMusic.sn@SD | - | NO_GUIDE_HIT |
| International | Albania Music | Albania Music | - | NO_GUIDE_HIT |
| International | AlbKanale Music TV | AlbKanaleMusicTV.al@HD | - | NO_GUIDE_HIT |
| International | Allo Cine | AlloCine.cm@SD | - | NO_GUIDE_HIT |
| International | AMC Presents | custom.amcpresents | - | NO_GUIDE_HIT |
| International | AMusic Channel | custom.amusic-channel-ng-music | - | NO_GUIDE_HIT |
| International | Artflix Movie Classics | ARTFLIXMovieClassics.us | - | NO_GUIDE_HIT |
| International | Asia Flix TV | custom.asia-flix-tv-ph-movie | - | NO_GUIDE_HIT |
| International | Audiokiss | Audiokiss.bo@SD | - | NO_GUIDE_HIT |
| International | Aurora Media Films | AuroraMediaFilms.gt@SD | - | NO_GUIDE_HIT |
| International | Baraza Music TV | Baraza Music TV | - | NO_GUIDE_HIT |
| International | BBC World | custom.bbcworld | - | NO_GUIDE_HIT |
| International | Best Thriller TV | BestThrillerTV.intl | - | NO_GUIDE_HIT |
| International | Bigscreen TV | custom.bigscreen-tv-ph-movie | - | NO_GUIDE_HIT |
| International | BIZ Music | custom.biz-music-uz-music | - | NO_GUIDE_HIT |
| International | Blues TV | custom.bluestv | - | NO_GUIDE_HIT |
| International | BOKTV | BOKTV.za@SD | - | NO_GUIDE_HIT |
| International | BRIDGE Rock | BRIDGERock.ru@SD | - | NO_GUIDE_HIT |
| International | CEACOM TV [ ] | CEACOMTV.bo@SD | - | NO_GUIDE_HIT |
| International | Cine Canal | custom.cinecanal | - | NO_GUIDE_HIT |
| International | Cinema (Mongolia) | Cinema.mn@SD | - | NO_GUIDE_HIT |
| International | Cinemax East | CINEMAXEAST | - | NO_GUIDE_HIT |
| International | Cinemax MoreMax | custom.cinemaxmoremax | - | NO_GUIDE_HIT |
| International | Cinevault 80s | Cinevault80s.us | - | NO_GUIDE_HIT |
| International | Cinevault Murder and Mayhem | CinevaultMurder.us | - | NO_GUIDE_HIT |
| International | Claro Musica TV | ClaroMusicaTV.co@SD | - | NO_GUIDE_HIT |
| International | Classique TV | ClassiqueTV.br | - | NO_GUIDE_HIT |
| International | CMC TV | CMCTV.hr | - | NO_GUIDE_HIT |
| International | CMC TV | custom.cmctv | - | NO_GUIDE_HIT |
| International | CMC-USA Country Music Channel | CMCUSACountryMusicChannel.us@SD | - | NO_GUIDE_HIT |
| International | Cowboy Movie Channel | custom.cowboymoviechannel | - | NO_GUIDE_HIT |
| International | Cumbia Mix | CumbiaMix.ar@HD | - | NO_GUIDE_HIT |
| International | Dance TV | DanceTV.us | - | NO_GUIDE_HIT |
| International | DanceHits80 | DanceHits80.ru@SD | - | NO_GUIDE_HIT |
| International | DanceTV Deep House District | DanceTVDeepHouseDistrict.ee@SD | - | NO_GUIDE_HIT |
| International | DBM TV | DBMTV.fr@SD | - | NO_GUIDE_HIT |
| International | DM Sat | custom.dm-sat-rs-music | - | NO_GUIDE_HIT |
| International | DW News | DWNews.de | - | NO_GUIDE_HIT |
| International | Euro Indie Music Chart TV | EuroIndieMusicChartTV.it@SD | - | NO_GUIDE_HIT |
| International | Falastini TV | FalastiniTV.ps@SD | - | NO_GUIDE_HIT |
| International | FashionTV Paris L'Original | FashionTVParisLOriginal.fr@SD | - | NO_GUIDE_HIT |
| International | FashionTV Secrets | FashionTVSecrets.fr@HD | - | NO_GUIDE_HIT |
| International | FILMBOX+ Emotion Bulgaria | FILMBOXPlusEmotion.pl | - | NO_GUIDE_HIT |
| International | FILMBOX+ Festival | FILMBOXPlusFestival.pl | - | NO_GUIDE_HIT |
| International | First Music Channel | FirstMusicChannel.by@SD | - | NO_GUIDE_HIT |
| International | First Music Channel Russia | FirstMusicChannelRussia.by@SD | - | NO_GUIDE_HIT |
| International | FMH Movies | FMHMovies.us@SD | - | NO_GUIDE_HIT |
| International | Folk Klub | FolkKlubTV.au@SD | - | NO_GUIDE_HIT |
| International | Folk TV | FolkTV.mk@SD | - | NO_GUIDE_HIT |
| International | Folx Slovenija | FolxSlovenija.si@SD | - | NO_GUIDE_HIT |
| International | FON Music | FONMusic.us | - | NO_GUIDE_HIT |
| International | Fun Vision | FunVision.be@SD | - | NO_GUIDE_HIT |
| International | Fusion TV | FUSIONTV.mq@SD | - | NO_GUIDE_HIT |
| International | Global Fashion Channel | GlobalFashionChannel.us@SD | - | NO_GUIDE_HIT |
| International | Grand Cinema | GrandCinema.tr@SD | - | NO_GUIDE_HIT |
| International | Gugak TV | GugakTV.kr@SD | - | NO_GUIDE_HIT |
| International | HBO | HBOAsia.sg@SD | - | NO_GUIDE_HIT |
| International | HBO Sur 2 | custom.hbosur2 | - | NO_GUIDE_HIT |
| International | Hero [ ] | Hero.fi@SD | - | NO_GUIDE_HIT |
| International | HMTV (Nigeria) | HMTV.ng@SD | - | NO_GUIDE_HIT |
| International | Hollywood | custom.hollywoodhd | - | NO_GUIDE_HIT |
| International | Horror TV | HorrorTV.intl | - | NO_GUIDE_HIT |
| International | Identite Tele Caraibes | IdentiteTeleCaraibes.mq@SD | - | NO_GUIDE_HIT |
| International | Infinita TV | InfinitaTV.ec@SD | - | NO_GUIDE_HIT |
| International | Isango TV [ ] | IsangoTV.rw@SD | - | NO_GUIDE_HIT |
| International | Itage TV | ItageTV.ng@SD | - | NO_GUIDE_HIT |
| International | Ivoire Channel | IvoireChannel.ci@SD | - | NO_GUIDE_HIT |
| International | Jordan Songs | JordanSongs.jo@SD | - | NO_GUIDE_HIT |
| International | JRTV Jarviradio | JRTVJarviradio.fi@SD | - | NO_GUIDE_HIT |
| International | K100 | K100.is@SD | - | NO_GUIDE_HIT |
| International | Kayhan TV | KayhanTV.af@SD | - | NO_GUIDE_HIT |
| International | Kiss Kiss Italia TV | ATV | - | NO_GUIDE_HIT |
| International | Klape i Tambure TV | KlapeiTambureTV.hr@SD | - | NO_GUIDE_HIT |
| International | Klara | Klara.be@SD | - | NO_GUIDE_HIT |
| International | KN Music TV | KNMusicTV.az@SD | - | NO_GUIDE_HIT |
| International | Konul Music TV | KonulMusicTV.tr | - | NO_GUIDE_HIT |
| International | Konul Music TV | custom.konul-music-tv-az-music | - | NO_GUIDE_HIT |
| International | La Elegida Television | LaElegidaTelevision.uy@SD | - | NO_GUIDE_HIT |
| International | La Top 102.9 | LaTop1029.hn@SD | - | NO_GUIDE_HIT |
| International | La Top 107.7 | LaTop1077.hn@SD | - | NO_GUIDE_HIT |
| International | La-X | LaX.pr@SD | - | NO_GUIDE_HIT |
| International | Live99FM | Live99FM.bq@SD | - | NO_GUIDE_HIT |
| International | Lollywood HD TV | LollywoodHDTV.cd@SD | - | NO_GUIDE_HIT |
| International | Look Thoong TV [ ] | LookThoongTV.la@SD | - | NO_GUIDE_HIT |
| International | LRT Klasika | LRTKlasika.lt@SD | - | NO_GUIDE_HIT |
| International | LRT Opus | LRTOpus.lt@SD | - | NO_GUIDE_HIT |
| International | M-1 | M1.lt@SD | - | NO_GUIDE_HIT |
| International | M1 | M1.ua@SD | - | NO_GUIDE_HIT |
| International | M2 | M2.ua@SD | - | NO_GUIDE_HIT |
| International | M20 Music | M20Music.us | - | NO_GUIDE_HIT |
| International | Maah TV | MaahTV.my@SD | - | NO_GUIDE_HIT |
| International | Magnificent Movies Network | MagnificentMoviesNetwork.us@SD | - | NO_GUIDE_HIT |
| International | Mazzika | Mazzika.eg@SD | - | NO_GUIDE_HIT |
| International | Med Muzik | MedMuzik.tr@SD | - | NO_GUIDE_HIT |
| International | MegaBox | MegaBox.ni@SD | - | NO_GUIDE_HIT |
| International | Metropoli Medios TV | MetropoliMediosTV.ec@SD | - | NO_GUIDE_HIT |
| International | Mi Musica Popular | MiMusicaPopular.us@SD | - | NO_GUIDE_HIT |
| International | Mi Musica Reggaeton | MiMusicaReggaeton.us@SD | - | NO_GUIDE_HIT |
| International | Mi Musica Romantica | MiMusicaRomantica.us@SD | - | NO_GUIDE_HIT |
| International | Mi Musica Salsa | MiMusicaSalsa.us@SD | - | NO_GUIDE_HIT |
| International | Mix Hollywood | MixHollywood.eg@SD | - | NO_GUIDE_HIT |
| International | Mix Hollywood | custom.mixhollywood | - | NO_GUIDE_HIT |
| International | Mongolia Music | custom.mongoliamusic | - | NO_GUIDE_HIT |
| International | Movie Dome Family | MovieDomeFamily.us | - | NO_GUIDE_HIT |
| International | MovieBox | MovieBox.mn@SD | - | NO_GUIDE_HIT |
| International | Movies Action | MoviesAction.sa | - | NO_GUIDE_HIT |
| International | Movies Thriller | MoviesThriller.sa@SD | - | NO_GUIDE_HIT |
| International | MovieSphere UK | custom.moviesphereuk | - | NO_GUIDE_HIT |
| International | Music IL | MusicIL.il@SD | - | NO_GUIDE_HIT |
| International | Music Information Channel | MusicInformationChannel.id@SD | - | NO_GUIDE_HIT |
| International | Music Reload | custom.musicreload | - | NO_GUIDE_HIT |
| International | Music Time | custom.musictime | - | NO_GUIDE_HIT |
| International | Music TV Granada | MusicTVGranada.es@SD | - | NO_GUIDE_HIT |
| International | Muz TV Uzbekistan | MuzTVUzbekistan.uz@SD | - | NO_GUIDE_HIT |
| International | Muzangala TV | MuzangalaTV.ao@SD | - | NO_GUIDE_HIT |
| International | MWD Movies | MWDMovies.mm@SD | - | NO_GUIDE_HIT |
| International | My Cinema | My Cinema | - | NO_GUIDE_HIT |
| International | My Cinema Europe | MyCinemaEurope.ch@SD | - | NO_GUIDE_HIT |
| International | Navahang TV | NavahangTV.fi@SD | - | NO_GUIDE_HIT |
| International | NogoumFMTV | NogoumFMTV.eg@SD | - | NO_GUIDE_HIT |
| International | Noroc TV | NorocTV.md@SD | - | NO_GUIDE_HIT |
| International | Now 90s | Now90s.us | - | NO_GUIDE_HIT |
| International | Number 1 Ask | Number1Ask.tr@SD | - | NO_GUIDE_HIT |
| International | Number 1 Damar | Number1Damar.tr@SD | - | NO_GUIDE_HIT |
| International | Number 1 Dance | Number1Dance.tr@SD | - | NO_GUIDE_HIT |
| International | Number 1 TV | Number1TV.tr@SD | - | NO_GUIDE_HIT |
| International | Oxygen Music | OxygenMusic.us | - | NO_GUIDE_HIT |
| International | Parranda Vallenata | ParrandaVallenata.co@SD | - | NO_GUIDE_HIT |
| International | Persiana Folk | PersianaFolk.fr@HD | - | NO_GUIDE_HIT |
| International | Persiana Nostalgia | PersianaNostalgia.fr@SD | - | NO_GUIDE_HIT |
| International | Persiana Vibe | PersianaVibe.fr@HD | - | NO_GUIDE_HIT |
| International | Play TV (Cameroon) | PlayTV.cm@SD | - | NO_GUIDE_HIT |
| International | PMC Royale | PMCRoyale.ae | - | NO_GUIDE_HIT |
| International | Power Love | PowerLove.tr@SD | - | NO_GUIDE_HIT |
| International | Power Türk Akustik | PowerTurkAkustik.tr@SD | - | NO_GUIDE_HIT |
| International | Power Türk Taptaze | PowerTurkTaptaze.tr@SD | - | NO_GUIDE_HIT |
| International | RDS Social TV | RDSSocialTV.it | - | NO_GUIDE_HIT |
| International | RHT Guadeloupe | RHTGuadeloupe.gp@SD | - | NO_GUIDE_HIT |
| International | RTL Gold (Luxembourg) | RTLGold.lu@SD | - | NO_GUIDE_HIT |
| International | RumbaMix TV | RumbaMixTV.pe@SD | - | NO_GUIDE_HIT |
| International | Scorch TV | ScorchTV.tt@SD | - | NO_GUIDE_HIT |
| International | Shanson TV | ShansonTV.ru | - | NO_GUIDE_HIT |
| International | Silk Way Cinema | SilkWayCinema.kz@SD | - | NO_GUIDE_HIT |
| International | Sine Plus | custom.sine-plus-ph-movie | - | NO_GUIDE_HIT |
| International | Sky Folk TV | SkyFolkTV.mk@SD | - | NO_GUIDE_HIT |
| International | Sony Movies | SonyMovies.in | - | NO_GUIDE_HIT |
| International | Sony Movies Latin America | SonyMoviesLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| International | Sparkle Movies | GBAJ400042T1 | - | NO_GUIDE_HIT |
| International | Star Action | StarzEncoreAction.intl | - | NO_GUIDE_HIT |
| International | StuBru | StuBru.be@SD | - | NO_GUIDE_HIT |
| International | Supermusica TV | SupermusicaTV.co@SD | - | NO_GUIDE_HIT |
| International | Tele Zoukla | TeleZoukla.mq@SD | - | NO_GUIDE_HIT |
| International | Tele7music | Tele7music.us | - | NO_GUIDE_HIT |
| International | Tequila Music TV | TequilaMusicTV.ro@SD | - | NO_GUIDE_HIT |
| International | Tezaur TV | TezaurTV.md@SD | - | NO_GUIDE_HIT |
| International | The Retro Channel | custom.the-retro-channel-pr-music | - | NO_GUIDE_HIT |
| International | Tjil TV | TjilTV.na@SD | - | NO_GUIDE_HIT |
| International | TMA | TMA.gp@SD | - | NO_GUIDE_HIT |
| International | Totalmusic | Totalmusic.uk | - | NO_GUIDE_HIT |
| International | Totalmusic 80s | Totalmusic80s.uk@HD | - | NO_GUIDE_HIT |
| International | Totalmusic Dance | custom.totalmusicdance | - | NO_GUIDE_HIT |
| International | Turkmen Owazy | TurkmenOwazy.tm@SD | - | NO_GUIDE_HIT |
| International | TV Cidade | TVCidade.cv@SD | - | NO_GUIDE_HIT |
| International | TVCARiB Cinema | TVCARiBCinema.sx@SD | - | NO_GUIDE_HIT |
| International | TVONE Nicaragua | TVONENicaragua.ni@SD | - | NO_GUIDE_HIT |
| International | TVS Classic Movies | TVSClassicMovies.us@SD | - | NO_GUIDE_HIT |
| International | TVS Drive In Movie | TVSDriveInMovie.us@SD | - | NO_GUIDE_HIT |
| International | TVS Music Network | TVSMusicNetwork.us@SD | - | NO_GUIDE_HIT |
| International | TVS Nostalgia Movies | TVSNostalgiaMovies.us@SD | - | NO_GUIDE_HIT |
| International | TVS Western Movie | TVSWesternMovie.us@SD | - | NO_GUIDE_HIT |
| International | Universal Cinema | UniversalCinema.us@SD | - | NO_GUIDE_HIT |
| International | Urban Action | UrbanAction.us | - | NO_GUIDE_HIT |
| International | Urban Mix | UrbanMix.latin | - | NO_GUIDE_HIT |
| International | V Classic TV | VClassicTV.cl@SD | - | NO_GUIDE_HIT |
| International | V2 Beat | custom.v2beat | - | NO_GUIDE_HIT |
| International | VAM TV | VAMTV.cw@SD | - | NO_GUIDE_HIT |
| International | Vantage Music | VantageMusic.ee@HD | - | NO_GUIDE_HIT |
| International | Vevo 70s & 80s | Vevo70s80s.us | - | NO_GUIDE_HIT |
| International | Vevo 90s & 00s | Vevo90s00s.us | - | NO_GUIDE_HIT |
| International | Vevo Hip Hop & R&B | GBBD2300001C0 | - | NO_GUIDE_HIT |
| International | Vevo Pop Germany | Vevo Pop | - | NO_GUIDE_HIT |
| International | Vevo Retro | custom.vevoretro | - | NO_GUIDE_HIT |
| International | Vevo Schlager Pop | custom.vevoschlagerpop | - | NO_GUIDE_HIT |
| International | Video Mix TV | VideoMixTV.us@SD | - | NO_GUIDE_HIT |
| International | VIP TV | custom.vip-tv-aw-music | - | NO_GUIDE_HIT |
| International | Vox Kongo TV | custom.vox-kongo-tv-cd-music | - | NO_GUIDE_HIT |
| International | XITE Summer | custom.xitesummer | - | NO_GUIDE_HIT |
| International | YRF Music Nepal | YRFMusic.in@Nepal | - | NO_GUIDE_HIT |
| International | ZICO TV | ZICOTV.rs@SD | - | NO_GUIDE_HIT |
| International | Матур ТВ | custom.maturtv | - | NO_GUIDE_HIT |
| International | Музыка 1 International | Muzyka1.ru@International | - | NO_GUIDE_HIT |
| International | Музыка Кино International | MuzykaKino.ru@International | - | NO_GUIDE_HIT |
| International | Первый Музыкальный RU BY | RUBY.intl | - | NO_GUIDE_HIT |
| International | Первый Музыкальный Канал Россия | custom.firstmusicchannelruhd | - | NO_GUIDE_HIT |
| Iran | 247 Box TV | 247BoxTV.ir | - | NO_GUIDE_HIT |
| Iran | AFN TV | AFNTV.ir@SD | - | NO_GUIDE_HIT |
| Iran | Afra Film | custom.afra-film-ir-movie | - | NO_GUIDE_HIT |
| Iran | Ava Series | AVASERIES | - | NO_GUIDE_HIT |
| Iran | Cafe Film | CafeFilm.ir@SD | - | NO_GUIDE_HIT |
| Iran | EN | FX2 | FX2 | - | NO_GUIDE_HIT |
| Iran | Gold Star | GoldStar.ir@SD | - | NO_GUIDE_HIT |
| Iran | iFilm 2 | iFilm2.ir@SD | - | NO_GUIDE_HIT |
| Iran | iFilm Arabic | iFilmArabic.ir@SD | - | NO_GUIDE_HIT |
| Iran | iFilm English | iFilmEnglish.ir@SD | - | NO_GUIDE_HIT |
| Iran | iFilm Persian | iFilmPersian.ir@SD | - | NO_GUIDE_HIT |
| Iran | Meta Film TV | MetaFilmTV.ir@SD | - | NO_GUIDE_HIT |
| Iran | Persiana Family | custom.persiana-family-ir-movie | - | NO_GUIDE_HIT |
| Iran | Persiana Iranian | custom.persiana-iranian-ir-movie | - | NO_GUIDE_HIT |
| Iran | Persiana Korea | custom.persiana-korea-ir-movie | - | NO_GUIDE_HIT |
| Iran | Persiana Plus | custom.persiana-plus-ir-movie | - | NO_GUIDE_HIT |
| Iran | SL 1 | custom.sl-1-ir-movie | - | NO_GUIDE_HIT |
| Iran | SL 2 | custom.sl-2-ir-movie | - | NO_GUIDE_HIT |
| Iran | T2 TV | T2TV.ir@SD | - | NO_GUIDE_HIT |
| Iran | Tamasha | Tamasha.ir@SD | - | NO_GUIDE_HIT |
| Iraq | Afarin TV | AfarinTV.iq@SD | - | NO_GUIDE_HIT |
| Iraq | Ishtar TV | IshtarTV.iq@SD | - | NO_GUIDE_HIT |
| Italy | 70-80 TV | 7080TV.it@SD | - | NO_GUIDE_HIT |
| Italy | Company TV | CompanyTV.it@SD | - | NO_GUIDE_HIT |
| Italy | Kiss Kiss Napoli TV | KissKissNapoliTV.it@SD | - | NO_GUIDE_HIT |
| Italy | m2o TV | m2oTV.it@SD | - | NO_GUIDE_HIT |
| Italy | RTL 102.5 Best | RTL1025Best.it@SD | - | NO_GUIDE_HIT |
| Italy | RTL 102.5 Bro&Sis | RTL1025BroSis.it@SD | - | NO_GUIDE_HIT |
| Italy | RTL 102.5 Disco | RTL1025Disco.it@SD | - | NO_GUIDE_HIT |
| Italy | RTL 102.5 Napule | RTL1025Napule.it@SD | - | NO_GUIDE_HIT |
| Italy | RTL 102.5 Traffic | RTL1025Traffic.it@SD | - | NO_GUIDE_HIT |
| Italy | SportOutdoor tv | SportOutdoorTV.it | - | NO_GUIDE_HIT |
| Kids | Boing (Italy) | Boing.it@HD | Boing.it | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Channel (Bulgaria) | DisneyChannel.bg@SD | DisneyChannel.bg | Disney.Channel.bg | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Channel (Czech Republic) | DisneyChannel.cz@SD | DISNEYCHANNEL.cz | Disney.Channel.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Channel (Germany) | DisneyChannel.de@SD | DisneyChannel.de | Disney.Channel.de | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Channel (Hungary) | DisneyChannel.hu@SD | DisneyChannel.hu | Disney.Channel.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Channel (Poland) | DisneyChannel.pl@HD | DisneyChannel.pl | Disney.Channel.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney Junior (Czech Republic) | DisneyJunior.cz@SD | DISNEYJUNIOR.cz | Disney.Junior.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Disney XD (Poland) | DisneyXD.pl@SD | DisneyXD.pl | Disney.XD.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Duck TV | DuckTV.us | DUCKTV.us | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Gulli Girl | GulliGirl.ru@SD | GulliGirl.ru | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Minimax (Hungary) | Minimax.hu@SD | Minimax.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nick Jr. (Czech Republic) | NickJr.cz@SD | Nick.Jr..cz | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nick Jr. (Hungary) | NickJr.hu@SD | NickJr.hu | Nick.Jr..hu | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nick Jr. (Italy) | NickJr.it@SD | NickJr.it | Nick.Jr.it | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nick Jr. (Poland) | NickJr.pl@SD | NickJr.pl | Nick.Jr..pl | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nickelodeon (Czech Republic) | Nickelodeon.cz@SD | NICKELODEON.cz | Nickelodeon.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nickelodeon (Hungary) | Nickelodeon.hu@SD | Nickelodeon.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nickelodeon (Poland) | Nickelodeon.pl@SD | Nickelodeon.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nicktoons (Czech Republic) | Nicktoons.cz@SD | Nicktoons.cz | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nicktoons (Hungary) | Nicktoons.hu@SD | Nicktoons.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Nicktoons (Poland) | Nicktoons.pl@SD | Nicktoons.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | Zoo Moo | ZooMoo.sg | USBC2400019EF | ZooMoo.us2 | MAPPED_NOT_CURRENTLY_FOUND |
| Kids | ADN TV+ | ADNTVPlus.fr | - | NO_GUIDE_HIT |
| Kids | Afarin TV | AfarinTV.iq | - | NO_GUIDE_HIT |
| Kids | Amou Yazid TV | AmouYazidTV.dz@SD | - | NO_GUIDE_HIT |
| Kids | Aqlvoy | Aqlvoy.uz@SD | - | NO_GUIDE_HIT |
| Kids | Atfal & Mawaheb TV | AtfalMawahebTV.sa@SD | - | NO_GUIDE_HIT |
| Kids | Balapan | Balapan.kz@HD | - | NO_GUIDE_HIT |
| Kids | Bang Bang TV | BangBangTV | - | NO_GUIDE_HIT |
| Kids | Bolajon | Bolajon.uz@SD | - | NO_GUIDE_HIT |
| Kids | Caillou | Caillou.fr@SD | - | NO_GUIDE_HIT |
| Kids | Carousel +4 | Carousel.ru@Plus4 | - | NO_GUIDE_HIT |
| Kids | Cartoon Network CEE Poland | CartoonNetworkCEE.uk@Poland | - | NO_GUIDE_HIT |
| Kids | Cartoon Network CEE Ukraine | CartoonNetworkCEE.uk@Ukraine | - | NO_GUIDE_HIT |
| Kids | Cartoon Network Latin America South Atlantic | CartoonNetworkLatinAmerica.us@SouthAtlantic | - | NO_GUIDE_HIT |
| Kids | Cartoonito CEE Czechia | CartoonitoCEE.uk@Czechia | - | NO_GUIDE_HIT |
| Kids | Cartoonito CEE Poland | CartoonitoCEE.uk@Poland | - | NO_GUIDE_HIT |
| Kids | Cartoonito Latin America | CartoonitoLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| Kids | CBeebies (Poland) | CBeebies.pl@SD | - | NO_GUIDE_HIT |
| Kids | Chikitoonz | Chikitoonz.pe@SD | - | NO_GUIDE_HIT |
| Kids | Clan | Clan.es@SD | - | NO_GUIDE_HIT |
| Kids | Detskiy | Detskiy.ru@SD | - | NO_GUIDE_HIT |
| Kids | Discovery Kids Latin America | DiscoveryKidsLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Kids | Discovery Kids Latin America Chile | DiscoveryKidsLatinAmerica.us@Chile | - | NO_GUIDE_HIT |
| Kids | Discovery Kids Latin America Colombia | DiscoveryKidsLatinAmerica.us@Colombia | - | NO_GUIDE_HIT |
| Kids | Disney Channel Latin America Center | DisneyChannelLatinAmerica.ar@Center | - | NO_GUIDE_HIT |
| Kids | Disney Channel Latin America Mexico | DisneyChannelLatinAmerica.ar@Mexico | - | NO_GUIDE_HIT |
| Kids | Disney Jr | DisneyJr.us | - | NO_GUIDE_HIT |
| Kids | Disney Jr. Latin America | DisneyJrLatinAmerica.ar@North | - | NO_GUIDE_HIT |
| Kids | Duronto TV | DurontoTV.bd | - | NO_GUIDE_HIT |
| Kids | EBS Kids | EBSKids.kr@SD | - | NO_GUIDE_HIT |
| Kids | EKids | EKids.bg@SD | - | NO_GUIDE_HIT |
| Kids | Epic Kids Digital | EpicKidsDigital.us | - | NO_GUIDE_HIT |
| Kids | ETV 2 | ETV2.ee@SD | - | NO_GUIDE_HIT |
| Kids | FunBox | FunBox.cl@SD | - | NO_GUIDE_HIT |
| Kids | Iunior TV | IuniorTV.it@SD | - | NO_GUIDE_HIT |
| Kids | Kolyokklub | Kolyokklub.hu@SD | - | NO_GUIDE_HIT |
| Kids | Lego Channel | LegoChannel.us@SD | - | NO_GUIDE_HIT |
| Kids | MBC 3 USA | MBC3USA.us@SD | - | NO_GUIDE_HIT |
| Kids | Minika Cocuk | MinikaCocuk.tr@SD | - | NO_GUIDE_HIT |
| Kids | Moonbug Kids | MoonbugKids.uk | - | NO_GUIDE_HIT |
| Kids | Nick Jr. Latin America | NickJrLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| Kids | Nickelodeon (Brazil) | Nickelodeon.br@SD | - | NO_GUIDE_HIT |
| Kids | Nickelodeon (Germany) | Nickelodeon.de@SD | - | NO_GUIDE_HIT |
| Kids | Nickelodeon CIS | NickelodeonCIS.kz@SD | - | NO_GUIDE_HIT |
| Kids | Nicktoons CIS | NicktoonsCIS.ru@SD | - | NO_GUIDE_HIT |
| Kids | ON Kids | ONKids.vn@SD | - | NO_GUIDE_HIT |
| Kids | Peques TV | PequesTV.pe@SD | - | NO_GUIDE_HIT |
| Kids | Powerkids Kartoon Channel | PowerkidsKartoonChannel.us | - | NO_GUIDE_HIT |
| Kids | Red Apple 21 (Fairfax County Public Schools) | RedApple21.us@SD | - | NO_GUIDE_HIT |
| Kids | Retro Cartoon | RetroCartoon.br@SD | - | NO_GUIDE_HIT |
| Kids | RiC today | RiCtoday.de@HD | - | NO_GUIDE_HIT |
| Kids | Skwad Play | SkwadPlay.us@SD | - | NO_GUIDE_HIT |
| Kids | Smotrim 100% Detskoe | Smotrim100Detskoe.ru@SD | - | NO_GUIDE_HIT |
| Kids | Smurf TV | SmurfTV.us | - | NO_GUIDE_HIT |
| Kids | Super Simple Songs | SuperSimpleSongs.us@SD | - | NO_GUIDE_HIT |
| Kids | Tooku | Tooku.ru | - | NO_GUIDE_HIT |
| Kids | Toon Goggles Junior | ToonGogglesJunior.us | - | NO_GUIDE_HIT |
| Kids | Toonami Aftermath | ToonamiAftermath.us@East | - | NO_GUIDE_HIT |
| Kids | Tooncast SouthAmerica | Tooncast.us@SouthAmerica | - | NO_GUIDE_HIT |
| Kids | TVC Arabic Kids | custom.tvcarabickids | - | NO_GUIDE_HIT |
| Kids | TVCARiB Kids & Teens | TVCARiBKidsTeens.sx | - | NO_GUIDE_HIT |
| Kids | TVOKids | TVOKids.ca@SD | - | NO_GUIDE_HIT |
| Kids | WOW Kidz Hindi | WOWKidz.in@Hindi | - | NO_GUIDE_HIT |
| Kids | WOW Kidz Tamil | WOWKidzTamil.in | - | NO_GUIDE_HIT |
| Kids | WOW Kidz Telugu | WOWKidz.in@Telugu | - | NO_GUIDE_HIT |
| Kids | Xtrema Cartoons | XtremaCartoons.ar@SD | - | NO_GUIDE_HIT |
| Kids | Yu-Gi-Oh! en espanol | YuGiOhenespanol.us@SD | - | NO_GUIDE_HIT |
| Lebanon | One TV | OneTV.lb@SD | TV.ONE.HD.us2 | MAPPED_NOT_CURRENTLY_FOUND |
| Lebanon | Aghani Aghani TV | AghaniAghaniTV.lb@SD | - | NO_GUIDE_HIT |
| Lebanon | Arabica TV | custom.arabica-tv | - | NO_GUIDE_HIT |
| Lebanon | mfm | mfm.lb@HD | - | NO_GUIDE_HIT |
| Lebanon | MTV Lebanon | MTVLebanon.lb@SD | - | NO_GUIDE_HIT |
| Lebanon | OneFM | OneFM.lb@SD | - | NO_GUIDE_HIT |
| Mexico | Bandamax | Bandamax.mx@SD | Bandamax.mx | MAPPED_NOT_CURRENTLY_FOUND |
| Mexico | CineLatino | CineLatino.mx@SD | CineLatino.mx | MAPPED_NOT_CURRENTLY_FOUND |
| Mexico | MultiPremier | MultiPremier.mx@SD | Multipremier.mx | MAPPED_NOT_CURRENTLY_FOUND |
| Mexico | Claro Cinema | ClaroCinema.mx@SD | - | NO_GUIDE_HIT |
| Mexico | Conecta TV | ConectaTV.mx@SD | - | NO_GUIDE_HIT |
| Mexico | De Pelicula Latin America | DePeliculaLatinAmerica.mx@SD | - | NO_GUIDE_HIT |
| Mexico | Lobo TV | LoboTV.mx@SD | - | NO_GUIDE_HIT |
| Mexico | MyTime Movie Network (Mexico) | MyTimeMovieNetwork.mx@SD | - | NO_GUIDE_HIT |
| Mexico | Popcorn Central | PopcornCentral.mx@SD | - | NO_GUIDE_HIT |
| Mexico | Vision Television | VisionTelevision.mx@SD | - | NO_GUIDE_HIT |
| Netherlands | BEATTV | BEATTV.nl@SD | - | NO_GUIDE_HIT |
| Netherlands | Canal+ Action Europe Magyar | CanalPlusActionEurope.nl@Magyar | - | NO_GUIDE_HIT |
| Netherlands | FomixTV | custom.fomixtv-nl-music | - | NO_GUIDE_HIT |
| Netherlands | Qmusic | Qmusic.nl@SD | - | NO_GUIDE_HIT |
| Netherlands | RadioNL TV | RadioNLTV.nl@SD | - | NO_GUIDE_HIT |
| Netherlands | TMF | TMF.nl@HDFAST | - | NO_GUIDE_HIT |
| North Macedonia | Cool TV | CoolTV.mk@SD | - | NO_GUIDE_HIT |
| North Macedonia | Jazz TV [ ] | JazzTV.mk@SD | - | NO_GUIDE_HIT |
| North Macedonia | Love TV | LoveTV.mk@SD | - | NO_GUIDE_HIT |
| North Macedonia | Rock TV (North Macedonia) [ ] | RockTV.mk@SD | - | NO_GUIDE_HIT |
| North Macedonia | TopEstrada TV | TopEstradaTV.mk@SD | - | NO_GUIDE_HIT |
| Pakistani | 8XM | 8XM.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | A Plus | APlus.pk | - | NO_GUIDE_HIT |
| Pakistani | ARY Q TV | ARYQTV.pk | - | NO_GUIDE_HIT |
| Pakistani | aur LIFE | aurLIFE.pk | - | NO_GUIDE_HIT |
| Pakistani | AVT Khyber | custom.avtkhyber | - | NO_GUIDE_HIT |
| Pakistani | Bol Entertainment | BolEntertainment.pk@HD | - | NO_GUIDE_HIT |
| Pakistani | Bol Entertainment | BolEntertainment.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | BSTV | BSTV.pk | - | NO_GUIDE_HIT |
| Pakistani | Cartoon Network (Pakistan) | CartoonNetwork.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Discover Pakistan | DiscoverPakistan.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Falak TV | FalakTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Green Entertainment | green.entertainment.pk | - | NO_GUIDE_HIT |
| Pakistani | HUM Masala | HUMMasala.pk | - | NO_GUIDE_HIT |
| Pakistani | HUM Sitaray | HUMSitaray.pk | - | NO_GUIDE_HIT |
| Pakistani | Jalwa TV | JalwaTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Jeremiah TV | JeremiahTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Joo Music | JooMusic.pk | - | NO_GUIDE_HIT |
| Pakistani | JooMusic | JooMusic.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | KTN TV | custom.ktntv | - | NO_GUIDE_HIT |
| Pakistani | Minimax (Pakistan) | Minimax.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Peace TV Urdu | PeaceTVUrdu.pk | - | NO_GUIDE_HIT |
| Pakistani | PTV Home | PTVHome.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | See TV | SeeTV.pk | - | NO_GUIDE_HIT |
| Pakistani | Sindh TV | SindhTV.pk@SD | - | NO_GUIDE_HIT |
| Pakistani | Tag TV | TagTV.pk | - | NO_GUIDE_HIT |
| Pakistani | Waseb TV | WasebTV.pk | - | NO_GUIDE_HIT |
| Panama | Corazon TV | CorazonTV.pa@SD | - | NO_GUIDE_HIT |
| Panama | Mas23 TV | Mas23TV.pa@SD | - | NO_GUIDE_HIT |
| Panama | Pindin TV | PindinTV.pa@SD | - | NO_GUIDE_HIT |
| Panama | Super Q Panama | SuperQPanama.pa@SD | - | NO_GUIDE_HIT |
| Panama | Tropical Moon Urban TV | TropicalMoonUrbanTV.pa@SD | - | NO_GUIDE_HIT |
| Paraguay | E40 | E40.py@SD | - | NO_GUIDE_HIT |
| Paraguay | GO TV | GOTV.py@SD | - | NO_GUIDE_HIT |
| Paraguay | HEi Now | HEiNow.py@SD | - | NO_GUIDE_HIT |
| Paraguay | Next | NextHD.py@SD | - | NO_GUIDE_HIT |
| Paraguay | Venus Media | VenusMedia.py@SD | - | NO_GUIDE_HIT |
| Peru | La Fabulosa TV | LaFabulosaTV.pe@SD | - | NO_GUIDE_HIT |
| Peru | Metropolitana del Cuzco | MetropolitanadelCuzco.pe@SD | - | NO_GUIDE_HIT |
| Peru | Miel TV | MielTV.pe@SD | - | NO_GUIDE_HIT |
| Peru | SanjuaneraTV | SanjuaneraTV.pe@SD | - | NO_GUIDE_HIT |
| Peru | Top Latino TV | TopLatinoTV.pe@SD | - | NO_GUIDE_HIT |
| Peru | TV Peruanisima | TVPeruanisima.pe@SD | - | NO_GUIDE_HIT |
| Peru | TVUNO | TVUNO.pe@SD | - | NO_GUIDE_HIT |
| Poland | AXN White (Poland) | AXNWhite.pl@SD | AXNWhite.pl | AXN.White.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Poland | HBO 2 (Poland) | HBO2.pl@SD | HBO2.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Poland | Stingray Greatest Hits | custom.stingray-greatest-hits-pl-music | plex.tv.Stingray.Greatest.Hits.plex | MAPPED_NOT_CURRENTLY_FOUND |
| Poland | Sundance TV (Poland) | SundanceTV.pl@SD | SundanceTV.pl | Sundance.TV.pl | MAPPED_NOT_CURRENTLY_FOUND |
| Poland | AXN Black (United States) Poland | AXNBlack.us@Poland | - | NO_GUIDE_HIT |
| Poland | AXN Poland | AXNPoland.pl@SD | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Comedy | FILMBOXPlusComedy.pl@Poland | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Comedy Magyar | FILMBOXPlusComedy.pl@Magyar | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Emotion | FILMBOXPlusEmotion.pl@Poland | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Festival | FILMBOXPlusFestival.pl@SD | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Festival Poland | FILMBOXPlusFestival.pl@Poland | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Hits | FILMBOXPlusHits.pl@Poland | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ Love & Crime Magyar | FILMBOXPlusLoveCrime.pl@Magyar | - | NO_GUIDE_HIT |
| Poland | FILMBOX+ One Magyar | FILMBOXPlusOne.pl@Magyar | - | NO_GUIDE_HIT |
| Poland | Music Box Polska Ukraine | MusicBoxPolska.pl@Ukraine | - | NO_GUIDE_HIT |
| Poland | Red Carpet TV International | RedCarpetTVInternational.pl | - | NO_GUIDE_HIT |
| Portugal | AXN Movies (Portugal) | AXNMovies.pt@SD | AXNMovies.pt | MAPPED_NOT_CURRENTLY_FOUND |
| Portugal | FUEL TV AU | FUELTV.pt@AU | - | NO_GUIDE_HIT |
| Portugal | Kuriakos Kids | KuriakosKids.pt@SD | - | NO_GUIDE_HIT |
| Portugal | Kuriakos Music | KuriakosMusic.pt@SD | - | NO_GUIDE_HIT |
| Portugal | RFPtv | RFPtv.pt@SD | - | NO_GUIDE_HIT |
| Religious | Ahlulbayt TV | AhlulbaytTV.uk | - | NO_GUIDE_HIT |
| Religious | Al Istiqama | AlistiqamaTV.om | - | NO_GUIDE_HIT |
| Religious | Al Quran Al Kareem TV | AlQuranAlKareemTV.sa | - | NO_GUIDE_HIT |
| Religious | Al Sunnah Al Nabawiyah | custom.alsunnahalnabawiyah | - | NO_GUIDE_HIT |
| Religious | Al Wafa Tarim TV | AlWafaTarim.ye | - | NO_GUIDE_HIT |
| Religious | Al-Mahdi TV | AlMahdiTV.us | - | NO_GUIDE_HIT |
| Religious | Al-Zahra TV Turkic | AlZahraTVTurkic.sa | - | NO_GUIDE_HIT |
| Religious | Amozhgary TV | AmozhgaryTV.iq | - | NO_GUIDE_HIT |
| Religious | ARY QTV | aryqtv.pk | - | NO_GUIDE_HIT |
| Religious | Azan TV | custom.azantv | - | NO_GUIDE_HIT |
| Religious | Bahrain Quran | BahrainQuran.bh | - | NO_GUIDE_HIT |
| Religious | Bahrain Quran | BahrainQuran.bh@SD | - | NO_GUIDE_HIT |
| Religious | Dua Channel | DuaChannel.sa | - | NO_GUIDE_HIT |
| Religious | Eslah TV | EslahTV.af | - | NO_GUIDE_HIT |
| Religious | FGN Channel | FGNChannel.in | - | NO_GUIDE_HIT |
| Religious | Hadi TV 1 | HadiTV1.pk | - | NO_GUIDE_HIT |
| Religious | Hadi TV Dua | HadiTVDua.pk | - | NO_GUIDE_HIT |
| Religious | Huda TV | HudaTV.eg | - | NO_GUIDE_HIT |
| Religious | Hyder TV | HyderTV.ca@SD | - | NO_GUIDE_HIT |
| Religious | IBN TV | IBNTV.tz | - | NO_GUIDE_HIT |
| Religious | IBN TV Africa | IBNTVAfrica.tz | - | NO_GUIDE_HIT |
| Religious | Iqraa TV | IqraaTV | - | NO_GUIDE_HIT |
| Religious | Islam Channel Bangla | custom.islamchannelbangla | - | NO_GUIDE_HIT |
| Religious | Islamic TV | IslamicTV.bd | - | NO_GUIDE_HIT |
| Religious | Izzah TV | IzzahTV.id@SD | - | NO_GUIDE_HIT |
| Religious | Madani Channel Bangla | MadaniChannelBangla.bd@SD | - | NO_GUIDE_HIT |
| Religious | Madani TV | MadaniTV.sa | - | NO_GUIDE_HIT |
| Religious | Madina Live | custom.bdix.madinalive | - | NO_GUIDE_HIT |
| Religious | Makkah Live | MakkahLive.sa | - | NO_GUIDE_HIT |
| Religious | Makkah TV | MakkahTV.sa | - | NO_GUIDE_HIT |
| Religious | Medina Live | MedinaLive.bd | - | NO_GUIDE_HIT |
| Religious | Muslim Network TV | MuslimNetworkTV.us | - | NO_GUIDE_HIT |
| Religious | Paighan TV | PaighanTV.pk@SD | - | NO_GUIDE_HIT |
| Religious | Peace TV | custom.peace-tv-tw8cm | - | NO_GUIDE_HIT |
| Religious | Peace TV Bangla | PeaceTVBangla.ae | - | NO_GUIDE_HIT |
| Religious | Peace TV English | PeaceTVEnglish.ae | - | NO_GUIDE_HIT |
| Religious | Peace TV Urdu | PeaceTVUrdu.ae@SD | - | NO_GUIDE_HIT |
| Religious | Qatar Quran TV | QatarQuranTV.qa | - | NO_GUIDE_HIT |
| Religious | Quran | custom.quran | - | NO_GUIDE_HIT |
| Religious | Quran TV | QuranTV.iq | - | NO_GUIDE_HIT |
| Religious | Safeer TV | SafeerTV.uk | - | NO_GUIDE_HIT |
| Religious | Salam Bangla | SalamBangla.in | - | NO_GUIDE_HIT |
| Religious | Saudi Quran | custom.saudi-quran-y9quu | - | NO_GUIDE_HIT |
| Religious | Saudi Quran | saudi_quran | - | NO_GUIDE_HIT |
| Religious | Saudi Sunnah | saudi_sunnah | - | NO_GUIDE_HIT |
| Religious | Sharjah Radio Quran | SharjahRadioQuran.ae | - | NO_GUIDE_HIT |
| Religious | The Islamic Network (TIN TV) | TheIslamicNetwork.us | - | NO_GUIDE_HIT |
| Religious | Velayat TV | VelayatTV.ir | - | NO_GUIDE_HIT |
| Religious | Zainabia Channel | ZainabiaChannel.sa | - | NO_GUIDE_HIT |
| Romania | H!t Music Channel (Romania) | HtMusicChannel.ro@SD | H!TMusicChannel.ro | H!T.Music.Channel.ro | MAPPED_NOT_CURRENTLY_FOUND |
| Romania | Magic TV (Romania) | MagicTV.ro@SD | MagicTV.ro | Magic.TV.ro | MAPPED_NOT_CURRENTLY_FOUND |
| Romania | Viasat Kino (Romania) | ViasatKino.ro@SD | Viasat.Kino.ro | MAPPED_NOT_CURRENTLY_FOUND |
| Romania | Atomic Academy TV | AtomicAcademyTV.ro@SD | - | NO_GUIDE_HIT |
| Romania | Atomic TV | AtomicTV.ro@SD | - | NO_GUIDE_HIT |
| Romania | Bollywood Classic Romania | BollywoodClassic.ro@Romania | - | NO_GUIDE_HIT |
| Romania | Boom TV | BoomTV.ro@HD | - | NO_GUIDE_HIT |
| Romania | Cinemaraton Plus | CinemaratonPlus.ro@HD | - | NO_GUIDE_HIT |
| Romania | CineWow | CineWow.ro@SD | - | NO_GUIDE_HIT |
| Romania | Favorit TV2 | FavoritTV2.ro@SD | - | NO_GUIDE_HIT |
| Romania | FILMBOX+ Comedy Romania | FILMBOXPlusComedy.pl@Romania | - | NO_GUIDE_HIT |
| Romania | FILMBOX+ Hits Romania | FILMBOXPlusHits.pl@Romania | - | NO_GUIDE_HIT |
| Romania | FILMBOX+ Love & Crime Romania | FILMBOXPlusLoveCrime.pl@Romania | - | NO_GUIDE_HIT |
| Romania | FILMBOX+ One Romania | FILMBOXPlusOne.pl@Romania | - | NO_GUIDE_HIT |
| Romania | Impact TV (Romania) | ImpactTV.ro@HD | - | NO_GUIDE_HIT |
| Romania | Impact TV 2 | ImpactTV2.ro@HD | - | NO_GUIDE_HIT |
| Romania | Impact TV Dance | ImpactTVDance.ro@SD | - | NO_GUIDE_HIT |
| Romania | Impact TV Manele | ImpactTVManele.ro@SD | - | NO_GUIDE_HIT |
| Romania | SkyShowtime 1 | SkyShowtime1.ro@HD | - | NO_GUIDE_HIT |
| Romania | SkyShowtime 2 | SkyShowtime2.ro@HD | - | NO_GUIDE_HIT |
| Romania | Super TV (Romania) | SuperTV.ro@SD | - | NO_GUIDE_HIT |
| Romania | Traditional TV | TraditionalTV.ro@SD | - | NO_GUIDE_HIT |
| Romania | TV AS | TVAS.ro@SD | - | NO_GUIDE_HIT |
| Russia | Dorama | Dorama.ru@SD | Dorama.ru | MAPPED_NOT_CURRENTLY_FOUND |
| Russia | TV Johaniter | Ani.ru@SD | Ani.ru | MAPPED_NOT_CURRENTLY_FOUND |
| Russia | BRIDGE Hits | BRIDGEHits.ru@SD | - | NO_GUIDE_HIT |
| Russia | City Eden Birma Play [ ] | CityEdenBirmaPlay.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden Classic Music | CityEdenClassicMusic.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoAction [ ] | CityEdenKinoAction.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoArt | CityEdenKinoArt.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoAsia [ ] | CityEdenKinoAsia.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoDetektiv | CityEdenKinoDetektiv.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoDrama | CityEdenKinoDrama.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoFantastika | CityEdenKinoFantastika.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoKlassika | CityEdenKinoKlassika.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoKomediya | CityEdenKinoKomediya.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden KinoMistika | CityEdenKinoMistika.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden Play | CityEdenPlay.ru@HD | - | NO_GUIDE_HIT |
| Russia | City Eden Sirtaki TV [ ] | CityEdenSirtakiTV.ru@HD | - | NO_GUIDE_HIT |
| Russia | Dom kino | custom.dom-kino-ru-movie | - | NO_GUIDE_HIT |
| Russia | Horoshee Kino | HorosheeKino.ru@SD | - | NO_GUIDE_HIT |
| Russia | Kino 1 (Russia) | Kino1.ru@International | - | NO_GUIDE_HIT |
| Russia | Kinopokaz | custom.kinopokaz-ru-movie | - | NO_GUIDE_HIT |
| Russia | Kinoseriya | custom.kinoseriya-ru-movie | - | NO_GUIDE_HIT |
| Russia | MTV Volgograd | MTVVolgograd.ru@SD | - | NO_GUIDE_HIT |
| Russia | Muz Soyuz | MuzSoyuz.ru@SD | - | NO_GUIDE_HIT |
| Russia | Muzhskoy | Muzhskoy.ru@HD | - | NO_GUIDE_HIT |
| Russia | Rodnoe Kino | custom.rodnoe-kino-ru-movie | - | NO_GUIDE_HIT |
| Russia | Russkiy roman | custom.russkiy-roman-ru-movie | - | NO_GUIDE_HIT |
| Russia | Shanson TV | ShansonTV.ru@SD | - | NO_GUIDE_HIT |
| Russia | Smotrim 100% Gorkogo | Smotrim100Gorkogo.ru@SD | - | NO_GUIDE_HIT |
| Russia | Smotrim 100% Klassika | Smotrim100Klassika.ru@SD | - | NO_GUIDE_HIT |
| Russia | SONGTV Russia | SONGTVRussia.ru@SD | - | NO_GUIDE_HIT |
| Russia | Star Cinema | StarCinema.ru@SD | - | NO_GUIDE_HIT |
| Russia | Star Family | StarFamily.ru@SD | - | NO_GUIDE_HIT |
| Russia | TV 21 | TV21.ru@SD | - | NO_GUIDE_HIT |
| Russia | TV1000 Russian Kino Global | TV1000RussianKinoGlobal.ru@SD | - | NO_GUIDE_HIT |
| Russia | viju TV1000 action | custom.viju-tv1000-action-ru-movie | - | NO_GUIDE_HIT |
| Russia | viju TV1000 russkoe | custom.viju-tv1000-russkoe-ru-movie | - | NO_GUIDE_HIT |
| Russia | Кино 1 International | custom.1-international-ru-movie | - | NO_GUIDE_HIT |
| Saudi Arabia | Aflam | custom.aflam | - | NO_GUIDE_HIT |
| Saudi Arabia | Fairuz | Fairuz.sa@HD | - | NO_GUIDE_HIT |
| Saudi Arabia | Majid Al Mohandis | MajidAlMohandis.sa@SD | - | NO_GUIDE_HIT |
| Saudi Arabia | MBC Loud | MBCLoud.sa@SD | - | NO_GUIDE_HIT |
| Saudi Arabia | MBC Mood | MBCMood.sa@HD | - | NO_GUIDE_HIT |
| Saudi Arabia | Movies Action | MoviesAction.sa@SD | - | NO_GUIDE_HIT |
| Saudi Arabia | Rabeh Saqer | RabehSaqer.sa@HD | - | NO_GUIDE_HIT |
| Saudi Arabia | Rotana Cinema KSA | RotanaCinemaKSA.sa@SD | - | NO_GUIDE_HIT |
| Saudi Arabia | Rotana Music | RotanaMusic.sa@SD | - | NO_GUIDE_HIT |
| Saudi Arabia | Tarab | Tarab.sa@SD | - | NO_GUIDE_HIT |
| Singapore | Cartoon Network Asia | CartoonNetworkAsia.sg@SD | - | NO_GUIDE_HIT |
| Singapore | Cartoonito Asia | CartoonitoAsia.sg@SD | - | NO_GUIDE_HIT |
| Singapore | Channel 5 (Singapore) | Channel5.sg@SD | - | NO_GUIDE_HIT |
| Singapore | Cinemax Asia [ ] | CinemaxAsia.sg@SD | - | NO_GUIDE_HIT |
| Singapore | CNA Originals | CNAOriginals.sg@SD | - | NO_GUIDE_HIT |
| Slovakia | ducktv | ducktv.sk@HD | - | NO_GUIDE_HIT |
| Spain | Sol Musica | SolMusica.es@SD | SolMusica.es | MAPPED_NOT_CURRENTLY_FOUND |
| Spain | Activa TV | ActivaTV.es@SD | - | NO_GUIDE_HIT |
| Spain | Cadena Elite | CadenaElite.es@SD | - | NO_GUIDE_HIT |
| Spain | Canal 33 Madrid | Canal33Madrid.es@SD | - | NO_GUIDE_HIT |
| Spain | LiraTV | LiraTV.es@SD | - | NO_GUIDE_HIT |
| Spain | Molahits TV | custom.molahits-tv-es-music | - | NO_GUIDE_HIT |
| Spain | Onda 15 TV | Onda15TV.es@SD | - | NO_GUIDE_HIT |
| Spain | Onda Valencia TV | OndaValenciaTV.es@SD | - | NO_GUIDE_HIT |
| Spain | POP World TV | POPWorldTV.es@SD | - | NO_GUIDE_HIT |
| Spain | RTV Vida | RTVVida.es@SD | - | NO_GUIDE_HIT |
| Spain | SpektraTV | SpektraTV.es@SD | - | NO_GUIDE_HIT |
| Spain | TOP Barca | custom.topbarca | - | NO_GUIDE_HIT |
| Spain | TVOMIX | TVOMIX.es@HD | - | NO_GUIDE_HIT |
| Spain | XPTV1 | XPTV1.es@SD | - | NO_GUIDE_HIT |
| Sports | Arena4 | Arena4.hu@SD | Arena4.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | ATG Live | ATGLive.se@SD | ATGLive.se | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Chrono | Chrono.intl | 6592 | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | ESPN (Brazil) | ESPN.br@SD | ESPN.br | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | ESPN (United States) | ESPN.us@HD | ESPN.us | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | ESPN 2 Argentina | ESPN2.ar | ESPN2.ar | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | ESPN 4 (Brazil) | ESPN4.br@SD | ESPN.4.br | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | FITE 24/7 | FITE247.us@SD | FITE247.us | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | FloHockey | FloHockey.us@HD | FloHockey.us | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | FloRacing | FloRacing.us@HD | FloRacing.us | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Fox Sports 1 | FoxSports1.us@HD | FoxSports1.us | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Game+ | GamePlus.ca@SD | GAMEPLUS.ca | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | L'Equipe | custom.lequipe | L'Equipe.fr | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | MMA-TV.com | MMATVcom.ru@SD | MMA‑TVcom.ru | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Sport 1 (Hungary) | Sport1.hu@SD | Sport1.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | Sport 2 (Hungary) | Sport2.hu@SD | Sport2.hu | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | TSN The Ocho | TSNTheOcho.ca@SD | TSNTheOcho.ca | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | TyC Sports | TyCSports.ar@SD | TyCSports.ar | MAPPED_NOT_CURRENTLY_FOUND |
| Sports | 2TV Sport | custom.2tvsport | - | NO_GUIDE_HIT |
| Sports | 30A Golf Kingdom | 30AGolfKingdom.us@SD | - | NO_GUIDE_HIT |
| Sports | A Sports | ASports.pk | - | NO_GUIDE_HIT |
| Sports | ACE TV Sports | custom.acetv.sports | - | NO_GUIDE_HIT |
| Sports | Al Iraqia Sport | AlIraqiaSport.sports | - | NO_GUIDE_HIT |
| Sports | AntenaPlay Events | AntenaPlayEvents.ro@SD | - | NO_GUIDE_HIT |
| Sports | Arryadia | Arryadia.ma@SD | - | NO_GUIDE_HIT |
| Sports | AS3 Sport TV | AS3SportTV.ve@SD | - | NO_GUIDE_HIT |
| Sports | Astrahan.Ru Sport | AstrahanRuSport.ru@SD | - | NO_GUIDE_HIT |
| Sports | Astrakhan RU Sport | custom.astrakhanrusport | - | NO_GUIDE_HIT |
| Sports | AYM Sports | M-Sports | - | NO_GUIDE_HIT |
| Sports | Bahrain Sports 1 | BahrainSports1.bh | - | NO_GUIDE_HIT |
| Sports | Bahrain Sports 1 | BahrainSports1.bh@SD | - | NO_GUIDE_HIT |
| Sports | Bahrain Sports 2 | BahrainSports2.bh@SD | - | NO_GUIDE_HIT |
| Sports | Bein ESP | BeinESP.intl | - | NO_GUIDE_HIT |
| Sports | beIN SPORTS | custom.beinsports.qa | - | NO_GUIDE_HIT |
| Sports | BEIN SPORTS 4 | custom.beinsports4 | - | NO_GUIDE_HIT |
| Sports | BEIN SPORTS 5 | custom.beinsports5 | - | NO_GUIDE_HIT |
| Sports | beIN SPORTS 6 | beINSports6.qa | - | NO_GUIDE_HIT |
| Sports | beIN Sports 7 | BeINSPORTS7 | - | NO_GUIDE_HIT |
| Sports | BEK Sports West | BEKSports.us@West | - | NO_GUIDE_HIT |
| Sports | BEK TV Sports | BEKSportsWest.us | - | NO_GUIDE_HIT |
| Sports | Bicolor+ Premium | BicolorPlusPremium.pe@SD | - | NO_GUIDE_HIT |
| Sports | CCTV-Billiards | CCTVBilliards.cn@HD | - | NO_GUIDE_HIT |
| Sports | CCTV-Golf & Tennis | CCTVGolfTennis.cn@HD | - | NO_GUIDE_HIT |
| Sports | CCTV-Storm Football | CCTVStormFootball.cn@HD | - | NO_GUIDE_HIT |
| Sports | Channel Fight | channel.fight.com | - | NO_GUIDE_HIT |
| Sports | Claro Sports | ClaroSports.mx@SD | - | NO_GUIDE_HIT |
| Sports | Cricbuzz | custom.cricbuzz | - | NO_GUIDE_HIT |
| Sports | CRTV (Chile) | CRTV.cl@SD | - | NO_GUIDE_HIT |
| Sports | DIRECTV Sports | custom.directvsports | - | NO_GUIDE_HIT |
| Sports | DSports 1 | DSports1.sports | - | NO_GUIDE_HIT |
| Sports | El PuertoTV | ElPuertoTV.do@SD | - | NO_GUIDE_HIT |
| Sports | Eliminatorias CONCACAF | custom.eliminatoriasconcacaf | - | NO_GUIDE_HIT |
| Sports | ESPN 2 Latin America | custom.espn2latinamerica | - | NO_GUIDE_HIT |
| Sports | ESPN 7 | custom.espn7 | - | NO_GUIDE_HIT |
| Sports | ESPN Argentina | custom.espnargentina | - | NO_GUIDE_HIT |
| Sports | ESPN CO | ESPNCO.sports | - | NO_GUIDE_HIT |
| Sports | ESPN Colombia | custom.espncolombia | - | NO_GUIDE_HIT |
| Sports | ESPN Latin America Mexico | ESPNLatinAmerica.us@Mexico | - | NO_GUIDE_HIT |
| Sports | ESPN Premium | custom.espnpremium | - | NO_GUIDE_HIT |
| Sports | ESPN Premium (Argentina) | ESPNPremium.ar@HD | - | NO_GUIDE_HIT |
| Sports | ESPN Premium Chile | custom.espnpremiumchile | - | NO_GUIDE_HIT |
| Sports | ESPN S2 | ESPNS2.sports | - | NO_GUIDE_HIT |
| Sports | Euro Sport 1 Romania | Eurosport1.fr@Romania | - | NO_GUIDE_HIT |
| Sports | Euro Sport 2 Czechia | Eurosport2.fr@Czechia | - | NO_GUIDE_HIT |
| Sports | Euro Sport 2 Hungary | Eurosport2.fr@Hungary | - | NO_GUIDE_HIT |
| Sports | Euro Sport 2 Romania | Eurosport2.fr@Romania | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 | custom.eurosport1 | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 Bulgaria | Eurosport1.fr@Bulgaria | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 Germany | custom.eurosport1germany | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 Hungary | Eurosport1.fr@Hungary | - | NO_GUIDE_HIT |
| Sports | Eurosport 1 UK | custom.eurosport1uk | - | NO_GUIDE_HIT |
| Sports | Eurosport 2 | custom.eurosport2 | - | NO_GUIDE_HIT |
| Sports | Eurosport 2 Bulgaria | Eurosport2.fr@Bulgaria | - | NO_GUIDE_HIT |
| Sports | Eurosport 4K Czechia | Eurosport4KCzechia.cz@UHD | - | NO_GUIDE_HIT |
| Sports | FIFA+ Spain | FIFAPlus.uk@Spain | - | NO_GUIDE_HIT |
| Sports | Fight TV | FightTV.combat | - | NO_GUIDE_HIT |
| Sports | FightBox | FightBox.nl@HD | - | NO_GUIDE_HIT |
| Sports | Five Stars Sports | five.stars.sports.com@five.stars.sports | - | NO_GUIDE_HIT |
| Sports | Fox Sports 501 | Fox.501.uk | - | NO_GUIDE_HIT |
| Sports | FrankenPlus | FrankenPlus.intl | - | NO_GUIDE_HIT |
| Sports | FS1 Salzburg | custom.fs1salzburg | - | NO_GUIDE_HIT |
| Sports | Futbol | Futbol.tj@SD | - | NO_GUIDE_HIT |
| Sports | Futbol TV | FutbolTV.uz@HD | - | NO_GUIDE_HIT |
| Sports | FUTV | FUTV.sports | - | NO_GUIDE_HIT |
| Sports | Glory Kickboxing Poland | GloryKickboxing.us@Poland | - | NO_GUIDE_HIT |
| Sports | Goal TV | GoalTV.in | - | NO_GUIDE_HIT |
| Sports | Golf Channel Latin America | GolfChannelLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| Sports | Golf Network | Golf Network | - | NO_GUIDE_HIT |
| Sports | HOOP TV | HOOP TV | - | NO_GUIDE_HIT |
| Sports | HTSpor TV | HTSporTV.tr@SD | - | NO_GUIDE_HIT |
| Sports | InTrouble | InTrouble.nl@SD | - | NO_GUIDE_HIT |
| Sports | Jordan Sport | JordanSport.jo@SD | - | NO_GUIDE_HIT |
| Sports | Kabaddi 24x7 | Kabaddi24x7.in@SD | - | NO_GUIDE_HIT |
| Sports | KTV Sport | KTVSport.kw@SD | - | NO_GUIDE_HIT |
| Sports | KTV Sport Plus | KTVSportPlus.kw | - | NO_GUIDE_HIT |
| Sports | KTV Sport Plus | KTVSportPlus.kw@SD | - | NO_GUIDE_HIT |
| Sports | Kuwait Sport 2 | custom.kuwaitsport2 | - | NO_GUIDE_HIT |
| Sports | L'Equipe | LEquipe.fr@SD | - | NO_GUIDE_HIT |
| Sports | L1 Max | L1Max.pe@SD | - | NO_GUIDE_HIT |
| Sports | M Sports | MSports.pk@SD | - | NO_GUIDE_HIT |
| Sports | MadeinBO TV | MadeinBOTV.it@SD | - | NO_GUIDE_HIT |
| Sports | Major League Cricket | major.league.cricket.com | - | NO_GUIDE_HIT |
| Sports | Match! Ultra | MatchUltra.ru@4K | - | NO_GUIDE_HIT |
| Sports | MNB Sport | MNBSport.mn@SD | - | NO_GUIDE_HIT |
| Sports | MRTV Sports | MRTVSports.mm@SD | - | NO_GUIDE_HIT |
| Sports | MTRSPT1 | custom.mtrspt | - | NO_GUIDE_HIT |
| Sports | MVMT Culture | MVMT Culture | - | NO_GUIDE_HIT |
| Sports | NBA AntenaPlay | NBAAntenaPlay.intl | - | NO_GUIDE_HIT |
| Sports | Oman Sports TV | OmanSportsTV.om | - | NO_GUIDE_HIT |
| Sports | Oman Sports TV | OmanSportsTV.om@SD | - | NO_GUIDE_HIT |
| Sports | ON Sports | ONSports.vn@HD | - | NO_GUIDE_HIT |
| Sports | ON Sports+ | ONSportsPlus.vn@SD | - | NO_GUIDE_HIT |
| Sports | Ovacion TV | OvacionTV.pe@SD | - | NO_GUIDE_HIT |
| Sports | Persiana Fight | PersianaFight.fr@HD | - | NO_GUIDE_HIT |
| Sports | Pickle TV | Pickle TV | - | NO_GUIDE_HIT |
| Sports | Prima Sport Czechia | PrimaSportCzechia.cz@SD | - | NO_GUIDE_HIT |
| Sports | Prime (Syria) | Prime.sy@HD | - | NO_GUIDE_HIT |
| Sports | PTV Sports | PTVSports.pk@SD | - | NO_GUIDE_HIT |
| Sports | RACER International | RACERInternational.pl@FAST | - | NO_GUIDE_HIT |
| Sports | RACING | Hagerty | racing.hagerty.com | - | NO_GUIDE_HIT |
| Sports | Rally TV | RallyTV.us@SD | - | NO_GUIDE_HIT |
| Sports | Rally TV | custom.rallytv | - | NO_GUIDE_HIT |
| Sports | Real Madrid TV English | RealMadridTVEnglish.es@SD | - | NO_GUIDE_HIT |
| Sports | Realitatea Sportiva | RealitateaSportiva.ro@SD | - | NO_GUIDE_HIT |
| Sports | Red Bull TV | custom.redbulltv | - | NO_GUIDE_HIT |
| Sports | Red Bull TV UK | RedBullTV.at@UK | - | NO_GUIDE_HIT |
| Sports | RS Sports 2 | RSSports2.sports | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Moldova | custom.setantasportmoldova | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Premium UA | custom.setantasportpremiumua | - | NO_GUIDE_HIT |
| Sports | Setanta Sport Qazaqstan | custom.setantasportqazaqstan | - | NO_GUIDE_HIT |
| Sports | Setanta Sports | custom.setantasports | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 1 | custom.setantasports1 | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 2 | custom.setantasports2 | - | NO_GUIDE_HIT |
| Sports | Setanta Sports 3 | custom.setantasports3 | - | NO_GUIDE_HIT |
| Sports | Sky Sport LaLiga | custom.skysportlaliga | - | NO_GUIDE_HIT |
| Sports | SKY SPORTS | skysports1.nz | - | NO_GUIDE_HIT |
| Sports | Sky Sports GT | custom.skysportsgt | - | NO_GUIDE_HIT |
| Sports | SN TV | sn.tv.com | - | NO_GUIDE_HIT |
| Sports | Solo Calcio Italia | SiSoloCalcio.it | - | NO_GUIDE_HIT |
| Sports | Speed Sports 1 | SpeedSports1.racing | - | NO_GUIDE_HIT |
| Sports | Spiler 1 | Spiler1.hu@SD | - | NO_GUIDE_HIT |
| Sports | Spiler 2 | Spiler2.hu@SD | - | NO_GUIDE_HIT |
| Sports | Sport 2 (Ukraine) | Sport2.ua@SD | - | NO_GUIDE_HIT |
| Sports | Sport TV | custom.sporttv | - | NO_GUIDE_HIT |
| Sports | Sport5 | custom.sport5 | - | NO_GUIDE_HIT |
| Sports | Sportdigital | custom.sportdigital | - | NO_GUIDE_HIT |
| Sports | Sportivnyy | Sportivnyy.ru@SD | - | NO_GUIDE_HIT |
| Sports | Sports First TV | SportsFirstTV.us | - | NO_GUIDE_HIT |
| Sports | Sports Fishing TV | SportsFishingTV.us | - | NO_GUIDE_HIT |
| Sports | Sqala TV | SqalaTV.pe@SD | - | NO_GUIDE_HIT |
| Sports | Strongman | Strongman.us@Germany | - | NO_GUIDE_HIT |
| Sports | Strongman UK | Strongman.us@UK | - | NO_GUIDE_HIT |
| Sports | T Sports | TSports.bd | - | NO_GUIDE_HIT |
| Sports | T Sports 7 | TSports7.th@SD | - | NO_GUIDE_HIT |
| Sports | Ten Cricket | custom.tencricket | - | NO_GUIDE_HIT |
| Sports | Ten Sports | TenSports.pk | - | NO_GUIDE_HIT |
| Sports | Tennis TV Classics | Tennis TV Classics | - | NO_GUIDE_HIT |
| Sports | TIGO SPORTS | TIGOSPORTS.sports | - | NO_GUIDE_HIT |
| Sports | TJK TV | TJKTV.tr@SD | - | NO_GUIDE_HIT |
| Sports | TNT Sports Premium | custom.tntsportspremium | - | NO_GUIDE_HIT |
| Sports | TR Sport | TRSport.it@SD | - | NO_GUIDE_HIT |
| Sports | Trace Sport Stars Russia | TraceSportStars.fr@Russia | - | NO_GUIDE_HIT |
| Sports | Trace Sports Stars | mixer.trace.sports.stars.com | - | NO_GUIDE_HIT |
| Sports | TUDN MX | custom.tudnmx | - | NO_GUIDE_HIT |
| Sports | Turf Movil | TurfMovil.cl@SD | - | NO_GUIDE_HIT |
| Sports | TVRI Sport | custom.tvrisport | - | NO_GUIDE_HIT |
| Sports | TVS Sports | TVSSports.us@SD | - | NO_GUIDE_HIT |
| Sports | TYC Sports | custom.tycsports | - | NO_GUIDE_HIT |
| Sports | TyC Sports USA | TyCSportsUSA.ar@SD | - | NO_GUIDE_HIT |
| Sports | Türkmenistan Sport | TurkmenistanSport.tm@SD | - | NO_GUIDE_HIT |
| Sports | USA ACCN | custom.usaaccn | - | NO_GUIDE_HIT |
| Sports | Vía X Sport | custom.vaxsport | - | NO_GUIDE_HIT |
| Sports | Win Sports | WinSports.co@SD | - | NO_GUIDE_HIT |
| Sports | Win Sports 2 | WinSports2.sports | - | NO_GUIDE_HIT |
| Sports | Win+ Futbol | WinPlusFutbol.co@SD | - | NO_GUIDE_HIT |
| Sports | Win+ Sport | WinSport.sports | - | NO_GUIDE_HIT |
| Sports | World Poker Tour Poland | WorldPokerTour.us@Poland | - | NO_GUIDE_HIT |
| Sports | X SPORT | custom.xsport | - | NO_GUIDE_HIT |
| Sports | Xtrem Sports | XtremSports.es@SD | - | NO_GUIDE_HIT |
| Sweden | Merry Christmas from Viafree | MerryChristmasfromViafree.se@SE | - | NO_GUIDE_HIT |
| Sweden | Merry Christmas from Viafree DK | MerryChristmasfromViafree.se@DK | - | NO_GUIDE_HIT |
| Sweden | Merry Christmas from Viafree NO | MerryChristmasfromViafree.se@NO | - | NO_GUIDE_HIT |
| Sweden | NonStop Kung Fu | NonStopKungFu.se@SE | - | NO_GUIDE_HIT |
| Sweden | NonStop Kung Fu DK | NonStopKungFu.se@DK | - | NO_GUIDE_HIT |
| Sweden | NonStop Kung Fu NO | NonStopKungFu.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Action (Sweden) DK | PlutoTVAction.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Action (Sweden) NO | PlutoTVAction.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Bud & Terence (Sweden) DK | PlutoTVBudTerence.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Bud & Terence (Sweden) NO | PlutoTVBudTerence.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Danske klassikere | PlutoTVDanskeklassikere.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Film (Sweden) DK | PlutoTVFilm.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Film (Sweden) NO | PlutoTVFilm.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Harlequin DK | PlutoTVHarlequin.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Harlequin NO | PlutoTVHarlequin.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Horror (Sweden) DK | PlutoTVHorror.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Horror (Sweden) NO | PlutoTVHorror.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Humor (Sweden) | PlutoTVHumor.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV John Wayne DK | PlutoTVJohnWayne.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV John Wayne NO | PlutoTVJohnWayne.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Komedie | PlutoTVKomedie.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Kultfilm | PlutoTVKultfilm.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Kultfilmer NO | PlutoTVKultfilmer.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Paranormal (Sweden) DK | PlutoTVParanormal.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Romantik DK | PlutoTVRomantik.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Romantikk | PlutoTVRomantikk.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Sci-Fi (Sweden) DK | PlutoTVSciFi.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Sci-Fi (Sweden) NO | PlutoTVSciFi.se@NO | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Star Trek (Sweden) | PlutoTVStarTrek.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Wild West DK | PlutoTVWildWest.se@DK | - | NO_GUIDE_HIT |
| Sweden | Pluto TV Wild West NO | PlutoTVWildWest.se@NO | - | NO_GUIDE_HIT |
| Sweden | Star Trek Movies | StarTrekMovies.se@SE | - | NO_GUIDE_HIT |
| Sweden | Star Trek Movies DK | StarTrekMovies.se@DK | - | NO_GUIDE_HIT |
| Sweden | Star Trek Movies NO | StarTrekMovies.se@NO | - | NO_GUIDE_HIT |
| Sweden | Viafree Movies | ViafreeMovies.se@SE | - | NO_GUIDE_HIT |
| Sweden | Viafree Movies DK | ViafreeMovies.se@DK | - | NO_GUIDE_HIT |
| Sweden | Viafree Movies NO | ViafreeMovies.se@NO | - | NO_GUIDE_HIT |
| Türkiye | AMC TV | 019de785-3ba8-7387-8c4a-e90faff9bb7d | - | NO_GUIDE_HIT |
| Türkiye | Dream Turk | DreamTurk.tr@SD | - | NO_GUIDE_HIT |
| Türkiye | Power Dance | PowerDance.tr@SD | - | NO_GUIDE_HIT |
| Türkiye | PowerTurk Slow | PowerTurkSlow.tr@SD | - | NO_GUIDE_HIT |
| Türkiye | TRT Muzik | TRTMuzik.tr@SD | - | NO_GUIDE_HIT |
| Ukraine | Cine+ Legend | CinePlusLegend.ua@SD | - | NO_GUIDE_HIT |
| Ukraine | FilmUADrama | custom.filmuadrama-ua-movie | - | NO_GUIDE_HIT |
| Ukraine | Megogo Music | MegogoMusic.ua@SD | - | NO_GUIDE_HIT |
| Ukraine | NASHE Music | NASHEMusic.ua@SD | - | NO_GUIDE_HIT |
| Ukraine | Viasat Kino | custom.viasat-kino-ua-movie | - | NO_GUIDE_HIT |
| Ukraine | Viasat Kino Action | custom.viasat-kino-action-ua-movie | - | NO_GUIDE_HIT |
| Ukraine | Viasat Kino World | ViasatKinoWorld.ua@SD | - | NO_GUIDE_HIT |
| Ukraine | Viasat Serial | ViasatSerial.ua@HD | - | NO_GUIDE_HIT |
| United Arab Emirates | PMC | PMC.ae@SD | 4906 | MAPPED_NOT_CURRENTLY_FOUND |
| United Arab Emirates | Cartoon Network Arabic | CartoonNetworkArabic.ae@SD | - | NO_GUIDE_HIT |
| United Arab Emirates | PMC Royale | PMCRoyale.ae@SD | - | NO_GUIDE_HIT |
| United Arab Emirates | Spacetoon Arabic | SpacetoonArabic.ae@SD | - | NO_GUIDE_HIT |
| United Kingdom | Alb UK TV | AlbUKTV.uk | - | NO_GUIDE_HIT |
| United Kingdom | AMC Europe Bulgary | AMCEurope.uk@Bulgary | - | NO_GUIDE_HIT |
| United Kingdom | BBC Series | BBCDrama.uk | - | NO_GUIDE_HIT |
| United Kingdom | BBC Top Gear | custom.bbctopgear | - | NO_GUIDE_HIT |
| United Kingdom | Clubbing TV UK | custom.clubbing-tv-uk-gb-music | - | NO_GUIDE_HIT |
| United Kingdom | FMTV | custom.fmtv-gb-music | - | NO_GUIDE_HIT |
| United Kingdom | Horse & Country | custom.horseandcountry | - | NO_GUIDE_HIT |
| United Kingdom | MovieSphere UK | custom.moviesphere-uk | - | NO_GUIDE_HIT |
| United Kingdom | Totalmusic 2000s | Totalmusic2000s.uk@HD | - | NO_GUIDE_HIT |
| United Kingdom | Totalmusic 80s | Totalmusic80s.uk | - | NO_GUIDE_HIT |
| United Kingdom | Totalmusic Concerts | TotalmusicConcerts.uk | - | NO_GUIDE_HIT |
| United Kingdom | Totalmusic Dance | TotalmusicDance.uk@HD | - | NO_GUIDE_HIT |
| United Kingdom | V2BEAT TV | V2BEATTV.uk@SD | - | NO_GUIDE_HIT |
| United Kingdom | Vantage Music UK | VantageMusic.ee@UK | - | NO_GUIDE_HIT |
| United States | Cine Sony | CineSony.us@SD | CineSONY.us | MAPPED_NOT_CURRENTLY_FOUND |
| United States | LIVExLIVE | LIVExLIVE.us@SD | LiveXLive.us | MAPPED_NOT_CURRENTLY_FOUND |
| United States | Movies! KPVM-LD | Movies.us@KPVMLD | Movies!.us2 | MAPPED_NOT_CURRENTLY_FOUND |
| United States | NOST | NOST.us@SD | NOST.us | MAPPED_NOT_CURRENTLY_FOUND |
| United States | 1Mus | 1Mus.us | - | NO_GUIDE_HIT |
| United States | 30A TV Classic Movies | 30ATVClassicMovies.us@SD | - | NO_GUIDE_HIT |
| United States | ABN Bible Movies Channel | custom.abn-bible-movies-channel-us-movie | - | NO_GUIDE_HIT |
| United States | Afrobeats | Afrobeats.us | - | NO_GUIDE_HIT |
| United States | AMC Series Latin America | AMCSeriesLatinAmerica.us@Panregional | - | NO_GUIDE_HIT |
| United States | American Horrors | AmericanHorrors.us@SD | - | NO_GUIDE_HIT |
| United States | AMG TV Classic | AMGTVClassic.us | - | NO_GUIDE_HIT |
| United States | ARTFLIX Movie Classics | ARTFLIXMovieClassics.us@SD | - | NO_GUIDE_HIT |
| United States | Avang TV | AvangTV.us@SD | - | NO_GUIDE_HIT |
| United States | AVI Rewind | AVIRewind.us@SD | - | NO_GUIDE_HIT |
| United States | AXN Black (United States) | AXNBlack.us@Bulgary | - | NO_GUIDE_HIT |
| United States | AXN Crime | AXNCrime.us@SD | - | NO_GUIDE_HIT |
| United States | AXN Latin America | AXNLatinAmerica.us@CentralAmerica | - | NO_GUIDE_HIT |
| United States | Botflix Radioo | BotflixRadioo.us@HD | - | NO_GUIDE_HIT |
| United States | California Music Channel | CaliforniaMusicChannel.us | - | NO_GUIDE_HIT |
| United States | Cine Terror BR | CineTerror.us@BR | - | NO_GUIDE_HIT |
| United States | Cinecanal | Cinecanal.us@Panregional | - | NO_GUIDE_HIT |
| United States | Cinecanal Pacific | Cinecanal.us@Pacific | - | NO_GUIDE_HIT |
| United States | Cinecanal South | Cinecanal.us@South | - | NO_GUIDE_HIT |
| United States | Cinemax Latin America | CinemaxLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| United States | Cinevault 80s [ ] | Cinevault80s.us@SD | - | NO_GUIDE_HIT |
| United States | Concert Channel | ConcertChannel.us@SD | - | NO_GUIDE_HIT |
| United States | Cornhole TV | Cornhole TV | - | NO_GUIDE_HIT |
| United States | Cowboy Channel | CowboyTV | - | NO_GUIDE_HIT |
| United States | Cowboy Movie Channel | custom.cowboy-movie-channel | - | NO_GUIDE_HIT |
| United States | DHE | DHE.us@SD | - | NO_GUIDE_HIT |
| United States | EBS Cinema | EBSCinema.us@SD | - | NO_GUIDE_HIT |
| United States | EBS Musika | EBSMusika.us@SD | - | NO_GUIDE_HIT |
| United States | EPIX TV | 019de785-3bbb-7b94-89d6-5aaa3a3706aa | - | NO_GUIDE_HIT |
| United States | Filmes Suspense | FilmesSuspense.us@BR | - | NO_GUIDE_HIT |
| United States | HBO 2 Latin America | HBO2LatinAmerica.us@HD | - | NO_GUIDE_HIT |
| United States | HBO Family Latin America | HBOFamilyLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| United States | HBO Latin America | HBOLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| United States | HBO Xtreme Latin America | HBOXtremeLatinAmerica.us@SD | - | NO_GUIDE_HIT |
| United States | High Vision TV | HighVisionTV.us@SD | - | NO_GUIDE_HIT |
| United States | HMI PROMZ NEWS | custom.hmi-promz-news-us-music | - | NO_GUIDE_HIT |
| United States | HTV | HTV.us@SD | - | NO_GUIDE_HIT |
| United States | Key TV Florida | custom.keytvflorida | - | NO_GUIDE_HIT |
| United States | Lacrosse TV | LacrosseTV.us@SD | - | NO_GUIDE_HIT |
| United States | Maxcine | Maxcine.us@HD | - | NO_GUIDE_HIT |
| United States | Maxcine 2 | Maxcine2.us@HD | - | NO_GUIDE_HIT |
| United States | Maxcine Comedy | MaxcineComedy.us@HD | - | NO_GUIDE_HIT |
| United States | Maxcine Family | MaxcineFamily.us@HD | - | NO_GUIDE_HIT |
| United States | MCN6 Music Channel | custom.mcn6-music-channel-us-music | - | NO_GUIDE_HIT |
| United States | Metaleitor TV | MetaleitorTV.us@SD | - | NO_GUIDE_HIT |
| United States | MMA TV | MMA TV | - | NO_GUIDE_HIT |
| United States | MovieSphere Gold WFXT | MovieSphereGold.us@WFXT | - | NO_GUIDE_HIT |
| United States | MTV Biggest Pop BR | MTVBiggestPop.us@BR | - | NO_GUIDE_HIT |
| United States | MTV Classic BR | MTVClassic.us@BR | - | NO_GUIDE_HIT |
| United States | My Cinema | MyCinema.us | - | NO_GUIDE_HIT |
| United States | Pluto TV Bang Bang | PlutoTVBangBang.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Classicos | PlutoTVCineClassicos.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Comedia (United States) BR | PlutoTVCineComedia.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Comedia Romantica | PlutoTVCineComediaRomantica.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Crime | PlutoTVCineCrime.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Inspiracao | PlutoTVCineInspiracao.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Cine Sucessos | PlutoTVCineSucessos.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Ficcao Cientifica | PlutoTVFiccaoCientifica.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Filmes Acao | PlutoTVFilmesAcao.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Filmes Aventura | PlutoTVFilmesAventura.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Filmes de Luta | PlutoTVFilmesdeLuta.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Filmes Nacionais | PlutoTVFilmesNacionais.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Horror (United States) CA | PlutoTVHorror.us@CA | - | NO_GUIDE_HIT |
| United States | Pluto TV Netmovies | PlutoTVNetmovies.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Shows por Stingray | PlutoTVShowsporStingray.us@BR | - | NO_GUIDE_HIT |
| United States | Pluto TV Terror Trash | PlutoTVTerrorTrash.us@BR | - | NO_GUIDE_HIT |
| United States | Poker Night In America | Poker Night In America | - | NO_GUIDE_HIT |
| United States | Popstar! TV | PopstarTV | - | NO_GUIDE_HIT |
| United States | RJTV | RJTV.us@SD | - | NO_GUIDE_HIT |
| United States | Sony Movies (United States) | SonyMovies.us@SD | - | NO_GUIDE_HIT |
| United States | Spirit TV [ ] | SpiritTV.us@SD | - | NO_GUIDE_HIT |
| United States | Star Action | StarAction.us@SD | - | NO_GUIDE_HIT |
| United States | Star Channel Latin America | StarChannelLatinAmerica.us | - | NO_GUIDE_HIT |
| United States | Stryk TV | StrykTV.us@HD | - | NO_GUIDE_HIT |
| United States | TCM Latin America South | TCMLatinAmerica.us@South | - | NO_GUIDE_HIT |
| United States | TCM West [ ] | TCM.us@West | - | NO_GUIDE_HIT |
| United States | The Country Network | custom.the-country-network-us-music | - | NO_GUIDE_HIT |
| United States | Whiplash Cinema | WhiplashCinema.us | - | NO_GUIDE_HIT |
| United States | WPT | WPT.intl | - | NO_GUIDE_HIT |
| United States | WVCU-LP | WVCULP.us@SD | - | NO_GUIDE_HIT |
| United States | Young Hollywood | YoungHollywood.us@SD | - | NO_GUIDE_HIT |
| Uzbekistan | BIZ Cinema | custom.biz-cinema-uz-movie | - | NO_GUIDE_HIT |
| Uzbekistan | FTV (Uzbekistan) | FTV.uz@SD | - | NO_GUIDE_HIT |
| Uzbekistan | Kinoteatr | Kinoteatr.uz@SD | - | NO_GUIDE_HIT |
| Venezuela | BTA TV | BTATV.ve@SD | - | NO_GUIDE_HIT |
| Venezuela | eSports Max TV | eSportsMaxTV.ve@SD | - | NO_GUIDE_HIT |
| Venezuela | KandelaTV | KandelaTV.ve@SD | - | NO_GUIDE_HIT |
| Venezuela | ShowVen TV | ShowVenTV.ve@SD | - | NO_GUIDE_HIT |
| Vietnam | Box Hits | BoxHits.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | CinemaWorld Vietnam | CinemaWorld.my@Vietnam | - | NO_GUIDE_HIT |
| Vietnam | Cinemax Asia Vietnam | CinemaxAsia.sg@Vietnam | - | NO_GUIDE_HIT |
| Vietnam | HTVC Movies | HTVCMovies.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | Music Box | MusicBox.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | ON Cine | ONCine.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | ON Movies | ONMovies.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | ON Music | ONMusic.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | Tra Vinh TV | TraVinhTV.vn@SD | - | NO_GUIDE_HIT |
| Vietnam | Vinh Long TV 3 | VinhLongTV3.vn@SD | - | NO_GUIDE_HIT |

## Published Guide Validation

- XMLTV channel IDs published: **1012**
- Active playlist IDs present in the published guide: **1012/2674 (37.8%)**
- Active playlist IDs with usable current/future programmes: **897/2674 (33.5%)**
- Active playlist IDs with usable programmes anywhere in the guide window (-6h/+7d): **899/2674 (33.6%)**
- Mapped playlist IDs present in the guide: **1012/1026 (98.6%)**
- Mapped playlist IDs with usable current/future programmes: **897/1026 (87.4%)**
- Mapped playlist IDs with usable programmes anywhere in the guide window: **899/1026 (87.6%)**
- Eligible programme rows published in the guide window: **94884**
- Mapped playlist IDs missing from the published XMLTV channel list: **14**
- Missing mapped playlist IDs: BangU.us, GirlfriendsFilms.us@SD, HerSphere.us@SD, LEOTV.cz, StingrayPopAdult.ca@SD, custom.24-7-xxx-metro, custom.24-7-xxx-reality-kings, custom.24-7-xxx-trans, custom.xxx-brazzers-europe, custom.xxx-ero-xxx, custom.xxx-hustler, custom.xxx-reality-kings, custom.xxx-super-one, custom.xxx-vivid-red
- Published mapped IDs without usable current/future programmes: **115**
- IDs without usable current/future programmes: 672a67138e0fe64b11195701, AamarBangla.in, AaryaaTV.in, AaryaaTV.in@SD, AlJazeera.qa, AmericanIdol.uk@SD, AmericanNinjaWarrior.us@SD, AnandaBarta.in@SD, BanglaJago.in@SD, BanglaJagoTV.in, BeJoykids.it@HD, Chrono.intl, CineWestern.es@SD, ColourBlind.intl, ComedyTadka.intl, DisneyChannel.bg@SD, ESPN2.ar, EkamraCinema.in, EkamraMusiq.in, FITE247.us, FITE247.us@SD, FourinaBed.intl, FriendsTV.in@SD, GBBB1600006RS, GangaurTV.in@SD, GlobalPunjab.in, HosannaTV.in@Tamil, Hot Ones, HouseOfCrime.us, INFAST.nl, INWILD.nl, KTVBangla.in@SD, Kadak, KissKissTV.it@SD, KungFuPlus.intl, LifeStyle.us, MNPlus.mn@SD, ManoranjanPrime.in@SD, Mastiii.in@SD, MetroTV.in@SD, MultiPremier.mx@SD, NTCTV.in@SD, NammaBangalore.in@SD, NatureTime.ca@France, NatureTime.us, OnePaschima.in@SD, OneTV.lb@SD, Only.Music.in, OuterVisionTV.intl, PMC.ae@SD, ParvasiTV.in@HD, PearTV.in@SD, PublicMovies.in@SD, PunjabPlus.in@SD, RTL1025Caliente.it@SD, RTV.bd, SarvDharmSangam.in@SD, SciFiWorld.intl, ShemarooUmang.in@SD, SonarBangla.in@SD (and 55 more)

## Source / Published Schedule Reconciliation

- IDs with usable current/future source schedule data: **871/2674 (32.6%)**
- IDs with usable current/future schedules in published XMLTV at report time: **897/2674 (33.5%)**
- IDs with usable programmes in the published guide's common -6h/+7d window: **899/2674 (33.6%)**
- Current/future source IDs without any usable published programme in that common window: **66**
- Source-scheduled IDs without a usable published programme in the common window: Amar Bangla (`AamarBangla.in`), Aaryaa TV (`AaryaaTV.in`), Aaryaa TV (`AaryaaTV.in@SD`), American Idol (`AmericanIdol.uk@SD`), American Ninja Warrior (`AmericanNinjaWarrior.us@SD`), Bang U (`BangU.us`), BeJoy.kids (`BeJoykids.it@HD`), Cine Western (Spain) (`CineWestern.es@SD`), Four in a Bed (`FourinaBed.intl`), Are We There Yet? (`GBBB1600006RS`), Gangaur TV (`GangaurTV.in@SD`), Girlfriends Films (`GirlfriendsFilms.us@SD`), HerSphere [ ] (`HerSphere.us@SD`), Hosanna TV (`HosannaTV.in@Tamil`), Hot Ones (`Hot Ones`), KTV Bangla (`KTVBangla.in@SD`), Kadak (`Kadak`), Kiss Kiss TV (`KissKissTV.it@SD`), LEO TV (`LEOTV.cz`), NTC TV (`NTCTV.in@SD`), NatureTime France (`NatureTime.ca@France`), Only Music (`Only.Music.in`), Punjab Plus (`PunjabPlus.in@SD`), RTL 102.5 Caliente (`RTL1025Caliente.it@SD`), Sonar Bangla (`SonarBangla.in@SD`), Spondon (`Spondon.in@SD`), Stingray Classic Rock (`StingrayClassicRock.ca`), Stingray Classic Rock (`StingrayClassicRock.ca@SD`), Stingray DJAZZ (`StingrayDJAZZ.ca@SD`), Stingray Easy Listening (`StingrayEasyListening.ca@SD`), Stingray Flashback 70's (`StingrayFlashback70s.ca@SD`), Stingray Greatest Holiday Hits (`StingrayGreatestHolidayHits.us@SD`), Stingray Hit List (`StingrayHitList.ca`), Stingray Hot Country (`StingrayHotCountry.ca@SD`), Stingray Jukebox Oldies (`StingrayJukeboxOldies.ca@SD`), Stingray Nothin' But 90s (`StingrayNothinBut90s.ca@SD`), Stingray Pop Adult (`StingrayPopAdult.ca@SD`), Stingray Remember the 80s (`StingrayRememberthe80s.ca`), Stingray Smooth Jazz (`StingraySmoothJazz.ca@SD`), Stingray Soul Storm (`StingraySoulStorm.ca@SD`), Stingray The Spa (`StingrayTheSpa.ca`), Stingray The Spa (`StingrayTheSpa.ca@SD`), Stingray Today's KPOP (`StingrayTodaySKPOP.us`), Suriya TV (`SuriyaTV.in`), Suriya TV (`SuriyaTV.in@SD`), Terra Mater WILD (`TerraMaterWILD.de@German`), Tipping Point (`TippingPoint.uk`), Trace Brazuca (`TraceBrazuca.fr@HD`), Trace Latina (`TraceLatina.us`), Ultimate TV (`UltimateTV.in@SD`), ZenLIFE by Stingray (`ZenLIFEbyStingray.ca@HD`), Metro (`custom.24-7-xxx-metro`), Reality Kings (`custom.24-7-xxx-reality-kings`), Trans (`custom.24-7-xxx-trans`), 24 Hour Free Movies (`custom.24-hour-free-movies`), 24 Hour Free Movies (`custom.24hourfreemovies`), Dhoom Music Bangla (`custom.bdix.dhoom-music-bangla`), FrightFlix (`custom.frightflix-us-movie`), Movie Music by Stingray (`custom.movie-music-by-stingray-ca-music`), Watch it Scream! (`custom.watch-it-scream-us-movie`), Brazzers Europe (`custom.xxx-brazzers-europe`), Ero Xxx (`custom.xxx-ero-xxx`), Hustler (`custom.xxx-hustler`), Reality Kings (`custom.xxx-reality-kings`), Super One (`custom.xxx-super-one`), Vivid Red (`custom.xxx-vivid-red`)
- IDs with an in-window published programme but no current/future source match at the later scan: **94**
- In-window published IDs not counted source-current/future: ATG Live (`ATGLive.se@SD`), AXN (Brazil) (`AXN.br@SD`), AXN Movies (Portugal) (`AXNMovies.pt@SD`), AXN White (Poland) (`AXNWhite.pl@SD`), TV Johaniter (`Ani.ru@SD`), Animal Planet (Czech Republic) (`AnimalPlanet.cz@SD`), Animal Planet (Hungary) (`AnimalPlanet.hu@SD`), Arena4 (`Arena4.hu@SD`), Bandamax (`Bandamax.mx@SD`), Boing (Italy) (`Boing.it@HD`), CineLatino (`CineLatino.mx@SD`), Cine Sony (`CineSony.us@SD`), Deluxe Lounge (`DeluxeLounge.de@SD`), Diema (`Diema.bg@SD`), Discovery Channel (Czech Republic) (`DiscoveryChannel.cz@SD`), Discovery Channel (Hungary) (`DiscoveryChannel.hu@SD`), Discovery Channel (Italy) (`DiscoveryChannel.it@SD`), Discovery Turbo (United States) (`DiscoveryTurbo.us@SD`), Disney Channel (Czech Republic) (`DisneyChannel.cz@SD`), Disney Channel (Germany) (`DisneyChannel.de@SD`), Disney Channel (Hungary) (`DisneyChannel.hu@SD`), Disney Channel (Poland) (`DisneyChannel.pl@HD`), Disney Junior (Czech Republic) (`DisneyJunior.cz@SD`), Disney XD (Poland) (`DisneyXD.pl@SD`), Documentary+ USA (`Documentary.us`), Dorama (`Dorama.ru@SD`), Duck TV (`DuckTV.us`), ESPN (Brazil) (`ESPN.br@SD`), ESPN (United States) (`ESPN.us@HD`), ESPN 4 (Brazil) (`ESPN4.br@SD`), Ekamra Bharat Odia (`EkamraBharatOdia.in@SD`), FITE 24/7 (`FITE247.us@SD`), FloHockey (`FloHockey.us@HD`), FloRacing (`FloRacing.us@HD`), Folx Music Television (`FolxMusicTelevision.de@SD`), Food Network (Czech Republic) (`FoodNetwork.cz@SD`), Fox Sports 1 (`FoxSports1.us@HD`), Game+ (`GamePlus.ca@SD`), Gulli Girl (`GulliGirl.ru@SD`), HBO (Czech Republic) (`HBO.cz@SD`), HBO 2 (Poland) (`HBO2.pl@SD`), History (Hungary) (`History.hu@SD`), History (Poland) (`History.pl@SD`), H!t Music Channel (Romania) (`HtMusicChannel.ro@SD`), IDJTV (`IDJTV.rs@SD`), Investigation Discovery (Hungary) (`InvestigationDiscovery.hu@SD`), LIVExLIVE (`LIVExLIVE.us@SD`), Lausitzwelle (`Lausitzwelle.de@SD`), M6 Music (`M6Music.fr@SD`), MMA-TV.com (`MMATVcom.ru@SD`), MTV (Germany) (`MTV.de@SD`), Magic TV (Bulgaria) (`MagicTV.bg@SD`), Magic TV (Romania) (`MagicTV.ro@SD`), Minimax (Hungary) (`Minimax.hu@SD`), Movies! KPVM-LD (`Movies.us@KPVMLD`), NOST (`NOST.us@SD`), National Geographic (Czech Republic) (`NationalGeographic.cz@SD`), National Geographic (Hungary) (`NationalGeographic.hu@SD`), National Geographic (Mexico) (`NationalGeographic.mx@SD`), National Geographic (Poland) (`NationalGeographic.pl@SD`), National Geographic Wild (Czech Republic) (`NationalGeographicWild.cz@SD`), National Geographic Wild (Hungary) (`NationalGeographicWild.hu@SD`), Nick Jr. (Czech Republic) (`NickJr.cz@SD`), Nick Jr. (Hungary) (`NickJr.hu@SD`), Nick Jr. (Italy) (`NickJr.it@SD`), Nick Jr. (Poland) (`NickJr.pl@SD`), Nickelodeon (Czech Republic) (`Nickelodeon.cz@SD`), Nickelodeon (Hungary) (`Nickelodeon.hu@SD`), Nickelodeon (Poland) (`Nickelodeon.pl@SD`), Nicktoons (Czech Republic) (`Nicktoons.cz@SD`), Nicktoons (Hungary) (`Nicktoons.hu@SD`), Nicktoons (Poland) (`Nicktoons.pl@SD`), Ócko (`Ocko.cz`), One Music Television (`OneMusicTelevision.de@SD`), Slager TV (`SlagerTV.hu@SD`), Sol Musica (`SolMusica.es@SD`), Spektrum (Czech Republic) (`Spektrum.cz@SD`), Spektrum (Hungary) (`Spektrum.hu@SD`), Sport 1 (Hungary) (`Sport1.hu@SD`), Sport 2 (Hungary) (`Sport2.hu@SD`), Sundance TV (Poland) (`SundanceTV.pl@SD`), TF1 Series Films (`TF1SeriesFilms.fr@SD`), TSN The Ocho (`TSNTheOcho.ca@SD`), TeleHit (`TeleHit.mx@SD`), Teleritmo (`Teleritmo.us`), Travel Channel (`TravelChannel.us@SD`), Viasat Explore (Czech Republic) (`ViasatExplore.cz@SD`), Viasat History (Czech Republic) (`ViasatHistory.cz@SD`), Viasat Kino (Romania) (`ViasatKino.ro@SD`), Viasat Nature (Czech Republic) (`ViasatNature.cz@SD`), Zwei Music Television (`ZweiMusicTelevision.de@SD`), Ocko Expres (`custom.ockoexpres`), Prime TV (`custom.tentvprime`), Utsav Plus (`ducktvPLUS.sk`)
- Source-current/future IDs whose published programme is no longer current by report time: **67**
- Source-current/future IDs no longer current in the published guide: Amar Bangla (`AamarBangla.in`), Aaryaa TV (`AaryaaTV.in`), Aaryaa TV (`AaryaaTV.in@SD`), American Idol (`AmericanIdol.uk@SD`), American Ninja Warrior (`AmericanNinjaWarrior.us@SD`), Bang U (`BangU.us`), BeJoy.kids (`BeJoykids.it@HD`), Cine Western (Spain) (`CineWestern.es@SD`), FITE 24 (`FITE247.us`), Four in a Bed (`FourinaBed.intl`), Are We There Yet? (`GBBB1600006RS`), Gangaur TV (`GangaurTV.in@SD`), Girlfriends Films (`GirlfriendsFilms.us@SD`), HerSphere [ ] (`HerSphere.us@SD`), Hosanna TV (`HosannaTV.in@Tamil`), Hot Ones (`Hot Ones`), KTV Bangla (`KTVBangla.in@SD`), Kadak (`Kadak`), Kiss Kiss TV (`KissKissTV.it@SD`), LEO TV (`LEOTV.cz`), NTC TV (`NTCTV.in@SD`), NatureTime France (`NatureTime.ca@France`), Only Music (`Only.Music.in`), Punjab Plus (`PunjabPlus.in@SD`), RTL 102.5 Caliente (`RTL1025Caliente.it@SD`), Sonar Bangla (`SonarBangla.in@SD`), Spondon (`Spondon.in@SD`), Stingray Classic Rock (`StingrayClassicRock.ca`), Stingray Classic Rock (`StingrayClassicRock.ca@SD`), Stingray DJAZZ (`StingrayDJAZZ.ca@SD`), Stingray Easy Listening (`StingrayEasyListening.ca@SD`), Stingray Flashback 70's (`StingrayFlashback70s.ca@SD`), Stingray Greatest Holiday Hits (`StingrayGreatestHolidayHits.us@SD`), Stingray Hit List (`StingrayHitList.ca`), Stingray Hot Country (`StingrayHotCountry.ca@SD`), Stingray Jukebox Oldies (`StingrayJukeboxOldies.ca@SD`), Stingray Nothin' But 90s (`StingrayNothinBut90s.ca@SD`), Stingray Pop Adult (`StingrayPopAdult.ca@SD`), Stingray Remember the 80s (`StingrayRememberthe80s.ca`), Stingray Smooth Jazz (`StingraySmoothJazz.ca@SD`), Stingray Soul Storm (`StingraySoulStorm.ca@SD`), Stingray The Spa (`StingrayTheSpa.ca`), Stingray The Spa (`StingrayTheSpa.ca@SD`), Stingray Today's KPOP (`StingrayTodaySKPOP.us`), Suriya TV (`SuriyaTV.in`), Suriya TV (`SuriyaTV.in@SD`), Terra Mater WILD (`TerraMaterWILD.de@German`), Tipping Point (`TippingPoint.uk`), Trace Brazuca (`TraceBrazuca.fr@HD`), Trace Latina (`TraceLatina.us`), Ultimate TV (`UltimateTV.in@SD`), ZenLIFE by Stingray (`ZenLIFEbyStingray.ca@HD`), Metro (`custom.24-7-xxx-metro`), Reality Kings (`custom.24-7-xxx-reality-kings`), Trans (`custom.24-7-xxx-trans`), 24 Hour Free Movies (`custom.24-hour-free-movies`), 24 Hour Free Movies (`custom.24hourfreemovies`), Dhoom Music Bangla (`custom.bdix.dhoom-music-bangla`), FrightFlix (`custom.frightflix-us-movie`), Movie Music by Stingray (`custom.movie-music-by-stingray-ca-music`), Watch it Scream! (`custom.watch-it-scream-us-movie`), Brazzers Europe (`custom.xxx-brazzers-europe`), Ero Xxx (`custom.xxx-ero-xxx`), Hustler (`custom.xxx-hustler`), Reality Kings (`custom.xxx-reality-kings`), Super One (`custom.xxx-super-one`), Vivid Red (`custom.xxx-vivid-red`)
- Published current/future IDs not counted source-current/future: **93**
- Published current/future IDs not counted source-current/future: ATG Live (`ATGLive.se@SD`), AXN (Brazil) (`AXN.br@SD`), AXN Movies (Portugal) (`AXNMovies.pt@SD`), AXN White (Poland) (`AXNWhite.pl@SD`), TV Johaniter (`Ani.ru@SD`), Animal Planet (Czech Republic) (`AnimalPlanet.cz@SD`), Animal Planet (Hungary) (`AnimalPlanet.hu@SD`), Arena4 (`Arena4.hu@SD`), Bandamax (`Bandamax.mx@SD`), Boing (Italy) (`Boing.it@HD`), CineLatino (`CineLatino.mx@SD`), Cine Sony (`CineSony.us@SD`), Deluxe Lounge (`DeluxeLounge.de@SD`), Diema (`Diema.bg@SD`), Discovery Channel (Czech Republic) (`DiscoveryChannel.cz@SD`), Discovery Channel (Hungary) (`DiscoveryChannel.hu@SD`), Discovery Channel (Italy) (`DiscoveryChannel.it@SD`), Discovery Turbo (United States) (`DiscoveryTurbo.us@SD`), Disney Channel (Czech Republic) (`DisneyChannel.cz@SD`), Disney Channel (Germany) (`DisneyChannel.de@SD`), Disney Channel (Hungary) (`DisneyChannel.hu@SD`), Disney Channel (Poland) (`DisneyChannel.pl@HD`), Disney Junior (Czech Republic) (`DisneyJunior.cz@SD`), Disney XD (Poland) (`DisneyXD.pl@SD`), Documentary+ USA (`Documentary.us`), Dorama (`Dorama.ru@SD`), Duck TV (`DuckTV.us`), ESPN (Brazil) (`ESPN.br@SD`), ESPN (United States) (`ESPN.us@HD`), ESPN 4 (Brazil) (`ESPN4.br@SD`), Ekamra Bharat Odia (`EkamraBharatOdia.in@SD`), FloHockey (`FloHockey.us@HD`), FloRacing (`FloRacing.us@HD`), Folx Music Television (`FolxMusicTelevision.de@SD`), Food Network (Czech Republic) (`FoodNetwork.cz@SD`), Fox Sports 1 (`FoxSports1.us@HD`), Game+ (`GamePlus.ca@SD`), Gulli Girl (`GulliGirl.ru@SD`), HBO (Czech Republic) (`HBO.cz@SD`), HBO 2 (Poland) (`HBO2.pl@SD`), History (Hungary) (`History.hu@SD`), History (Poland) (`History.pl@SD`), H!t Music Channel (Romania) (`HtMusicChannel.ro@SD`), IDJTV (`IDJTV.rs@SD`), Investigation Discovery (Hungary) (`InvestigationDiscovery.hu@SD`), LIVExLIVE (`LIVExLIVE.us@SD`), Lausitzwelle (`Lausitzwelle.de@SD`), M6 Music (`M6Music.fr@SD`), MMA-TV.com (`MMATVcom.ru@SD`), MTV (Germany) (`MTV.de@SD`), Magic TV (Bulgaria) (`MagicTV.bg@SD`), Magic TV (Romania) (`MagicTV.ro@SD`), Minimax (Hungary) (`Minimax.hu@SD`), Movies! KPVM-LD (`Movies.us@KPVMLD`), NOST (`NOST.us@SD`), National Geographic (Czech Republic) (`NationalGeographic.cz@SD`), National Geographic (Hungary) (`NationalGeographic.hu@SD`), National Geographic (Mexico) (`NationalGeographic.mx@SD`), National Geographic (Poland) (`NationalGeographic.pl@SD`), National Geographic Wild (Czech Republic) (`NationalGeographicWild.cz@SD`), National Geographic Wild (Hungary) (`NationalGeographicWild.hu@SD`), Nick Jr. (Czech Republic) (`NickJr.cz@SD`), Nick Jr. (Hungary) (`NickJr.hu@SD`), Nick Jr. (Italy) (`NickJr.it@SD`), Nick Jr. (Poland) (`NickJr.pl@SD`), Nickelodeon (Czech Republic) (`Nickelodeon.cz@SD`), Nickelodeon (Hungary) (`Nickelodeon.hu@SD`), Nickelodeon (Poland) (`Nickelodeon.pl@SD`), Nicktoons (Czech Republic) (`Nicktoons.cz@SD`), Nicktoons (Hungary) (`Nicktoons.hu@SD`), Nicktoons (Poland) (`Nicktoons.pl@SD`), Ócko (`Ocko.cz`), One Music Television (`OneMusicTelevision.de@SD`), Slager TV (`SlagerTV.hu@SD`), Sol Musica (`SolMusica.es@SD`), Spektrum (Czech Republic) (`Spektrum.cz@SD`), Spektrum (Hungary) (`Spektrum.hu@SD`), Sport 1 (Hungary) (`Sport1.hu@SD`), Sport 2 (Hungary) (`Sport2.hu@SD`), Sundance TV (Poland) (`SundanceTV.pl@SD`), TF1 Series Films (`TF1SeriesFilms.fr@SD`), TSN The Ocho (`TSNTheOcho.ca@SD`), TeleHit (`TeleHit.mx@SD`), Teleritmo (`Teleritmo.us`), Travel Channel (`TravelChannel.us@SD`), Viasat Explore (Czech Republic) (`ViasatExplore.cz@SD`), Viasat History (Czech Republic) (`ViasatHistory.cz@SD`), Viasat Kino (Romania) (`ViasatKino.ro@SD`), Viasat Nature (Czech Republic) (`ViasatNature.cz@SD`), Zwei Music Television (`ZweiMusicTelevision.de@SD`), Ocko Expres (`custom.ockoexpres`), Prime TV (`custom.tentvprime`), Utsav Plus (`ducktvPLUS.sk`)


## Playlist EPG Headers

| Playlist | Header status |
|---|---|
| IPTV-Playlist.m3u | OK |
| International-Playlist.m3u | OK |

## Source Playlist Fingerprints

- IPTV-Playlist.m3u SHA-256: **0131d84eb38482b48764906691dabdb4bc1eb5510a5c70dc761d2aec79507382**
- International-Playlist.m3u SHA-256: **62224d538cca4fec20cfd0f687fac0b3a9b2736c97739186ac38cde9df1d8033**

