#!/usr/bin/env python3
"""Build and continuously improve EPG mappings from public XMLTV sources."""
import csv, gzip, hashlib, io, json, os, re, unicodedata, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
from official_epg_sources import (
    HUM_TV_SOURCE, HUM_TV_CHANNEL_ID, fetch_hum_tv_programmes,
    ARY_DIGITAL_SOURCE, ARY_DIGITAL_CHANNEL_ID, fetch_ary_digital_programmes,
    SAB_TV_SOURCE, SAB_TV_CHANNEL_ID, fetch_sab_tv_programmes,
    RTV_SOURCE, RTV_CHANNEL_ID, fetch_rtv_programmes,
    BTV_SOURCE, BTV_CHANNEL_ID, fetch_btv_programmes,
    MAASRANGA_SOURCE, MAASRANGA_CHANNEL_ID, fetch_maasranga_programmes,
)
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from epg_source_cache import fetch_source_bytes
from epg_mapping_policy import mapping_id_region_compatible, CURATED_REGION_OVERRIDES
from generate_epg import (
    ALWAYS_DROP_GENERIC_TITLES, COUNTRY_GROUP_CODES, is_slot_placeholder,
    normalized_title, normalize_country_code, playlist_entry_country_code, playlist_id_country_code,
    source_country_codes, sources_with_mapped_channels,
)


def is_filler_title(text):
    """Titles the generator never publishes ("No Data", "Movie", "Program @ 5:00 AM").

    Coverage must not count these as schedule data, or the report overstates
    what the published guide can actually show.
    """
    return normalized_title(text) in ALWAYS_DROP_GENERIC_TITLES or is_slot_placeholder(text)

PLAYLIST = Path("IPTV-Playlist.m3u")
MAPPING = Path("reports/epg-channel-mapping.csv")
EPG_PUBLIC_URL = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/epg/epg.xml"
EPG_PUBLISHED_PATH = Path("epg/epg.xml")

# Bound source-fetch latency while allowing healthy feeds to finish concurrently.
SOURCE_FETCH_TIMEOUT_SECONDS = 90
SOURCE_FETCH_WORKERS = 8

EPG_ALIASES = {
    "SiSoloCalcio.it": ["Si Solo Calcio.it"],
    "DDHimachalPradesh.in@SD": ["ts1217", "1217", "LIVETV_LIVETVCHANNEL_DD_SHIMLA"],
    "MTVIndia.in@SD": ["jtv248", "248"], "MusicMastii.in": ["jtv584", "584", "IN4#MASTII.in"],
    "KappaTV.in@ALT1": ["jtv786", "786", "377"], "IqraBangla.uk": ["3914", "IqraBangla.uk", "IqraBangla.uk@SD"], "DeenTV.uk": ["1235", "DeenTV.uk", "DeenTV.uk@SD"],
    "ATNBanglaUK.uk": ["6753"],
    "TamilanTV.in": ["jtv2958", "2958"],
    "SonyKALHindi.us": ["US1#Sony.KAL.us"], "custom.bdix.aakashaath": ["AakaashAath.in@SD"],
    "custom.bdix.abpananda": ["ABPAnanda.in@SD"], "custom.abp.ananda": ["ABPAnanda.in@SD"],
    "custom.bdix.9bangla": ["TV9Bangla.in@SD"], "custom.ctvn.akd.plus": ["CTVNAKDPlus.in@SD"],
    "RepublicBangla.in": ["RepublicBangla.in@SD"], "custom.anmol.cinema": ["AnmolCinema.in@SD", "Zee.Anmol.Cinema.Today.Movies.in2"],
    "custom.anmol.cinema.2": ["AnmolCinema2.in@SD", "Zee.Anmol.Cinema.2.in2"], "custom.the.q.india": ["TheQIndia.us@SD"],
    "custom.news.18.bangla": ["News18Bangla.in@SD"], "custom.news.18.assam": ["News18AssamNorthEast.in@SD"],
    "custom.aaj.tak": ["AajTak.in@SD"], "custom.10.tv": ["10TV.in@SD"], "custom.good.news.today": ["GoodNewsToday.in@SD"],
    "custom.india.today": ["IndiaToday.in@SD"], "SETASHD": ["SonyEntertainmentTelevision.in@HD"],
    "SouthStation.in": ["SouthStation.in@HD"],
    "custom.epic": ["EpicTV.in@SD"], "custom.isai.aruvi.tv": ["IsaiAruvi.in@SD"], "custom.the.q": ["TheQIndia.us@SD"],

 "ColorsInfinity.in": ["ColorsInfinity.in@HD", "ColorsInfinity.in@SD"],
    "Enter10Bangla.in": ["ENTER10.BANGLA.in", "Enterr10Bangla.in", "Enterr10Bangla.in@SD"], "tntsports1.uk": ["TNTSport1.uk", "TNTSports1.uk", "tntsports1.uk"],
    "tntsports2.uk": ["TNTSport2.uk", "TNTSports2.uk", "tntsports2.uk"], "tntsports3.uk": ["TNTSport3.uk", "TNTSports3.uk", "tntsports3.uk"],
    "tntsports4.uk": ["TNTSport4.uk", "TNTSports4.uk", "tntsports4.uk"], "skysportsmainevent.uk": ["SkySportsMainEvent.uk", "SkySpMainEvHD.uk", "SkySpMainEv.uk"],
    "skysportspremiereleague.uk": ["SkySportsPremierLeague.uk", "SkySp.PL.HD.uk", "SkySp.PL.uk"],

    # Verified identities found in existing source feeds during the strict unmapped audit.
    "TravelxpEnglish.us": ["Travelxp.uk"],
    "WildFlixHindi.in": ["IN460000585"],
    "WorldWarTV.us": ["WorldWarTV.uk"],
    "XXTremeJobsHindi.in": ["IN46000011Q"],
    "SonyMax2.in@SD": ["143801", "LIVETV_LIVETVCHANNEL_SONY_MAX_2", "jtv483"],
    "MovieSphere.us@AU": ["Moviesphere.au"],
    # Same AU service: exact name match after region suffix, with 64 current
    # programme rows in epg_ripper_AU1 (2026-10-26 strict unmapped audit).
    "custom.moviesphere-au": ["Moviesphere.au"],
    # Exact AU-region candidate from the 2026-11-06 strict unmapped audit:
    # MovieSphere AU -> Moviesphere.au (68 usable current/future programme rows).
    "custom.moviesphereau": ["Moviesphere.au"],
    # Exact Poland-region candidate from the 2026-11-06 strict unmapped audit:
    # FightBox Poland -> FightBox.pl (56 usable current/future programme rows).
    "FightBox.nl@Poland": ["FightBox.pl"],

    "MTV.in@SD": ["MTV.in", "jtv248", "248"],
    "DDNational.in@SD": ["DD.National.in", "DDNational.in", "577110", "158252", "158253", "ts1218", "ts191", "LIVETV_LIVETVCHANNEL_DD_NATIONAL", "LIVETV_LIVETVCHANNEL_DD_NATIONAL_HD", "jtv202", "202"],
    "JaihindTV.in@SD": ["Jaihind.tv.in", "JAI.HIND.in", "577033", "143217", "ts370", "LIVETV_LIVETVCHANNEL_JAIHIND_TV", "jtv465", "307", "465"],
    "DangalTV.in@SD": ["DANGAL.in", "Dangal.in", "576965", "142771", "LIVETV_LIVETVCHANNEL_DANGAL", "jtv701", "701"],
    "ShemarooTV.in@SD": ["Shemaroo.TV.in", "ShemarooTV.in", "577145", "143778", "ts818", "LIVETV_LIVETVCHANNEL_SHEMAROO_TV", "jtv1961", "1961"],
    "9XJalwa.in": ["9X.Jalwa.in", "407811", "9XJalwa.in", "INBC2800013L6", "LIVETV_LIVETVCHANNEL_9X_JALWA", "jtv440", "440"],
    "VasanthTV.in@SD": ["Vasanth.TV.in", "VASANTH.TV.in", "VasanthTV.in", "577216", "144068", "ts499", "LIVETV_LIVETVCHANNEL_VASANTH_TV", "jtv727", "727"],
    # Exact display-name matches (after stripping quality tags) in fresh India
    # provider feeds that are already in SOURCES (airtel/jiotv/yupptv). Checked
    # 2026-10-26 against the feed repo's current files: each ID had >=20
    # programme rows in the next 7 days and sample titles matched the channel.
    # All are Indian-service (.in) playlist IDs; none is a Bangladesh identity.
    "NationalGeographic.in@SD": ["LIVETV_LIVETVCHANNEL_NATIONAL_GEOGRAPHIC_CHANNEL"],
    "NationalGeographic.in@HD": ["LIVETV_LIVETVCHANNEL_NATIONAL_GEOGRAPHIC_CHANNEL_HD"],
    "ColorsSuper.in@SD": ["LIVETV_LIVETVCHANNEL_COLORS_SUPER"],
    "DarshanaTV.in@SD": ["3354"],
    "ETVComedy.in@HD": ["jtv3561"],
    "EpicBharat.in@Digital": ["jtv3383"],
    "SuperHungama.in@SD": ["LIVETV_LIVETVCHANNEL_SUPER_HUNGAMA"],
    "ZeeCineClassic.in@SD": ["ZEEFAST_LIVECHANNEL_5"],
    "ZeeComedyNation.in@HD": ["ZEEFAST_LIVECHANNEL_4"],
    "ZeeSouthFlix.in@HD": ["ZEEFAST_LIVECHANNEL_3"],
    "JalshaMovies.in@HD": ["LIVETV_LIVETVCHANNEL_JALSHA_MOVIES_HD"],
    "NHBollyFlix.in@HD": ["jtv3336"],
    "PunjabiShorts.in@SD": ["jtv3471"],
    "SonyPix.in@HD": ["LIVETV_LIVETVCHANNEL_SONY_PIX_HD"],
    "StarMovies.in": ["LIVETV_LIVETVCHANNEL_STAR_MOVIES_HD"],
    "ThalaaTV.in@HD": ["6601"],
    "TollyTV.in@HD": ["6613"],
    "DisneyChannel.in@HD": ["LIVETV_LIVETVCHANNEL_DISNEY_CHANNEL_HD"],
    # SunDirect GO / airtel exact-name matches (2026-10-26). Epic Music titles
    # agree across both feeds (Astro Tunes, Sunrise 90's); airtel has more rows.
    "KeralaVision.in@SD": ["149044"],
    "EpicMusic.in@Digital": ["LIVETV_LIVETVCHANNEL_SHOWBOX"],
    "custom.bdix.cnninternationla": ["157679"],
    "ToonamiAftermathEast.us": ["ToonamiAftermath.us"],
    "DocumentaryPlus": ["plex.tv.Documentary+.plex"],
    # Reuses the prior mapped EPG identity for the same channel after ID normalization.
    # Verified against fresh dishtv/jiotv feeds (exact display name, current English rows).
    "Hungama.in@SD": ["143150"],
    "ZBMusic.in@HD": ["jtv3319"],
    # Verified against current JioTV/Dish TV source IDs for the same channels.
    "AmarBanglaDigital.in": ["jtv1962"],
    "EpicBhojpuriDigital.in": ["157803", "jtv3384"],
    # Exact, region-compatible candidates from the 2026-11-04 strict unmapped audit.
    # Cinemax and History resolve to Czech XMLTV identities with current schedules
    # in the Czech regional feed; WeatherSpy resolves to the India Samsung TV Plus
    # identity. These are explicit aliases, not broad name-matching rules.
    "Cinemax.cz@Czechia": ["Cinemax.cz"],
    "History.cz@SD": ["History.Channel.cz"],
    "WeatherSpy.in@SD": ["INBA5100028R4"],
    # Trace Urban is the French-origin international music channel; iptv-org
    # identifies its canonical XMLTV ID as TraceUrban.fr (broadcast area includes EU/Africa).
    "TraceUrban.fr@InternationalHD": ["Trace.Urban.fr", "TraceUrban.fr"],
    # Exact, region-compatible Samsung TV Plus US identity from the strict unmapped audit.
    "MyTimeMovieNetwork.us@SD": ["plex.tv.MyTime.Movie.Network.plex"],
    "MyTimeMovieNetworkEast.us": ["USBC3900018K6"],
    # Exact, region-compatible matches from the latest strict unmapped audit.
    "Vision.in@SD": ["Channel.Vision.in", "jtv1762"],
    "DePeliculaUS.us@SD": ["De.Pelicula.us2"],
    "BBCEarth.uk@US": ["USBD1700001RW"],
    # The playlist entry is explicitly Nick Jr East (US); this exact EPGShare
    # US2 identity has current/future schedule rows and avoids West/UK variants.
    "custom.nick-jr-east": ["Nick.Jr.HD.us2"],
    # Exact EPGShare IT1 identities verified in its channel catalogue.
    "DeluxeRap.de": ["DeluxeRap.de@SD"],
    "DeejayTV.it": ["Deejay.TV.it", "DeejayTV.it@SD"],
    "R101TV.it": ["R101tv.it", "R101TV.it@SD"],
    "RadioItaliaTV.it": ["Radio.Italia.TV.HD.it", "RadioItaliaTV.it@HD", "RadioItaliaTV.it@SD"],
    "RTL1025TV.it": ["RTL.102.5.HD.it", "RTL1025TV.it@HD"],
    # Some regional XMLTV feeds publish these Russian channels without the SD suffix.
    "RusskiyBestseller.ru@SD": ["RusskiyBestseller.ru"],
    "RusskiyDetektiv.ru@SD": ["RusskiyDetektiv.ru"],
    # Exact channel identities from the M3U Edit regional/provider catalogues (2026-11-16).
    # The EPG generator still requires current/future programme rows before publishing.
    "custom.ddbharati": ["DD.bharati.in"],
    "custom.historytv18hindi": ["History.TV18.HD.Hindi.in"],
    "custom.bbcworld": ["BBC.World.News.id"],
    "custom.beinsports1": ["beIN_SPORTS1_DIGITAL_Mono_EN.bein"],
    "custom.beinsports2": ["beIN_SPORTS2_DIGITAL_Mono_EN.bein"],
    "custom.beinsports3": ["beIN_SPORTS3_DIGITAL_Mono_EN.bein"],
    "custom.go3sport1": ["Go3.Sport.1.lt"],
    "custom.lequipe": ["L\'Equipe.fr"],
    "custom.m4sport": ["m4.hu"],
    "custom.maxsport1": ["MAX.Sport.1.bg"],
    "custom.maxsport2": ["MAX.Sport.2.bg"],
    "custom.maxsport3": ["MAX.Sport.3.bg"],
    "custom.maxsport4": ["MAX.Sport.4.bg"],
    "custom.mggtv": ["MGG.TV.fr"],
    "custom.setantasports1eurasia": ["Setanta.Sports.1.[EU].ua"],
    "custom.spiler1": ["Spíler1.TV.hu"],
    "custom.spiler2": ["Spíler2.TV.hu"],
    "custom.sport1hungary": ["Sport1.hu"],
    "custom.sport2hungary": ["Sport2.hu"],
    "custom.sport2ukraine": ["Sport.2.[UA-RU].ua", "Sport.2.[UA-UA].ua"],
    "custom.sport4": ["Sport.4.[UA-RU].ua"],
    "custom.willowextra": ["Willow.2.Xtra.us2"],
    "custom.thewalkingdeaduniverse": ["plex.tv.The.Walking.Dead.Universe.plex"],
    "custom.highwaythruhell": ["plex.tv.Highway.Thru.Hell.plex"],
    # Verified India EPG source identities for the 2026-11-22 playlist import.
    "AndTV.in@HD": ["AndTV.in@SD"],
    "DDKashir.in@SD": ["DD.Kashir.in", "577429", "142788", "LIVETV_LIVETVCHANNEL_DD_KASHIR", "jtv716", "716"],
    "ETVPlus.in@HD": ["ETV.PLUS.in", "577159", "143030", "LIVETV_LIVETVCHANNEL_ETV_PLUS", "jtv2956", "jtv692", "692"],
    "ETVBeats.in@HD": ["IN4900002RV", "3559"],
    "ETVCinema.in@HD": ["ETV.CINEMA.in", "ETVCinema.in", "577195", "143026", "LIVETV_LIVETVCHANNEL_ETV_CINEMA", "jtv1665", "jtv252", "252", "1665"],
    "ETVJosh.in@HD": ["IN4900004LP", "jtv3560"],
    "ETVMusic.in@SD": ["143023", "LIVETV_LIVETVCHANNEL_ETV_ABHIRUCHI", "jtv3559", "565"],
    "MHOne.in@SD": ["MH.ONE.in", "577353", "143539"],
    "MHOneDilSe.in@SD": ["143536"],
    "MNX.in@SD": ["MNX.HD.in", "MNX.in", "577121", "143549", "147570", "LIVETV_LIVETVCHANNEL_MNX", "LIVETV_LIVETVCHANNEL_MNX_HD", "jtv462", "jtv877", "877"],
    "MoviesNow.in@HD": ["MOVIES.NOW.in", "577100", "143554", "147571", "LIVETV_LIVETVCHANNEL_MOVIES_NOW", "LIVETV_LIVETVCHANNEL_MOVIES_NOW_HD", "jtv151", "151"],
    "MTV.in@HD": ["MTV.HD.in", "MTV.in", "577408", "143558", "159093", "LIVETV_LIVETVCHANNEL_MTV", "jtv1145", "jtv248"],
    "Nepal1.in@SD": ["NEPAL.1.in", "577312", "143584"],
    "SonyMax.in@HD": ["Sony.Max.SD.in", "SONY.MAX.in", "157590", "159098", "LIVETV_LIVETVCHANNEL_SONY_MAX", "Sony.Max.in", "476"],
    "Spondon.in@SD": ["Spondon.in", "jtv2435"],
    "StarMovies.in@HD": ["LIVETV_LIVETVCHANNEL_STAR_MOVIES_HD"],
    "StarMoviesSelect.in@HD": ["STAR.MOVIES.SELECT.in", "143830", "158863", "LIVETV_LIVETVCHANNEL_STAR_MOVIES_SELECT", "LIVETV_LIVETVCHANNEL_STAR_MOVIES_SELECT_HD", "jtv1110", "jtv3276"],
    "StarSports1Hindi.in@HD": ["STAR.SPORTS.1.HINDI.in", "StarSports1Hindi.in", "576985", "577203", "143838", "143839", "jtv1108", "jtv362"],
    "StarSports2.in@HD": ["STAR.SPORTS.2.HD.in", "STAR.SPORTS.2.in", "StarSports2.in", "143844", "143845", "LIVETV_LIVETVCHANNEL_STAR_SPORTS_2", "LIVETV_LIVETVCHANNEL_STAR_SPORTS_2_HD", "jtv1109", "jtv1141"],
}

EPG_LOCKS = {
    "ColorsCineplex.in@SD": ["543298"],
    # Retain existing provider IDs and accept the exact XMLTV IDs verified in
    # the 2026-11-01 M3U4U export. These are UK diaspora services.
    "IqraBangla.uk": ["3914", "IqraBangla.uk", "IqraBangla.uk@SD"],
    "Star.Jalsha.in": ["StarJalsha.in@SD"],
    # ATN Bangla UK sits in the Bangladesh display group, so it must use
    # explicit IDs only. The M3U4U ID is an exact match for this UK service.
    # This does not relax matching for ATNBangla.bd or other domestic channels.
    "ATNBanglaUK.uk": ["6753", "ATNBanglaUK.uk", "ATNBanglaUK.uk@SD"],
    # NTV Europe is a UK diaspora service; Sky’s exact GB#4540 identity is locked
    # to this playlist ID despite the historical .bd origin suffix.
    "NTVEurope.bd": ["4540", "NTVEurope.bd", "NTVEurope.bd@SD"],
    # Official broadcaster schedules use exact domestic playlist identities.
    "RTV.bd": ["RTV.bd"],
    "BTVNational.bd": ["BTVNational.bd"],
    "MaasrangaTV.bd": ["MaasrangaTV.bd"],
    # JioTV lists the exact Nick Bangla service as channel 1341. This explicit
    # identity lock applies only to NickBangla.bd; other domestic .bd IDs remain exact-only.
    "NickBangla.bd": ["jtv1341"],
}

REPORT = Path("reports/epg-coverage.md")
PLAYLIST_AUDIT_REPORT = Path("reports/epg-playlist-audit.md")
SOURCE_AUDIT_REPORT = Path("reports/epg-source-audit.md")
BANGLADESH_SOURCE_AUDIT_REPORT = Path("reports/bangladesh-epg-source-audit.md")
SOURCES = [
    "https://epgshare01.online/epgshare01/epg_ripper_IN1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_IN2.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_IN4.xml.gz",
    "https://www.free-epg.de/api/epg/pk.xml.gz",
    "https://iptv-epg.org/files/epg-in.xml.gz",
    # Additional regional sources also used by the mapping-discovery pass.
    "https://epg.lat/files/in.xml.gz",
    "https://epg.lat/files/us.xml.gz",
    "https://www.free-epg.de/api/epg/in.xml.gz",
    "https://www.free-epg.de/api/epg/us.xml.gz",
    "https://www.open-epg.com/files/india.xml.gz",
    # Supplemental country guides for international playlist regions improve schedule coverage.
    "https://iptv-epg.org/files/epg-ar.xml.gz",
    "https://iptv-epg.org/files/epg-bg.xml.gz",
    "https://iptv-epg.org/files/epg-br.xml.gz",
    "https://iptv-epg.org/files/epg-ca.xml.gz",
    "https://iptv-epg.org/files/epg-cl.xml.gz",
    "https://iptv-epg.org/files/epg-co.xml.gz",
    "https://iptv-epg.org/files/epg-cz.xml.gz",
    "https://iptv-epg.org/files/epg-de.xml.gz",
    "https://iptv-epg.org/files/epg-es.xml.gz",
    "https://iptv-epg.org/files/epg-fr.xml.gz",
    "https://iptv-epg.org/files/epg-gr.xml.gz",
    "https://iptv-epg.org/files/epg-hk.xml.gz",
    "https://iptv-epg.org/files/epg-hu.xml.gz",
    "https://iptv-epg.org/files/epg-it.xml.gz",
    "https://iptv-epg.org/files/epg-mx.xml.gz",
    "https://iptv-epg.org/files/epg-nl.xml.gz",
    "https://iptv-epg.org/files/epg-pe.xml.gz",
    "https://iptv-epg.org/files/epg-pl.xml.gz",
    "https://iptv-epg.org/files/epg-pt.xml.gz",
    "https://iptv-epg.org/files/epg-ro.xml.gz",
    "https://iptv-epg.org/files/epg-ru.xml.gz",
    "https://iptv-epg.org/files/epg-rs.xml.gz",
    "https://iptv-epg.org/files/epg-se.xml.gz",
    "https://iptv-epg.org/files/epg-tr.xml.gz",
    "https://iptv-epg.org/files/epg-gb.xml.gz",
    # Additional country feeds from iptv-epg.org for active International groups.
    "https://iptv-epg.org/files/epg-at.xml.gz",
    "https://iptv-epg.org/files/epg-au.xml.gz",
    "https://iptv-epg.org/files/epg-cr.xml.gz",
    "https://iptv-epg.org/files/epg-pa.xml.gz",
    "https://iptv-epg.org/files/epg-py.xml.gz",
    "https://iptv-epg.org/files/epg-sg.xml.gz",
    # Targeted FreeEPG country guides for regions represented in International-Playlist.m3u.
    "https://free-epg.de/api/epg/at.xml.gz",
    "https://free-epg.de/api/epg/cn.xml.gz",
    "https://free-epg.de/api/epg/cr.xml.gz",
    "https://free-epg.de/api/epg/ec.xml.gz",
    "https://free-epg.de/api/epg/ee.xml.gz",
    "https://free-epg.de/api/epg/pa.xml.gz",
    "https://free-epg.de/api/epg/sa.xml.gz",
    "https://free-epg.de/api/epg/ua.xml.gz",
    # Samsung TV Plus schedules for India and the US; useful for matching FAST channels.
    "https://i.mjh.nz/SamsungTVPlus/in.xml",
    "https://i.mjh.nz/SamsungTVPlus/us.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/dishtv.xml",
    "https://m3u-edit.com/epg-source.php?file=india_tataplay.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=IN1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=IN4.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=BG1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=BEIN1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=FR1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=HU1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=ID1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=LT1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=PLEX1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=UA1.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=US2.xml.gz",
    "https://m3u-edit.com/epg-source.php?file=india_dishtv.in.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/yupptv.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/zee5.xml",
    "https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/slingtv.xml",
    "https://avkb.short.gy/epg.xml.gz",
    "https://avkb.short.gy/jioepg.xml.gz",
    "https://avkb.short.gy/tsepg.xml.gz",
    # Targeted FAST-channel guides avoid the oversized all-sources mega-feed.
    "https://epgshare01.online/epgshare01/epg_ripper_DISTROTV1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_PLEX1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_RAKUTEN1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_UK1.xml.gz",
    "https://www.open-epg.com/files/unitedkingdom.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_US2.xml.gz",
    "https://iptv-epg.org/files/epg-us.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_AE1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_AU1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_CA2.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_CH1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_CZ1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_DO1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_ES1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_FR1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_GR1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_HK1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_HU1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_IT1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_MY1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_MX1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_NL1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_PL1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_RO1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_SA2.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_TR1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_BEIN1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_BR1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_BR2.xml.gz",
    "https://hum.tv/schedule/",
    "https://rtvonline.com/home/",
    "https://migrate.btvlive.gov.bd/channel/BTV",
    "https://maasranga.tv/full-width/program-time-schedule/",
    "https://arydigital.tv/schedule/",
    "https://sabtv.pk/schedule/",
]


PRIVATE_SOURCE_ENV = "M3U4U_XMLTV_URL"
PRIVATE_SOURCE_LABEL = "M3U4U XMLTV (private Actions secret)"
IPTV_ORG_LOCAL_GUIDE = Path("/tmp/iptv-org-guide.xml")
IPTV_ORG_LOCAL_SOURCE = "file:///tmp/iptv-org-guide.xml"
IPTV_ORG_SOURCE_LABEL = "iptv-org/epg (targeted build-time guide)"


def configured_sources():
    """Add private M3U4U and the targeted iptv-org guide without exposing private URLs."""
    sources = list(SOURCES)
    private_url = os.environ.get(PRIVATE_SOURCE_ENV, "").strip()
    if private_url:
        parsed = urlparse(private_url)
        if (
            parsed.scheme.lower() == "https"
            and (parsed.hostname or "").lower() in {"m3u4u.com", "www.m3u4u.com"}
            and parsed.path.startswith(("/epg/", "/xml/"))
        ):
            if private_url not in sources:
                sources.append(private_url)
        else:
            print(
                f"Ignoring {PRIVATE_SOURCE_ENV}: use an HTTPS M3U4U XMLTV endpoint; "
                "the configured URL is not printed."
            )
    # The first coverage pass runs before iptv-org is fetched. The second pass
    # runs after generation, so include its bounded local guide in the source
    # audit and schedule matching whenever that build-time artifact exists.
    if IPTV_ORG_LOCAL_GUIDE.is_file() and IPTV_ORG_LOCAL_SOURCE not in sources:
        sources.append(IPTV_ORG_LOCAL_SOURCE)
    return sources


def source_label(src):
    if src == os.environ.get(PRIVATE_SOURCE_ENV, "").strip():
        return PRIVATE_SOURCE_LABEL
    if src == IPTV_ORG_LOCAL_SOURCE:
        return IPTV_ORG_SOURCE_LABEL
    if src == ARY_DIGITAL_SOURCE:
        return "ARY Digital official weekly schedule (Pakistan)"
    if src == RTV_SOURCE:
        return "RTV official daily schedule (Bangladesh)"
    if src == MAASRANGA_SOURCE:
        return "Maasranga official weekly grid (undated)"
    return src


def source_error(src, exc):
    if source_label(src) == PRIVATE_SOURCE_LABEL:
        return "details suppressed for private source"
    return str(exc)[:220]


ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
def attrs(s): return dict(ATTR_RE.findall(s))
def norm_name(s):
    s = str(s or "").lower(); s = re.sub(r"\b(hd|sd|uhd|fhd|tv|channel)\b", "", s); return re.sub(r"[^a-z0-9]+", "", s)
def norm_id(s): return re.sub(r"[^a-z0-9]+", "", re.sub(r"@(?:sd|hd|uhd|fhd)$", "", str(s or "").lower()))
def parse_stamp(value):
    m = re.match(r"^(\d{14})(?:\s*([+-]\d{4}))?", str(value or ""));
    if not m: return None
    try:
        dt = datetime.strptime(m.group(1), "%Y%m%d%H%M%S"); off = m.group(2)
        if off:
            mins = int(off[1:3]) * 60 + int(off[3:5]); dt = dt.replace(tzinfo=timezone(timedelta(minutes=(mins if off[0] == "+" else -mins))))
        else: dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError: return None

PLAYLISTS = [Path("IPTV-Playlist.m3u"), Path("International-Playlist.m3u")]
INACTIVE_GROUPS = {"Backup", "Review", "Test", "Not Playing", "New Channels", "New Backups", "New Backup"}

def playlist_records(path):
    """Return M3U entries with stream URLs and parsed identity fields."""
    if not path.exists():
        return []
    records = []
    current = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("#EXTINF:"):
            a = attrs(line)
            current = {
                "tvg_id": a.get("tvg-id", "").strip(),
                "name": a.get("tvg-name", "").strip() or line.rsplit(",", 1)[-1].strip(),
                "group": a.get("group-title", "").strip(),
                "country": a.get("tvg-country", "").strip().upper(),
            }
        elif current and line.strip().startswith(("http://", "https://")):
            current["url"] = line.strip()
            records.append(current)
            current = None
    return records


def header_status(path):
    """Check a playlist's declared XMLTV reference against the published guide URL."""
    if not path.exists():
        return "MISSING PLAYLIST"
    header = next((line for line in path.read_text(encoding="utf-8-sig").splitlines() if line.startswith("#EXTM3U")), "")
    refs = re.findall(r'(?:url-tvg|x-tvg-url)="([^"]+)"', header)
    if not refs:
        return "MISSING EPG HEADER"
    return "OK" if all(url == EPG_PUBLIC_URL for url in refs) else "MISMATCH"


def parse_playlist():
    combined = {}
    for playlist_path in PLAYLISTS:
        if not playlist_path.exists(): continue
        lines = playlist_path.read_text(encoding="utf-8-sig").splitlines(); cur = None
        for line in lines:
            if line.startswith("#EXTINF:"):
                a = attrs(line)
                tvg_id = a.get("tvg-id", "").strip()
                group = a.get("group-title", "").strip()
                country = playlist_entry_country_code(
                    tvg_id, a.get("tvg-country", ""), group
                )
                cur = {
                    "tvg_id": tvg_id,
                    "name": a.get("tvg-name", "").strip() or line.rsplit(",", 1)[-1].strip(),
                    "group": group,
                    "country": country,
                }
            elif cur and line.strip().startswith(("http://", "https://")):
                if cur["tvg_id"] and cur["group"] not in INACTIVE_GROUPS:
                    cid, name = cur["tvg_id"], cur["name"]
                    if cid not in combined: combined[cid] = {**cur, "aliases": [name]}
                    elif name and name not in combined[cid]["aliases"]: combined[cid]["aliases"].append(name)
                cur = None
    return sorted(combined.values(), key=lambda x: (x["group"], x["name"].lower(), x["tvg_id"]))

# All valid non-empty programme languages remain eligible. If multiple titles
# represent the same programme, prefer English, then Bengali, then other languages.
LANG_PRIORITY = {"en": 3, "eng": 3, "bn": 2, "ben": 2}
LANG_PREFIXES = (("en-", 3), ("en_", 3), ("bn-", 2), ("bn_", 2))


def _script_rank(text):
    scripts = set()
    for char in text:
        if unicodedata.category(char).startswith("L"):
            name = unicodedata.name(char, "")
            if "LATIN" in name:
                scripts.add("latin")
            elif "BENGALI" in name:
                scripts.add("bengali")
            elif name:
                scripts.add("other")
    if scripts == {"latin"} or scripts == {"latin", "bengali"}:
        return 3
    if scripts == {"bengali"}:
        return 2
    return 1 if scripts else 0


def language_priority(elem):
    text = (elem.text or "").strip()
    lang = (elem.attrib.get("{http://www.w3.org/XML/1998/namespace}lang") or elem.attrib.get("lang") or "").strip().lower()
    if lang:
        if lang in LANG_PRIORITY:
            return LANG_PRIORITY[lang]
        for prefix, rank in LANG_PREFIXES:
            if lang.startswith(prefix):
                return rank
        return 1
    return _script_rank(text)


def is_english_text_element(elem):
    """Compatibility name: accept non-empty titles in any valid script/language."""
    text = (elem.text or "").strip()
    if not text:
        return True
    return any(unicodedata.category(char).startswith("L") for char in text)


def fetch_source(url):

    if url == SAB_TV_SOURCE:
        programmes = fetch_sab_tv_programmes()
        ids = {SAB_TV_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("SAB TV")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names
    if url == ARY_DIGITAL_SOURCE:
        programmes = fetch_ary_digital_programmes()
        ids = {ARY_DIGITAL_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("ARY Digital")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names

    if url == BTV_SOURCE:
        programmes = fetch_btv_programmes()
        ids = {BTV_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("BTV National")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names

    if url == MAASRANGA_SOURCE:
        programmes = fetch_maasranga_programmes()
        ids = {MAASRANGA_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("Maasranga TV")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names

    if url == RTV_SOURCE:
        programmes = fetch_rtv_programmes()
        ids = {RTV_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("RTV")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names

    if url == HUM_TV_SOURCE:
        programmes = fetch_hum_tv_programmes()
        ids = {HUM_TV_CHANNEL_ID} if programmes else set()
        future = set()
        counts = defaultdict(int)
        names = defaultdict(set)
        now = datetime.now(timezone.utc)
        for program in programmes:
            cid = program["channel_id"]
            counts[cid] += 1
            names[norm_name("Hum TV")].add(cid)
            if program["stop_dt"] >= now:
                future.add(cid)
        return ids, future, counts, names

    data = fetch_source_bytes(
        url,
        headers={"User-Agent": "BDIX-IPTV-EPG-Maintenance/4.0", "Accept": "application/xml,text/xml,application/gzip,*/*"},
        timeout=SOURCE_FETCH_TIMEOUT_SECONDS,
    )
    if url.endswith(".gz") or data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    ids = set()
    future = set()
    counts = defaultdict(int)
    names = defaultdict(set)
    now = datetime.now(timezone.utc)
    lower = now - timedelta(hours=6)
    upper = now + timedelta(days=7)
    for _, elem in ET.iterparse(io.BytesIO(data), events=("end",)):
        if elem.tag == "channel":
            cid = elem.attrib.get("id", "").strip()
            if cid:
                ids.add(cid)
                for dn in elem.findall("display-name"):
                    if dn.text:
                        names[norm_name(dn.text)].add(cid)
            elem.clear()
        elif elem.tag == "programme":
            cid = elem.attrib.get("channel", "").strip()
            start = parse_stamp(elem.attrib.get("start", ""))
            stop = parse_stamp(elem.attrib.get("stop", "")) if elem.attrib.get("stop") else None
            title = elem.find("title")
            if (
                cid and start and stop and stop > start
                and start <= upper and stop >= lower
                and title is not None and bool((title.text or "").strip())
                and not is_filler_title(title.text)
                and is_english_text_element(title)
            ):
                counts[cid] += 1
                if stop >= now:
                    future.add(cid)
            elem.clear()
    return ids, future, counts, names


def source_health(ids, future_ids, counts):
    """Distinguish schedule feeds from channel-only or stale XMLTV catalogues."""
    programme_rows = sum(counts.values())
    if not ids:
        return "NO_CHANNELS"
    if programme_rows == 0:
        return "NO_PROGRAMMES"
    if not future_ids:
        return "NO_CURRENT_FUTURE"
    return "OK"


def fetch_all_sources(source_urls, max_workers=SOURCE_FETCH_WORKERS):
    """Fetch source feeds concurrently and return results in configured order."""
    urls = list(source_urls)
    if not urls:
        return [], []

    results = {}
    workers = max(1, min(int(max_workers), len(urls)))
    with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="epg-source") as pool:
        futures = {pool.submit(fetch_source, src): src for src in urls}
        for future in as_completed(futures):
            src = futures[future]
            try:
                data = future.result()
                ids, future_ids, counts, names = data
                status = (
                    source_label(src), source_health(ids, future_ids, counts),
                    len(ids), len(future_ids), sum(counts.values()), "",
                )
            except Exception as exc:
                data = (set(), set(), defaultdict(int), defaultdict(set))
                status = (source_label(src), "FAILED", 0, 0, 0, source_error(src, exc))
            results[src] = (data, status)

    return (
        [results[src][0] for src in urls],
        [results[src][1] for src in urls],
    )

def load_previous():
    out={}
    if not MAPPING.exists(): return out
    with MAPPING.open(encoding="utf-8-sig",newline="") as fh:
        for r in csv.DictReader(fh):
            if r.get("tvg_id"): out[r["tvg_id"]]=r
    return out

def retained_mapping(
    is_bangladesh,
    old_epg,
    candidates,
    target_country="",
    source_id_country_fn=None,
    explicit_override_ids=(),
):
    """Retain only safe legacy mappings; discard stale cross-region IDs.

    The optional arguments preserve compatibility with existing callers/tests.
    Region filtering is deliberately based on explicit ID territory evidence;
    ambiguous numeric/global IDs are retained unless other mapping logic can
    independently verify or replace them.
    """
    # EPG.PW terms prohibit copying/retransmission; prevent legacy IDs from
    # reactivating its schedules in the public guide without explicit permission.
    prior_ids = [
        value.strip()
        for value in (old_epg or "").split("|")
        if value.strip() and not value.strip().casefold().startswith("epgpw:")
    ]
    target = str(target_country or "").strip().upper()
    overrides = set(explicit_override_ids or ())
    if target and source_id_country_fn:
        region_safe = []
        for source_id in prior_ids:
            if source_id in overrides:
                region_safe.append(source_id)
                continue
            source_country = str(source_id_country_fn(source_id) or "").strip().upper()
            if source_country and source_country != target:
                continue
            region_safe.append(source_id)
        prior_ids = region_safe
    old_epg = " | ".join(prior_ids)
    if not old_epg:
        return ""
    if is_bangladesh:
        prior = set(prior_ids)
        if not prior <= set(candidates):
            return ""
    return old_epg


def source_id_country(source_id):
    """Infer a country only from a recognized terminal ISO-style XMLTV ID suffix."""
    return playlist_id_country_code(source_id)

def source_region_compatible(target_country, source_id, source_url="", target_id=""):
    """Require region agreement for name-derived candidates."""
    explicit_override = source_id in CURATED_REGION_OVERRIDES.get(target_id, set())
    return mapping_id_region_compatible(
        normalize_country_code(target_country),
        source_id_country(source_id),
        source_country_codes(source_url),
        explicit_override=explicit_override,
        require_feed_match=True,
    )


def source_id_mapping_compatible(channel, source_id, source_url):
    """Use the same shared policy for exact/normalized source IDs."""
    target_id = channel.get("tvg_id", "")
    explicit_override = source_id in CURATED_REGION_OVERRIDES.get(target_id, set())
    return mapping_id_region_compatible(
        normalize_country_code(channel.get("country", "")),
        source_id_country(source_id),
        source_country_codes(source_url),
        explicit_override=explicit_override,
        require_feed_match=False,
    )


def source_id_name_matches_channel(channel, source_id, source_names):
    """Require a source-feed display name to identify a numeric/legacy alias.

    Numeric IDs are provider-local in practice. A number is not an identity by
    itself: its display name must agree with this playlist channel in this feed.
    """
    expected = {
        norm_name(value)
        for value in channel.get("aliases", [channel.get("name", "")])
        if norm_name(value)
    }
    observed = {
        str(name).strip()
        for name, ids in source_names.items()
        if source_id in ids and str(name).strip()
    }
    return bool(expected and observed and observed.intersection(expected) and observed <= expected)


def source_candidate_identity_compatible(
    channel, source_id, source_names, *, legacy=False, locked=False
):
    """Prevent provider-local numeric IDs and stale aliases from self-validating.

    Explicit identity locks remain authoritative. Other bare numeric IDs must
    have an exact display-name match in the current source feed. Legacy IDs
    carried forward from the mapping CSV must also pass that identity check.
    """
    if locked:
        return True
    if str(source_id).isdigit() or legacy:
        return source_id_name_matches_channel(channel, source_id, source_names)
    return True


def main():
    channels=parse_playlist(); previous=load_previous(); source_data=[]; source_status=[]
    # Retain feeds already represented in mappings and add country-specific
    # discovery feeds for active regions in both maintained playlists. Targeted
    # provider and iptv-org augmentation then adds exact source identities.
    source_urls = sources_with_mapped_channels(configured_sources())
    source_data, source_status = fetch_all_sources(source_urls)
    rows=[]
    for ch in channels:
        candidates=[]; prev=previous.get(ch["tvg_id"],{}); locked_ids=EPG_LOCKS.get(ch["tvg_id"]); is_bangladesh=(ch["group"].strip()=="Bangladesh" or bool(re.search(r"\.bd(?:@|$)", ch["tvg_id"], re.I)))
        previous_ids = {
            x.strip() for x in (prev.get("epg_id", "").split("|") if prev.get("epg_id") else []) if x.strip()
        }
        explicit_alias_ids = set(EPG_ALIASES.get(ch["tvg_id"], []))
        locked_id_set = set(locked_ids or [])
        if locked_ids: candidates=list(dict.fromkeys(x.strip() for x in locked_ids if x.strip()))
        elif is_bangladesh: candidates=[ch["tvg_id"]] + EPG_ALIASES.get(ch["tvg_id"], [])
        else:
            candidates += [x.strip() for x in (prev.get("epg_id","").split("|") if prev.get("epg_id") else []) if x.strip()]
            candidates += [ch["tvg_id"], re.sub(r"@(?:sd|hd|uhd|fhd)$","",ch["tvg_id"],flags=re.I)] + EPG_ALIASES.get(ch["tvg_id"], [])
            candidates=list(dict.fromkeys(x for x in candidates if x))
        normalized={norm_id(x) for x in candidates}; name_keys={norm_name(x) for x in ch.get("aliases",[ch["name"]]) if norm_name(x)}
        hits=[]; hit_sources=[]; total=0; live=False; best_live=[]
        for src,data in zip(source_urls,source_data):
            ids,future,counts,names=data
            def identity_ok(source_id):
                locked = source_id in locked_id_set
                legacy = (
                    source_id in previous_ids
                    and source_id not in explicit_alias_ids
                    and source_id != ch["tvg_id"]
                )
                return source_candidate_identity_compatible(
                    ch, source_id, names, legacy=legacy, locked=locked
                )

            if is_bangladesh:
                # Bangladesh remains exact-ID/explicit-alias only. Numeric
                # aliases are accepted only when locked or named exactly in-feed.
                src_hits=[
                    x for x in candidates
                    if x in ids and identity_ok(x)
                ]
            else:
                src_hits=[
                    x for x in candidates
                    if x in ids
                    and source_id_mapping_compatible(ch, x, src)
                    and identity_ok(x)
                ]
                if not src_hits:
                    src_hits=[
                        x for x in ids
                        if norm_id(x) in normalized
                        and source_id_mapping_compatible(ch, x, src)
                        and identity_ok(x)
                    ]
                if not src_hits:
                    name_hits=set()
                    for name_key in name_keys:
                        name_hits.update(
                            source_id for source_id in names.get(name_key,set())
                            if source_region_compatible(
                                ch.get("country", ""), source_id, src, target_id=ch["tvg_id"]
                            )
                        )
                    src_hits=sorted(name_hits)
            matched_schedule_ids = [cid for cid in src_hits if counts.get(cid, 0) > 0]
            if matched_schedule_ids:
                hit_sources.append(source_label(src))
                for cid in matched_schedule_ids:
                    if cid not in hits: hits.append(cid)
                    total += counts.get(cid,0)
                    if cid in future: best_live.append(cid); live=True
        old_epg=retained_mapping(
            is_bangladesh,
            prev.get("epg_id", ""),
            candidates,
            target_country=ch.get("country", ""),
            source_id_country_fn=playlist_id_country_code,
            explicit_override_ids=CURATED_REGION_OVERRIDES.get(ch["tvg_id"], set()),
        )
        # Explicit identity locks are curated mappings even when a source is
        # temporarily unavailable. They do not count as usable schedule coverage.
        if locked_ids and not old_epg:
            old_epg = " | ".join(dict.fromkeys(locked_ids))
        if best_live:
            epg_id = " | ".join(dict.fromkeys(best_live))
        elif hits:
            epg_id = " | ".join(dict.fromkeys(hits))
        else:
            epg_id = old_epg
        if live: status="MAPPED"
        elif hits: status="MAPPED_ID_ONLY" if total==0 else "MAPPED_ENDED"
        elif old_epg: status="MAPPED_NOT_CURRENTLY_FOUND"
        else: status="NO_GUIDE_HIT"
        rows.append({"group":ch["group"],"channel":ch["name"],"tvg_id":ch["tvg_id"],"epg_id":epg_id,"source":" | ".join(hit_sources),"status":status,"note":"Auto-maintained; verify ambiguous/name matches manually."})

    # Strict candidates use exact normalized display names only. Removing
    # territory/language words can collapse distinct services into false matches.
    # This list is manual-review evidence, never an automatic mapping mechanism.
    # Bangladesh-group channels are excluded from name matching entirely.

    audit_rows = []
    unmapped_rows = [row for row in rows if not row["epg_id"]]
    channels_with_candidates = set()
    for row in unmapped_rows:
        if row["group"].strip() == "Bangladesh":
            continue
        target_name = norm_name(row["channel"])
        target_country = next(
            (channel.get("country", "") for channel in channels if channel["tvg_id"] == row["tvg_id"]),
            "",
        )
        candidates_by_id = {}
        for src, source_tuple in zip(source_urls, source_data):
            source_ids, source_future, source_counts, source_names = source_tuple
            for source_name_key, source_ids_for_name in source_names.items():
                if not source_name_key or len(source_name_key) < 5:
                    continue
                # Exact equality only. Regional suffixes remain part of identity.
                is_exact = target_name == source_name_key
                if not is_exact:
                    continue
                for source_id in source_ids_for_name:
                    if source_id not in source_future or not source_region_compatible(target_country, source_id, src, target_id=row["tvg_id"]):
                        continue
                    item = candidates_by_id.setdefault(source_id, {
                        "source_id": source_id,
                        "source_name": source_name_key,
                        "programme_rows": source_counts.get(source_id, 0),
                        "sources": [],
                        "match_type": "EXACT_NAME",
                    })
                    item["programme_rows"] = max(item["programme_rows"], source_counts.get(source_id, 0))
                    if source_label(src) not in item["sources"]:
                        item["sources"].append(source_label(src))
                    if is_exact:
                        item["match_type"] = "EXACT_NAME"
        ranked = sorted(
            candidates_by_id.values(),
            key=lambda item: (item["match_type"] != "EXACT_NAME", -item["programme_rows"], item["source_id"]),
        )[:5]
        if ranked:
            channels_with_candidates.add(row["tvg_id"])
        for item in ranked:
            audit_rows.append({
                "group": row["group"],
                "channel": row["channel"],
                "tvg_id": row["tvg_id"],
                "candidate_name": item["source_name"],
                "candidate_epg_id": item["source_id"],
                "similarity": 1.0,
                "usable_programmes": item["programme_rows"],
                "source_urls": item["sources"],
                "review_status": "MANUAL_REVIEW_ONLY",
                "match_type": item["match_type"],
            })

    audit_path = Path("reports/epg-unmapped-audit.md")
    audit_path.parent.mkdir(parents=True, exist_ok=True)
    audit_lines = [
        "# Strict Unmapped EPG Audit",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        "Only exact normalized display-name matches or exact matches after removing a recognized territory/language suffix are listed below. Every candidate has current/future schedule rows in a configured feed, but candidates remain review-only and are never automatically applied.",
        "Bangladesh-group channels are not name-matched here. Their domestic schedules require exact ID/explicit alias evidence; a similar Indian or foreign channel is not acceptable.",
        "",
        f"- Unmapped active channel identities reviewed: **{len(unmapped_rows)}**",
        f"- Unmapped identities with exact/region-normalized schedule candidates: **{len(channels_with_candidates)}**",
        f"- Candidate rows: **{len(audit_rows)}**",
        f"- Unmapped identities without an exact schedule-backed candidate: **{len(set(row['tvg_id'] for row in unmapped_rows) - channels_with_candidates)}**",
        "",
        "## Exact candidates for manual review",
        "",
        "| Group | Playlist channel | Playlist tvg-id | Candidate source name | Candidate EPG ID | Match type | Usable programme rows | Source feed(s) | Decision |",
        "|---|---|---|---|---|---|---:|---|---|",
    ]
    for item in sorted(audit_rows, key=lambda x: (x["group"], x["channel"].lower(), x["match_type"], x["candidate_epg_id"])):
        urls = "<br>".join(item["source_urls"])
        audit_lines.append(
            f"| {item['group']} | {item['channel']} | {item['tvg_id']} | {item['candidate_name']} | {item['candidate_epg_id']} | {item['match_type']} | {item['usable_programmes']} | {urls} | MANUAL_REVIEW_ONLY |"
        )
    audit_lines += [
        "",
        "## Bangladesh-specific review",
        "",
        f"- Bangladesh-group IDs without a mapping: **{sum(1 for row in unmapped_rows if row['group'].strip() == 'Bangladesh')}**",
        "The nasimali/epg-auto diaspora guide uses numeric Sky channel IDs with generic display names such as Channel 3914; channel identity is never inferred from list ordering. Explicit sources are used for Iqra Bangla, ATN Bangla UK, NTV Europe, Channel S UK, and Deen TV. These mappings do not imply a general domestic Bangladesh EPG source.",
        "No dependable public, current XMLTV feed for the domestic Bangladesh channel set was verified. NTV Europe and Channel S UK use dedicated UK diaspora channel feeds; the remaining domestic channels stay unmapped until a trustworthy exact-ID schedule source is verified. No schedule is fabricated from stale static schedules or unrelated foreign channels.",
        "",
    ]
    audit_fingerprints = [
        f"- {path.name} SHA-256: **{hashlib.sha256(path.read_bytes()).hexdigest()}**"
        for path in PLAYLISTS if path.exists()
    ]
    audit_lines += ["", "## Source Playlist Fingerprints", "", *audit_fingerprints, ""]
    audit_path.write_text("\n".join(audit_lines) + "\n", encoding="utf-8")

    MAPPING.parent.mkdir(parents=True,exist_ok=True)
    with MAPPING.open("w",encoding="utf-8",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=["group","channel","tvg_id","epg_id","source","status","note"]); w.writeheader(); w.writerows(sorted((r for r in rows if r["group"].strip() != "Adult"),key=lambda r:(r["group"],r["channel"])))

    group_summary = defaultdict(lambda: {"active": 0, "mapped": 0, "live": 0, "unmapped": 0})
    for row in rows:
        stats = group_summary[row["group"]]
        stats["active"] += 1
        stats["mapped"] += bool(row["epg_id"])
        stats["live"] += row["status"] == "MAPPED"
        stats["unmapped"] += not bool(row["epg_id"])

    total_active = len(rows)
    total_mapped = sum(bool(r["epg_id"]) for r in rows)
    total_live = sum(r["status"] == "MAPPED" for r in rows)
    total_unmapped = sum(not bool(r["epg_id"]) for r in rows)
    lines = [
        "# EPG Coverage & Mapping Report",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        "This report audits active unique channel identities across the two maintained playlists configured in the automated EPG pipeline. A source mapping is not counted as usable current/future coverage unless it has a valid programme interval and valid non-empty multilingual title data within the generator's -6-hour/+7-day window; English titles rank first, then Bengali, then other valid languages.",
        f"The XMLTV guide is published at **{EPG_PUBLISHED_PATH.as_posix()}**. The published guide uses the playlist's tvg-id as the XMLTV channel ID, not the upstream provider's source ID.",
        "",
        "## Overall Coverage",
        "",
        f"- Active unique playlist channel IDs audited: **{total_active}**",
        f"- IDs with an EPG source mapping: **{total_mapped}/{total_active} ({round(100*total_mapped/total_active,1) if total_active else 0}%)**",
        f"- IDs with usable current/future source schedules (nonblank multilingual titles (English preferred, then Bengali, then other valid languages)): **{total_live}/{total_active} ({round(100*total_live/total_active,1) if total_active else 0}%)**",
        f"- IDs with no EPG source mapping: **{total_unmapped}**",
        "",
        "## Coverage by Playlist Group",
        "",
        "| Group | Active IDs | Mapped IDs | Current/future | No mapping |",
        "|---|---:|---:|---:|---:|",
    ]
    for group in sorted(group_summary):
        s = group_summary[group]
        lines.append(f"| {group} | {s['active']} | {s['mapped']} | {s['live']} | {s['unmapped']} |")

    lines += ["", "## Source Status", ""]
    for src, status, ids, future, programmes, error in source_status:
        lines.append(
            f"- **{status}** — {src} — {ids} channel IDs; {future} IDs with usable current/future programmes; {programmes} eligible programme rows with valid non-empty titles in any language in the guide window"
            + (f"; {error}" if error else "")
        )

    lines += [
        "",
        "## Channels Requiring Attention",
        "",
        "The table includes every active channel identity without usable current/future guide data, not only Indian channels. NO_GUIDE_HIT means no configured source could be matched; MAPPED_ID_ONLY means an identity was found but no usable schedule was available; MAPPED_NOT_CURRENTLY_FOUND means a retained mapping was not found in the currently configured feeds.",
        "",
        "| Group | Channel | Playlist ID | EPG source ID | Status |",
        "|---|---|---|---|---|",
    ]
    for r in sorted([x for x in rows if x["status"] != "MAPPED"], key=lambda z: (z["group"], z["status"], z["channel"].lower())):
        lines.append(f'| {r["group"]} | {r["channel"]} | {r["tvg_id"]} | {r["epg_id"] or "-"} | {r["status"]} |')

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    guide_channels = set()
    guide_live = set()
    guide_window = set()
    guide_programmes = 0
    guide_error = ""
    now_guide = datetime.now(timezone.utc)
    lower_guide = now_guide - timedelta(hours=6)
    upper_guide = now_guide + timedelta(days=7)
    try:
        if not EPG_PUBLISHED_PATH.exists() or EPG_PUBLISHED_PATH.stat().st_size == 0:
            raise RuntimeError(f"{EPG_PUBLISHED_PATH} is missing or empty")
        for _, elem in ET.iterparse(str(EPG_PUBLISHED_PATH), events=("end",)):
            if elem.tag == "channel":
                cid = elem.attrib.get("id", "").strip()
                if cid:
                    guide_channels.add(cid)
                elem.clear()
            elif elem.tag == "programme":
                cid = elem.attrib.get("channel", "").strip()
                start = parse_stamp(elem.attrib.get("start", ""))
                stop = parse_stamp(elem.attrib.get("stop", "")) if elem.attrib.get("stop") else None
                title = elem.find("title")
                if (
                    cid and start and stop and stop > start
                    and start <= upper_guide and stop >= lower_guide
                    and title is not None and bool((title.text or "").strip())
                    and not is_filler_title(title.text)
                    and is_english_text_element(title)
                ):
                    guide_programmes += 1
                    guide_window.add(cid)
                    if stop >= now_guide:
                        guide_live.add(cid)
                elem.clear()
    except Exception as exc:
        guide_error = str(exc)[:300]

    active_ids = {r["tvg_id"] for r in rows if r["tvg_id"]}
    mapped_targets = {r["tvg_id"] for r in rows if r["tvg_id"] and r["epg_id"]}
    present_ids = mapped_targets & guide_channels
    live_ids = mapped_targets & guide_live
    active_present = active_ids & guide_channels
    active_live = active_ids & guide_live
    active_window = active_ids & guide_window
    missing = sorted(mapped_targets - guide_channels)
    without_live = sorted(present_ids - guide_live)
    source_live_ids = {r["tvg_id"] for r in rows if r["tvg_id"] and r["status"] == "MAPPED"}
    source_live_without_publication = sorted(source_live_ids - active_window)
    published_window_without_source = sorted(active_window - source_live_ids)
    source_live_without_current = sorted(source_live_ids - active_live)
    published_live_without_source = sorted(active_live - source_live_ids)
    channel_names = {r["tvg_id"]: r["channel"] for r in rows if r["tvg_id"]}
    header_results = [(path, header_status(path)) for path in PLAYLISTS]
    lines += [
        "",
        "## Published Guide Validation",
        "",
        f"- XMLTV channel IDs published: **{len(guide_channels)}**",
        f"- Active playlist IDs present in the published guide: **{len(active_present)}/{len(active_ids)} ({round(100*len(active_present)/len(active_ids),1) if active_ids else 0}%)**",
        f"- Active playlist IDs with usable current/future programmes: **{len(active_live)}/{len(active_ids)} ({round(100*len(active_live)/len(active_ids),1) if active_ids else 0}%)**",
        f"- Active playlist IDs with usable programmes anywhere in the guide window (-6h/+7d): **{len(active_window)}/{len(active_ids)} ({round(100*len(active_window)/len(active_ids),1) if active_ids else 0}%)**",
        f"- Mapped playlist IDs present in the guide: **{len(present_ids)}/{len(mapped_targets)} ({round(100*len(present_ids)/len(mapped_targets),1) if mapped_targets else 0}%)**",
        f"- Mapped playlist IDs with usable current/future programmes: **{len(live_ids)}/{len(mapped_targets)} ({round(100*len(live_ids)/len(mapped_targets),1) if mapped_targets else 0}%)**",
        f"- Mapped playlist IDs with usable programmes anywhere in the guide window: **{len(mapped_targets & guide_window)}/{len(mapped_targets)} ({round(100*len(mapped_targets & guide_window)/len(mapped_targets),1) if mapped_targets else 0}%)**",
        f"- Eligible programme rows published in the guide window: **{guide_programmes}**",
        f"- Mapped playlist IDs missing from the published XMLTV channel list: **{len(missing)}**",
        "- Missing mapped playlist IDs: " + (", ".join(missing[:60]) if missing else "none") + (f" (and {len(missing)-60} more)" if len(missing) > 60 else ""),
        f"- Published mapped IDs without usable current/future programmes: **{len(without_live)}**",
        "- IDs without usable current/future programmes: " + (", ".join(without_live[:60]) if without_live else "none") + (f" (and {len(without_live)-60} more)" if len(without_live) > 60 else ""),
    ]
    def format_identity_list(ids):
        return ", ".join(
            f"{channel_names.get(cid, 'Unknown channel')} (`{cid}`)" for cid in ids
        ) if ids else "none"
    lines += [
        "",
        "## Source / Published Schedule Reconciliation",
        "",
        f"- IDs with usable current/future source schedule data: **{total_live}/{total_active} ({round(100*total_live/total_active,1) if total_active else 0}%)**",
        f"- IDs with usable current/future schedules in published XMLTV at report time: **{len(active_live)}/{len(active_ids)} ({round(100*len(active_live)/len(active_ids),1) if active_ids else 0}%)**",
        f"- IDs with usable programmes in the published guide's common -6h/+7d window: **{len(active_window)}/{len(active_ids)} ({round(100*len(active_window)/len(active_ids),1) if active_ids else 0}%)**",
        f"- Current/future source IDs without any usable published programme in that common window: **{len(source_live_without_publication)}**",
        "- Source-scheduled IDs without a usable published programme in the common window: " + format_identity_list(source_live_without_publication),
        f"- IDs with an in-window published programme but no current/future source match at the later scan: **{len(published_window_without_source)}**",
        "- In-window published IDs not counted source-current/future: " + format_identity_list(published_window_without_source),
        f"- Source-current/future IDs whose published programme is no longer current by report time: **{len(source_live_without_current)}**",
        "- Source-current/future IDs no longer current in the published guide: " + format_identity_list(source_live_without_current),
        f"- Published current/future IDs not counted source-current/future: **{len(published_live_without_source)}**",
        "- Published current/future IDs not counted source-current/future: " + format_identity_list(published_live_without_source),
        "",
    ]
    if guide_error:
        lines.append(f"- XMLTV validation error: **{guide_error}**")
    lines += ["", "## Playlist EPG Headers", "", "| Playlist | Header status |", "|---|---|"]
    for path, status in header_results:
        lines.append(f"| {path.as_posix()} | {status} |")
    source_fingerprints = [
        f"- {path.name} SHA-256: **{hashlib.sha256(path.read_bytes()).hexdigest()}**"
        for path in PLAYLISTS if path.exists()
    ]
    lines += ["", "## Source Playlist Fingerprints", "", *source_fingerprints, ""]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    source_audit_lines = [
        "# EPG Source Health Audit",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        "This is a runtime availability and schedule-coverage report, not a permission gate. The source-review register is advisory and does not block discovery, mapping, generation, or publication.",
        "",
        "| Status | Source | Channel IDs | Current/future IDs | Eligible programme rows | Error / note |",
        "|---|---|---:|---:|---:|---|",
    ]
    for src, status, ids, future, programmes, error in source_status:
        safe_src = str(src).replace("|", "\\|")
        safe_error = (str(error).replace("|", "\\|").replace("\n", " ") if error else "-")
        source_audit_lines.append(
            f"| {status} | {safe_src} | {ids} | {future} | {programmes} | {safe_error} |"
        )
    source_audit_lines += [
        "",
        "## Source handling notes",
        "",
        "- M3U4U is optional and is read only from the GitHub Actions secret named M3U4U_XMLTV_URL. Reports use a generic source label; the personalized URL and fetch errors are never logged.",
        "- iptv-org/epg is fetched as a playlist-targeted supplemental guide in all available channel languages; when present, its build-time guide is included in this source audit.",
        "- EPG.PW is not ingested into the public guide because its published terms prohibit copying/retransmission and limit use to personal use. This is a source-specific constraint, not a blanket exclusion of third-party sources.",
        "- Bangladesh schedule mappings remain exact-ID/explicit-alias only. An official schedule source that fails TLS or parsing is recorded as failed and contributes no programme coverage.",
        "",
    ]
    SOURCE_AUDIT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    SOURCE_AUDIT_REPORT.write_text("\n".join(source_audit_lines) + "\n", encoding="utf-8")

    # Separate domestic Bangladesh audit: source-wide feed counts must not be
    # mistaken for verified Bangladesh channel matches.
    bangladesh_rows = [
        row for row in rows
        if row.get("group", "").strip().casefold() == "bangladesh"
        or re.search(r"\.bd(?:@|$)", row.get("tvg_id", ""), re.I)
    ]
    bangladesh_mapped = [row for row in bangladesh_rows if str(row.get("epg_id", "")).strip()]
    bangladesh_live = [row for row in bangladesh_rows if row.get("status") == "MAPPED"]
    source_status_map = {
        str(src): (status, ids, future, programmes, error)
        for src, status, ids, future, programmes, error in source_status
    }
    matched_sources = {}
    for row in bangladesh_rows:
        for source in (part.strip() for part in str(row.get("source", "")).split("|")):
            if not source:
                continue
            item = matched_sources.setdefault(source, {"ids": set(), "live": set()})
            item["ids"].add(row.get("tvg_id", ""))
            if row.get("status") == "MAPPED":
                item["live"].add(row.get("tvg_id", ""))

    candidate_sources = [
        (src, status, ids, future, programmes, error)
        for src, status, ids, future, programmes, error in source_status
        if any(token in str(src).casefold() for token in (
            "rtvbd.tv", "rtvonline.com", "btvlive.gov.bd", "bangladesh", "/bd.xml", "bgdportal", "m3u4u xmltv"
        ))
    ]
    bd_lines = [
        "# Bangladesh EPG Source Audit",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        f"- Active Bangladesh playlist identities: **{len(bangladesh_rows)}**",
        f"- Identities with a retained source mapping: **{len(bangladesh_mapped)}**",
        f"- Identities with usable current/future schedules: **{len(bangladesh_live)}**",
        f"- Identities without a source mapping: **{len(bangladesh_rows) - len(bangladesh_mapped)}**",
        "",
        "This report distinguishes a feed's overall channel count from an exact/explicit match to a Bangladesh playlist identity. Source availability alone does not count as Bangladesh coverage.",
        "Scope note: the Bangladesh denominator includes active rows whose group-title is Bangladesh OR whose tvg-id has a .bd country suffix, even when that row is currently placed in another group. The Bangladesh row in reports/epg-coverage.md is grouped strictly by group-title, so its denominator can differ; the two figures measure different scopes.",
        "",
        "## Sources matched to Bangladesh playlist identities",
        "",
        "| Source label | Matched Bangladesh IDs | IDs with usable current/future schedules | Source health | Error / note |",
        "|---|---:|---:|---|---|",
    ]
    if matched_sources:
        for source, item in sorted(matched_sources.items(), key=lambda pair: pair[0].casefold()):
            health = source_status_map.get(source)
            health_status = health[0] if health else "NOT SCANNED"
            error = (health[4] if health else "No current source scan entry")
            bd_lines.append(
                f"| {source.replace('|', '\\|')} | {len(item['ids'])} | {len(item['live'])} | {health_status} | {str(error or '-').replace('|', '\\|').replace(chr(10), ' ')} |"
            )
    else:
        bd_lines.append("| none | 0 | 0 | NO VERIFIED MATCH | No configured source currently matches a Bangladesh playlist identity |")

    bd_lines += [
        "",
        "## Bangladesh-relevant source health",
        "",
        "| Status | Source | Source channel IDs | Source IDs with current/future programmes | Eligible programme rows | Error / note |",
        "|---|---|---:|---:|---:|---|",
    ]
    if candidate_sources:
        for src, status, ids, future, programmes, error in candidate_sources:
            safe_src = str(src).replace("|", "\\|")
            safe_error = str(error or "-").replace("|", "\\|").replace("\n", " ")
            bd_lines.append(f"| {status} | {safe_src} | {ids} | {future} | {programmes} | {safe_error} |")
    else:
        bd_lines.append("| - | No Bangladesh-specific XMLTV source configured | 0 | 0 | 0 | No current source scan entry |")

    bd_lines += [
        "",
        "## Unmapped Bangladesh identities",
        "",
        "| Channel | Playlist tvg-id | Mapping status |",
        "|---|---|---|",
    ]
    unmapped_bd = sorted(
        (row for row in bangladesh_rows if not str(row.get("epg_id", "")).strip()),
        key=lambda row: (str(row.get("channel", "")).casefold(), str(row.get("tvg_id", ""))),
    )
    for row in unmapped_bd[:150]:
        channel = str(row.get("channel", "")).replace("|", "\\|")
        tvg_id = str(row.get("tvg_id", "")).replace("|", "\\|")
        status = str(row.get("status", "")).replace("|", "\\|")
        bd_lines.append(f"| {channel} | {tvg_id} | {status} |")
    if not unmapped_bd:
        bd_lines.append("| none | - | all Bangladesh identities have mappings |")
    if len(unmapped_bd) > 150:
        bd_lines.append(f"| _and {len(unmapped_bd) - 150} more_ | - | truncated for readability |")

    bd_lines += [
        "",
        "## Matching and source notes",
        "",
        "- Domestic Bangladesh channels use exact playlist IDs or explicit aliases only; no fuzzy match to Indian/foreign channels is accepted.",
        "- The official RTV schedule adapter is monitored here; TLS or parsing failures contribute zero coverage until the source can be fetched securely.",
        "- M3U4U is included only when the optional M3U4U_XMLTV_URL GitHub Actions secret is configured. Its URL and request details are suppressed in reports.",
        "- EPG.PW is not fetched into the public build because its current published terms prohibit copying, retransmission, and derivative works. This is a source-specific upstream restriction, not a repository source-register gate.",
        "",
    ]
    BANGLADESH_SOURCE_AUDIT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    BANGLADESH_SOURCE_AUDIT_REPORT.write_text("\n".join(bd_lines) + "\n", encoding="utf-8")

    mapping_by_id = {r["tvg_id"]: r for r in rows if r["tvg_id"]}
    report_lines = [
        "# EPG Audit — Published Playlists",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        "This report measures the two maintained M3U playlists included in the automated EPG pipeline. This report covers only the two maintained playlists.",
        "",
        "| Playlist | Stream entries | Active unique IDs | Mapped IDs | Current/future source schedules | IDs in published guide | IDs with published schedules | No mapping | EPG header |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for path in PLAYLISTS:
        records = playlist_records(path)
        active_for_file = [x for x in records if x["tvg_id"] and x["group"] not in INACTIVE_GROUPS]
        active_for_file_ids = {x["tvg_id"] for x in active_for_file}
        mapped_for_file = {cid for cid in active_for_file_ids if mapping_by_id.get(cid, {}).get("epg_id")}
        current_for_file = {cid for cid in active_for_file_ids if mapping_by_id.get(cid, {}).get("status") == "MAPPED"}
        present_for_file = active_for_file_ids & guide_channels
        live_for_file = active_for_file_ids & guide_live
        no_map = len(active_for_file_ids - mapped_for_file)
        status = header_status(path)
        report_lines.append(
            f"| {path.name} | {len(records)} | {len(active_for_file_ids)} | {len(mapped_for_file)} | {len(current_for_file)} | {len(present_for_file)} | {len(live_for_file)} | {no_map} | {status} |"
        )

    report_lines += ["", "## Group coverage", "", "| Group | Active unique IDs | Mapped IDs | Current/future source schedules | No mapping |", "|---|---:|---:|---:|---:|"]
    for group in sorted(group_summary):
        s = group_summary[group]
        report_lines.append(f"| {group} | {s['active']} | {s['mapped']} | {s['live']} | {s['unmapped']} |")
    report_lines += [
        "",
        "## Interpretation",
        "",
        "- Mapped IDs means a playlist identity was connected to a source XMLTV ID.",
        "- Current/future source schedules means source data contains eligible programmes with valid non-empty titles in any language inside the generator's -6-hour/+7-day window; overlapping title variants are selected English first, Bengali second, then other valid languages.",
        "- IDs in published guide and IDs with published schedules are verified against XMLTV using the playlist's tvg-id identities; these counts are not source-provider IDs.",
        "- Domestic Bangladesh channels are not fuzzy-matched to similarly named Indian or foreign services. They remain unmapped until a trustworthy listing source or an exact explicit mapping can be verified.",
        "",
    ]
    if guide_error:
        report_lines += ["## Published XMLTV validation", "", "ERROR: " + guide_error, ""]
    PLAYLIST_AUDIT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    report_lines += ["", "## Source Playlist Fingerprints", "", *source_fingerprints, ""]
    PLAYLIST_AUDIT_REPORT.write_text("\n".join(report_lines), encoding="utf-8")

    # A dedicated IPTV-Playlist action list prevents the larger International
    # playlist from hiding gaps in the primary playlist. It reports identity,
    # source-schedule and published-guide states separately; it never edits
    # mappings or promotes channels.
    primary_path = Path("IPTV-Playlist.m3u")
    primary_records = playlist_records(primary_path)
    primary_active = {}
    for record in primary_records:
        cid = record["tvg_id"]
        if cid and record["group"] not in INACTIVE_GROUPS:
            primary_active.setdefault(cid, record)
    priority = {
        "NO_GUIDE_HIT": 0,
        "MAPPED_NOT_CURRENTLY_FOUND": 1,
        "MAPPED_ID_ONLY": 1,
        "MAPPED_ENDED": 1,
        "MAPPED": 2,
    }
    priority_lines = [
        "# IPTV-Playlist EPG Priority Audit",
        "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        "",
        "This report is scoped only to IPTV-Playlist.m3u. It is an action list, not an automatic mapping mechanism. Backup, Review, Test and discovery-queue groups are excluded using the same active-group policy as the main EPG audit.",
        "",
        f"- Active unique IPTV-Playlist identities: **{len(primary_active)}**",
        f"- IDs with a retained source mapping: **{sum(bool(mapping_by_id.get(cid, {}).get('epg_id')) for cid in primary_active)}**",
        f"- IDs with current/future source schedules: **{sum(mapping_by_id.get(cid, {}).get('status') == 'MAPPED' for cid in primary_active)}**",
        f"- IDs with published current/future programmes: **{sum(cid in guide_live for cid in primary_active)}**",
        f"- IDs without a source mapping: **{sum(not mapping_by_id.get(cid, {}).get('epg_id') for cid in primary_active)}**",
        "",
        "## Channel-level priorities",
        "",
        "| Priority | Group | Channel | Playlist tvg-id | Mapping status | Source EPG ID(s) | Source feed(s) | Published schedule |",
        "|---|---|---|---|---|---|---|---|",
    ]
    def primary_priority(cid):
        row = mapping_by_id.get(cid, {})
        if cid in guide_live:
            return 3
        return priority.get(row.get("status", "NO_GUIDE_HIT"), 0)
    for cid, record in sorted(
        primary_active.items(),
        key=lambda item: (
            primary_priority(item[0]),
            item[1]["group"].casefold(),
            item[1]["name"].casefold(),
            item[0],
        ),
    ):
        mapped = mapping_by_id.get(cid, {})
        status = mapped.get("status", "NO_MAPPING")
        published = "YES" if cid in guide_live else ("CHANNEL ONLY" if cid in guide_channels else "NO")
        clean = lambda value: str(value or "-").replace("|", "\\|").replace("\\n", " ")
        priority_label = (
            "PUBLISHED" if cid in guide_live else
            "NO SOURCE MAPPING" if not mapped.get("epg_id") else
            "NO CURRENT SOURCE SCHEDULE" if status != "MAPPED" else
            "NOT IN PUBLISHED GUIDE"
        )
        priority_lines.append(
            f"| {priority_label} | {clean(record['group'])} | {clean(record['name'])} | {clean(cid)} | {clean(status)} | {clean(mapped.get('epg_id'))} | {clean(mapped.get('source'))} | {published} |"
        )
    priority_lines += [
        "",
        "## Safe interpretation",
        "",
        "- NO SOURCE MAPPING: discover exact provider IDs and validate channel identity before adding an explicit alias.",
        "- NO CURRENT SOURCE SCHEDULE: investigate feed freshness, source ID correctness and programme validity; a retained ID alone is not coverage.",
        "- NOT IN PUBLISHED GUIDE: inspect XMLTV generation and publication gates before changing a mapping.",
        "- PUBLISHED: the playlist tvg-id has current/future programmes in the published XMLTV.",
        "- Bangladesh identities remain exact-ID/explicit-alias only. No fuzzy or cross-region mapping is applied.",
        "",
    ]
    priority_lines += ["", "## Source Playlist Fingerprints", "", *source_fingerprints, ""]
    Path("reports/iptv-playlist-epg-priority.md").write_text("\n".join(priority_lines), encoding="utf-8")


if __name__=="__main__": main()
