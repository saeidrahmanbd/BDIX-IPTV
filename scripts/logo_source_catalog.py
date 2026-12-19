#!/usr/bin/env python3
"""Shared, source-attributed logo catalogue and lookup helpers.

This module contains reusable data and helper functions only. Playlist mutation is performed by the active repair tool.
"""
import json
import html
import hashlib
import shutil
import re
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlparse, unquote, urljoin
from urllib.request import Request, urlopen

LOGOS = Path("logos")
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
UA = "BDIX-IPTV-logo-audit/2.0 (https://github.com/saeidrahmanbd/BDIX-IPTV)"
IPTV_CHANNELS_URL = "https://iptv-org.github.io/api/channels.json"
IPTV_LOGOS_URL = "https://iptv-org.github.io/api/logos.json"

# A 503-byte generic placeholder was served for three unrelated channels.
# Block by content hash so renamed downloads cannot bypass filename deny-lists.
BLOCKED_IMAGE_SHA256 = frozenset({"9b5936f4006146e4e1e9025b474c02863c0b5614132ad40db4b925a10e8bfbb9"})


def is_blocked_image(raw):
    return hashlib.sha256(raw).hexdigest() in BLOCKED_IMAGE_SHA256

# These three lookalike matches from the prior pass were not the right logo.
REJECTED_PREVIOUS_MATCHES = {
    "nvisionbd-action-24.jpg": ("nvisionbd-action-24.svg", "Prior match was an event photo, not the channel logo"),
    "nvisionbd-digital-fashion.png": ("nvisionbd-digital-fashion.svg", "Prior match was a different business logo"),
    "nvisionbd-sport-2.jpg": ("nvisionbd-sport-2.svg", "Prior match was a different regional sports channel"),
    "nvisionbd-official-digital-fashion.png": ("nvisionbd-digital-fashion.svg", "Commons result was a business agency, not this TV channel"),
    "nvisionbd-official-sport-2.jpg": ("nvisionbd-sport-2.svg", "Commons result was Polsat Sport 2, a different service"),
    "nvisionbd-official-the-q.png": ("nvisionbd-the-q.svg", "Commons result was a standalone Q mark with ambiguous channel identity"),
}

# Repository-first policy: scan every eligible file in /logos before any external lookup.
# Known exact local assets. Use only if the target file exists and is non-generic.
LOCAL_LOGO_FILES = {
    "Zee Cinema HD": "zee-cinema.png",
    "Zee TV HD": "zee-tv.png",
    "Zee Cafe HD": "zee-cafe.png",
    "Zing": "zing.png",
    "Zoom Music": "zoom-music.png",
    "Wild Earth": "wildearth.png",
    "Cowboy Movie Channel": "cowboy-movie-channel.png",
    "NBC Sports": "nbc-sports.png",
    "Talk Sport": "talksport.png",
    "Ducktv": "duck-tv.png",
    "Afrobeats": "afrobeats.png",
    "24/7 Batul The Great": "bantul-the-great-35f9777f.png",
    "Ktv Sports Plus": "ktv-sport-plus.png",
    "Spondon Radio": "spondon.png",
    "Sony Cine": "cine-sony-720p-c27cf4bb09.png",
    "Oman Sports": "oman-sports-tv.png",
    "Wow Kids": "wow-kidz.png",
    "Wild Life": "wildearth.png",
    "ESPN 6": "espn-6-latin-america-d2cb135b2b4f86ef5cd3.png",
    "WPT": "world-poker-tour.png",
    "Bein ESP": "bein-sports-xtra-en-espanol.png",
    "World Poker Tour": "world-poker-tour.png",
    "DSports 1": "dsports.png",
    "RugbyPass TV": "rugby-pass-tv-int.png",
    "Hadi TV Dua": "hadi-tv-1-38c0fcb267a0bae57a0e.png",
}

# Exact channel/region matches from the public tv-logo/tv-logos collection.
# Use only where the playlist name or its known channel identity identifies region.
TV_LOGO_HINTS = {
    "Boomerang": "countries/united-states/boomerang-us.png",
    "Boomerang UK": "countries/united-kingdom/boomerang-uk.png",
    "And Picture": "countries/india/and-pictures-hd-in.png",
    "Channel 5 (Singapore)": "countries/singapore/channel-5-sg.png",
    "Dhinchaak": "countries/india/dhinchaak-in.png",
    "Rakuten TV Viki": "misc/vod/rakuten-viki-vod.png",
    "TheQ": "countries/india/the-q-in.png",
    "Bt Sports 2": "countries/united-kingdom/hd/bt-sport-2-hd-uk.png",
    "Comedy Central": "countries/united-states/comedy-central-us.png",
    "Cosmote Sports 1": "countries/greece/cosmote-sport-1-gr.png",
    "Cosmote Sports 4": "countries/greece/cosmote-sport-4-gr.png",
    "Digi Sport 1": "countries/romania/digi-sport-1-ro.png",
    "Digi Sport 2": "countries/romania/digi-sport-2-ro.png",
    "Epic": "countries/india/epic-in.png",
    "Fashion TV HD": "countries/international/fashion-tv-int.png",
    "FX TV": "countries/united-states/fx-us.png",
    "Golf Channel": "countries/united-states/nbc-golf-channel-us.png",
    "Laff TV": "countries/united-states/laff-us.png",
    "Laligatv": "countries/nordic/norway/laliga-tv-no.png",
    "Mtv Classic": "countries/united-kingdom/mtv-classic-uk.png",
    "Epix": "countries/united-states/epix-us.png",
    "Magenta Sports 2": "countries/austria/magenta-sport-2-at.png",
    "Movie Sphere": "countries/united-states/movie-sphere-us.png",
    "Movie Sphere Au": "countries/united-states/movie-sphere-us.png",
    "My Time Movie": "misc/vod/my-time-movie-network-vod.png",
    "Premier Sports 1": "countries/united-kingdom/premier-sports-1-uk.png",
    "Sports Grid": "misc/vod/sports-grid-vod-us.png",
    "The Q": "countries/india/the-q-in.png",
    "Tsn Aq1": "countries/canada/tsn-1-ca.png",
    "UK TNT Sports 1 HD": "countries/united-kingdom/hd/tnt-sports-1-hd-uk.png",
    "UK TNT Sports 2 HD": "countries/united-kingdom/hd/tnt-sports-2-hd-uk.png",
    "UK TNT Sports 3 HD": "countries/united-kingdom/hd/tnt-sports-3-hd-uk.png",
    "UK TNT Sports 4 HD": "countries/united-kingdom/hd/tnt-sports-4-hd-uk.png",
    "US Sky Sports Main Event": "countries/united-kingdom/hd/sky-sports-main-event-hd-uk.png",
    "US Sky Sports Premier League": "countries/united-kingdom/hd/sky-sports-premier-league-hd-uk.png",
    "US Willow By Cricbuzz": "countries/united-states/willow-us.png",
    "Ziggo Sport Live": "countries/netherlands/ziggo-sport-nl.png",
    "Bravo": "countries/united-states/bravo-us.png",
    "Cinemax East": "countries/united-states/cinemax-us.png",
}
TV_LOGO_BASE = "https://raw.githubusercontent.com/tv-logo/tv-logos/main/"
TV_LOGO_REPO = "https://github.com/tv-logo/tv-logos"

# Official station pages used only as a last-mile image lookup. The page parser
# accepts explicit logo-marked <img> elements; OG images are allowed only for
# station profile pages where they are commonly the station avatar.
DIRECT_PAGE_HINTS = {
    "Tarab": ("https://shahid.mbc.net/en/livestream/Tarab/livechannel-49922763510387", True),
    "Al Sunnah TV": ("https://www.youtube.com/channel/UCROKYPep-UuODNwyipe6JMw", True),
    "SportOutdoor tv": ("https://www.sportoutdoor.tv/chi_siamo", False),
    "MVMT Culture": ("https://thegrapplingnetwork.com/", False),
    "Rana Cable TV": ("http://ranacabletv.alwaysdata.net/", False),
    "Racing Victoria": ("https://www.racingvictoria.com.au/about-us/who-we-are", False),
    "Tennis TV Classics": ("https://www.tennistv.com/", False),
    "FX2": ("https://shernik.com/live/fx2/", True),
    "EN | FX2": ("https://shernik.com/live/fx2/", True),
    "Highway Thru Hell": ("https://www.weathergroup.com/shows/highway-thru-hell", False),
    "Comedy Tadka": ("https://www.yupptv.com/channels/comedy-tadka/live", False),
    "Rádio Temas de Novelas": ("https://www.radiotemasdenovelas.com/", True),
    "MAX TV": ("https://maxmusicmedia.com/live/", True),
    "Konul Music TV": ("https://www.archytele.com/live/azerbaijan/konul-music-tv", True),
    "Persiana Folk": ("https://persiantelebox.com/live/persiana-folk", False),
    "Persiana SetMix": ("https://www.archytele.com/live/france/persiana-setmix", True),
    "Vox Kongo TV": ("https://api.innovasat-ott.com/channel/vox-kongo-tv", True),

    "Global Panjab": ("https://globalpunjabtv.com/", True),
    "Bangla Hits": ("https://zeno.fm/radio/bangla-hits/", True),
    "Doyel Radio": ("https://zeno.fm/radio/doyel-radio/", True),
    "Moner Radio": ("https://zeno.fm/radio/monarul/", True),
    "Radio Janata": ("https://zeno.fm/radio/radio-janata/", True),
    "Sagor FM": ("https://zeno.fm/radio/sagor-fm/", True),
    "Wifm 100.9": ("https://wifmradio.com/", True),
    "Flo Racing": ("https://www.floracing.com/", True),
    "Nick Bangla": ("https://www.nick.com.bd/", False),
    "10 TV": ("https://10tv.in/", True),
    "88 Stereo [not 24/7]": ("https://www.88stereo.com/", False),
    "Radio Adamya": ("https://zeno.fm/radio/radio-adamya/", True),
    "Radio Barakah": ("https://zeno.fm/radio/radio-barakah/", True),
    "Radio Zenith FM": ("https://zeno.fm/radio/radio-zenith-fm/", True),
    "Dream Music Prime": ("https://zeno.fm/radio/dream-music-prime/", True),
    "Wifm 100.9": ("https://www.wifmradio.com/", False),
    "Tapmad": ("https://www.tapmad.com/", False),
    # Jagobd identifies itself as an authorized broadcaster partner and exposes
    # station-specific pages for these three channels. Prefer explicit logo
    # image tags; use OG image only as the channel-page fallback.
    "Shikor TV Canada": [
        # Prefer the broadcaster's own site, accepting only an explicitly
        # logo-marked image. Jagobd remains a secondary identity-confirmation
        # page and may expose the channel avatar through its OG image.
        ("https://shikortvcanada.com/", False),
        ("https://www.jagobd.com/shikortv", True),
    ],
    "Ten TV Prime": ("https://www.jagobd.com/primetv", True),
    "TV One UK": ("https://www.jagobd.com/tv-one-uk", True),
    # Official broadcaster pages; accept only explicitly logo-marked image tags.
    "Mei Alai TV": ("https://www.meialai.in/", False),
    "NKR TV Kannada": ("https://www.nkrtv.in/", False),
    "Tamilan TV": ("https://tamilantelevision.com/", False),
    "BBC Top Gear": ("https://www.topgear.com/", False),
    "BBC Top Gear Finland": ("https://www.topgear.com/", False),
    "Hot Ones": ("https://hotones.com/", False),
    # Official Lucha Plus site exposes the exact channel wordmark as ColorLogo artwork.
    "Lucha Plus": ("https://luchaplus.com/", False),
    "Bang Bang TV": ("https://www.yupptv.com/channels/bang-bang-tv/live", False),
    "Best Action TV": ("https://www.yupptv.com/channels/best-action-tv/live", False),
    "RiC today": ("https://www.yfe.tv/ric-today", False),
    "RS Sports 2": ("https://www.rsnewswebtv.com.br/pagina/historia-dos-canais-da-rs-news", False),
    "Channel 16 Israel": ("https://ch16.co.il/", False),
}


def find_page_logo(page_url, allow_og_image=False):
    """Find a logo image URL on an official station page without copying page art."""
    raw, mime = fetch_bytes(page_url, timeout=20, max_bytes=2_000_000)
    if "html" not in mime and not raw.lstrip().startswith((b"<!DOCTYPE html", b"<html")):
        return None
    source = raw.decode("utf-8", errors="ignore")
    img_candidates = []
    for tag in re.findall(r"<img\b[^>]*>", source, flags=re.I):
        attrs = {
            key.lower(): html.unescape(value)
            for key, value in re.findall(r"""([\w:-]+)\s*=\s*["']([^"']*)["']""", tag)
        }
        src = attrs.get("src") or attrs.get("data-src") or ""
        if not src or src.startswith(("data:", "blob:")):
            continue
        descriptor = " ".join([attrs.get("alt", ""), attrs.get("title", ""), attrs.get("class", ""), attrs.get("id", ""), src]).lower()
        score = sum(2 for word in ("logo", "brand", "station") if word in descriptor)
        if score:
            img_candidates.append((score, urljoin(page_url, src)))
    if img_candidates:
        img_candidates.sort(key=lambda item: item[0], reverse=True)
        return img_candidates[0][1]
    if allow_og_image:
        meta_tags = re.findall(r"<meta\b[^>]*>", source, flags=re.I)
        for tag in meta_tags:
            attrs = {
                key.lower(): html.unescape(value)
                for key, value in re.findall(r"""([\w:-]+)\s*=\s*["']([^"']*)["']""", tag)
            }
            property_name = (attrs.get("property") or attrs.get("name") or "").lower()
            image_url = attrs.get("content") or ""
            if property_name in ("og:image", "twitter:image") and image_url.strip():
                resolved = urljoin(page_url, image_url.strip())
                if resolved.startswith(("http://", "https://")):
                    return resolved
    return None

# Exact station assets discovered on broadcaster/streaming-service pages.
DIRECT_LOGO_HINTS = {
    "Barbie and Friends": {
        "url": "https://provider-static.plex.tv/epg/cms/production/94835898-1a4d-44ea-ae3d-e2d4eb2aa238/PLEX_Barbie_and_Friends_Horizontal_Cover_Art_HORRDX.jpg",
        "format": "JPG",
        "page": "https://worldscreen.com/tvkids/full-lineup-of-mattel-fast-channels-now-available/",
        "source": "Plex's channel artwork file is explicitly titled Barbie and Friends and visibly contains the Barbie and Friends wordmark, Mattel mark, and programme characters; the exact FAST channel identity on Plex and partner platforms is corroborated by World Screen",
        "license": "Plex-hosted Mattel channel cover artwork; source attribution only, no separate reuse licence asserted; copyright and trademark rights remain with Mattel and relevant distributors",
        "license_url": "",
    },
    "Discovery Kids Brazil": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/7/7f/Discovery_Kids_2021_2D_sin_wordmark.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Discovery_Kids_2021_2D_sin_wordmark.svg",
        "source": "Wikimedia Commons file explicitly identified as the Latin America Discovery Kids logo since 2021; the Brazil feed uses the same regional Discovery Kids brand",
        "license": "Wikimedia Commons PD-textlogo; trademark rights remain with Warner Bros. Discovery",
        "license_url": "https://commons.wikimedia.org/wiki/Template:PD-textlogo",
    },
    "Four in a Bed": {
        "url": "https://metadata-static.plex.tv/1/gracenote/154456c9a67b9174aab5f38e770f860b.jpg",
        "format": "JPG",
        "page": "https://watch.plex.tv/en-GB/live-tv/channel/four-in-a-bed",
        "source": "Plex's live TV channel page is explicitly named Four in a Bed; Plex-hosted Gracenote cover artwork visibly carries the exact Four in a Bed wordmark",
        "license": "Plex-hosted Gracenote programme cover artwork; source attribution only, no separate reuse licence asserted; copyright and trademark rights remain with Channel 4 and relevant distributors",
        "license_url": "",
    },
    # Sky Sport LaLiga intentionally has no direct hint: the exact-looking TVCL SVG is community-uploaded, not broadcaster-issued.
    "TVS Music Network": {
        "url": "https://i.imgur.com/pXOyNEy.png",
        "format": "PNG",
        "page": "https://github.com/vbelevcev/SkyTV/blob/main/UzbaTVFull.m3u8",
        "source": "Exact TVSMusicNetwork.us entry and matching logo reference in a public channel playlist",
        "license": "Community playlist source attribution; original TVS branding rights retained by the broadcaster",
        "license_url": "",
    },
    "Eliminatorias CONCACAF": {
        "url": "https://www.concacaf.com/media/1u3p4uhx/concacaf_qualifiers_logo_primary_pos.png",
        "format": "PNG",
        "page": "https://www.concacaf.com/en/world-cup-qualifying-men/",
        "source": "Official Concacaf Qualifiers competition mark, published on Concacaf.com",
        "license": "Competition mark; source attribution only, no separate copyright licence asserted",
        "license_url": "",
    },
    "Arena Life": {
        "url": "https://www.cem.bg/files/176457840753645.png",
        "format": "PNG",
        "page": "https://www.cem.bg/linear_reg.php?cat=1&fCity=&fRange=0&fSpread=0&fType=1&filter=1&filterName=Arena%20Life&lang=en&page=1",
        "source": "Official Bulgarian Council for Electronic Media public-registry logo for Arena Life",
        "license": "Source attribution only; broadcaster trademark rights remain with Vivacom",
        "license_url": "",
    },
    "Chikitoonz": {
        "url": "https://chikitoonz.com/cdn/shop/t/36/assets/logo-ct.webp?v=107293329233434205971792114251",
        "format": "WEBP",
        "page": "https://chikitoonz.com/en",
        "source": "Official Chiki Toonz website brand-logo asset",
        "license": "Source attribution only; Chiki Toonz trademark rights remain with Chiki Productions LLC",
        "license_url": "",
    },
    "Persiana Folk": {
        "url": "https://raw.githubusercontent.com/shayanline/iptv-iran/main/assets/logos/PersianaFolk.fr.png",
        "format": "PNG",
        "page": "https://github.com/shayanline/iptv-iran/blob/main/assets/logos/PersianaFolk.fr.png",
        "source": "Exact Persiana Folk channel asset in a public channel-logo repository; independently matched to the Persiana Folk stream identity",
        "license": "Public repository reference; original logo rights belong to Persiana Media Group",
        "license_url": "https://github.com/shayanline/iptv-iran",
    },
    "Totalmusic 2000s": {
        "url": "https://www.40mediagroup.com/channels/sm/totalmusic-00s.webp",
        "format": "WEBP",
        "page": "https://www.40mediagroup.com/",
        "source": "Official 40media Group channel artwork",
        "license": "Exact Totalmusic 00s channel artwork displayed on the official 40media Group website; source attribution only, no separate copyright licence asserted.",
        "license_url": "",
    },

    "BTV Sangsad": {
        "url": "https://i.imgur.com/jkouxLg.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/bd/SangsadTV",
        "source": "IPTV-org Sangsad TV channel page",
        "license": "Station logo sourced from IPTV-org channel listing",
        "license_url": "",
    },
    "92.8 FM Radio Bhumi": {
        "url": "https://cdn-radiotime-logos.tunein.com/s260643g.png",
        "format": "PNG",
        "page": "https://tunein.com/radio/Radio-Bhumi-928-s260643/",
        "source": "TuneIn station logo",
        "license": "Station logo served by TuneIn",
        "license_url": "",
    },
    "Radio Bhumi 92.80 FM": {
        "url": "https://cdn-radiotime-logos.tunein.com/s260643g.png",
        "format": "PNG",
        "page": "https://tunein.com/radio/Radio-Bhumi-928-s260643/",
        "source": "TuneIn station logo",
        "license": "Station logo served by TuneIn",
        "license_url": "",
    },
    "Radio Capital FM 94.8": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/t5fqtbwxajbg.png",
        "format": "PNG",
        "page": "https://mytuner-radio.com/radio/radio-capital-fm-429052/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Bangla Radio": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/bangla-95.png",
        "format": "PNG",
        "page": "https://radio-bd.com/bangla-95/",
        "source": "Radio-bd.com station logo",
        "license": "Station logo served by Radio-bd.com",
        "license_url": "",
    },
    "Radio Shadhin - 92.4 FM": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/bpa8gzkd9hsp.jpg",
        "format": "JPEG",
        "page": "https://mytuner-radio.com/radio/radio-shadhin-429049/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Radio Shadin": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/bpa8gzkd9hsp.jpg",
        "format": "JPEG",
        "page": "https://mytuner-radio.com/radio/radio-shadhin-429049/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Radio Din Raat 93.6 FM": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/9vhbuhzmucws.jpg",
        "format": "JPEG",
        "page": "https://mytuner-radio.com/radio/radio-din-raat-468346/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Radio Mahananda - 98.8": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/658/radio-mahananda-988-fm.717ad31a.png",
        "format": "PNG",
        "page": "https://mytuner-radio.com/radio/radio-mahananda-988-fm-491658/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Peoples Radio": {
        "url": "https://static2.mytuner.mobi/media/tvos_radios/vsn68ujrhaxj.jpg",
        "format": "JPEG",
        "page": "https://mytuner-radio.com/radio/peoples-radio-916-fm-429045/",
        "source": "myTuner station logo",
        "license": "Station logo served by myTuner",
        "license_url": "",
    },
    "Radio Bushra": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/bushra.png",
        "format": "PNG",
        "page": "https://radio-bd.com/bushra/",
        "source": "Radio-bd.com station logo",
        "license": "Station logo served by Radio-bd.com",
        "license_url": "",
    },
    "Radio Padma – 99.2 FM": {
        "url": "https://i1.sndcdn.com/avatars-yIzlzJLEhaHQVxe9-lbOLvA-t1080x1080.jpg",
        "format": "JPEG",
        "page": "https://soundcloud.com/radiopadma",
        "source": "Radio Padma SoundCloud profile",
        "license": "Station artwork served by SoundCloud",
        "license_url": "",
    },
    "Radio Tangail": {
        "url": "https://zenoimages.s3.us-west-001.backblazeb2.com/0932bfac-ea04-4f30-9e3e-e268bc9462e8/images/logo",
        "format": "PNG",
        "page": "https://zeno.fm/radio/radiotangail/",
        "source": "Radio Tangail Zeno station page",
        "license": "Station logo served by Zeno",
        "license_url": "",
    },
    "My 90s Bengali Online": {
        "url": "https://proxy.zeno.fm/content/stations/agxzfnplbm8tc3RhdHNyMgsSCkF1dGhDbGllbnQYgIDQwZOSmAoMCxIOU3RhdGlvblByb2ZpbGUYgICwjMSC4AgMogEEemVubw/image/?u=1700245114000",
        "format": "",
        "page": "https://zeno.fm/radio/mybangla/",
        "source": "My Bangla Zeno station page",
        "license": "Station artwork served by Zeno",
        "license_url": "",
    },
    "Afra Film": {
        "url": "https://afratv.com/images/Logo4.png",
        "format": "PNG",
        "page": "https://afratv.com/AFRAFILM.html",
        "source": "AFRA Film official page",
        "license": "Broadcaster logo served on its official website",
        "license_url": "",
    },
    "Amar Ujala": {
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Amar_Ujala_Logo.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:Amar_Ujala_Logo.png",
        "source": "Wikimedia Commons",
        "license": "Public domain text logo",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
    "News 18 Assam": {
        "url": "https://images.seeklogo.com/logo-png/60/1/news18-assam-logo-png_seeklogo-606384.png",
        "format": "PNG",
        "page": "https://seeklogo.com/vector-logo/606384/news18-assam",
        "source": "Seeklogo News18 Assam brand listing",
        "license": "Source listing; reuse rights not specified",
        "license_url": "",
    },
    "CTVN AKD Plus": {
        "url": "https://pbs.twimg.com/profile_images/1150729632125091840/G4nLPu2__400x400.jpg",
        "format": "JPEG",
        "page": "https://x.com/CalcuttaNetwork",
        "source": "Calcutta Television Network profile image",
        "license": "Channel logo used as profile artwork",
        "license_url": "",
    },
    "Madani TV Bangla": {
        "url": "https://images.muslimandquran.com/frontend/images/Madani_Channel_Bangla_Live",
        "format": "",
        "page": "https://muslimandquran.com/islamic-media/live-islamic-tv-channels/madani-channel-bangla-live",
        "source": "Madani Channel Bangla Live listing",
        "license": "Station logo shown on third-party channel listing",
        "license_url": "",
    },
    "Nexus Television": {
        "url": "https://en.wikipedia.org/wiki/Special:FilePath/Nexus_Television_Logo.png",
        "format": "PNG",
        "page": "https://en.wikipedia.org/wiki/Nexus_Television",
        "source": "Nexus Television channel article",
        "license": "File license applies; see source page",
        "license_url": "",
    },
    "Cricbuzz": {
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Cricbuzz_Logo.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:Cricbuzz_Logo.png",
        "source": "Wikimedia Commons",
        "license": "Public domain text logo",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
    "Unique TV": {
        "url": "https://jiotvimages.cdn.jio.com/dare_images/images/Unique_Tv.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/in/UniqueTV",
        "source": "IPTV-org channel record; image served by JioTV",
        "license": "Channel artwork listed for Unique TV; original rights retained by broadcaster/platform",
        "license_url": "",
    },
    "Oman Sports": {
        "url": "https://i.imgur.com/1omi7p8.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/om/OmanSportsTV",
        "source": "IPTV-org Oman Sports TV channel page",
        "license": "Station logo sourced from IPTV-org channel listing",
        "license_url": "",
    },
    "Dhaka FM 90.4": {
        "url": "https://dhakafm904.com/assets/images/dhakafm-logo.png",
        "format": "PNG",
        "page": "https://dhakafm904.com/overview.html",
        "source": "Dhaka FM official website",
        "license": "Station logo served by the broadcaster",
        "license_url": "",
    },
    "Global Panjab": {
        "url": "https://globalpunjabtv.in/wp-content/uploads/2019/08/logo-2.png",
        "format": "PNG",
        "page": "https://globalpunjabtv.in/",
        "source": "Global Punjab TV website",
        "license": "Broadcaster logo served on its website",
        "license_url": "",
    },
    "Pk Geo Super": {
        "url": "https://upload.wikimedia.org/wikipedia/en/5/5f/Geo_Super_logo.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/pk/GeoSuper",
        "source": "IPTV-org Geo Super channel page",
        "license": "Channel logo from IPTV-org listing",
        "license_url": "",
    },
    "Radio Vivid Voice | Mymensingh": {
        "url": "https://radio.streamitter.com/images/logos/EFVAMB.png",
        "format": "PNG",
        "page": "https://github.com/junguler/m3u-radio-music-playlists/blob/4f7f422c65652805edf56a71b7ab17ac417b2755/strea-m-itter/bangladesh.m3u",
        "source": "Streamitter Bangladesh radio logo reference",
        "license": "Station artwork; reuse rights not specified",
        "license_url": "",
    },
    "Fuel TV Apac": {
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Fuel_TV.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Fuel_TV.svg",
        "source": "Wikimedia Commons Fuel TV logo",
        "license": "See the Commons file page for source and licensing",
        "license_url": "",
    },
    "Fuel TV Europe": {
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Fuel_TV.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Fuel_TV.svg",
        "source": "Wikimedia Commons Fuel TV logo",
        "license": "See the Commons file page for source and licensing",
        "license_url": "",
    },
    "Radio Bangla Rock": {
        "url": "https://radio.streamitter.com/images/logos/R13IIV.png",
        "format": "PNG",
        "page": "https://radio.bongonet.net:8020/radiobanglarock",
        "source": "Radio Bangla Rock public playlist logo reference",
        "license": "Station logo; reuse rights not specified",
        "license_url": "",
    },
    "Radio Gaan Baksho": {
        "url": "https://radiospinner.com/media/logos/180/84732/logo_t6wxUJOvSy.png",
        "format": "PNG",
        "page": "https://github.com/junguler/m3u-radio-music-playlists/blob/4f7f422c65652805edf56a71b7ab17ac417b2755/radio_spinner/bangladeshi.m3u",
        "source": "RadioSpinner Bangladeshi radio logo reference",
        "license": "Station artwork; reuse rights not specified",
        "license_url": "",
    },
    "Love Gold Bangla": {
        "url": "https://i.imgur.com/pLqV8yN.png",
        "format": "PNG",
        "page": "https://github.com/alaminislam203/my_playlist",
        "source": "Public radio playlist logo reference",
        "license": "Station logo; reuse rights not specified",
        "license_url": "",
    },
    "Madina Live": {
        "url": "https://images-na.ssl-images-amazon.com/images/I/71CywdrFaZL.png",
        "format": "PNG",
        "page": "https://cdn-globecast.akamaized.net/live/eds/saudi_sunnah/hls_roku/index.m3u8",
        "source": "Madina Live public playlist logo reference",
        "license": "Station logo; reuse rights not specified",
        "license_url": "",
    },
    "Persiana Travel": {
        "url": "https://s3.aynaott.com/storage/be9b48d87dcd7711cac19c17d8e01b27",
        "fallback_urls": ["https://www.lyngsat.com/logo/tv/pp/persiana-travel-fr.png"],
        "format": "",
        "page": "https://github.com/judy-gotv/iptv/blob/fb3fc31b1d46c2aef55bcadbe5f0be65ab3c5796/BD.m3u",
        "source": "Ayna OTT logo reference in a public playlist",
        "license": "Logo image; reuse rights not specified",
        "license_url": "",
    },
    "Setanta Sport": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/5/5d/Setanta-logo.jpg",
        "format": "JPEG",
        "page": "https://github.com/kilirushi/iptv/blob/f8765b54e7b66080201e07d168418e302c672c7d/cate/bein_sport.m3u",
        "source": "Setanta Sport logo reference in public playlist",
        "license": "Source/rights should be verified separately",
        "license_url": "",
    },
    "51 Radio TV [geo-blocked]": {
        "url": "https://raw.githubusercontent.com/iprtl/p1/master/logo/51radiotv.webp",
        "format": "WEBP",
        "page": "https://github.com/iprtl/p1/tree/master/logo",
        "source": "IPRTL logo collection exact 51 Radio TV match",
        "license": "Logo source found in public repository; reuse rights not stated",
        "license_url": "",
    },
    "Uttorbango Betar": {
        "url": "https://d371i8ihhgym7w.cloudfront.net/95642916.png",
        "format": "PNG",
        "page": "https://github.com/junguler/m3u-radio-music-playlists/blob/4f7f422c65652805edf56a71b7ab17ac417b2755/radio-ly/bd.m3u",
        "source": "Public Bangladesh radio playlist exact logo reference",
        "license": "Station artwork; reuse rights not specified",
        "license_url": "",
    },
    "Abc Music Radio": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/abc.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Bangla Hits": {
        "url": "https://radio.streamitter.com/images/logos/R13IIV.png",
        "format": "PNG",
        "page": "https://radio.bongonet.net:8020/radiobanglarock",
        "source": "Bangladesh radio station logo collection",
        "license": "Station artwork; confirm exact station identity during visual review",
        "license_url": "",
    },
    "Magical Blade FM": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/magical-blade-fm.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Radio Janata": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/janata.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Radio Barakah": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/barakah.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Radio Zenith FM": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/zenith.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Radio Ritmo On Line": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/ritmo.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Vyas Channel": {
        "url": "https://www.presentations.gov.in/download/cec-svg/?refresh=69a0b882ea0a41772140674&wpdmdl=649",
        "format": "SVG",
        "page": "https://www.presentations.gov.in/logos/consortium-for-educational-communication-cec/",
        "source": "Government of India Presentation Gov catalogue: official CEC SVG brandmark. Used as the operator mark because a dedicated Vyas logo asset could not be validated.",
        "license": "Official CEC institutional mark; CEC retains rights. Operator mark, not a dedicated Vyas channel logo.",
        "license_url": "",
    },    "Awaz TV": {
        "url": "https://i.imgur.com/FiUzzqb.png",
        "format": "PNG",
        "page": "https://gist.github.com/imran3/d7c2652e8955f45278f85bc3290b5130",
        "source": "Exact Awaz TV listing with AwazTVNetwork.pk identity",
        "license": "Broadcaster logo served by a community playlist; reuse rights not specified",
        "license_url": "",
    },
    "Laboral TV": {
        "url": "https://tv.laboralsst.com.br/logo.png",
        "format": "PNG",
        "page": "https://tv.laboralsst.com.br/",
        "source": "Laboral TV official stream site",
        "license": "Official station logo; broadcaster retains rights",
        "license_url": "",
    },
    "DreamWorks Channel Asia": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/DreamWorks_Channel_Logo.svg/512px-DreamWorks_Channel_Logo.svg.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:DreamWorks_Channel_Logo.svg",
        "source": "Wikimedia Commons channel logo asset",
        "license": "See source file metadata; broadcaster retains trademark rights",
        "license_url": "https://commons.wikimedia.org/wiki/File:DreamWorks_Channel_Logo.svg",
    },
    "30A TV Classic Movies": {
        "url": "https://babaktv.com/wp-content/uploads/2023/09/30A-Classi-Movies.jpeg",
        "format": "JPEG",
        "page": "https://30a-tv.com/feeds/pzaz/30atvmovies.m3u8",
        "source": "Exact 30A TV Classic Movies logo used by published channel listings",
        "license": "Broadcaster logo served by a channel listing; reuse rights not specified",
        "license_url": "",
    },
    "Armenia Premium": {
        "url": "https://i.imgur.com/IxOFvqz.png",
        "format": "PNG",
        "page": "https://gist.github.com/Hyperat0m/d33781da55beef57e91956f9e35b31b3",
        "source": "Exact Armenia Premium channel listing",
        "license": "Broadcaster logo served by a community playlist; reuse rights not specified",
        "license_url": "",
    },
    "NickOnline HD": {
        "url": "https://x1colegal.com/logo.png",
        "format": "PNG",
        "page": "https://publiciptv.com/countries/br/m3u",
        "source": "Public IPTV's exact NickOnline stream listing",
        "license": "Broadcaster logo served by a public channel listing; reuse rights not specified",
        "license_url": "",
    },
    "NickOnline Bob Esponja": {
        "url": "https://x1colegal.com/logo.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/iptv/streams/br.m3u",
        "source": "IPTV-org's exact NickOnline Bob Esponja stream listing",
        "license": "Broadcaster logo served by a public channel listing; reuse rights not specified",
        "license_url": "",
    },
    "DreamWorks Channel Asia": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/DreamWorks_Channel_Logo.svg/640px-DreamWorks_Channel_Logo.svg.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:DreamWorks_Channel_Logo.svg",
        "source": "Wikimedia Commons channel logo asset at a supported thumbnail size",
        "license": "See source file metadata; broadcaster retains trademark rights",
        "license_url": "https://commons.wikimedia.org/wiki/File:DreamWorks_Channel_Logo.svg",
    },
    "Laboral TV": {
        "url": "https://images.weserv.nl/?url=tv.laboralsst.com.br/logo.png",
        "format": "PNG",
        "page": "https://tv.laboralsst.com.br/",
        "source": "Laboral TV official stream site, fetched through an image proxy after DNS failure",
        "license": "Official station logo; broadcaster retains rights",
        "license_url": "",
    },
    "30A TV Classic Movies": {
        "url": "https://images.weserv.nl/?url=babaktv.com/wp-content/uploads/2023/09/30A-Classi-Movies.jpeg",
        "format": "JPEG",
        "page": "https://30a-tv.com/feeds/pzaz/30atvmovies.m3u8",
        "source": "Exact 30A TV Classic Movies logo from a published channel listing",
        "license": "Broadcaster logo served by a channel listing through an image proxy; reuse rights not specified",
        "license_url": "",
    },
    "Wc Music": {
        "url": "https://cdn.instant.audio/images/logos/radio-bd-com/wc-music.png",
        "format": "PNG",
        "page": "https://radio-bd.com/",
        "source": "Radio-bd.com station logo collection",
        "license": "Station logo served by directory; reuse rights not specified",
        "license_url": "",
    },
    "Star Gold Select": {
        "url": "https://cdn.jiostar.com/jiostar/wp-content/uploads/2024/11/Star-Gold-Select-HD.png",
        "format": "PNG",
        "page": "https://www.jiostar.com/mediatoolkit/all-logos/",
        "source": "JioStar official media toolkit (Star Gold Select HD)",
        "license": "Official broadcaster/channel logo; rights retained by JioStar",
        "license_url": "",
    },
    "FashionBox": {
        "url": "https://spiintl.com/data/files/kcfinderUploadDir/images/logo/fashionboxhd-logo.png",
        "format": "PNG",
        "page": "https://spiintl.com/channels/fashionbox",
        "source": "SPI International official FashionBox HD channel page",
        "license": "Official channel logo; rights retained by SPI International",
        "license_url": "",
    },
    "Fashion&LifeStyle": {
        "url": "https://fast.ntvplus.tv/files/image/68/79/05/-channel%218rb.png",
        "format": "PNG",
        "page": "https://ntvplus.tv/channel/fashion-lifestyle-hd-562",
        "source": "NTV+ official Fashion&LifeStyle HD channel listing image",
        "license": "Official channel image served by NTV+; reuse rights not separately specified",
        "license_url": "",
    },
    "Global Fashion Channel": {
        "url": "https://globalfashionchannel.com/wp-content/uploads/2016/03/GFC400r.png",
        "format": "PNG",
        "page": "https://globalfashionchannel.com/about-2/",
        "source": "Global Fashion Channel official website",
        "license": "Official brand logo; trademark and copyright retained by Global Fashion Channel",
        "license_url": "",
    },
    "Subin TV": {
        "url": "https://www.subintv.in/SUBINLOGO.png",
        "format": "PNG",
        "page": "https://www.subintv.in/",
        "source": "Subin TV official broadcaster website",
        "license": "Official broadcaster logo; rights retained by Subin TV",
        "license_url": "",
    },
    "Family Feud": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/c/c7/Logo_of_Family_Feud.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:Logo_of_Family_Feud.png",
        "source": "Wikimedia Commons file sourced from familyfeud.com and attributed to FremantleMedia",
        "license": "Public-domain text logo as tagged by Wikimedia Commons; trademark rights remain with FremantleMedia",
        "license_url": "https://commons.wikimedia.org/wiki/File:Logo_of_Family_Feud.png",
    },
    "Hum Sitarey": {
        "url": "https://humnetwork.tv/wp-content/uploads/2018/12/sitaray.jpg",
        "format": "JPEG",
        "page": "https://www.humnetwork.tv/channels-2/indexs.php",
        "source": "HUM Network's official Channels page; the page labels the image as HUM Sitaray",
        "license": "Official broadcaster logo; trademark and copyright rights remain with Hum Network",
        "license_url": "https://www.humnetwork.tv/",
    },
    "Velayat TV": {
        "url": "https://raw.githubusercontent.com/shayanline/iptv-iran/main/assets/logos/VelayatTV.ir.png",
        "format": "PNG",
        "page": "https://github.com/shayanline/iptv-iran/blob/main/playlists/iran.m3u",
        "source": "Exact VelayatTV.ir logo reference in the public iptv-iran playlist; channel identity cross-checked against Velayat TV Network's official website",
        "license": "Third-party source attribution only; original Velayat TV trademark and copyright rights remain with the broadcaster; no separate copyright licence asserted",
        "license_url": "https://velayat.tv/aboutus/",
    },
    "Matur TV": {
        "url": "https://i.imgur.com/Pg7K7eV.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/ru/MaturTV",
        "source": "IPTV-org MaturTV.ru channel record, cross-checked against the broadcaster website",
        "license": "Source attribution only; original Matur TV logo rights remain with the broadcaster",
        "license_url": "https://matur-tv.ru/",
    },
    "Матур ТВ": {
        "url": "https://i.imgur.com/Pg7K7eV.png",
        "format": "PNG",
        "page": "https://iptv-org.github.io/channels/ru/MaturTV",
        "source": "IPTV-org MaturTV.ru channel record; the playlist uses the channel's Cyrillic name",
        "license": "Source attribution only; original Matur TV logo rights remain with the broadcaster",
        "license_url": "https://matur-tv.ru/",
    },
    "BBC Top Gear": {
        "url": "https://www.topgear.com/_next/static/images/mobile-gear-bb6b868fdeb7bcd61c2e5a7bbfe8ba4b.svg",
        "format": "SVG",
        "page": "https://www.topgear.com/",
        "source": "Official BBC Top Gear website header brand mark, served from its first-party static asset host",
        "license": "BBC Studios brand artwork; source attribution only, trademark and copyright rights remain with BBC Studios",
        "license_url": "https://www.topgear.com/",
    },
    "BBC Top Gear Finland": {
        "url": "https://www.topgear.com/_next/static/images/mobile-gear-bb6b868fdeb7bcd61c2e5a7bbfe8ba4b.svg",
        "format": "SVG",
        "page": "https://www.topgear.com/",
        "source": "Official BBC Top Gear website header brand mark, reused for the Finland feed of the same programme brand",
        "license": "BBC Studios brand artwork; source attribution only, trademark and copyright rights remain with BBC Studios",
        "license_url": "https://www.topgear.com/",
    },
    "Hot Ones": {
        "url": "https://cdn.shopify.com/s/files/1/0931/0447/2355/files/hot-ones-first-we-feast-logo-color.png?v=1744665659",
        "format": "PNG",
        "page": "https://hotones.com/",
        "source": "Official Hot Ones store footer logo, served from its first-party Shopify CDN",
        "license": "Hot Ones / First We Feast brand artwork; source attribution only, trademark and copyright rights remain with the owner",
        "license_url": "https://hotones.com/",
    },
    "Chrono": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/imwzux.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Chrono stream UUID; the source playlist's channel ID is 49",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Colour Blind": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/idvans.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Colour Blind stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Best Thriller TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/ewehpt.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Best Thriller TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Horror TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/horror-tv.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Horror TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Kung Fu+": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/kung-fu.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Kung Fu stream UUID; same UUID is used by this playlist's Kung Fu+ row",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Love 2 Hate TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/vfjgky.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Love 2 Hate TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Outer Vision TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/ewwdxf.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Outer Vision TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Sci-Fi World": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/oxsgsi.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Sci-Fi World stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Space Series": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/epxndj.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Space Series stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Tensions TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/tensions-tv.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Tensions TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Unchained TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/gjwmjv.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Unchained TV stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Urban Action": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/urban-action.png",
        "format": "PNG",
        "page": "https://sultanovic.info/forum/12-2347-100",
        "source": "YuppTV CDN logo listed beside the identical Urban Action stream UUID",
        "license": "Channel artwork; attribution to YuppTV/source listing, trademark rights remain with owner",
        "license_url": "",
    },
    "Oye Music": {
        "url": "https://jiotvimages.cdn.jio.com/dare_images/images/channel/f61c3b5bb79f9be2c6ac08a6f93fa59e.png",
        "format": "PNG",
        "page": "https://www.jiotv.com/live-channel/oye-music/2936",
        "source": "Official JioTV channel artwork linked from the Oye Music channel page",
        "license": "JioTV/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.jiotv.com/",
    },
    "Genie K-Drama": {
        "url": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/US2000012KX_20260819T010653SQUARE.png",
        "page": "https://i.mjh.nz/SamsungTVPlus/us.xml",
        "source": "Samsung TV Plus US artwork for the exact US2000012KX channel identity",
        "license": "Samsung/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.samsungtvplus.com/",
    },
    "Genie K-Movie": {
        "url": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/US200001137_20260819T010646SQUARE.png",
        "referer": "https://www.samsungtvplus.com/",
        "page": "https://i.mjh.nz/SamsungTVPlus/us.xml",
        "source": "Samsung TV Plus US artwork for the exact US200001137 channel identity",
        "license": "Samsung/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.samsungtvplus.com/",
    },
    "Popflix": {
        "url": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/GBAJ400045P5_20250107T025757SQUARE.png",
        "format": "PNG",
        "page": "https://i.mjh.nz/SamsungTVPlus/gb.xml",
        "source": "Samsung TV Plus UK artwork for the exact GBAJ400045P5 channel identity",
        "license": "Samsung/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.samsungtvplus.com/",
    },
    "Wipeout Xtra Powered by Banijay": {
        "url": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/GBBD3000001QB_20250107T030832SQUARE.png",
        "format": "PNG",
        "page": "https://i.mjh.nz/SamsungTVPlus/gb.xml",
        "source": "Samsung TV Plus UK artwork for the exact GBBD3000001QB Wipeout Xtra feed",
        "license": "Banijay/Samsung channel artwork; source attribution only, rights remain with owners",
        "license_url": "https://www.banijay.com/",
    },
    "Rana Cable Music": {
        "url": "http://ranacabletv.alwaysdata.net/images/rana%20_cable_music.png",
        "format": "PNG",
        "page": "https://pastecode.dev/s/jyvnvyjc",
        "source": "Logo image hosted on the channel's own Rana Cable TV domain; public listing shows the same channel identity",
        "license": "Channel artwork; source attribution only, rights remain with channel owner",
        "license_url": "https://ranacable.duckdns.org/",
    },
    "Al Wafa Tarim TV": {
        "url": "https://i.ibb.co/3yfMjmf/logo-3.png",
        "format": "PNG",
        "page": "https://iptv-org.pro/channels/id/al-wafa-tarim/",
        "source": "Exact Al Wafa Tarim TV channel profile artwork; broadcaster identity is corroborated by the official Al Wafa Tarim stream site",
        "license": "Channel artwork; source attribution only, rights remain with broadcaster",
        "license_url": "https://live.alwafatarim.tv/",
    },
    "Win+ Sport": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/b/b0/Win_Sports%2B_logo.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Win_Sports%2B_logo.svg",
        "source": "Win Sports+ official-source wordmark, matching the Win+ Sport brand identity",
        "license": "Public-domain text logo on Wikimedia Commons; trademark rights may still apply",
        "license_url": "https://commons.wikimedia.org/wiki/File:Win_Sports%2B_logo.svg",
    },
    "DSports 1": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/4/42/DSports.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:DSports.svg",
        "source": "Official DIRECTV Sports DSports brand wordmark, used for the DSports channel family",
        "license": "Public-domain text logo on Wikimedia Commons; trademark rights may still apply",
        "license_url": "https://commons.wikimedia.org/wiki/File:DSports.svg",
    },
    "RugbyPass TV": {
        "url": "https://info.rugbypass.tv/images/rptv-logo-new.svg",
        "format": "SVG",
        "page": "https://info.rugbypass.tv/",
        "source": "Official RugbyPass TV logo asset linked from the official RugbyPass TV site",
        "license": "World Rugby/RugbyPass brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://info.rugbypass.tv/",
    },
    "Muslim Network TV": {
        "url": "https://www.muslimnetwork.tv/wp-content/uploads/2020/12/MNTV_White_Logo%404x.png",
        "format": "PNG",
        "page": "https://www.muslimnetwork.tv/about/",
        "source": "Official Muslim Network TV wordmark linked from its official About page",
        "license": "Sound Vision Foundation/Muslim Network TV brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.muslimnetwork.tv/about/",
    },
    "The Islamic Network (TIN TV)": {
        "url": "https://www.theislamicnetwork.org/data/media/page_691dc254194131.56694355.png",
        "format": "PNG",
        "page": "https://www.theislamicnetwork.org/",
        "source": "Official organization logo shown on The Islamic Network's website",
        "license": "The Islamic Network brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.theislamicnetwork.org/",
    },
    "Vevo Schlager Pop": {
        "url": "https://tvpnlogopeu.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/DEBC21000022L_20250107T024438SQUARE.png",
        "format": "PNG",
        "page": "https://www.samsung.com/de/tvs/smart-tv/samsung-tv-plus/",
        "source": "Exact Samsung TV Plus Germany artwork for the Vevo Schlager Pop channel",
        "license": "Samsung/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.samsungtvplus.com/",
    },
    "Persiana Vibe": {
        "url": "https://www.lyngsat.com/logo/tv/pp/persiana-vibe-fr.png",
        "format": "PNG",
        "page": "https://github.com/nsdevaraj/48239b1a55a1df69be38126ed1092e13",
        "source": "Exact Persiana Vibe FR logo; the same playlist record uses the identical raphls.persiana.live stream endpoint",
        "license": "Channel artwork; source attribution to LyngSat, rights remain with broadcaster",
        "license_url": "https://www.lyngsat.com/logo/tv/pp/persiana-vibe-fr.png",
    },
    "Wild West TV": {
        "url": "https://image.xumo.com/v1/channels/channel/99951356/168x168.png?type=color_onBlack",
        "format": "PNG",
        "page": "https://www.xumo.com/",
        "source": "Exact Xumo channel icon for Wild West TV (Xumo channel 99951356)",
        "license": "Xumo/channel brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.xumo.com/",
    },
    "NASCAR": {
        "url": "https://image.xumo.com/v1/channels/channel/99951413/168x168.png?type=color_onBlack",
        "format": "PNG",
        "page": "https://www.xumo.com/",
        "source": "Xumo channel artwork for the NASCAR Channel; the official NASCAR channel record identifies the US/English sports service",
        "license": "NASCAR/Xumo brand artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.xumo.com/",
    },
    "Silent Witness & New Tricks": {
        "url": "https://canvas-lb.tubitv.com/opts/Nbi04He3-VcD9g==/2601f920-7f1b-4a8f-a583-00b77ede189e/CHgQeDoFMS4xLjZAAQ==",
        "format": "PNG",
        "page": "https://tubitv.com/live/400000064/silent-witness-and-new-tricks",
        "source": "Exact Tubi channel artwork for live channel 400000064, matching the playlist's Silent Witness and New Tricks identity",
        "license": "Tubi/channel artwork; source attribution only, rights remain with owner",
        "license_url": "https://tubitv.com/",
    },
    "Cornhole TV": {
        "url": "https://cdn.tvpassport.com/image/station/240x135/v2/s125196_h15_aa.png",
        "format": "PNG",
        "page": "https://www.tvpassport.com/tv-listings/stations/acl-cornhole-tv/39099",
        "source": "Exact ACL Cornhole TV station logo from its TV Passport station record",
        "license": "ACL channel artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.aclcornhole.tv/",
    },
    "Qatar Quran TV": {
        "url": "https://gulf-times.com/gulftimes/uploads/images/2026/02/16/417825.jpg",
        "format": "JPEG",
        "page": "https://www.gulf-times.com/article/720638/qatar/all-set-for-dedicated-quran-tv-channel",
        "source": "Official Qatar TV Holy Quran channel identity artwork accompanying the Qatar Media Corporation launch announcement",
        "license": "Qatar TV/channel artwork; source attribution only, rights remain with Qatar Media Corporation",
        "license_url": "https://www.qtv.qa/",
    },
    "FrankenPlus": {
        "url": "https://commons.wikimedia.org/wiki/Special:Redirect/file/Franken_Plus_Logo_2021.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Franken_Plus_Logo_2021.svg",
        "source": "Franken Plus 2021 logo; the file page credits TV Mainfranken Verwaltungs GmbH as author",
        "license": "Public-domain text/logo under Wikimedia Commons PD-textlogo; trademark rights may still apply",
        "license_url": "https://commons.wikimedia.org/wiki/File:Franken_Plus_Logo_2021.svg",
    },
    "RUBY": {
        "url": "https://images.seeklogo.com/logo-png/48/1/perviy-muzikalny-logo-png_seeklogo-489994.png",
        "format": "PNG",
        "page": "https://seeklogo.com/vector-logo/489994/perviy-muzikalny",
        "source": "Perviy Muzikalny logo; the listing identifies the brand as Первый музыкальный and credits ООО «Музыкальный канал»",
        "license": "Channel brand artwork; source attribution to Seeklogo, trademark rights remain with owner",
        "license_url": "https://one.by/",
    },
    "Cowboy Channel": {
        "url": "https://a.jsrdn.com/hls/23180/cowboy-channel/poster_20250512_172554.jpg",
        "format": "JPEG",
        "page": "https://github.com/rajmalviyan/f6c2f9ceacf61a55042496db4bdc9b3d",
        "source": "Official JSrdn channel poster for Cowboy Channel; the source playlist lists the same exact Teton Ridge Amagi stream URL",
        "license": "Teton Ridge/Cowboy Channel artwork; source attribution only, rights remain with owner",
        "license_url": "https://www.cowboychannelplus.com/",
    },
    "Rana Cable Movie": {
        "url": "http://ranacabletv.alwaysdata.net/images/Rana_Cable_Movie.png",
        "format": "PNG",
        "page": "https://pastecode.dev/s/jyvnvyjc",
        "source": "Exact Rana Cable Movie logo hosted on the channel's own domain; source playlist uses the same RanaMovie stream endpoint",
        "license": "Channel artwork; source attribution only, rights remain with channel owner",
        "license_url": "https://ranacable.duckdns.org/",
    },
    "DanceTV Algorhythm": {
        "url": "https://www.lyngsat.com/logo/tv/dd/dance-tv-nl.png",
        "format": "PNG",
        "page": "https://www.dancetv.net/tech-house/",
        "source": "Exact DanceTV Algorhythm stream endpoint is paired with this DanceTV brand logo in independent channel listings; used as the channel-family mark, not a generic music icon",
        "license": "DanceTV channel-family artwork; source attribution to LyngSat, trademark rights remain with broadcaster",
        "license_url": "https://www.dancetv.net/",
    },

    # Exact YuppTV CDN logos matched to the active channel feeds.
    "Bang Bang TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/dxqsmq.png",
        "format": "PNG",
        "page": "https://www.yupptv.com/channels/bang-bang-tv/live",
        "source": "YuppTV CDN channel artwork matched to the exact BANG-BANG-TV-ENG feed",
        "license": "YuppTV/broadcaster channel artwork; source attribution only, original rights remain with the broadcaster",
        "license_url": "",
    },
    "Best Action TV": {
        "url": "https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/qxnpms.png",
        "format": "PNG",
        "page": "https://www.yupptv.com/channels/best-action-tv/live",
        "source": "YuppTV CDN channel artwork matched to the exact Best Action TV feed",
        "license": "YuppTV/broadcaster channel artwork; source attribution only, original rights remain with the broadcaster",
        "license_url": "",
    },
    "Pickle TV": {
        "url": "https://media.unreel.me/prod/freelivesports/logo/63fba2fd-ea9b-485f-bc45-44b1eef221a5",
        "format": "",
        "page": "https://gist.github.com/sh400sp-ctrl/6bbd74b685e6bd0b79d329767e237949",
        "source": "Exact same Wurl Pickle TV stream and Unreel channel-logo URL in a public M3U record",
        "license": "Provider-served SportsTribal/Unreel channel artwork; source attribution only, original rights remain with the broadcaster",
        "license_url": "",
    },


    "RiC today": {
        "url": "https://www.dwdl.de/images/1612969583_rictoday.jpg",
        "format": "JPG",
        "referer": "https://www.dwdl.de/nachrichten/81489/kindersender_ric_international_erhaelt_neuen_namen/",
        "page": "https://www.dwdl.de/nachrichten/81489/kindersender_ric_international_erhaelt_neuen_namen/",
        "source": "DWDL editorial image of the official RiC.today logo, credited to Your Family Entertainment AG",
        "license": "YFE channel artwork shown in DWDL editorial coverage; source attribution only, trademark and copyright rights remain with Your Family Entertainment AG",
        "license_url": "https://www.yfe.tv/",
    },

    "Bangla Jago TV": {
        "url": "https://banglajagotv.com/wp-content/themes/BANGLAJAGOTV/images/logo.png",
        "format": "PNG",
        "referer": "https://banglajagotv.com/",
        "page": "https://banglajagotv.com/",
        "source": "Official Bangla Jago TV website masthead logo",
        "license": "Channel brand artwork; rights remain with Bangla Jago TV",
        "license_url": "https://banglajagotv.com/",
    },
    "SportOutdoor tv": {
        "url": "https://www.dtti.it/wp-content/uploads/2014/07/sportoutdoor_logo.jpg",
        "format": "JPG",
        "referer": "https://www.dtti.it/digitale-terrestre/nasce-sportoutdoor-tv-prima-piattaforma-tv-web-interamente-dedicata-mondo-sport-outdoor-39207/",
        "page": "https://www.dtti.it/digitale-terrestre/nasce-sportoutdoor-tv-prima-piattaforma-tv-web-interamente-dedicata-mondo-sport-outdoor-39207/",
        "source": "DTTI launch article image identifying the SportOutdoor TV channel logo",
        "license": "Channel logo shown in editorial coverage; rights remain with SportOutdoor TV",
        "license_url": "https://sportoutdoor.tv/",
    },
    "That's 80s": {
        "url": "https://images-0.rakuten.tv/storage/global-live-channel/translation/artwork/d1bd1f06-f3a0-47ec-abac-62342ff42fdb.jpeg",
        "format": "JPG",
        "referer": "https://www.rakuten.tv/ie/lists/free-channels-music",
        "page": "https://www.rakuten.tv/ie/lists/free-channels-music",
        "source": "Rakuten TV provider artwork for the That's 80s live music channel",
        "license": "Provider-served channel artwork; rights remain with Rakuten TV and the channel owner",
        "license_url": "https://www.rakuten.tv/",
    },
    "EN | FX2": {
        "url": "https://chosfil.com/upload/photos/2025/08/5N8rYtGK7n7qYzM7ts8J_19_fc6245e0a9cf21a80aa435299f003207_image.jpg",
        "format": "JPG",
        "referer": "https://shernik.com/live/fx2/",
        "page": "https://shernik.com/live/fx2/",
        "source": "FX2 channel logo image; Shernik's official channel page confirms the FX2 service identity",
        "license": "Channel brand artwork; rights remain with FX2 and its rights holder",
        "license_url": "https://shernik.com/live/fx2/",
    },
    "Tennis TV Classics": {
        "url": "https://media.unreel.me/prod/freelivesports/logo/ea15b263-636c-4536-9a75-bde70ab88423",
        "referer": "https://www.tennistv.com/",
        "page": "https://www.tennistv.com/",
        "source": "Provider playlist's Tennis TV Classics entry points to this Unreel-hosted channel artwork",
        "license": "Provider-served channel artwork; rights remain with ATP Media and the provider",
        "license_url": "https://www.tennistv.com/",
    },
    "Nick Jr East": {
        "url": "https://i.imgur.com/KT4tdQs.png",
        "format": "PNG",
        "page": "https://github.com/iptv-org/logos",
        "source": "IPTV-org logo asset for the Nick Jr United States East feed",
        "license": "Third-party channel logo reference; rights remain with Nickelodeon and the source publisher",
        "license_url": "https://www.nickjr.com/",
    },
    "ID Investigation Discovery": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/InvestigationDiscoveryLogo2020.svg/960px-InvestigationDiscoveryLogo2020.svg.png",
        "format": "PNG",
        "page": "https://commons.wikimedia.org/wiki/File:Investigation_Discovery_logo.svg",
        "source": "Wikimedia Commons Investigation Discovery network logo",
        "license": "Wikimedia Commons file license; trademark rights remain with Warner Bros. Discovery",
        "license_url": "https://commons.wikimedia.org/wiki/File:Investigation_Discovery_logo.svg",
    },
    "Trace Gospel Nigeria and East Africa": {
        "url": "https://i.imgur.com/X0UmU3K.png",
        "format": "PNG",
        "page": "https://github.com/iptv-org/logos",
        "source": "IPTV-org Trace Gospel channel-family logo, reused for the same TRACE Gospel regional brand",
        "license": "Third-party channel logo reference; rights remain with TRACE and the source publisher",
        "license_url": "https://trace.tv/",
    },
    "Trace Gospel Southern Africa": {
        "url": "https://i.imgur.com/X0UmU3K.png",
        "format": "PNG",
        "page": "https://github.com/iptv-org/logos",
        "source": "IPTV-org Trace Gospel channel-family logo, reused for the same TRACE Gospel regional brand",
        "license": "Third-party channel logo reference; rights remain with TRACE and the source publisher",
        "license_url": "https://trace.tv/",
    },
    "Travel Channel East": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Travel_Channel_-_Logo.svg",
        "format": "SVG",
        "page": "https://commons.wikimedia.org/wiki/File:Travel_Channel_-_Logo.svg",
        "source": "Wikimedia Commons logo authored by Travel Channel International Ltd.",
        "license": "Public-domain text logo per Wikimedia Commons; trademark rights may still apply",
        "license_url": "https://commons.wikimedia.org/wiki/File:Travel_Channel_-_Logo.svg",
    },
    "DanceTV EDM Mainstage": {
        "url": "https://www.lyngsat.com/logo/tv/dd/dance-tv-nl.png",
        "format": "PNG",
        "page": "https://www.dancetv.net/",
        "source": "LyngSat DanceTV network logo used as the shared brand mark for DanceTV subchannels",
        "license": "Channel-family logo reference; rights remain with DanceTV and LyngSat",
        "license_url": "https://www.dancetv.net/",
    },
    "DanceTV Minimal Tech": {
        "url": "https://www.lyngsat.com/logo/tv/dd/dance-tv-nl.png",
        "format": "PNG",
        "page": "https://www.dancetv.net/",
        "source": "LyngSat DanceTV network logo used as the shared brand mark for DanceTV subchannels",
        "license": "Channel-family logo reference; rights remain with DanceTV and LyngSat",
        "license_url": "https://www.dancetv.net/",
    },
    "Persiana Latino": {
        "url": "https://www.lyngsat.com/logo/tv/pp/persiana-latino-fr.png",
        "format": "PNG",
        "page": "https://www.lyngsat.com/stream/tvchannels/fr/Persiana-Latino.html",
        "source": "LyngSat exact Persiana Latino channel logo",
        "license": "Third-party channel logo reference; rights remain with Persiana Media Group and LyngSat",
        "license_url": "https://www.persianagroup.tv/",
    },
    "First Music Channel Russia": {
        "url": "https://i.imgur.com/YdyFJrl.png",
        "format": "PNG",
        "page": "https://github.com/iptv-org/logos",
        "source": "IPTV-org logo asset for First Music Channel, the same RU/BY brand identity",
        "license": "Third-party channel logo reference; rights remain with First Music Channel and the source publisher",
        "license_url": "https://first-music.tv/",
    },

    "Comedy Tadka": {
        "url": "https://blr1.vultrobjects.com/images/trademark/6309201/imageshrine/87714ed108b8a456e0ee3c50185f2c49.jpg",
        "format": "JPG",
        "page": "https://www.quickcompany.in/trademarks/2724565-comedy-tadka",
        "source": "Registered Indian Class 38 broadcast trademark 2724565 for Comedy Tadka, proprietor Sarthak Entertainment; channel is also listed in YuppTV's official channel package",
        "license": "Trademark registry image; attribution/source identification only, trademark and copyright rights remain with Sarthak Entertainment",
        "license_url": "https://www.quickcompany.in/trademarks/2724565-comedy-tadka",
    },
    "Xplore": {
        "url": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/INBA4900023QJ_20220427T054726SQUARE.png_20220427054727.png",
        "format": "PNG",
        "page": "https://i.mjh.nz/SamsungTVPlus/in.m3u8",
        "source": "Samsung TV Plus India catalogue entry INBA4900023QJ; exact channel identity and Samsung CDN logo URL matched",
        "license": "Artwork served from Samsung's official CDN; source attribution only, no separate reuse licence asserted.",
        "license_url": "",
    },
    "Mattel Jr.": {
        "url": "https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/US4500002UB_20260421T141738SQUARE.png",
        "format": "PNG",
        "page": "https://news.samsung.com/us/samsung-mattel-brings-barbie-hot-wheels-action-mattel-jr-samsung-tv-plus/",
        "source": "Samsung TV Plus channel asset US4500002UB, corroborated by Samsung's official Mattel channel launch announcement",
        "license": "Artwork served from Samsung's official CDN; source attribution only, no separate reuse licence asserted.",
        "license_url": "",
    },
    "Al-Ataba Al-Alawiya Quran TV": {
        "url": "https://www.imamali.net/design/image/temp/tv_logo.webp",
        "format": "WEBP",
        "page": "https://www.imamali.net/?page=live",
        "source": "Official Alawi Shrine live page links its Al-Ataba Al-Alawiya Satellite Channel; the adjacent tv_logo.webp is the channel-section mark",
        "license": "Artwork hosted by the official shrine website; source attribution only, no separate reuse licence asserted.",
        "license_url": "",
    },
}

STOP_WORDS = {"hd", "uhd", "fhd", "sd", "4k", "8k", "1080p", "720p", "576p", "hevc", "h265", "h264"}
COMMONS_STOP_WORDS = {"the"}
SUPPORTED_FORMATS = {"SVG", "PNG", "JPEG", "JPG", "WEBP"}


def norm(value):
    value = unicodedata.normalize("NFKD", str(value or "")).encode("ascii", "ignore").decode().lower()
    value = value.replace("&", " and ").replace("+", " plus ")
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def clean_channel_name(value):
    words = norm(value).split()
    while words and (words[-1] in STOP_WORDS or re.fullmatch(r"\d{3,4}p", words[-1])):
        words.pop()
    return " ".join(words)


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", clean_channel_name(value)).strip("-") or "channel"


def basename(value):
    path = unquote(urlparse(value).path) if "://" in value else value
    return Path(path).name


def raw_logo_url(filename):
    return RAW_BASE + filename


def fetch_bytes(url, timeout=30, max_bytes=5_000_000, referer=""):
    headers = {"User-Agent": UA}
    if referer:
        headers["Referer"] = referer
    request = Request(url, headers=headers)
    last_error = None
    for attempt in range(3):
        try:
            with urlopen(request, timeout=timeout) as response:
                raw = response.read(max_bytes + 1)
                content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
            if len(raw) > max_bytes:
                raise ValueError("download exceeds 5 MB limit")
            return raw, content_type
        except Exception as error:
            last_error = error
            if attempt < 2 and ("Temporary failure in name resolution" in str(error) or "timed out" in str(error).lower()):
                time.sleep(attempt + 1)
                continue
            raise
    raise last_error


def fetch_json(url):
    raw, _ = fetch_bytes(url, timeout=45, max_bytes=20_000_000)
    return json.loads(raw.decode("utf-8"))


def is_generic_file(path):
    path = Path(path)
    if not path.is_file():
        return False
    try:
        raw = path.read_bytes()
    except OSError:
        return False
    if is_blocked_image(raw):
        return True
    if path.suffix.lower() == ".svg":
        return "CHANNEL MARK" in raw.decode("utf-8", errors="ignore").upper()
    return False


def is_generic_logo_url(value):
    return is_generic_file(LOGOS / basename(value))


def valid_image(raw, content_type, file_format=""):
    """Validate the actual image signature; MIME headers can be wrong on logo CDNs."""
    if len(raw) < 200 or is_blocked_image(raw):
        return False
    fmt = (file_format or "").upper()
    signatures = {
        "PNG": raw.startswith(b"\x89PNG\r\n\x1a\n"),
        "JPEG": raw.startswith(b"\xff\xd8\xff"),
        "JPG": raw.startswith(b"\xff\xd8\xff"),
        "WEBP": raw[:4] == b"RIFF" and raw[8:12] == b"WEBP",
        "AVIF": b"ftypavif" in raw[:40] or b"ftypavis" in raw[:40],
    }
    if fmt in signatures:
        return signatures[fmt]
    if fmt == "SVG":
        head = raw.lstrip()[:1000].lower()
        if b"<svg" not in head and not head.startswith(b"<?xml"):
            return False
        text = raw.decode("utf-8", errors="ignore")
        return "CHANNEL MARK" not in text.upper() and "<script" not in text.lower()
    # If a source did not explicitly pin a format, trust the bytes over a
    # mismatched Content-Type header (some Samsung image CDN responses do this).
    if any(signatures.values()):
        return True
    head = raw.lstrip()[:1000].lower()
    if b"<svg" in head or head.startswith(b"<?xml") or content_type == "image/svg+xml":
        text = raw.decode("utf-8", errors="ignore")
        return "<svg" in text.lower() and "CHANNEL MARK" not in text.upper() and "<script" not in text.lower()
    return False


def extension_for(content_type, file_format="", source_url=""):
    fmt = (file_format or "").upper()
    by_fmt = {"SVG": ".svg", "PNG": ".png", "JPEG": ".jpg", "JPG": ".jpg", "WEBP": ".webp"}
    if fmt in by_fmt:
        return by_fmt[fmt]
    by_mime = {"image/svg+xml": ".svg", "image/png": ".png", "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/webp": ".webp", "image/avif": ".avif"}
    if content_type in by_mime:
        return by_mime[content_type]
    suffix = Path(urlparse(source_url).path).suffix.lower()
    return suffix if suffix in (".svg", ".png", ".jpg", ".jpeg", ".webp") else ".png"


def parse_extinf(line):
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
    label = line.split(",", 1)[-1].strip() if "," in line else ""
    return attrs, label


def set_tvg_logo(line, url):
    return re.sub(r'tvg-logo="[^"]*"', 'tvg-logo="' + url + '"', line, count=1)


# Read original channel-logo URLs from the last pre-placeholder revision.
# This recovers exact historical channel-to-image mappings and avoids guessing
# based on approximate names from general logo catalogs.
HISTORICAL_PLAYLIST_URL = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/cde4fc51a5fe73858c167366ae5651b138433fb8/NVisionBD-Playlist.m3u"
HISTORICAL_PLAYLIST_PAGE = "https://github.com/saeidrahmanbd/BDIX-IPTV/blob/cde4fc51a5fe73858c167366ae5651b138433fb8/NVisionBD-Playlist.m3u"


def load_historical_logo_index():
    raw, _ = fetch_bytes(HISTORICAL_PLAYLIST_URL, timeout=45, max_bytes=25_000_000)
    historical = raw.decode("utf-8", errors="replace")
    by_name = {}
    url_users = {}
    for line in historical.splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        attrs, label = parse_extinf(line)
        url = (attrs.get("tvg-logo") or "").strip()
        if not url.startswith(("http://", "https://")):
            continue
        base = basename(url).lower()
        if (base in ("unidentified.png", "unknown.png", "no-logo.png")
                or "placeholder" in base or "generic" in base
                or "nvisionbd-" in base):
            continue
        key = norm(label)
        if not key:
            continue
        by_name.setdefault(key, set()).add(url)
        url_users.setdefault(url, set()).add(key)

    # Do not reuse one old image for many unrelated channels; some historic
    # metadata entries shared a single generic sports image by mistake.
    output = {}
    for key, urls in by_name.items():
        if len(urls) != 1:
            continue
        url = next(iter(urls))
        if len(url_users.get(url, set())) > 2:
            continue
        extension = Path(urlparse(url).path).suffix.lower()
        fmt = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP", ".svg": "SVG"}.get(extension, "")
        output[key] = {
            "url": url,
            "format": fmt,
            "page": HISTORICAL_PLAYLIST_PAGE,
            "source": "Exact original tvg-logo URL from playlist history",
            "license": "Historical source URL; reuse rights not specified",
            "license_url": "",
        }
    return output


def load_iptv_org_indexes():
    channels = fetch_json(IPTV_CHANNELS_URL)
    logos = fetch_json(IPTV_LOGOS_URL)
    by_id = {}
    name_to_ids = {}
    for channel in channels:
        cid = str(channel.get("id") or "")
        if not cid:
            continue
        by_id[cid.casefold()] = channel
        aliases = [channel.get("name", "")] + list(channel.get("alt_names") or [])
        for alias in aliases:
            key = clean_channel_name(alias)
            if key:
                name_to_ids.setdefault(key, set()).add(cid)
    logos_by_id = {}
    for logo in logos:
        cid = str(logo.get("channel") or "")
        fmt = str(logo.get("format") or "").upper()
        if cid and fmt in SUPPORTED_FORMATS and logo.get("url"):
            logos_by_id.setdefault(cid.casefold(), []).append(logo)
    return by_id, name_to_ids, logos_by_id


def choose_iptv_logo(channel_id, logos_by_id):
    found = logos_by_id.get(channel_id.casefold(), [])
    if not found:
        return None
    active = [logo for logo in found if logo.get("in_use") is True]
    if active:
        found = active
    def rank(logo):
        tags = {str(tag).lower() for tag in (logo.get("tags") or [])}
        white_penalty = 1 if "white" in tags else 0
        horizontal = 1 if "horizontal" in tags else 0
        default_feed = 1 if not logo.get("feed") else 0
        pixels = int(logo.get("width") or 0) * int(logo.get("height") or 0)
        vector = 1 if str(logo.get("format") or "").upper() == "SVG" else 0
        return (default_feed, horizontal, -white_penalty, vector, pixels)
    found.sort(key=rank, reverse=True)
    return found[0]


def get_iptv_org_candidate(channel_label, tvg_id, indexes):
    by_id, name_to_ids, logos_by_id = indexes
    raw_id = (tvg_id or "").strip()
    if raw_id and not raw_id.lower().startswith(("custom.", "new.", "local.")):
        candidate_id = raw_id.split("@", 1)[0].strip()
        channel = by_id.get(candidate_id.casefold())
        if channel and choose_iptv_logo(candidate_id, logos_by_id):
            return choose_iptv_logo(candidate_id, logos_by_id), "IPTV-org exact ID: " + candidate_id
    key = clean_channel_name(channel_label)
    ids = name_to_ids.get(key, set())
    if len(ids) != 1:
        # Some channel catalogs write a brand as one token (10TV) while the
        # playlist uses a separator (10 TV). Accept this only if the compact
        # spelling resolves to one unique channel ID across all known aliases.
        compact_key = re.sub(r"\s+", "", key)
        compact_ids = set()
        for alias, alias_ids in name_to_ids.items():
            if re.sub(r"\s+", "", alias) == compact_key:
                compact_ids.update(alias_ids)
        if len(compact_ids) == 1:
            ids = compact_ids
        else:
            return None
    candidate_id = next(iter(ids))
    logo = choose_iptv_logo(candidate_id, logos_by_id)
    if not logo:
        return None
    return logo, "IPTV-org exact unique channel name: " + candidate_id


def download_to_repo(source_url, channel, source_format=""):
    raw, mime = fetch_bytes(source_url)
    if not valid_image(raw, mime, source_format):
        raise ValueError("source bytes are not a supported channel image")
    ext = extension_for(mime, source_format, source_url)
    filename = "nvisionbd-official-" + slug(channel) + ext
    destination = LOGOS / filename
    if destination.exists() and not is_generic_file(destination):
        return filename
    LOGOS.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    return filename


def commons_candidate(channel):
    query = '"' + str(channel).replace('"', "") + '" logo'
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": query, "gsrnamespace": 6, "gsrlimit": 12,
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata"
    }
    data = fetch_json("https://commons.wikimedia.org/w/api.php?" + urlencode(params))
    target_words = [word for word in clean_channel_name(channel).split() if word not in COMMONS_STOP_WORDS]
    found = []
    for page in ((data.get("query") or {}).get("pages") or {}).values():
        title = page.get("title", "").replace("File:", "")
        stem_words = norm(Path(title).stem).split()
        if not target_words or not all(word in stem_words for word in target_words):
            continue
        # Require an explicit logo/wordmark title, and reject extra brand names
        # or organization types that imply a different logo. Extra tokens are
        # limited to format/quality descriptors and the occasional channel label.
        if not any(word in stem_words for word in ("logo", "logotype", "wordmark")):
            continue
        harmless_extras = {
            "logo", "logotype", "wordmark", "channel", "tv", "network", "official",
            "transparent", "white", "black", "hd", "uhd", "sd", "4k", "png", "svg",
            "webp", "jpg", "jpeg", "2023", "2024", "2025", "2026"
        }
        extra_tokens = set(stem_words) - set(target_words) - harmless_extras
        if extra_tokens:
            continue
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = str(info.get("mime") or "").lower()
        fmt = {"image/svg+xml": "SVG", "image/png": "PNG", "image/jpeg": "JPEG", "image/webp": "WEBP"}.get(mime, "")
        if fmt not in SUPPORTED_FORMATS:
            continue
        if int(info.get("width") or 0) < 40 or int(info.get("height") or 0) < 25:
            continue
        metadata = info.get("extmetadata") or {}
        license_name = str((metadata.get("LicenseShortName") or {}).get("value") or "").strip()
        license_url = str((metadata.get("LicenseUrl") or {}).get("value") or "").strip()
        if not license_name or not license_url or not info.get("url"):
            continue
        pixels = int(info.get("width") or 0) * int(info.get("height") or 0)
        found.append((pixels, page, info, fmt, license_name, license_url))
    found.sort(key=lambda item: item[0], reverse=True)
    if not found:
        return None
    if len(found) > 1 and found[0][0] <= found[1][0] * 1.15:
        return None
    _, page, info, fmt, license_name, license_url = found[0]
    return {
        "url": info["url"], "format": fmt, "title": page.get("title", ""),
        "page": info.get("descriptionurl", ""), "license": license_name,
        "license_url": license_url,
    }


def get_local_logo(channel):
    """Search the repository's entire /logos folder before any external lookup.

    Match by normalized channel name only. Generic template assets, nvisionbd-
    placeholders, placeholder-* files, backups and unrelated fuzzy name matches
    are never accepted automatically.
    """
    target = clean_channel_name(channel)
    if not target:
        return None

    # Exact, curated overrides remain first in line. Search nested folders
    # such as /logos/unused too, then promote the exact file to /logos root.
    explicit = LOCAL_LOGO_FILES.get(channel)
    if explicit:
        path = LOGOS / explicit
        if not path.is_file():
            path = next((p for p in LOGOS.rglob(explicit) if p.is_file()), None)
        if path and path.is_file() and not is_generic_file(path):
            destination = LOGOS / explicit
            if path.parent != LOGOS and not destination.exists():
                shutil.copyfile(path, destination)
            return explicit

    supported = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".avif"}
    matches = []
    # Recursive scan includes logos/unused as requested; an exact match there
    # is copied into /logos root so playlist URLs remain simple and stable.
    for path in LOGOS.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in supported:
            continue
        lower_name = path.name.lower()
        if lower_name.startswith("placeholder-"):
            continue
        if lower_name.startswith("nvisionbd-") and not lower_name.startswith("nvisionbd-official-"):
            continue
        if re.search(r"-backup-?\d*(?:\.|$)", lower_name):
            continue
        if is_generic_file(path):
            continue

        stem = path.stem.lower()
        # Already source-checked logos saved by this workflow can also be reused.
        if stem.startswith("nvisionbd-official-"):
            stem = stem[len("nvisionbd-official-"):]
        # Remove generated hash and quality/resolution suffixes from filenames.
        stem = re.sub(r"-[a-f0-9]{8,}$", "", stem)
        previous = None
        while stem != previous:
            previous = stem
            stem = re.sub(
                r"-(?:1080p|720p|576p|480p|360p|4k|8k|uhd|fhd|hd|sd|hevc|h265|h264)$",
                "", stem, flags=re.I
            )
        candidate = clean_channel_name(stem)
        if candidate != target:
            continue

        # Prefer a canonical filename over a hashed / resolution-specific copy.
        original_norm = clean_channel_name(path.stem)
        has_hash = bool(re.search(r"-[a-f0-9]{8,}$", path.stem.lower()))
        has_quality = bool(re.search(
            r"-(?:1080p|720p|576p|480p|360p|4k|8k|uhd|fhd|hd|sd|hevc|h265|h264)$",
            path.stem.lower()
        ))
        ext_rank = {".svg": 0, ".png": 1, ".webp": 2, ".jpg": 3, ".jpeg": 4}.get(path.suffix.lower(), 9)
        matches.append((has_hash, has_quality, ext_rank, path.name.casefold(), path.name))

    if not matches:
        return None
    matches.sort()
    # Prefer a canonical copy in /logos root. If the exact match lives in
    # /logos/unused, restore a root copy rather than leaving the playlist to
    # depend on the unused subfolder.
    chosen = next((item for item in matches if (LOGOS / item[-1]).is_file()), matches[0])
    source_path = next(path for path in LOGOS.rglob(chosen[-1]) if path.is_file())
    destination = LOGOS / source_path.name
    if source_path.parent != LOGOS:
        if not destination.exists():
            shutil.copyfile(source_path, destination)
        elif is_generic_file(destination):
            destination.unlink()
            shutil.copyfile(source_path, destination)
    return destination.name

def build_audit():
    playlist_names = ["IPTV-Playlist.m3u", "International-Playlist.m3u"]
    rows = []
    for playlist_name in playlist_names:
        path = Path(playlist_name)
        if not path.is_file():
            rows.append((playlist_name, 0, 0, []))
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        labels, generic_files = set(), set()
        entry_count = 0
        for line in content.splitlines():
            if not line.startswith("#EXTINF:"):
                continue
            entry_count += 1
            attrs, label = parse_extinf(line)
            logo = attrs.get("tvg-logo", "")
            if logo and is_generic_logo_url(logo):
                generic_files.add(basename(logo))
                labels.add(label)
        rows.append((playlist_name, entry_count, len(generic_files), sorted(labels)))
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Generic Channel Logo Audit — Two Playlists", "",
        f"Audit date: {timestamp}  ",
        "Repository: https://github.com/saeidrahmanbd/BDIX-IPTV  ",
        "Method: scans current playlist metadata and checks referenced local SVG files for the generic CHANNEL MARK template.", "",
        "## Summary", "",
        "| Playlist | Entries | Unique generic placeholder assets |",
        "|---|---:|---:|",
    ]
    for playlist_name, entries_count, generic_count, _ in rows:
        lines.append(f"| {playlist_name} | {entries_count} | {generic_count} |")
    target = next((row for row in rows if row[0] == "NVisionBD-Playlist.m3u"), ("", 0, 0, []))
    lines += ["", f"Current NVisionBD placeholder assets: **{target[2]} unique files**.", "",
              "## Remaining affected NVisionBD channel labels", ""]
    for label in target[3]:
        lines.append("- " + label.replace("\n", " "))
    lines += ["", "## Scope and quality rules", "",
              "- Only NVisionBD-Playlist.m3u is modified by the replacement workflow.",
              "- A replacement must be a validated image, must not contain the CHANNEL MARK template, and must have a source recorded in the replacement-results report.",
              "- If multiple channels share a name, or no trustworthy source is found, the placeholder is retained and listed for manual review.",
              "- Old generic files are not deleted automatically, to avoid breaking any other reference.", ""]
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    AUDIT.write_text("\n".join(lines), encoding="utf-8")


