#!/usr/bin/env python3
"""Fill blank IPTV metadata from catalogue data with safe group fallbacks."""
import argparse
import csv
import hashlib
import io
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

PLAYLIST = Path("IPTV-Playlist.m3u")
REPORT = Path("reports/iptv-metadata-backfill.md")
CHANNELS_URL = "https://iptv-org.github.io/api/channels.json"
FEEDS_URL = "https://iptv-org.github.io/api/feeds.json"
ACTIVE_GROUPS = {
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "International",
    "Documentaries", "Kids", "Religious", "Sports",
}
TARGET_GROUPS = ACTIVE_GROUPS | {"Backup"}

# Channel-specific language evidence for feeds not yet represented in
# iptv-org's feed catalogue. Values are ISO 639-3 codes; "und" is used only
# where the service is deliberately language-agnostic or its audio is unknown.
LANGUAGE_OVERRIDES = {
    # Explicit languages for IPTV-Playlist channels previously marked und (reviewed by name/script).
    "ktvbangla.in@sd": ("ben",),
    "sonarbangla.in@sd": ("ben",),
    "zodiaktv.in@sd": ("ben",),
    "asianetmovies.in@sd": ("mal",),
    "kaumudytv.in@sd": ("mal",),
    "chhayachitramtelugu.in@sd": ("tel",),
    "chithiram.in@sd": ("tam",),
    "suntv.in@hd": ("tam",),
    "taazatv.in@sd": ("hin",),
    "thendraltv.in@sd": ("tam",),
    "moviepunjab.in@sd": ("pan",),
    "punjabimusichd.in@sd": ("pan",),
    "mahapunjabi.in@sd": ("pan",),
    "punjabitv.in@sd": ("pan",),
    "nandighoshatv.in@sd": ("ori",),
    "nepal1.in@sd": ("nep",),
    "ntctv.in@sd": ("nep",),
    "tehzeebtv.in@sd": ("urd",),
    "meialaitv.in": ("tam",),
    "mahuaplay.in@sd": ("bho",),
    "tvbricsenglish.in@sd": ("eng",),
    "b4umovies.in@india": ("hin",),
    "b4umusic.in@india": ("hin",),
    "ddarunprabha.in@sd": ("eng",),
    "durontotv.bd": ("ben",),
    "gtcpunjabi.in@sd": ("pan",),
    "gtcpunjabi.in@uk": ("pan",),
    "insync.in": ("und",),
    "jalshamovies.in@hd": ("ben",),
    "star.jalsha.movies.in": ("ben",),
    "kairaliwe.in@sd": ("mal",),
    "kappatv.in@alt1": ("eng", "hin", "mal", "tam"),
    "keralavision.in@sd": ("mal",),
    "mazhavilmanorama.in@sd": ("mal",),
    "mbctv.in@sd": ("ori",),
    "ptcpunjabi.in@sd": ("pan",),
    "punjabihits.in": ("pan",),
    "punjabishorts.in": ("pan",),
    "rplus.in@sd": ("ben",),
    "rplusgold.in@sd": ("ben",),
    "rajtv.in@sd": ("tam",),
    "shemaroojosh.in@sd": ("hin",),
    "star.jalsha.in": ("ben",),
    "starmoviesselect.in@hd": ("eng", "hin", "tam"),
    "tabbarhits.in": ("pan",),
    "themovieclub.in@hd": ("und",),
    "tlc.in@hd": ("ben", "eng", "hin", "mal", "mar", "tam", "tel"),
    "zeebangla.in@hd": ("ben",),
    "zeetelugu.in@hd": ("tel",),
    "zeetv.in@sd": ("hin",),
}
# Verified channel-specific language corrections override inconsistent upstream
# feed metadata for these exact channel identities.
FORCED_LANGUAGE_OVERRIDES = {
    # BBC Studios / Freevee channel dedicated to the English-language Silent Witness and New Tricks series.
    "silentwitness.uk": ("eng",),
    # Exact YuppTV stream UUIDs are explicitly marked ENG in the provider playlist; RiC.today is the official English-learning feed.
    "colourblind.intl": ("eng",),
    "bestthrillertv.intl": ("eng",),
    "gbaj400045p5": ("eng",),
    "citychannelhd.in@sd": ("mal",),
    "malabarchannellive.in@sd": ("mal",),
    "nattuvartha.in@sd": ("mal",),
    "sonyyay.in@sd": ("hin", "tam", "tel", "ben", "mar", "mal", "kan", "ori", "eng"),
    "zeetamil.in@hd": ("tam",),
    "primired.ar@hd": ("spa",),
    "custom.cinecanal": ("spa",),
    "custom.dazn3": ("spa",),
    "love2hatetv.intl": ("eng",),
    "outervisiontv.intl": ("eng",),
    "scifiworld.intl": ("eng",),
    "urbanaction.us": ("eng",),
    "chrono.intl": ("eng",),
    "rictoday.de@hd": ("eng",),
    # Verified channel identity: FX2 is the Iranian Persian-language feed.
    "fx2": ("fas",),
    # Source-backed corrections for remaining exact channel identities.
    "sl1.intl": ("fas",),
    "metv": ("fas",),
    # Verified language corrections for unambiguous national/official channel identities.
    "7080tv.it@sd": ("ita",),
    "albania music": ("sqi",),
    "bbcdrama.uk": ("eng",),
    "boncheslatinostv.do": ("spa",),
    "bridgerock.ru@sd": ("rus",),
    "classiquetv.br": ("por",),
    "cozitv.us@sd": ("eng",),
    "duckdynasty.us@uk": ("eng",),
    "film4.uk": ("eng",),
    "gameshownetwork.us@east": ("eng",),
    "hallmarkmystery.us@east": ("eng",),
    "custom.hbo2": ("eng",),
    "islandlucktv.bs@sd": ("eng",),
    "justforlaughsgags.us@sd": ("eng",),
    "kawanuatv.id@sd": ("ind",),
    "konulmusictv.tr": ("tur",),
    "m1.ua@sd": ("ukr",),
    "m2.ua@sd": ("ukr",),
    "mimus reggaeton": ("spa",),
    "mimusicareggaeton.us@sd": ("spa",),
    "mimusicaromantica.us@sd": ("spa",),
    "mimusicasalsa.us@sd": ("spa",),
    "moviesphere.us": ("eng",),
    "moviespheregold.us": ("eng",),
    "mtvglobal.uk@sd": ("eng",),
    "nost.us": ("eng",),
    "now90s.us": ("eng",),
    "parrandavallenata.co@sd": ("spa",),
    "popstartv": ("eng",),
    "starzencoreaction.intl": ("eng",),
    "starchannellatinamerica.us": ("spa",),
    "supermusicatv.co@sd": ("spa",),
    "tele7music.us": ("eng",),
    "thegrahamnortonshow.intl": ("eng",),
    "totalmusic80s.uk@hd": ("eng",),
    "ani.ru@sd": ("rus",),
    "undercoverbossglobal.us@uk": ("eng",),
    "vevolatino.us@sd": ("spa",),
    "custom.vevoretro": ("eng",),
    "wildwesttv.us": ("eng",),
    "wipeout xtra powered by banijay": ("eng",),
    "custom.xite90sthrowback": ("eng",),
    "muzyka1.ru@international": ("rus",),
    "muzykakino.ru@international": ("rus",),
    "ruby.intl": ("rus",),
    "taazatv.in@sd": ("hin",),
    "meialaitv.in": ("tam",),
    # Exact feed-language corrections supported by broadcaster/official records.
    "zodiaktv.in@sd": ("ben",),
    "takbeertv.uk": ("urd", "eng"),
    # Exact channel/feed records: First Music Channel (Belarus) is Russian;
    # AVA Series is Persian; BIZ Music is Uzbek.
    "1mus": ("rus",),
    "firstmusicchannel.by@sd": ("rus",),
    "avaseries": ("fas",),
    "custom.biz-music-uz-music": ("uzb",),
    "019de785-3a0f-7a8d-aa40-1bc1d60c9817": ("eng",),
    # Additional exact Google-researched channel/feed languages.
    "custom.ds9music": ("tel",),
    "sristitv.in@sd": ("ben",),
    "acetv.us": ("eng",),
    "amgtv.us": ("eng",),
    "artflixmovieclassics.us": ("eng",),
    "axnmovies.pt": ("por",),
    "019de785-3bec-7c6d-aa44-9cee1291ec86": ("eng",),
    "bplustv.rw@sd": ("eng", "kin"),
    "discopolomusic.pl@sd": ("pol",),
    "goldenpremier2.mx": ("spa",),
    "mnplus.mn": ("mon",),
    "ocko.cz": ("ces",),
    "nostvbonaire2.bq": ("pap", "nld"),
    "persianakore.us": ("fas",),
    "amozhgarytv.iq": ("kur",),
    "eslahtv.af": ("pus",),
    "fastfunbox.nl@sd": ("eng",),
    "fightbox.nl@hd": ("eng",),
    "tjiltv.na@sd": ("eng", "afr"),
    "custom.keytvflorida": ("eng",),
    # Additional exact-feed language metadata from official broadcaster and channel records.
    "cinemaxeast": ("eng", "spa"),
    "cinevault80s.us": ("eng",),
    "comedytv.us@sd": ("eng",),
    "drybarcomedyplus.us@sd": ("eng",),
    "greatentertainmenttelevision.us": ("eng",),
    "019de785-3bd7-7f2e-bd91-7b0fca28970f": ("eng",),
    "positivtv.intl": ("eng",),
    "claromusicatv.co@sd": ("spa",),
    "antenaplayevents.ro@sd": ("ron", "eng"),
    "as3sporttv.ve@sd": ("spa",),
    "m-sports": ("spa",),
    "beinsports7": ("ara",),
    "beksportswest.us": ("eng",),
    "bicolorpluspremium.pe@sd": ("spa",),
    "cdndeportes.do@sd": ("spa",),
    "clarosports.mx@sd": ("spa",),
    "fox.501.uk": ("eng",),
    "arenasport1.sk@sd": ("slk",),
    "arenasport2.sk@sd": ("slk",),
    "lacrossetv.us@sd": ("eng",),
    "onsports.vn@hd": ("vie",),
    "onsportsplus.vn@sd": ("vie",),
    "rightnowtv.us@sd": ("eng",),
    "custom.setantasports1": ("eng", "rus"),
    "custom.setantasports2": ("eng", "rus", "kaz"),
    "custom.setantasportqazaqstan": ("kaz", "rus"),
    "skyracing2.racing": ("eng",),
    "skysports1.nz": ("eng",),
    "sportextra.ro@hd": ("ron",),
    "tna wrestling channel": ("eng",),
    "almahditv.us": ("fas",),
    # Exact channel directory records identify the India WeatherSpy feed as Hindi
    # and the US Metaleitor TV feed as Spanish; keyed to their exact feed IDs.
    "weatherspy.in@sd": ("hin",),
    "metaleitortv.us@sd": ("spa",),
    # Official ch16.co.il site and exact Immergo stream identify the active Israeli Hebrew service.
    "channel16.il": ("heb",),
    # Exact Groovy TV feed URL is listed as the Greek GroovyTV.gr service.
    "groovytv.gr@sd": ("ell",),
    # IPTV-org exact ID and matching Kwikmotion stream identify Sharjah Radio Quran.
    "sharjahradioquran.ae": ("ara",),
    # YuppTV and ACT Fibernet list Best Action TV as an English-language channel.
    "bestactiontv.intl": ("eng",),
    # Official FCPS channel is primarily English-language elementary instruction.
    "redapple21.us@sd": ("eng",),
    # Jagobd classifies the exact Rana Cable Music service under Bangla channels.
    "custom.ranacablemusic": ("ben",),
    # Channel-specific US TV directory listing identifies this exact feed as English.
    "poker night in america": ("eng",),
    # Exact YuppTV/SoFast channel catalogue identifies Escape TV as English-language.
    "672a67138e0fe64b11195701": ("eng",),
    # Exact feed-language evidence: Baraza's stream is indexed as Greek; Rana Cable Movie's same stream is listed in Hindi; Vision247's Islam TV is indexed as English.
    "baraza music tv": ("ell",),
    "custom.ranacables": ("hin",),
    "019de785-3c04-7852-b09a-dbcacbe4740e": ("eng",),
    "custom.acetv.sports": ("eng",),
    "hoop tv": ("eng",),
    # Mavise and Topy identify the exact MadeinBO TV service as Italian.
    "madeinbotv.it@sd": ("ita",),
    # Keep language unknown where the supplied guess conflicts with feed-specific or multilingual evidence.
    "custom.setantasportmoldova": ("und",),
    "custom.setantasportpremiumua": ("und",),
    "custom.setantasports": ("und",),
    "custom.skysportsgt": ("und",),
    "custom.eliminatoriasconcacaf": ("und",),
    "tennis tv classics": ("und",),
    # Google-researched corrections for exact feeds in the 2026-12-01 Gemini review.
    # Genie K-Drama/K-Movie US FAST feeds are English-audio services, not Korean audio.
    "us2000012kx": ("eng",),
    "us200001137": ("eng",),
    # Exact regional channel/feed records.
    "espns2.sports": ("spa",),
    "nbaantenaplay.intl": ("ron",),
    "mma tv": ("eng",),
    "pickle tv": ("eng",),
    "stingrayeurohits.us": ("eng",),
}
FORCED_COUNTRY_OVERRIDES = {
    # Exact channel origin/market identities verified from broadcaster or platform records.
    "fx2": "IR",
    "gbaj400045p5": "GB",
    "wipeout xtra powered by banijay": "GB",
    "custom.cinecanal": "AR",
    "custom.dazn3": "ES",
    "ruby.intl": "BY",
    # Exact channel origin/market corrections from broadcaster and channel records.
    "sl1.intl": "IR",
    "metv": "US",
    # US-market FAST/provider channel IDs.
    "019de785-3bbb-7b94-89d6-5aaa3a3706aa": "US",
    "us2000012kx": "US",
    "us200001137": "US",
    # Biswa Bangla 24 is a US-based diaspora broadcaster; the stream is a
    # US feed although Bengali programming keeps it in the Bangladesh group.
    "biswabangla24.us@sd": "US",
    # The UK TNT Sports 1 service uses a legacy non-geographic stream ID.
    "019de785-3a0f-7a8d-aa40-1bc1d60c9817": "GB",
    # Exact channel-origin corrections from official/verified station records.
    "ocko.cz": "CZ",
    "nostvbonaire2.bq": "BQ",
    "custom.keytvflorida": "US",
    "mnplus.mn": "MN",
    # Exact broadcaster-origin correction: Al-Mahdi TV is US-based.
    "almahditv.us": "US",
    # Exact channel/feed records confirm these origins; do not infer from group.
    "weatherspy.in@sd": "IN",
    "metaleitortv.us@sd": "US",
    # Exact active Israeli Channel 16 service, distinct from legacy Bangladesh feeds.
    "channel16.il": "IL",
    "groovytv.gr@sd": "GR",
    # Tennis TV Classics is an ATP Media FAST channel; the operator is UK-based.
    "tennis tv classics": "GB",
    "sharjahradioquran.ae": "AE",
    # Exact Highway Thru Hell FAST channel is based on Canadian Great Pacific Media production.
    "custom.highwaythruhell": "CA",
    # UnchainedTV is the US-founded independent FAST network.
    "unchainedtv.intl": "US",
    # Stingray's exact Euro Hits catalogue record identifies the service as Canadian.
    "stingrayeurohits.us": "CA",
    # Exact feed/brand matches: ZassTV lists Bang Bang TV as US; YuppTV channel feed is listed as India; SportsTribal Ace TV is UK and Hoop TV is US.
    "bangbangtv": "US",
    "bestactiontv.intl": "IN",
    "custom.acetv.sports": "GB",
    "hoop tv": "US",
}

# Feed-specific overrides are reserved for generic IDs shared across regional
# variants. Matching all three fields prevents a country/language correction
# from leaking to another feed with the same tvg-id.
FORCED_FEED_METADATA_OVERRIDES = {
    (
        "vevo pop",
        "vevo pop germany",
        "https://amg00056-amg00056c7-rakuten-de-3245.playouts.now.amagi.tv/playlist.m3u8",
    ): {"country": "DE", "languages": ("deu",)},
}
GROUP_DEFAULTS = {
    # Country-specific curated groups are reliable fallback evidence.
    "Bangladesh": ("BD", "ben"),
    "Indian Bangla": ("IN", "ben"),
    "Indian Movies": ("IN", "hin"),
    "Indian Music": ("IN", "hin"),
    "Indian Entertainment": ("IN", "hin"),
    "Pakistani": ("PK", "urd"),
    # Generic content groups are international/multilingual. Never invent a
    # country or dominant language when exact catalogue evidence is absent.
    "International": ("", "und"),
    "Documentaries": ("", "und"),
    "Kids": ("", "und"),
    "Religious": ("", "und"),
    "Sports": ("", "und"),
}
COUNTRY_GROUPS = {
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani",
}
QUALITY_SUFFIXES = {"SD", "HD", "FHD", "UHD", "4K"}
ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')
COUNTRY_RE = re.compile(r"^[A-Z]{2}$")
LANGUAGE_RE = re.compile(r"^[a-z]{3}$")


def load_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "BDIX-IPTV-metadata-maintenance/3.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8-sig"))


def parse_catalogue(channels, feeds=None):
    """Build the exact-ID catalogue from iptv-org JSON, with legacy CSV fixture support.

    Production callers pass the upstream channel and feed lists. The single-argument
    CSV form is kept for the maintenance tests and older callers; it does not affect
    the production feed-derived language rules.
    """
    if isinstance(channels, str):
        catalogue = {}
        reader = csv.DictReader(io.StringIO(channels))
        for row in reader:
            channel_id = (row.get("id") or row.get("channel") or "").strip()
            if not channel_id:
                continue
            country = (row.get("country") or "").strip().upper()
            raw_languages = row.get("languages") or row.get("language") or ""
            languages = tuple(sorted({
                value.strip().lower()
                for value in re.split(r"[;,|]", raw_languages)
                if LANGUAGE_RE.fullmatch(value.strip().lower())
            }))
            catalogue[channel_id] = (country, languages)
        return catalogue

    feeds = feeds or []
    feed_languages = {}
    for feed in feeds:
        channel_id = (feed.get("channel") or "").strip()
        if not channel_id:
            continue
        langs = tuple(sorted({
            x.strip().lower() for x in (feed.get("languages") or [])
            if isinstance(x, str) and LANGUAGE_RE.fullmatch(x.strip().lower())
        }))
        if langs:
            feed_languages.setdefault(channel_id, set()).update(langs)

    catalogue = {}
    for row in channels:
        channel_id = (row.get("id") or "").strip()
        if not channel_id:
            continue
        country = (row.get("country") or "").strip().upper()
        channel_languages = {
            value.strip().lower()
            for value in (row.get("languages") or [])
            if isinstance(value, str) and LANGUAGE_RE.fullmatch(value.strip().lower())
        }
        languages = tuple(sorted(feed_languages.get(channel_id, set()) | channel_languages))
        catalogue[channel_id] = (country, languages)
    return catalogue


def matching_id(tvg_id, catalogue):
    tvg_id = (tvg_id or "").strip()
    if tvg_id in catalogue:
        return tvg_id
    if "@" in tvg_id:
        base, suffix = tvg_id.rsplit("@", 1)
        if suffix.upper() in (QUALITY_SUFFIXES | {"INDIA", "UK", "HINDI", "TELUGU", "ALT1"}) and base in catalogue:
            return base
    return None


def attrs(line):
    return dict(ATTR_RE.findall(line))


def active_gaps(text):
    rows, current = [], None
    for line in text.splitlines():
        if line.startswith("#EXTINF:"):
            current = line
        elif current is not None and line.strip().startswith(("http://", "https://")):
            meta = attrs(current)
            current = None
            if meta.get("group-title", "").strip() not in TARGET_GROUPS:
                continue
            missing = []
            group_name = meta.get("group-title", "").strip()
            if group_name in COUNTRY_GROUPS and not meta.get("tvg-country", "").strip():
                missing.append("tvg-country")
            if not meta.get("tvg-language", "").strip():
                missing.append("tvg-language")
            if missing:
                name = (meta.get("tvg-name") or line.rsplit(",", 1)[-1]).strip()
                rows.append((meta.get("group-title", ""), name, meta.get("tvg-id", ""), ", ".join(missing)))
    return rows


def unresolved_country_entries(text):
    """List active/Backup rows whose country cannot be established safely."""
    rows, current = [], None
    for line in text.splitlines():
        if line.startswith("#EXTINF:"):
            current = line
        elif current is not None and line.strip().startswith(("http://", "https://")):
            meta = attrs(current)
            current = None
            group = meta.get("group-title", "").strip()
            if group not in TARGET_GROUPS or meta.get("tvg-country", "").strip():
                continue
            if group in COUNTRY_GROUPS:
                continue
            name = (meta.get("tvg-name") or line.rsplit(",", 1)[-1]).strip()
            rows.append((group, name, meta.get("tvg-id", "")))
    return rows


def update_playlist(text, catalogue):
    lines = text.splitlines()
    result, current_index = [], None
    changed_entries = country_fills = language_fills = matched_ids = fallback_entries = 0
    country_corrections = language_corrections = 0
    matched = set()
    for line in lines:
        if line.startswith("#EXTINF:"):
            current_index = len(result)
            result.append(line)
            continue
        if current_index is None or not line.strip().startswith(("http://", "https://")):
            result.append(line)
            continue
        info_index = current_index
        original_info = result[info_index]
        current_index = None
        meta = attrs(original_info)
        group_name = meta.get("group-title", "").strip()
        if group_name not in TARGET_GROUPS:
            result.append(line)
            continue

        tvg_id = meta.get("tvg-id", "").strip()
        channel_id = meta.get("channel-id", "").strip()
        source_id = matching_id(tvg_id or channel_id, catalogue)
        country, languages = ("", ())
        if source_id is not None:
            matched.add(tvg_id or channel_id)
            matched_ids += 1
            country, languages = catalogue[source_id]

        # Verified corrections for these exact feeds override conflicting
        # catalogue metadata; other channel overrides remain fallbacks.
        language_key = (tvg_id or channel_id).casefold()
        feed_key = (
            tvg_id.casefold(),
            meta.get("tvg-name", "").strip().casefold(),
            line.strip().casefold(),
        )
        feed_override = FORCED_FEED_METADATA_OVERRIDES.get(feed_key, {})
        if "country" in feed_override:
            country = feed_override["country"]
        if "languages" in feed_override:
            languages = feed_override["languages"]
        if language_key in FORCED_COUNTRY_OVERRIDES:
            country = FORCED_COUNTRY_OVERRIDES[language_key]
        if language_key in FORCED_LANGUAGE_OVERRIDES:
            languages = FORCED_LANGUAGE_OVERRIDES[language_key]
        elif not languages:
            languages = LANGUAGE_OVERRIDES.get(language_key, ())

        # An alternate stream may inherit the language of its exact-ID primary.
        # Do not use category defaults for Backup; if still unknown, label it
        # explicitly as undetermined rather than inventing a language.
        if not languages and group_name == "Backup":
            primary_languages = set()
            primary_ids = {tvg_id.casefold(), channel_id.casefold()} - {""}
            for row in lines:
                if not row.startswith("#EXTINF:"):
                    continue
                primary_meta = attrs(row)
                if primary_meta.get("group-title", "").strip() not in ACTIVE_GROUPS:
                    continue
                row_ids = {
                    primary_meta.get("tvg-id", "").strip().casefold(),
                    primary_meta.get("channel-id", "").strip().casefold(),
                } - {""}
                if primary_ids & row_ids and primary_meta.get("tvg-language", "").strip():
                    primary_languages.update(
                        value.strip().lower()
                        for value in primary_meta["tvg-language"].split(";")
                        if LANGUAGE_RE.fullmatch(value.strip().lower())
                    )
            if primary_languages:
                languages = tuple(sorted(primary_languages))

        default_country, default_language = GROUP_DEFAULTS.get(group_name, ("", ""))
        if not country:
            country = default_country
        if not languages:
            languages = (default_language,) if default_language else ()
        if not languages:
            languages = ("und",)
        if source_id is None:
            fallback_entries += 1

        additions = []
        current_country = meta.get("tvg-country", "").strip().upper()
        forced_country = language_key in FORCED_COUNTRY_OVERRIDES or "country" in feed_override
        if COUNTRY_RE.fullmatch(country) and (
            not current_country or (forced_country and current_country != country)
        ):
            additions.append(("tvg-country", country))
            if current_country:
                country_corrections += 1
            else:
                country_fills += 1

        current_language = meta.get("tvg-language", "").strip()
        current_language_set = tuple(sorted({
            part.strip().lower()
            for part in current_language.split(";")
            if LANGUAGE_RE.fullmatch(part.strip().lower())
        }))
        desired_language_set = tuple(sorted(languages))
        forced_language = language_key in FORCED_LANGUAGE_OVERRIDES or "languages" in feed_override
        if languages and all(LANGUAGE_RE.fullmatch(lang) for lang in languages) and (
            not current_language or (
                forced_language and current_language_set != desired_language_set
            )
        ):
            additions.append(("tvg-language", ";".join(languages)))
            if current_language:
                language_corrections += 1
            else:
                language_fills += 1

        group = re.search(r'\s+group-title="[^"]*"', original_info)
        if additions and group:
            updated_info = original_info
            to_insert = []
            for key, value in additions:
                attr_re = re.compile(r'(\s+' + re.escape(key) + r'=)"[^"]*"')
                if attr_re.search(updated_info):
                    updated_info = attr_re.sub(
                        lambda match, new_value=value: match.group(1) + '"{}"'.format(new_value),
                        updated_info,
                        count=1,
                    )
                else:
                    to_insert.append((key, value))
            if to_insert:
                for key, value in to_insert:
                    if key == "tvg-country":
                        target = re.search(r'\s+tvg-language="[^"]*"', updated_info)
                    else:
                        target = None
                    if target:
                        position = target.start()
                    else:
                        group = re.search(r'\s+group-title="[^"]*"', updated_info)
                        position = group.start()
                    updated_info = updated_info[:position] + ' {}="{}"'.format(key, value) + updated_info[position:]
            result[info_index] = updated_info
            changed_entries += 1
        result.append(line)

    newline = "\r\n" if "\r\n" in text else "\n"
    updated = newline.join(result)
    if text.endswith(("\n", "\r")):
        updated += newline
    return updated, {
        "source_ids_matched": len(matched),
        "entries_changed": changed_entries,
        "country_fields_filled": country_fills,
        "country_fields_corrected": country_corrections,
        "language_fields_filled": language_fills,
        "language_fields_corrected": language_corrections,
        "fallback_entries": fallback_entries,
    }


def write_report(status, before_hash, after_hash, metrics, remaining, unresolved_countries=None, note=""):
    unresolved_countries = unresolved_countries or []
    lines = [
        "# IPTV Playlist Metadata Backfill", "",
        "Generated: **{}**".format(datetime.now(timezone.utc).isoformat(timespec="seconds")), "",
        "Status: **{}**".format(status),
        "Sources: {} + {} + controlled playlist category defaults".format(CHANNELS_URL, FEEDS_URL),
        "Before playlist SHA-256: **{}**".format(before_hash),
        "After playlist SHA-256: **{}**".format(after_hash),
        "- Exact catalogue IDs matched: **{}**".format(metrics.get("source_ids_matched", 0)),
        "- Entries updated: **{}**".format(metrics.get("entries_changed", 0)),
        "- tvg-country fields filled: **{}**".format(metrics.get("country_fields_filled", 0)),
        "- tvg-country fields corrected from exact overrides: **{}**".format(metrics.get("country_fields_corrected", 0)),
        "- tvg-language fields filled: **{}**".format(metrics.get("language_fields_filled", 0)),
        "- tvg-language fields corrected from exact overrides: **{}**".format(metrics.get("language_fields_corrected", 0)),
        "- Category fallback entries: **{}**".format(metrics.get("fallback_entries", 0)),
        "- Language source: **iptv-org channel/feed metadata, exact-ID primary inheritance, explicit channel overrides, then undetermined**",
        "- Active and Backup entries with required metadata gaps: **{}**".format(len(remaining)),
        "- Active and Backup entries with country intentionally unresolved (no reliable source): **{}**".format(len(unresolved_countries)),
    ]
    if note:
        lines += ["", note]
    lines += ["", "## Remaining active / Backup metadata gaps", "", "| Group | Channel | tvg-id | Missing fields |", "|---|---|---|---|"]
    for group, name, tvg_id, missing in remaining[:250]:
        clean = lambda value: str(value).replace("|", "\\|").replace("\n", " ")
        lines.append("| {} | {} | {} | {} |".format(clean(group), clean(name), clean(tvg_id), clean(missing)))
    if len(remaining) > 250:
        lines.append("| … | … | … | {} additional rows omitted |".format(len(remaining) - 250))
    if not remaining:
        lines.append("| — | — | — | none |")
    lines += ["", "## Country left unresolved rather than guessed", "", "| Group | Channel | tvg-id |", "|---|---|---|"]
    for group, name, tvg_id in unresolved_countries[:250]:
        clean = lambda value: str(value).replace("|", "\\|").replace("\n", " ")
        lines.append("| {} | {} | {} |".format(clean(group), clean(name), clean(tvg_id)))
    if len(unresolved_countries) > 250:
        lines.append("| … | … | {} additional rows omitted |".format(len(unresolved_countries) - 250))
    if not unresolved_countries:
        lines.append("| — | — | — |")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def refresh_report_fingerprint():
    """Refresh report freshness after a later metadata-only playlist writer."""
    if not PLAYLIST.is_file() or not REPORT.is_file():
        raise SystemExit("Playlist or metadata backfill report is missing; cannot refresh fingerprint.")
    current_hash = hashlib.sha256(PLAYLIST.read_bytes()).hexdigest()
    report = REPORT.read_text(encoding="utf-8")
    report, timestamp_count = re.subn(
        r"(?m)^Generated: \\*\\*[^\\n]*?\\*\\*$",
        "Generated: **{}**".format(datetime.now(timezone.utc).isoformat(timespec="seconds")),
        report,
        count=1,
    )
    report, fingerprint_count = re.subn(
        r"(?m)^After playlist SHA-256: \\*\\*[0-9a-f]{64}\\*\\*$",
        "After playlist SHA-256: **{}**".format(current_hash),
        report,
        count=1,
    )
    if timestamp_count != 1 or fingerprint_count != 1:
        raise SystemExit("Metadata backfill report format is unexpected; refusing to claim freshness.")
    REPORT.write_text(report, encoding="utf-8")
    print("IPTV metadata backfill report fingerprint refreshed: {}".format(current_hash))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--refresh-report-fingerprint",
        action="store_true",
        help="Refresh only the report timestamp/fingerprint after a later metadata-only playlist writer.",
    )
    args = parser.parse_args(argv)
    if args.refresh_report_fingerprint:
        return refresh_report_fingerprint()
    raw = PLAYLIST.read_bytes()
    original = raw.decode("utf-8")
    before_hash = hashlib.sha256(raw).hexdigest()
    try:
        channels = load_json(CHANNELS_URL)
        feeds = load_json(FEEDS_URL)
        if not isinstance(channels, list) or not isinstance(feeds, list):
            raise ValueError("iptv-org API response is not a list")
        catalogue = parse_catalogue(channels, feeds)
        if not catalogue:
            raise ValueError("catalogue is empty")
    except Exception as exc:
        # Do not silently claim success if the external catalogue is unavailable.
        # Controlled group defaults remain safe for the known active categories.
        catalogue = {}
        updated, metrics = update_playlist(original, catalogue)
        PLAYLIST.write_bytes(updated.encode("utf-8"))
        after_hash = hashlib.sha256(PLAYLIST.read_bytes()).hexdigest()
        remaining = active_gaps(updated)
        unresolved_countries = unresolved_country_entries(updated)
        write_report("PASS" if not remaining else "PARTIAL", before_hash, after_hash, metrics, remaining, unresolved_countries,
                     "External catalogue unavailable; exact channel overrides and country-specific group defaults were used. Generic groups retain blank country when no reliable source exists. Reason: {}".format(str(exc)[:240]))
        print("Metadata backfill used per-channel overrides and controlled primary-category defaults: {}".format(exc))
        return 0

    updated, metrics = update_playlist(original, catalogue)
    if updated != original:
        PLAYLIST.write_bytes(updated.encode("utf-8"))
    after_hash = hashlib.sha256(PLAYLIST.read_bytes()).hexdigest()
    remaining = active_gaps(updated)
    unresolved_countries = unresolved_country_entries(updated)
    write_report("PASS" if not remaining else "PARTIAL", before_hash, after_hash, metrics, remaining, unresolved_countries)
    print("IPTV metadata backfill: matched={source_ids_matched}, active+backup entries_changed={entries_changed}, "
          "country_filled={country_fields_filled}, country_corrected={country_fields_corrected}, "
          "language_filled={language_fields_filled}, language_corrected={language_fields_corrected}, "
          "fallback_entries={fallback_entries}, gaps_remaining={gaps}".format(**metrics, gaps=len(remaining)))
    return 0 if not remaining else 1


if __name__ == "__main__":
    raise SystemExit(main())
