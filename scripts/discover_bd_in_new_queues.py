# Owner-approved retry after discovery validator repair (2026-12-02).
#!/usr/bin/env python3
"""Discover qualified South Asian channel candidates into manual-review queues.

Bangladesh channels remain genre-unrestricted but require independent country
identity. India and Pakistan require both independent country identity and their
positive genre gate. Supplemental South Asia/language feeds expand the search pool but cannot
establish country. India/Pakistan candidates need a country-coded ID or matching
exact URL/name/country evidence on two independent source hosts. Bangladesh
candidates remain eligible across genres. Existing primary rows are preserved.
"""
# Owner-authorized policy-alignment retry marker (2026-11-19).
# [manual-new-channel-discovery] Fresh daily discovery trigger for 2026-11-20.

from __future__ import annotations
import json, os, re, time, unicodedata, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlparse
from zoneinfo import ZoneInfo

from country_verification import norm_name, id_country, ISO_CODES
from stream_url_identity import stream_url_key, stream_endpoint_family_key
from stream_credential_policy import classify_sensitive_stream_url
import discovery_state

PLAYLIST = Path("IPTV-Playlist.m3u")
REPORT = Path("reports/iptv-channel-discovery.md")
RETIRED_ENDPOINTS_FILE = Path("config/discovery-retired-endpoints.json")
BD_TZ = ZoneInfo("Asia/Dhaka")
RAW_LOGO_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
# The country feeds remain the primary evidence sources. Supplemental South
# Asia and language feeds widen the discovery pool; candidates from these feeds
# are accepted only when their own ID/country metadata independently resolves
# to BD, IN or PK. A feed label is never treated as proof of broadcast country.
SOURCES = (
    ("Bangladesh", "https://iptv-org.github.io/iptv/countries/bd.m3u"),
    ("India", "https://iptv-org.github.io/iptv/countries/in.m3u"),
    ("Pakistan", "https://iptv-org.github.io/iptv/countries/pk.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/regions/sas.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/ben.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/hin.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/urd.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/pan.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/tam.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/tel.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/mal.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/kan.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/guj.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/mar.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/ori.m3u"),
    ("South Asia", "https://iptv-org.github.io/iptv/languages/asm.m3u"),
    # Independent, separately maintained collections. These are candidate
    # discovery sources only; the same country/genre/denylist/probe gates apply.
    ("Bangladesh", "https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/bd.m3u"),
    ("India", "https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/in.m3u"),
    ("Pakistan", "https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/pk.m3u"),
    ("South Asia", "https://nexonic-technologies.github.io/nexonic-iptv/playlists/verified.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8"),
    ("India", "https://raw.githubusercontent.com/gnaidu05/iptv/main/playlists/india-active.m3u"),
    ("India", "https://raw.githubusercontent.com/gnaidu05/iptv/main/playlists/india.m3u"),
    # Canonical per-country stream indexes expose individual endpoints directly.
    # Keep these alongside the generated country playlists: their contents can
    # differ while every candidate still passes the same country/genre/probe gates.
    ("Bangladesh", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u"),
    ("India", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u"),
    ("Pakistan", "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/pk.m3u"),
    # Independent maintained India mirror; it is a candidate index, not proof
    # of availability. Strict genre, identity and live-stream checks still apply.
    ("India", "https://raw.githubusercontent.com/ttmttm/iptv_2026/master/streams/in.m3u"),
    # Additional independently maintained regional sources. Their labels are
    # deliberately South Asia: country is accepted only from a stable country-coded
    # channel ID or independent exact-stream corroboration.
    ("South Asia", "https://raw.githubusercontent.com/abusaeeidx/Mrgify-BDIX-IPTV/main/playlist.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/Rayyan98/my-curated-iptv/main/real_data/main_working.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/Rayyan98/my-curated-iptv/main/real_data/extended_working.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/SC-MX02/IPTV-BD/main/all_tv_playlist.m3u"),
    # Additional public collections maintained independently of iptv-org.
    # Provider-specific feeds can contribute new identities missed by country indexes.
    ("Bangladesh", "https://raw.githubusercontent.com/amazeyourself/m3u/main/akashgo.m3u"),
    ("India", "https://raw.githubusercontent.com/amazeyourself/m3u/main/ashokadigital.m3u"),
    ("India", "https://raw.githubusercontent.com/amazeyourself/m3u/main/ektv.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/Zaman-Topu/Ip-tv-Collection/main/FINAL_IPTV_ACTIVE.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/Zaman-Topu/Ip-tv-Collection/main/FINAL_IPTV_COMPLETE.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist.m3u"),
    ("India", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist-hindi.m3u"),
    ("India", "https://raw.githubusercontent.com/wizakorhd/iptv/main/playlist-english-india.m3u"),
    # Additional independently maintained feeds found in the December 2026
    # source review. These remain candidate indexes: all country, identity,
    # genre, denylist, URL and stream-verification rules still apply.
    ("South Asia", "https://raw.githubusercontent.com/time2shine/Rokon-IPTV/main/playlist.m3u"),
    ("Bangladesh", "https://raw.githubusercontent.com/Mrbotrx/BDXI_KB/main/playlists/Bangladesh.m3u8"),
    ("India", "https://raw.githubusercontent.com/Mrbotrx/BDXI_KB/main/playlists/India.m3u8"),
    ("South Asia", "https://raw.githubusercontent.com/Mrbotrx/BD-OTT-PLAYLIST/main/india/India_vip.m3u"),
    ("South Asia", "https://raw.githubusercontent.com/tunnabri-ops/BDIX-IPTV/main/bdix/playlist.m3u"),
    # Added 2027-01-02. Same gates as every other feed.
    ("Bangladesh", "https://raw.githubusercontent.com/ishtee/bangla-iptv/main/bangla-iptv-list.m3u"),
)
BAD_WORDS = {
    "vod", "catchup", "catch-up", "test", "demo", "proxy", "proxied",
    "cors", "webcam", "radio", "podcast", "event", "ppv", "timeshift",
}
# Legacy India exclusions are retained for the International playlist's distinct policy.
FORBIDDEN_CATEGORY_PATTERNS = {
    "news": re.compile(r"\b(?:news|headlines?|current affairs|newsroom|gnt)\b", re.IGNORECASE),
    "religious": re.compile(r"\b(?:religious|religion|darshana tv|angel|hosanna|devotional|bhakti|bhakthi|spiritual|worship|gospel|christian|christ|hindu|hinduism|sanatan|sikh|gurbani|gurubani|church|temple|sermons?|prayer|madani|iqra|huda|noor|deen|mta|qtv|islam|islamic|muslim|quran|quranic|koran|allah|muhammad|mohammed|hadith|sunnah|salafi|sufi|ramadan|mecca|makkah|madinah|medina|masjid|mosque|ummah|deen|fiqh|tafsir|azan|adhan|jumuah|hajj|umrah|kaaba|sharia|peace\s*tv)\b", re.IGNORECASE),
}
# Strict India-only exclusions for IPTV-Playlist.m3u. Bangladesh remains
# unrestricted; International does not opt into this additional policy.
IPTV_KNOWN_INDIAN_EDUCATION_NAMES = {
    "vyas channel", "shiksha tv", "gyandarshan", "gyandarshan hd",
    "dd gyan darshan", "kite victers", "victers", "swayam prabha",
}
IPTV_KNOWN_INDIAN_EDUCATION_IDS = {
    "vyaschannel.in", "shikshatv.in", "gyandarshan.in", "gyandarshanhd.in",
    "ddgyandarshan.in", "kitevicters.in", "victers.in", "swayamprabha.in",
}
IPTV_FORBIDDEN_CATEGORY_PATTERNS = {
    "news": re.compile(r"\b(?:news(?:\s*\d+)?|headlines?|current affairs|newsroom|bulletin|breaking news|gnt|aaj tak|india today|times now|republic(?:\s+(?:bharat|bangla))?|abp(?:\s+ananda)?|zee news|wion|tv\s*9)\b", re.I),
    "education": re.compile(r"\b(?:education(?:al)?|higher education|university|universities|college|school|e[ -]?learning|learning channel|academic|curriculum|lecture|classroom|courseware|shiksha|vidya|vyas channel|gyandarshan|gyan darshan|swayam|victers|diksha|e[ -]?vidya|educational television|vtu)\b", re.I),
    "business": re.compile(r"\b(?:business|finance|financial|stock market|share market|market news|economy|economic|corporate|investment|investing|trading|money|cnbc|zee business|ndtv profit|et now|moneycontrol|bloomberg)\b", re.I),
    "agriculture": re.compile(r"\b(?:farming|agriculture|agri|krishi|horticulture)\b", re.I),
    "knowledge": re.compile(r"\bknowledge\b", re.I),
}
IPTV_KNOWN_ISLAMIC_RELIGIOUS_IDS = {
    "ahlulbayttv.uk", "alistiqamatv.om", "alqamartv.ae", "alwafatarim.ye", "almahditv.us",
    "alzahratvturkic.sa", "amozhgarytv.iq", "duachannel.sa", "eslahtv.af",
    "channelwin.in", "deentv.uk", "emanchannel", "fgnchannel.in", "haditv1.pk", "haditvdua.pk", "hudatv.eg", "hydertv.ca",
    "ibntv.tz", "ibntvafrica.tz", "iplustv.in", "izzahtv.id", "iqrabangla.uk", "iqraatv",
    "madanichannelbangla.bd", "madanitv.sa", "medinalive.bd", "safeertv.uk",
    "muslimnetworktv.us", "noortv.uk", "takbeertv.uk", "tvone.uk", "velayattv.ir", "zainabiachannel.sa",
}
IPTV_ISLAMIC_MARKERS = re.compile(
    r"\b(?:islam|islamic|muslim|quran|quranic|koran|allah|muhammad|mohammed|"
    r"hadith|sunnah|salafi|sufi|ramadan|mecca|makkah|madinah|medina|masjid|"
    r"mosque|ummah|deen|fiqh|tafsir|azan|adhan|jumuah|hajj|umrah|kaaba|"
    r"sharia|peace\s*tv|madani|iqra|huda|noor|mta|qtv|karbala|najaf|ashura|"
    r"zainab|zainabia|hussain|imam|shia|sunni|ahlulbayt|deentv|eman|safeer|takbeer|velayat)\b", re.I
)
IPTV_NON_ISLAMIC_RELIGIOUS_MARKERS = re.compile(
    r"\b(?:christian|christ|church|gospel|bible|jesus|catholic|protestant|"
    r"evangelical|pastor|sermon|hindu|hinduism|sanatan|bhakti|krishna|ram|"
    r"shiva|hanuman|ganesh|krsna|jain|jainism|sikh|gurbani|gurubani|buddhist|"
    r"buddhism|buddha|aastha|sadhna|sanskar|jinvani|satsang|jagran|"
    r"disha|darshana|shekinah|calvary|santvani|sharnam|sai\s*tv|sarv\s*dharm\s*sangam|"
    r"amrit\s*gurbani|cbn(?:\s+tv)?|shri\s+shyam|bhagyam)\b", re.I
)
IPTV_DOCUMENTARY_MARKERS = re.compile(
    r"\b(?:documentar(?:y|ies)|wildlife|nature|history|science|discovery(?:\s+(?:channel|world|turbo))?|"
    r"national\s+geographic|nat\s*geo|animal\s+planet|history\s*tv)\b", re.I
)
DISCOVERY_EXTRA_CATEGORY_PATTERNS = {}

def discovery_baseline_text(original: str) -> str:
    """Return the immutable pre-insertion baseline text.

    The final line must end with a real newline. A literal backslash-n appended
    to the last URL changes that protected row's URL, so the probe reports a
    false "pre-existing block modified" blocker on an unchanged playlist.
    """
    return original.rstrip() + "\n"


def canonical_channel_name(value: str) -> str:
    # NFKD first so styled suffixes such as superscript "HD" are stripped too.
    value = unicodedata.normalize("NFKD", str(value or ""))
    value = re.sub(r"\([^)]*\)|\[[^]]*\]", " ", value)
    value = re.sub(r"\b(?:\d{3,4}p|uhd|fhd|hd|sd|4k|hdr)\b", " ", value, flags=re.IGNORECASE)
    value = unicodedata.normalize("NFKD", value).casefold()
    return re.sub(r"[^a-z0-9]+", " ", value).strip()

IPTV_KNOWN_INDIAN_CATEGORY_NAMES = {
    "news": {"r plus", "bhi channel", "tv 100", "tv 100 national"},
    "education": {"vtu"},
    "knowledge": {"dd kisan", "krishi darshan", "cvr health"},
    "religious": {"disha tv", "shekinah tv", "darshana tv"},
}
IPTV_KNOWN_INDIAN_CATEGORY_IDS = {
    "rplus.in": "news", "bhi.channel.in": "news", "tv100.in": "news", "tv100national.in": "news",
    "metrotv.in": "news",
    "vtu.in": "education", "dishatv.in": "religious", "shekinahtv.in": "religious", "darshanatv.in": "religious",
    "ddkisan.in": "knowledge", "krishidarshan.in": "knowledge", "cvrhealth.in": "knowledge",
    "ayushnextcommunicationnetwork.in": "knowledge",
    # Exact provider IDs verified as Indian news and non-Islamic religious TV.
    "apn.in": "news",
    "nijamtv.in": "religious",
}


def known_indian_forbidden_category(a: dict[str, str], name: str) -> str | None:
    """Resolve known Indian channels whose names alone do not reveal their genre."""
    names = {
        canonical_channel_name(value)
        for value in (name, a.get("tvg-name", ""))
        if str(value or "").strip()
    }
    ids = {
        str(a.get(key, "")).strip().casefold().split("@", 1)[0]
        for key in ("tvg-id", "channel-id") if a.get(key)
    }
    if names & IPTV_KNOWN_INDIAN_EDUCATION_NAMES or ids & IPTV_KNOWN_INDIAN_EDUCATION_IDS:
        return "education"
    for category, aliases in IPTV_KNOWN_INDIAN_CATEGORY_NAMES.items():
        if names & aliases:
            return category
    for channel_id in ids:
        category = IPTV_KNOWN_INDIAN_CATEGORY_IDS.get(channel_id)
        if category:
            return category
    return None


def explicit_foreign_country(
    a: dict[str, str], name: str = "", fallback: str | None = None
) -> str | None:
    """Reject corroborated foreign identities without over-trusting stale IDs.

    The BD/IN source feed is valid country evidence for diaspora and regional
    channels. A recognized .bd/.in ID is stronger still. Within a BD/IN feed,
    known Pakistan/Netherlands/Canada-only rows are rejected by country ID plus
    broadcaster identity; an isolated .ca/.us/.gb suffix is only a warning.
    Without a BD/IN source context, explicit foreign country metadata is a gate.
    """
    scope = str(fallback or a.get("x-discovery-source-country", "")).strip().casefold()
    if scope in {"bangladesh", "bd"}:
        scope = "BD"
    elif scope in {"india", "in"}:
        scope = "IN"
    elif scope in {"pakistan", "pk"}:
        scope = "PK"
    else:
        scope = scope.upper()
    id_countries = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    if {"BD", "IN", "PK"} & id_countries:
        return None
    identity = f"{name} {a.get('tvg-name', '')}".casefold()
    if scope in {"BD", "IN", "PK"}:
        if "PK" in id_countries and scope != "PK":
            return "PK"
        if "NL" in id_countries and re.search(r"\bbtl\s*tv\b", identity):
            return "NL"
        if "CA" in id_countries and re.search(r"\bqello\s*concerts?\b", identity):
            return "CA"
        return None
    declared = str(a.get("tvg-country", "")).strip().upper()
    if declared.casefold() in ISO_CODES and declared not in {"BD", "IN", "PK"}:
        return declared
    foreign = sorted(code for code in id_countries if code not in {"BD", "IN", "PK"})
    return foreign[0] if foreign else None


def is_indian_discovery_candidate(a: dict[str, str], name: str) -> bool:
    """Infer India from .in IDs first, then the BD/IN source feed and metadata.

    A .in ID activates Indian genre exclusions even when the row was found in
    the Bangladesh feed. Other regional suffixes alone do not override a BD/IN
    source feed because legitimate diaspora channels may use those suffixes.
    """
    id_countries = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    if "IN" in id_countries:
        return True
    if "BD" in id_countries:
        return False
    source_country = str(a.get("x-discovery-source-country", "")).strip().upper()
    if source_country in {"BD", "IN"}:
        return source_country == "IN"
    declared_country = str(a.get("tvg-country", "")).strip().upper()
    if declared_country in {"BD", "IN"}:
        return declared_country == "IN"
    if id_countries or declared_country.casefold() in ISO_CODES:
        return False
    return known_indian_forbidden_category(a, name) is not None

PERMANENTLY_BANNED_CHANNEL_NAMES = {
    canonical_channel_name(name) for name in (
        "E-Vidya 10",
        "E-Vidya 11",
        "E-Vidya 12",
        "E-Vidya 4",
        "E-Vidya 5",
        "E-Vidya 6",
        "E-Vidya 7",
        "E-Vidya 8",
        "E-Vidya 9",
        "Friends TV",
        "Friends TV KB",
        "HSTV",
        "BTV HD",
        "4 SiDES TV",
        "DD India",
        "Global Punjab",
        "Jan TV",
        "Kaumudy TV",
        "Nandighosha TV",
        "Odisha TV",
        "Raftaar Media",
        "Taaza TV",
        "Tamilan TV",
        "Tehzeeb TV",
        "NKR TV Kannada",
        "Ayush TV",
        "VCV",
        "KCL TV",
        "Jeevan TV",
        "Siri Kannada All Time",
        "Pankh",
        "Starnet",
        "Unique TV",
        "Subin TV",
        "TV BRICS English",
        "Mei Alai TV",
        "Makkal TV",
        "Madhimugam TV",
        "Bangla Jago TV",
        "DD Bharati",
        "Food Food",
        "XXTreme Jobs Hindi",
        "Power Turk",
        "Safari TV Tamil",
        "CVR Health",
        "Vokta TV",
        "Pulari TV",
        "NM Media Channel HD",
        "Zodiak TV",
        "77.Discovery Kids",
        "ANN News",
        "ARY News",
        "Sports Legends",
        "Nepal 1",
    )
}
# Stable base channel IDs (region/quality suffixes after "@" are ignored). This
# exact-ID denylist prevents renamed aliases and alternate feeds from returning.
# Explicit owner-approved International news exceptions. These exact IDs may
# remain in the International group despite the general non-Bangladeshi-news rule.
EXCEPTIONAL_INTERNATIONAL_NEWS_IDS = {
    "aljazeera.qa",
    "custom.bbcworld",
    "cnn.us",
    "dwnews.de",
}

PERMANENTLY_BANNED_CHANNEL_IDS = {
    "nepal1.in",
    "jaihindtv.in",
    "4sidestv.in",
    "ddindia.in",
    "globalpunjab.in",
    "jantv.in",
    "kaumudytv.in",
    "nandighoshatv.in",
    "odishatv.in",
    "raftaarmedia.in",
    "taazatv.in",
    "tamilantv.in",
    "tehzeebtv.in",
    "nkrtvkannada.in",
    "ayushtv.in",
    "vcv.in",
    "kcltv.in",
    "jeevantv.in",
    "sirikannadaalltime.in",
    "pankh.in",
    "starnet.in",
    "uniquetv.in",
    "subintv.in",
    "tvbricsenglish.in",
    "meialaitv.in",
    "makkaltv.in",
    "madhimugamtv.in",
    "banglajagotv.in",
    "ddbharati.in",
    "foodfood.in",
    "xxtremejobshindi.in",
    "powerturktv.tr",
    "cvrhealth.in",
    "voktatv.bd",
    "nmmediachannelhd.in",
    "zodiaktv.in",
}
# These identities appeared in discovery without sufficient channel-level country proof.
# Hold them out until source records carry a country-coded ID or independent exact-stream proof.
# This is discovery-only; existing owner-curated primary and Backup rows are untouched.
DISCOVERY_COUNTRY_REVIEW_HOLD_NAMES = {
    canonical_channel_name(name) for name in (
        "Steelbird Music",
        "Colors Bangla Cinema",
        "Amar Bangla",
        "News 21 Bangla",
        "Disney International HD",
        "EET TV",
    )
}

# A programme title is not a standalone linear TV channel. Keep this exact
# denylist narrow so incomplete optional metadata alone never blocks a channel.
NON_CHANNEL_PROGRAM_NAMES = {canonical_channel_name("Gopal Bhar")}

FORBIDDEN_WORDS = {"news"}
FORBIDDEN_BRANDS = re.compile(
    r"\b(?:"
    r"network\s*10|saam\s*tv|total\s*tv(?:\s*haryana)?|calvary\s*tv|santvani(?:\s+channel)?|sharnam\s*tv|sharanam\s*tv|aad(?:i|ee)nath|aaseervatham|aastha|sadhna|sanskar|jinvani|satsang|jagran|"
    r"bhagwat|aradhana|prarthana|divya|shubh\s*tv|aagaaz\s+times|"
    r"aaj\s+ki\s+khabar|abp(?:\s+(?:ananda|asmita|ganga|majha|news))?|"
    r"abn\s+andhra\s+jyoti|aaj\s+tak|times\s+now|india\s+today|news18|"
    r"ndtv\s+profit|ndtv\s+24x7|republic(?:\s+bharat|\s+tv)?|news\s+nation|"
    r"sudarshan\s+news|tv9(?:\s+\w+)?|zee\s+news|"
    r"cnbc(?:\s+awaaz|\s+bajar|\s+tv18(?:\s+prime)?)?|dd\s+news|"
    r"et\s+now|mirror\s+now|bharat\s+samachar|pratidin\s+time|amrit\s+gurbani|"
    r"sansad\s+tv(?:\s+[12])?|zee\s+business|"
    
    r""
    r""
    r"sai\s+tv|darshana\s+tv|sarv\s+dharm\s+sangam"
    r")\b",
    re.IGNORECASE,
)
BAD_HOSTS = ("proxy", "proxied", "cors", "localhost", "workers.dev", "worker.dev", "pages.dev")
# Expiry timestamps are not authentication failures by themselves. Keep rejecting
# credentials/signatures; preserve ordinary expires/e query parameters unchanged.
BAD_QUERY_KEYS = {"token", "auth", "authorization", "hdnts", "sig", "signature", "session", "jwt", "ticket", "key", "edge-cache-token", "hdnea", "hmac", "wmsauthsign"}
QUALITY = {"uhd", "fhd", "hd", "sd", "4k", "1080p", "720p", "576p", "480p", "360p", "240p"}
COUNTRY_CODE = {"Bangladesh": "bd", "India": "in", "Pakistan": "pk"}
# Country-group threshold used by discovery-policy validation. A new country group
# must not be created from fewer than five legitimate primary identities.
COUNTRY_THRESHOLD = 5
OTHER_PLAYLISTS = (Path("International-Playlist.m3u"),)
BAD_RE = re.compile(r"(?<![^\W_])(?:" + "|".join(re.escape(w) for w in sorted(BAD_WORDS)) + r")(?![^\W_])")
ID_CC_RE = re.compile(r"\.([a-z]{2})(?:@|$)")
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


# Account credentials embedded in the path (Xtream-style), with or without a
# ".ts"/".m3u8" suffix. The shared policy only covers the "/live/…​.ts" form.
ACCOUNT_PATH_RE = re.compile(r"(?:/live/[^/]+/[^/]+/\d+(?:\.(?:ts|m3u8))?|^/[^/]+/[^/]+/\d+)$", re.I)
FETCH_ATTEMPTS = 3
MAX_NEW_CHANNELS = 200
MAX_NEW_BACKUPS = 800
MAX_ALTERNATES_PER_NEW_CHANNEL = 5
GENRE_PRIMARY_GROUPS = {"indian movies": "Movies", "indian music": "Music", "indian entertainment": "Entertainment"}


GENERIC_NAMES = {"", "tv", "live", "live tv", "channel", "stream"}
INDIAN_LIFESTYLE_NAMES = {"tlc"}


def country_evidence(a) -> str:
    """How the country of an accepted candidate was established."""
    if any(id_country(a.get(k, "")) for k in ("tvg-id", "channel-id")):
        return "high, country-coded ID"
    return "medium, corroborated by streams or a curated channel"


def has_account_credentials(url: str) -> bool:
    p = urlparse(url)
    query = {k.casefold(): v for k, v in parse_qsl(p.query)}
    # A device MAC logs in to a portal account; "e" (expiry epoch) plus "s" is a signed link.
    return bool(classify_sensitive_stream_url(url) == "xtream-credential-path"
                or ACCOUNT_PATH_RE.search(p.path)
                or query.keys() & {"mac", "devicemac"}
                or ("s" in query and re.fullmatch(r"\d{10}", query.get("e", ""))))


def primary_identity_index(entries) -> dict[str, tuple[str, str]]:
    """Name key -> (country, group) for owner-curated primaries with an unambiguous country."""
    found: dict[str, set[tuple[str, str]]] = {}
    for a, name, _ in entries:
        group = (a.get("group-title") or "").strip().casefold()
        if group in {"review", "backup", "backups", "new channels", "new backup", "new backups", "not playing", "adult", "test"}:
            continue
        country = channel_country(a)
        for key in channel_identity_keys(a, name):
            if key.startswith("name:"):
                found.setdefault(key, set()).add((country or "?", group))
    return {
        key: sorted(values)[0] for key, values in found.items()
        if len({c for c, _ in values}) == 1 and next(iter(values))[0] in {"BD", "IN", "PK"}
    }


def with_primary_corroboration(feed_country: str, a: dict[str, str], name: str, primaries) -> dict[str, str]:
    """Let an exact-name alternate of a curated primary inherit its country.

    Needs two signals: the exact normalized name of a primary, plus the feed or
    the record claiming that same country. Any conflicting claim blocks it.
    Such a record can only become a New Backups row, never a New Channels row.
    """
    keys = [k for k in channel_identity_keys(a, name) if k.startswith("name:")]
    match = next((primaries[k] for k in keys if k in primaries), None)
    if not match or a.get(URL_CORROBORATED_COUNTRY_KEY):
        return a
    country, group = match
    claims = _own_country_claims(a)
    if claims - {country} or not (claims or COUNTRY_CODE.get(feed_country, "").upper() == country):
        return a
    record = dict(a)
    record[URL_CORROBORATED_COUNTRY_KEY] = country
    if country == "IN" and group in GENRE_PRIMARY_GROUPS:
        record.setdefault("tvg-genre", GENRE_PRIMARY_GROUPS[group])
    return record


def attrs(line: str) -> dict[str, str]:
    return dict(ATTR_RE.findall(line))


def split_extinf(line: str) -> tuple[str, str]:
    quoted = False
    for i, ch in enumerate(line):
        if ch == '"':
            quoted = not quoted
        elif ch == ',' and not quoted:
            return line[:i], line[i + 1:]
    return line, ""


def norm(value: str) -> str:
    return norm_name(value)


def base_id(value: str) -> str:
    return (value or "").strip().casefold().split("@", 1)[0]


def channel_identity_keys(a: dict[str, str], name: str) -> set[str]:
    """Stable name/ID keys that ignore quality and regional display qualifiers."""
    clean = re.sub(r"\([^)]*\)|\[[^]]*\]", " ", str(name or ""))
    clean = re.sub(r"\b(?:\d{3,4}p|uhd|fhd|hd|sd|4k|hdr)\b", " ", clean, flags=re.I)
    clean = re.sub(r"\b(?:india|indian|bangladesh|pakistan|pakistani)\s*$", "", clean, flags=re.I)
    # Preserve a meaningful plus suffix in brand/channel names (e.g. Movies Now+).
    clean = clean.replace("+", " plus ")
    normalized = norm_name(clean)
    # Owner-confirmed same-feed aliases must share a channel identity so a
    # source changing its URL/hostname cannot reintroduce the duplicate.
    same_feed_aliases = {
        "bollywoodold": "bollywoodoldhindimovieclassic24",
        "hindimovieclassic24": "bollywoodoldhindimovieclassic24",
    }
    normalized = same_feed_aliases.get(normalized, normalized)
    keys = {"name:" + normalized} if normalized else set()
    for field in ("tvg-id", "channel-id"):
        channel_id = base_id(a.get(field, ""))
        if channel_id:
            keys.add("id:" + channel_id)
    return keys

def identity_id_conflicts(candidate_keys: set[str], known_keys: set[str]) -> bool:
    """Do not treat a different display identity sharing only an ID as a backup."""
    shared = candidate_keys & known_keys
    return (
        any(key.startswith("id:") for key in shared)
        and not any(key.startswith("name:") for key in shared)
    )


def parse(text: str):
    lines = text.replace("\r", "").splitlines()
    out = []
    for i, line in enumerate(lines):
        if not line.startswith("#EXTINF:"):
            continue
        j = i + 1
        player_options = []
        while j < len(lines):
            candidate = lines[j].strip()
            if candidate.startswith("#EXTVLCOPT:"):
                # Preserve only playback headers that are safe and commonly
                # required by public HLS origins. Never import cookies, keys,
                # arbitrary player directives, or DRM/Kodi properties.
                option = candidate[len("#EXTVLCOPT:"):]
                key, separator, value = option.partition("=")
                key = key.strip().casefold()
                value = value.strip()
                if separator and key in {"http-referrer", "http-origin", "http-user-agent"} and value:
                    if key in {"http-referrer", "http-origin"}:
                        parsed = urlparse(value)
                        valid = parsed.scheme in {"http", "https"} and bool(parsed.netloc)
                    else:
                        valid = len(value) <= 512 and not any(ord(ch) < 32 for ch in value)
                    if valid and not any(item.split("=", 1)[0].casefold() == key for item in player_options):
                        player_options.append(f"#EXTVLCOPT:{key}={value}")
                j += 1
                continue
            if not candidate or (candidate.startswith("#") and not candidate.startswith("#EXTINF:")):
                j += 1
                continue
            break
        if j >= len(lines) or not lines[j].strip().lower().startswith(("http://", "https://")):
            continue
        a = attrs(line)
        if player_options:
            a["_discovery-player-options"] = player_options
        _, display = split_extinf(line)
        name = (a.get("tvg-name") or display).strip()
        out.append((a, name, lines[j].strip()))
    return out


def channel_country(a: dict[str, str], fallback: str | None = None) -> str | None:
    """Resolve a channel's country from channel-level identity metadata only.

    Order of evidence, per docs/PLAYLIST-AUTOMATION-POLICY.md:
    1. A channel ID country suffix (``name.bd@SD``). Two different suffixes are
       ambiguous and resolve to None.
    2. Otherwise the channel's own ``tvg-country``.
    A conflicting ``tvg-country`` next to an ID suffix is stale metadata; the
    ID wins and the conflict is still visible to ``evaluate``.

    A source feed's label (``x-discovery-source-country``, or the ``fallback``
    argument carried from the feed) is never proof of a channel's country: an
    aggregator's "India" feed carries Pakistani, Bangladeshi and foreign
    channels. The label is ignored entirely.
    """
    del fallback  # feed-level labels are deliberately ignored
    id_countries = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    if len(id_countries) > 1:
        return None  # ambiguous: the channel's own IDs disagree
    if id_countries:
        (resolved,) = id_countries
        return resolved
    declared = str(a.get("tvg-country", "") or "").strip().upper()
    if re.fullmatch(r"[A-Z]{2}", declared):
        return declared
    # Stream-level corroboration is consulted only when the record makes no
    # channel-level country claim of its own; see with_url_corroboration().
    corroborated = str(a.get(URL_CORROBORATED_COUNTRY_KEY, "") or "").strip().upper()
    if re.fullmatch(r"[A-Z]{2}", corroborated):
        return corroborated
    return None


# Internal key set only by with_url_corroboration(). Source playlists cannot
# supply it: the helper strips any value found in a source record first.
URL_CORROBORATED_COUNTRY_KEY = "_url-corroborated-country"


def _own_country_claims(a: dict[str, str]) -> set[str]:
    """Every channel-level country claim the record carries itself (IDs and tvg-country)."""
    claims = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    declared = str(a.get("tvg-country", "") or "").strip().upper()
    if re.fullmatch(r"[A-Z]{2}", declared):
        claims.add(declared)
    return claims


def url_identity_index(entries) -> dict[str, dict[str, set[str]]]:
    """Index exact URL/name/country matches and distinct independent source hosts."""
    index: dict[str, dict[str, set[str]]] = {}
    for item in entries:
        a, name, url = item[:3]
        source = item[3] if len(item) > 3 else ""
        key = stream_url_key(url)
        if not key:
            continue
        claims = _own_country_claims(a)
        if not claims:
            continue
        entry = index.setdefault(key, {"countries": set(), "names": set(), "sources": set(), "id_countries": set()})
        if len(claims) > 1:
            entry["countries"].add("CONFLICT")
        else:
            country = next(iter(claims))
            entry["countries"].add(country)
            id_claims = {
                code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
                if (code := id_country(value))
            }
            entry["id_countries"].update(id_claims)
            host = urlparse(source).netloc.casefold()
            if host:
                entry["sources"].add(f"{country}:{host}")
        entry["names"].add(norm(name))
    return index


def with_url_corroboration(a: dict[str, str], name: str, url: str, index) -> dict[str, str]:
    """Attach independent country evidence for an exact stream/name match."""
    record = {k: v for k, v in a.items() if k != URL_CORROBORATED_COUNTRY_KEY}
    entry = index.get(stream_url_key(url))
    if not entry:
        return record
    countries = entry["countries"]
    if len(countries) != 1 or "CONFLICT" in countries or norm(name) not in entry["names"]:
        return record
    country = next(iter(countries))
    hosts = {x.split(":", 1)[1] for x in entry["sources"] if x.startswith(country + ":")}
    if country in entry.get("id_countries", set()) or len(hosts) >= 2:
        own_claims = _own_country_claims(record)
        if not own_claims or own_claims == {country}:
            record[URL_CORROBORATED_COUNTRY_KEY] = country
    return record
def is_exceptional_international_news(a: dict[str, str]) -> bool:
    ids = {base_id(a.get(k, "")) for k in ("tvg-id", "channel-id") if a.get(k)}
    return bool(ids & EXCEPTIONAL_INTERNATIONAL_NEWS_IDS)


def is_religious_context(a: dict[str, str], name: str) -> bool:
    genre_fields = ("group-title", "tvg-content", "tvg-genre", "tvg-category", "tvg-categories", "category", "categories")
    genre_text = " ".join(str(a.get(k, "")) for k in genre_fields)
    identity_text = " ".join((name, a.get("tvg-name", ""), a.get("tvg-id", ""), a.get("channel-id", ""), a.get("tvg-description", ""), a.get("description", "")))
    return bool(
        re.search(r"\b(?:religious|religion|devotional|spiritual|worship|faith|prayer|sermon)\b", genre_text, re.I)
        or IPTV_ISLAMIC_MARKERS.search(identity_text)
        or IPTV_NON_ISLAMIC_RELIGIOUS_MARKERS.search(identity_text)
    )


def is_islamic_religious_channel(a: dict[str, str], name: str) -> bool:
    ids = {base_id(a.get(k, "")) for k in ("tvg-id", "channel-id") if a.get(k)}
    if ids & IPTV_KNOWN_ISLAMIC_RELIGIOUS_IDS:
        return True
    values = " ".join([name] + [str(a.get(k, "")) for k in (
        "tvg-name", "tvg-id", "channel-id", "tvg-description", "description",
        "tvg-content", "tvg-genre", "tvg-category", "group-title",
    )])
    return bool(IPTV_ISLAMIC_MARKERS.search(values) and not IPTV_NON_ISLAMIC_RELIGIOUS_MARKERS.search(values))


def prohibited_channel(
    a: dict[str, str],
    name: str,
    country: str | None = None,
    *,
    discovery: bool = False,
    iptv_discovery: bool = False,
) -> str | None:
    """Apply permanent exclusions and the current owner-approved IPTV policy."""
    ids = {
        (value or "").strip().casefold().split("@", 1)[0]
        for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (value or "").strip()
    }
    if ids & PERMANENTLY_BANNED_CHANNEL_IDS:
        return "permanently banned channel"
    for candidate in (name, a.get("tvg-name", "")):
        if canonical_channel_name(candidate) in PERMANENTLY_BANNED_CHANNEL_NAMES:
            return "permanently banned channel"
    if ids & EXCEPTIONAL_INTERNATIONAL_NEWS_IDS:
        if iptv_discovery:
            return "exceptional international news channel is excluded from automatic discovery"
        return None

    if iptv_discovery:
        foreign_country = explicit_foreign_country(a, name, country)
        if foreign_country:
            return f"channel country {foreign_country} is outside Bangladesh/India/Pakistan"
        source_country = str(a.get("x-discovery-source-country", "")).strip().upper()
        if country is None and source_country in {"BD", "IN", "PK"}:
            country = source_country

    resolved_country = channel_country(a, country)
    if iptv_discovery:
        # Bangladesh is eligible across genres, but religious channels must be
        # positively Islamic (docs/PLAYLIST-AUTOMATION-POLICY.md). India and
        # Pakistan also reject religious channels outside the Movies/Music/
        # Entertainment allowlist, so the same confirmation gate applies there.
        if resolved_country in {"BD", "IN", "PK"} and is_religious_context(a, name):
            identity_text = " ".join((name, a.get("tvg-name", ""), a.get("tvg-id", ""), a.get("channel-id", ""), a.get("tvg-description", ""), a.get("description", "")))
            if IPTV_NON_ISLAMIC_RELIGIOUS_MARKERS.search(identity_text):
                return "non-Islamic religious channel is prohibited"
            if not is_islamic_religious_channel(a, name):
                return "religious channel is not confirmed Islamic"

        if resolved_country in {None, "IN"} and is_indian_discovery_candidate(a, name):
            known_category = known_indian_forbidden_category(a, name)
            if known_category:
                return f"Indian {known_category} channel is prohibited"
        if resolved_country == "IN" and re.search(r"\bmh\s*(?:1|one)\s*prime\b|\bmh1prime\b", name, re.IGNORECASE):
            return "known Indian prohibited MH One Prime channel is prohibited"
        if resolved_country not in {"IN", "PK"}:
            return None

        metadata_keys = (
            "tvg-id", "channel-id", "tvg-name", "tvg-description", "description",
            "tvg-content", "tvg-genre", "tvg-category", "tvg-categories",
            "genre", "genres", "category", "categories", "group-title",
            "tvg-network", "network", "provider",
        )
        values = " ".join([name] + [str(a.get(key, "")) for key in metadata_keys])
        expanded_values = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", values)
        for category, pattern in IPTV_FORBIDDEN_CATEGORY_PATTERNS.items():
            if pattern.search(expanded_values):
                if category in {"knowledge", "agriculture"} and IPTV_DOCUMENTARY_MARKERS.search(expanded_values):
                    continue
                return f"{'Indian' if resolved_country == 'IN' else 'Pakistani'} {category} channel is prohibited"
        known_category = known_indian_forbidden_category(a, name)
        if known_category:
            return f"Indian {known_category} channel is prohibited"
    else:
        group = a.get("group-title", "").strip()
        values = " ".join((name, a.get("tvg-name", ""), a.get("tvg-id", ""), a.get("channel-id", "")))
        if resolved_country not in {"IN", "PK"}:
            return None
        for category, pattern in FORBIDDEN_CATEGORY_PATTERNS.items():
            if pattern.search(group) or pattern.search(values):
                return f"{'Indian' if resolved_country == 'IN' else 'Pakistani'} {category} channel is prohibited"
        if discovery:
            for category, pattern in DISCOVERY_EXTRA_CATEGORY_PATTERNS.items():
                if pattern.search(group) or pattern.search(values):
                    return f"{'Indian' if resolved_country == 'IN' else 'Pakistani'} {category} channel is prohibited"

    if resolved_country in {"IN", "PK"}:
        values = " ".join((name, a.get("tvg-name", ""), a.get("tvg-id", ""), a.get("channel-id", "")))
        if FORBIDDEN_BRANDS.search(values):
            return "known Indian prohibited brand/category is prohibited"
        for word in FORBIDDEN_WORDS:
            if re.search(r"(?<![\w])" + re.escape(word) + r"(?![\w])", values, re.UNICODE):
                return f"Indian {word} channel is prohibited"
    return None

def iptv_discovery_genre(a: dict[str, str], name: str, country: str | None = None) -> tuple[str | None, str]:
    """Strict positive genre gate: India/Pakistan allow Movies, Music, Entertainment only."""
    fields = (
        "tvg-content", "tvg-genre", "tvg-category", "tvg-categories", "genre",
        "genres", "category", "categories", "group-title", "tvg-description",
        "description", "tvg-name", "tvg-network",
    )
    values = " ".join([name] + [str(a.get(k, "")) for k in fields])
    expanded = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", values)
    if is_exceptional_international_news(a):
        return "International", ""
    if IPTV_FORBIDDEN_CATEGORY_PATTERNS["news"].search(expanded):
        return None, "news is not eligible outside the four owner-approved International exceptions"
    if is_religious_context(a, name):
        return None, "religious channels are not eligible for India/Pakistan discovery"
    if re.search(r"\b(?:sports?|cricket|football|soccer|tennis|kabaddi|wrestling|motorsport|eurosport|formula\s*1|basketball|volleyball|hockey|badminton|rugby|golf|boxing|mma|pickleball|racing|beinsports?)\b", expanded, re.I):
        return None, "sports channels are not eligible for India/Pakistan discovery"
    if re.search(r"\b(?:kids?|children|childrens|cartoon|animation|animated|junior|nick\s*jr|nickelodeon|disney\s*(?:junior|channel)|baby\s*tv|pogo|hungama|sonic|discovery\s*kids|green\s*gold|sony\s*yay|doraemon)\b", expanded, re.I):
        return None, "kids channels are not eligible for India/Pakistan discovery"
    if IPTV_DOCUMENTARY_MARKERS.search(expanded) or re.search(r"\bknowledge\b", expanded, re.I):
        return None, "documentary/knowledge channels are not eligible for India/Pakistan discovery"
    if re.search(r"\b(?:education|educational|business|finance|financial|farming|agriculture|agri|krishi|horticulture|lifestyle|fashion|adult|xxx|porn|erotic)\b", expanded, re.I):
        return None, "channel genre is outside the permitted Movies, Music and Entertainment categories"
    matches = []
    if re.search(r"\b(?:movie|movies|film|films|cinema)\b", expanded, re.I):
        matches.append("Movies")
    if re.search(r"\b(?:music|musical|songs?|concerts?|music video)\b", expanded, re.I):
        matches.append("Music")
    if re.search(r"\b(?:entertainment|general entertainment|drama|serials?|soap opera|variety)\b", expanded, re.I):
        matches.append("Entertainment")
    if len(matches) == 1:
        return matches[0], ""
    if len(matches) > 1:
        return None, "channel has mixed or ambiguous genre signals"
    return None, "genre is not positively verified as Movies, Music or Entertainment"

def evaluate(country: str, a: dict[str, str], name: str, url: str, reference=None, *, strict_country_provenance: bool = False):
    """Evaluate country-feed or supplemental South Asian candidates under owner rules."""
    if country not in COUNTRY_CODE and country != "South Asia":
        return None, "unknown source feed"
    if canonical_channel_name(name) in DISCOVERY_COUNTRY_REVIEW_HOLD_NAMES:
        return None, "held from automatic discovery until country identity is independently verified"
    # Supplemental region/language feeds are discovery indexes only. Their labels
    # and tvg-country metadata may supply a provisional policy context, but
    # strict discovery acceptance still requires a country-coded ID or exact
    # stream/name/country corroboration from two independent source hosts.
    if country in COUNTRY_CODE:
        fallback_country = country
    else:
        # Use explicit BD/IN/PK metadata only as a provisional policy context;
        # strict_country_provenance below decides whether proof is sufficient.
        fallback_country = channel_country(a, None)
        if fallback_country not in {"BD", "IN", "PK"}:
            fallback_country = None
    forbidden = prohibited_channel(a, name, fallback_country, discovery=True, iptv_discovery=True)
    if forbidden:
        return None, forbidden

    resolved_country = channel_country(a, fallback_country)
    if canonical_channel_name(name) in GENERIC_NAMES:
        return None, "name does not identify a channel"
    if resolved_country == "IN" and canonical_channel_name(name) in INDIAN_LIFESTYLE_NAMES:
        return None, "Indian lifestyle channel is prohibited"
    # Diaspora status, South Asian language, Fashion and feed labels never
    # override country eligibility. Only channel-level country evidence counts.
    international_news = is_exceptional_international_news(a)
    if resolved_country not in {"BD", "IN", "PK"}:
        return None, "country is unknown, conflicting, or outside Bangladesh/India/Pakistan"

    # Bare tvg-country claims are vulnerable to mislabelled public aggregators.
    # Require a country-coded channel ID or the exact URL/name/country on two
    # distinct source hosts. Feed labels never count as country evidence.
    id_country_claims = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    corroborated_country = str(a.get(URL_CORROBORATED_COUNTRY_KEY, "")).upper()
    if strict_country_provenance and resolved_country not in id_country_claims and corroborated_country != resolved_country:
        return None, f"{resolved_country} country claim is not independently corroborated by a country-coded ID or matching streams on two source hosts"

    explicit_id_countries = {
        code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if (code := id_country(value))
    }
    declared_country = str(a.get("tvg-country", "")).strip().upper()
    id_confirms_resolved_country = resolved_country in explicit_id_countries
    if re.fullmatch(r"[A-Z]{2}", declared_country) and declared_country != resolved_country:
        # A channel ID that agrees with the resolved country takes precedence
        # over stale tvg-country metadata; any other conflict is rejected.
        if not id_confirms_resolved_country:
            return None, f"country metadata conflict: declared {declared_country}, resolved {resolved_country}"
    if explicit_id_countries - {resolved_country}:
        return None, "channel ID country conflicts with the resolved country"

    if resolved_country in {"IN", "PK"} or international_news:
        genre, genre_reason = iptv_discovery_genre(a, name, resolved_country)
        if not genre:
            return None, genre_reason

    if has_account_credentials(url):
        return None, "account credentials in stream path"
    if resolved_country in {"IN", "PK"} and "news" in url.casefold():
        return None, f"{'Indian' if resolved_country == 'IN' else 'Pakistani'} news channel is prohibited (stream address)"

    p = urlparse(url)
    if p.scheme not in {"http", "https"} or not p.netloc or p.fragment:
        return None, "invalid stream URL"
    bad_name = re.sub(r"\btest\b", " ", name, flags=re.IGNORECASE) if re.search(
        r"\btest\s+cricket\b", name, re.IGNORECASE
    ) else name
    if BAD_RE.search(" ".join((bad_name, a.get("tvg-id", ""), a.get("group-title", ""))).casefold()):
        return None, "bad word (vod/test/proxy/...)"
    if any(x in p.netloc.casefold() for x in BAD_HOSTS):
        return None, "proxy/worker host"
    if any(key.casefold() in BAD_QUERY_KEYS for key, _ in parse_qsl(p.query, keep_blank_values=True)):
        return None, "tokenized URL"
    if not (p.path.casefold().endswith((".m3u8", ".m3u", ".ts")) and "vod" not in p.path.casefold() and "catchup" not in p.path.casefold()):
        return None, "unsupported stream path"
    return dict(a), ""

def acceptable(country: str, a: dict[str, str], name: str, url: str, reference=None) -> bool:
    return evaluate(country, a, name, url, reference)[0] is not None


DISCOVERY_QUEUE_LOGOS = {
    "abzydhakad.in": "abzy-dhakad-7dca30448c8821ab3ced.png",
    "cinejomjomat.in": "cine-jomjomat.png",
    "filamchibhojpuri.in": "filamchi-bhojpuri.png",
    "zeebiskope.in": "zee-biskope.png",
    "zeetamil.in": "zee-tamil.png",
    "srktv.in": "srk-tv-f30ff7145477e90b31d8.png",
    "steelbirdmusic.in": "steelbird-music.png",
    "tlc.in": "tlc-india.png",
}

def normalize_queue_logo(extinf_line: str, logo_root: Path = Path("logos")) -> str:
    """Keep only verified local artwork and use exact channel-ID fallbacks."""
    root = Path(logo_root).resolve()
    match = re.search(r'\btvg-logo="([^"]*)"', extinf_line)
    local_logo = None
    if match:
        logo = match.group(1).strip()
        if logo.startswith("logos/"):
            relative = logo[len("logos/"):]
        elif logo.startswith(RAW_LOGO_BASE):
            relative = unquote(logo[len(RAW_LOGO_BASE):].split("?", 1)[0].split("#", 1)[0])
        else:
            relative = ""
        rel_path = Path(relative) if relative else None
        if rel_path and not rel_path.is_absolute() and ".." not in rel_path.parts:
            target = (root / rel_path).resolve()
            if root in target.parents and target.is_file():
                local_logo = "logos/" + rel_path.as_posix()
        if local_logo:
            return re.sub(
                r'\btvg-logo="[^"]*"',
                lambda _: f'tvg-logo="{local_logo}"',
                extinf_line,
                count=1,
            )
        # Remove an untrusted, remote, empty or broken logo before exact-ID fallback.
        extinf_line = re.sub(r'\s+tvg-logo="[^"]*"', "", extinf_line, count=1)

    a = attrs(extinf_line)
    identity = base_id(a.get("tvg-id") or a.get("channel-id") or "")
    fallback_name = DISCOVERY_QUEUE_LOGOS.get(identity)
    if not fallback_name:
        return extinf_line
    fallback = Path(fallback_name)
    target = (root / fallback).resolve()
    if fallback.is_absolute() or ".." in fallback.parts or root not in target.parents or not target.is_file():
        return extinf_line
    head, display = split_extinf(extinf_line)
    head = head.rstrip() + f' tvg-logo="logos/{fallback.as_posix()}"'
    return head + "," + display

QUEUE_RESOLUTION_RE = re.compile(r"\s*\(\s*\d{3,4}[pi]\s*\)", re.I)
QUEUE_DISPLAY_GROUPS = {"new channels", "new backup", "new backups"}


def normalize_queue_display_name(extinf_line: str) -> str:
    """Remove technical resolution labels from discovery-queue names only."""
    head, display = split_extinf(extinf_line)
    group = (attrs(head).get("group-title") or "").strip().casefold()
    if group not in QUEUE_DISPLAY_GROUPS:
        return extinf_line

    def clean(value: str) -> str:
        return re.sub(r"\s{2,}", " ", QUEUE_RESOLUTION_RE.sub("", str(value or ""))).strip()

    display = clean(display)
    match = re.search(r'\btvg-name="([^"]*)"', head)
    if match:
        tvg_name = clean(match.group(1))
        head = re.sub(
            r'\btvg-name="[^"]*"',
            lambda _: f'tvg-name="{tvg_name}"',
            head,
            count=1,
        )
    return head + "," + display

def set_group_title(extinf_line: str, group: str) -> str:
    return re.sub(
        r'\bgroup-title="[^"]*"',
        lambda _: f'group-title="{group}"',
        extinf_line,
        count=1,
    )


def normalize_existing_queue_roles(text: str) -> tuple[str, list[str], list[str], list[str]]:
    """Keep New Channels genuinely new and New Backups tied to represented channels."""
    lines = text.replace("\r", "").splitlines()
    first = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), len(lines))
    prefix = lines[:first]
    blocks = []
    if first < len(lines):
        start = first
        for i in range(first + 1, len(lines)):
            if lines[i].startswith("#EXTINF:"):
                blocks.append(lines[start:i])
                start = i
        blocks.append(lines[start:])

    queue_groups = {"new channels", "new backup", "new backups"}
    primary_keys, primary_urls = set(), set()
    details = []
    for block in blocks:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        if not info:
            details.append((block, {}, "", "", "", set()))
            continue
        a = attrs(info)
        _, display = split_extinf(info)
        name = (a.get("tvg-name") or display).strip()
        group = (a.get("group-title") or "").strip()
        url = next((line.strip() for line in block if line.strip().lower().startswith(("http://", "https://"))), "")
        keys = channel_identity_keys(a, name)
        details.append((block, a, name, group, url, keys))
        if group.casefold() not in queue_groups | {"backup", "backups", "review", "not playing", "adult", "test"}:
            primary_keys.update(keys)
            if url:
                primary_urls.add(stream_url_key(url))

    kept, moved_to_channels, moved_to_backups, removed_duplicates = [], [], [], []
    kept_new_channel_keys = set()
    for block, a, name, group, url, keys in details:
        group_key = group.casefold()
        if group_key == "new channels":
            if keys & primary_keys:
                if url and stream_url_key(url) in primary_urls:
                    removed_duplicates.append(name)
                    continue
                block[0] = set_group_title(block[0], "New Backups")
                moved_to_backups.append(name)
            else:
                if keys & kept_new_channel_keys:
                    removed_duplicates.append(name)
                    continue
                kept_new_channel_keys.update(keys)
        elif group_key in {"new backup", "new backups"}:
            if keys & primary_keys:
                if url and stream_url_key(url) in primary_urls:
                    removed_duplicates.append(name)
                    continue
                block[0] = set_group_title(block[0], "New Backups")
            else:
                if keys & kept_new_channel_keys:
                    removed_duplicates.append(name)
                    continue
                block[0] = set_group_title(block[0], "New Channels")
                moved_to_channels.append(name)
                kept_new_channel_keys.update(keys)
        # Apply queue-only display cleanup after original names were used for
        # identity classification and audit reporting.
        info_index = next((i for i, line in enumerate(block) if line.startswith("#EXTINF:")), None)
        if info_index is not None:
            block[info_index] = normalize_queue_display_name(block[info_index])
        kept.append(block)

    # Reclassified rows must remain in contiguous queue blocks. Preserve the
    # relative order of non-queue rows and entries within each queue.
    def block_group(block: list[str]) -> str:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        return (attrs(info).get("group-title") or "").strip().casefold() if info else ""

    queue_start = next(
        (index for index, block in enumerate(kept)
         if block_group(block) in {"new channels", "new backup", "new backups", "review"}),
        len(kept),
    )
    prefix_blocks, queue_tail = kept[:queue_start], kept[queue_start:]
    channel_blocks = [block for block in queue_tail if block_group(block) == "new channels"]
    backup_blocks = [block for block in queue_tail if block_group(block) in {"new backup", "new backups"}]
    remaining_blocks = [block for block in queue_tail if block_group(block) not in {"new channels", "new backup", "new backups"}]
    kept = prefix_blocks + channel_blocks + backup_blocks + remaining_blocks

    result = "\n".join(prefix + [line for block in kept for line in block]).rstrip() + "\n"
    return result, moved_to_channels, moved_to_backups, removed_duplicates
def purge_forbidden_existing_queue_rows(text: str) -> tuple[str, list[str]]:
    """Purge queue rows outside the new BD/IN/PK country and genre policy."""
    lines = text.replace("\r", "").splitlines()
    first = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), len(lines))
    prefix = lines[:first]
    blocks = []
    if first < len(lines):
        start = first
        for i in range(first + 1, len(lines)):
            if lines[i].startswith("#EXTINF:"):
                blocks.append(lines[start:i])
                start = i
        blocks.append(lines[start:])
    kept, removed = [], []
    # Only New Channels contains newly discovered identities. New Backups are
    # alternate feeds for existing channel identities and must not inherit the
    # country/genre allowlist used by automatic new-channel discovery.
    queue_groups = {"New Channels"}
    for block in blocks:
        extinf_line = next((line for line in block if line.startswith("#EXTINF:")), "")
        if not extinf_line:
            kept.extend(block)
            continue
        a = attrs(extinf_line)
        group = a.get("group-title", "").strip()
        _, display = split_extinf(extinf_line)
        name = (a.get("tvg-name") or display).strip()
        # Permanent identity/name bans apply to every playlist group, including
        # protected Review and Backup. Temporary discovery-policy checks remain
        # limited to discovery queues so this cleanup cannot purge unrelated
        # existing primary channels.
        normalized_ids = {
            re.sub(r"@.*$", "", str(a.get(key, "")).strip().casefold())
            for key in ("tvg-id", "channel-id") if a.get(key)
        }
        is_discovery_queue = group.casefold() in {value.casefold() for value in queue_groups}
        is_manual_review_queue = group.casefold() in {"review", "new channels", "new backups", "new backup"}
        # Permanent identity bans may be removed from manual-review queues,
        # never from owner-curated primary or Backup groups.
        permanently_banned = bool(normalized_ids & PERMANENTLY_BANNED_CHANNEL_IDS)
        permanently_banned = permanently_banned or canonical_channel_name(name) in PERMANENTLY_BANNED_CHANNEL_NAMES
        if is_manual_review_queue and permanently_banned:
            removed.append(name or "(unnamed)")
            continue
        if is_discovery_queue:
            queue_country = channel_country(a)
            queue_id_countries = {
                code for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
                if (code := id_country(value))
            }
            reason = None
            if queue_country not in queue_id_countries:
                reason = "discovery queue row lacks an independently country-coded channel ID; legacy country metadata is not proof"
            elif len(queue_id_countries) != 1 or queue_country not in queue_id_countries:
                reason = "discovery queue row has conflicting channel-ID country evidence"
            if not reason:
                reason = prohibited_channel(a, name, queue_country, discovery=True, iptv_discovery=True)
            if not reason and queue_country not in {"BD", "IN", "PK"}:
                reason = "country is unknown or outside Bangladesh/India/Pakistan"
            if not reason and queue_country in {"IN", "PK"}:
                _, reason = iptv_discovery_genre(a, name)
            if not reason and canonical_channel_name(name) in NON_CHANNEL_PROGRAM_NAMES:
                reason = "programme title, not a standalone live TV channel"
            if reason:
                removed.append(name or "(unnamed)")
                continue
            block[0] = normalize_queue_display_name(normalize_queue_logo(extinf_line))
        kept.extend(block)
    result = "\n".join(prefix + kept).rstrip() + "\n"
    return result, removed


def extinf(a: dict[str, str], name: str, group: str, country: str) -> str:
    """Build a discovery queue row and normalize its verified country."""
    metadata = dict(a)
    # Resolution belongs to the stream, not the channel name.
    name = re.sub(r"\s*\(\s*\d{3,4}[pi]\s*\)", "", name).strip()
    resolved_country = channel_country(metadata, country)
    if resolved_country in {"BD", "IN", "PK"}:
        metadata["tvg-country"] = resolved_country
    fields = []
    for key in ("tvg-id", "tvg-name", "tvg-logo", "tvg-country", "tvg-language", "channel-id"):
        value = (metadata.get(key) or "").strip()
        if value:
            fields.append(f'{key}="{name if key == "tvg-name" else value}"')
    if not metadata.get("tvg-name", "").strip():
        fields.append(f'tvg-name="{name}"')
    fields.append(f'x-discovery-source-country="{COUNTRY_CODE.get(country, "").upper()}"')
    fields.append(f'group-title="{group}"')
    return "#EXTINF:-1 " + " ".join(fields) + "," + name


def queue_extinf(a: dict[str, str], name: str, group: str, country: str, logo_root: Path = Path("logos")) -> str:
    """Build a candidate row and enforce queue-name and local-authentic-logo rules."""
    line = normalize_queue_display_name(extinf(a, name, group, country))
    return normalize_queue_logo(line, logo_root)


def insert_queue_rows(current_lines, group, additions, registry):
    """Insert only new queue blocks at the contract position; preserve every old block."""
    if not additions:
        return current_lines
    rank = {str(value).strip(): index for index, value in enumerate(registry)}
    target_key = str(group).strip()
    if target_key not in rank:
        raise SystemExit(f"Queue group {group!r} is absent from the permanent registry.")

    def split(lines):
        first = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), len(lines))
        prefix, blocks, current = list(lines[:first]), [], None
        for line in lines[first:]:
            if line.startswith("#EXTINF:"):
                if current is not None:
                    blocks.append(current)
                current = [line]
            elif current is None:
                prefix.append(line)
            else:
                current.append(line)
        if current is not None:
            blocks.append(current)
        return prefix, blocks

    prefix, blocks = split(current_lines)
    seen, closed, last, last_rank = set(), set(), "", -1
    for block in blocks:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        existing_group = (attrs(info).get("group-title") or "").strip()
        key = existing_group
        if not key or key not in rank:
            raise SystemExit(f"Existing IPTV row has an empty or unregistered group {existing_group!r}; discovery write refused.")
        if key != last:
            if key in closed:
                raise SystemExit(f"Existing IPTV group is already split before discovery: {existing_group}")
            if last and rank[key] < last_rank:
                raise SystemExit(f"Existing IPTV group order is already invalid before discovery: {existing_group}")
            if last:
                closed.add(last)
            last, last_rank = key, rank[key]

    additions_blocks = []
    index = 0
    while index < len(additions):
        if not additions[index].startswith("#EXTINF:"):
            raise SystemExit(f"Queue addition for {group!r} does not start with EXTINF; discovery write refused.")
        end = index + 1
        while end < len(additions) and not additions[end].startswith("#EXTINF:"):
            end += 1
        block = additions[index:end]
        url_positions = [
            offset for offset, line in enumerate(block)
            if line.strip().lower().startswith(("http://", "https://"))
        ]
        if len(url_positions) != 1 or url_positions[0] != len(block) - 1:
            raise SystemExit(f"Queue addition for {group!r} must contain exactly one final stream URL; discovery write refused.")
        if any(not line.startswith("#EXTVLCOPT:") for line in block[1:-1]):
            raise SystemExit(f"Queue addition for {group!r} contains an unsupported player directive; discovery write refused.")
        info = block[0]
        actual_group = (attrs(info).get("group-title") or "").strip()
        if actual_group != target_key:
            raise SystemExit(f"Queue addition targets {actual_group!r}, expected {group!r}.")
        additions_blocks.append(block)
        index = end

    matching = [i for i, block in enumerate(blocks)
                if (attrs(next(line for line in block if line.startswith("#EXTINF:"))).get("group-title") or "").strip() == target_key]
    if matching:
        if matching != list(range(matching[0], matching[-1] + 1)):
            raise SystemExit(f"Existing IPTV queue group {group!r} is split; refusing to modify the playlist.")
        insert_at = matching[-1] + 1
    else:
        insert_at = next(
            (i for i, block in enumerate(blocks)
             if rank[(attrs(next(line for line in block if line.startswith("#EXTINF:"))).get("group-title") or "").strip()] > rank[target_key]),
            len(blocks),
        )
    blocks[insert_at:insert_at] = additions_blocks

    closed, last, last_rank = set(), "", -1
    for block in blocks:
        info = next(line for line in block if line.startswith("#EXTINF:"))
        value = (attrs(info).get("group-title") or "").strip()
        key = value
        if key != last:
            if key in closed:
                raise SystemExit(f"Queue insertion would split IPTV group {value}; playlist left unchanged.")
            if last:
                closed.add(last)
            if rank[key] < last_rank:
                raise SystemExit(f"Queue insertion would violate permanent IPTV group order at {value}; playlist left unchanged.")
            last, last_rank = key, rank[key]
    return prefix + [line for block in blocks for line in block]


def main() -> int:
    # Preserve all valid existing rows byte-for-byte. Remove only prohibited discovery-queue rows
    # that fail the permanent denylist, country/genre policy or channel-type checks.
    # Identity-only conflicts remain for manual inspection; primary/Backup/Review rows stay intact.
    original = PLAYLIST.read_text(encoding="utf-8-sig")
    original, purged_existing = purge_forbidden_existing_queue_rows(original)
    original, normalized_to_channels, normalized_to_backups, normalized_duplicates = normalize_existing_queue_roles(original)
    moved_to_channels: list[str] = list(normalized_to_channels)
    moved_to_backups: list[str] = list(normalized_to_backups)
    removed_queue_duplicates: list[str] = list(normalized_duplicates)
    entries = parse(original)
    existing_urls = {stream_url_key(u) for _, _, u in entries}
    queue_groups = {"new channels", "new backup", "new backups"}
    represented_identity_keys = set()
    blocked_identity_keys = set()
    for a, name, _ in entries:
        keys = channel_identity_keys(a, name)
        group_key = (a.get("group-title") or "").strip().casefold()
        # A primary row or an existing New Channels candidate represents the
        # identity. Backup-only and New-Backups-only rows do not create a primary.
        if group_key not in {"review", "backup", "backups", "new backup", "new backups"}:
            represented_identity_keys.update(keys)
        # Do not duplicate a quarantined Review identity automatically.
        if group_key not in {"backup", "backups", "new backup", "new backups"}:
            blocked_identity_keys.update(keys)

    candidates = []
    rejected = 0
    reasons: Counter = Counter()
    seen_source_urls = set(existing_urls)
    existing_endpoint_families = {stream_endpoint_family_key(u) for _, _, u in entries}
    retired_data = json.loads(RETIRED_ENDPOINTS_FILE.read_text(encoding="utf-8"))
    retired_endpoint_families = set(retired_data.get("endpoint_keys", []))
    seen_endpoint_families = existing_endpoint_families | retired_endpoint_families
    source_stats: Counter = Counter()

    def fetch_source(item):
        source_country, source = item
        error = ""
        for attempt in range(FETCH_ATTEMPTS):
            try:
                req = urllib.request.Request(source, headers={"User-Agent": "BDIX-IPTV-discovery/4.0"})
                with urllib.request.urlopen(req, timeout=35) as response:
                    source_text = response.read().decode("utf-8", "replace")
                return source_country, source, parse(source_text), None
            except Exception as exc:
                error = str(exc)
                # A missing file will not reappear within seconds.
                if getattr(exc, "code", None) in {404, 410} or attempt == FETCH_ATTEMPTS - 1:
                    break
                time.sleep(2 * (attempt + 1))
        return source_country, source, [], error

    # Fetch independent indexes concurrently so adding sources does not turn
    # the daily discovery run into a long serial chain of network timeouts.
    fetched_sources = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(fetch_source, item) for item in SOURCES]
        for future in as_completed(futures):
            fetched_sources.append(future.result())

    # Process results in configured source order for reproducible tie-breaking.
    source_order = {source: index for index, (_, source) in enumerate(SOURCES)}
    fetched_sources.sort(key=lambda item: source_order[item[1]])
    # Exact stream-URL identity across all successfully fetched feeds. A country
    # claim is corroborated only by the same normalized name and exact URL,
    # with no conflicting identity-bearing copy; country-coded IDs are strongest.
    url_index = url_identity_index(
        (a, name, url, source)
        for _, source, source_entries, fetch_error in fetched_sources if not fetch_error
        for a, name, url in source_entries
    )
    primaries = primary_identity_index(entries)
    state = discovery_state.load()
    feed_health: Counter = Counter()
    for _, source, source_entries, fetch_error in fetched_sources:
        feed_health[discovery_state.record_feed(state, source, source_entries, fetch_error)] += 1
    discovery_state.save(state)
    for source_country, source, source_entries, fetch_error in fetched_sources:
        source_label = f"{source_country} [{source}]"
        if fetch_error:
            source_stats[f"{source_label}: unavailable"] += 1
            print(f"Source unavailable: {source}: {fetch_error}")
            continue
        source_stats[f"{source_label}: records"] += len(source_entries)
        for a, name, url in source_entries:
            key = stream_url_key(url)
            endpoint_family = stream_endpoint_family_key(url)
            record = with_url_corroboration(a, name, url, url_index)
            record = with_primary_corroboration(source_country, record, name, primaries)
            normalized, reason = evaluate(source_country, record, name, url, strict_country_provenance=True)
            if normalized is not None and discovery_state.cooling(state, key):
                normalized, reason = None, "confirmed dead recently; waiting for retry cooldown"
            if normalized is not None and key not in seen_source_urls and endpoint_family not in seen_endpoint_families:
                resolved_country = channel_country(normalized, source_country if source_country in COUNTRY_CODE else None)
                if URL_CORROBORATED_COUNTRY_KEY in normalized:
                    source_stats[f"{source_label}: country inherited from identical stream URL in another feed"] += 1
                if resolved_country not in {"BD", "IN", "PK"}:
                    rejected += 1
                    reasons["supplemental feed lacks BD/IN/PK country evidence"] += 1
                    continue
                resolved_country_name = {"BD": "Bangladesh", "IN": "India", "PK": "Pakistan"}[resolved_country]
                candidates.append((resolved_country_name, normalized, name, url))
                source_stats[f"{source_label}: eligible unique streams"] += 1
                seen_source_urls.add(key)
                seen_endpoint_families.add(endpoint_family)
            else:
                rejected += 1
                reasons[reason or "duplicate stream URL"] += 1

    candidates.sort(key=lambda x: (x[0] != "Bangladesh", norm(x[2]), x[3]))
    new_channels, new_backups = [], []
    planned_identity_keys = set(blocked_identity_keys)
    alternates_of_new: Counter = Counter()
    staged_new_keys: set[str] = set()

    for country, a, name, url in candidates:
        keys = channel_identity_keys(a, name)
        known_keys = represented_identity_keys | planned_identity_keys
        if identity_id_conflicts(keys, known_keys):
            rejected += 1
            reasons["channel ID conflicts with display name; identity not staged as a backup"] += 1
            continue
        if keys & represented_identity_keys:
            new_backups.append((country, a, name, url))
        elif keys & planned_identity_keys:
            # Keep spare URLs for a channel first seen in this run: if its first
            # URL fails the probe, the validator promotes a verified alternate.
            slot = next(iter(sorted(keys & staged_new_keys)), None)
            if slot and alternates_of_new[slot] < MAX_ALTERNATES_PER_NEW_CHANNEL:
                alternates_of_new[slot] += 1
                new_backups.append((country, a, name, url))
            else:
                rejected += 1
                reasons["duplicate channel identity already staged in a discovery queue"] += 1
        else:
            new_channels.append((country, a, name, url))
            planned_identity_keys.update(keys)
            staged_new_keys.update(keys)

    # Keep the queue useful at scale: the previous 100/200 ceiling discarded
    # qualified identities even when independent feeds supplied more candidates.
    # Probe and validation remain mandatory before publication.
    # Bangladesh sorts first, so any overflow drops other countries before it.
    truncated = max(0, len(new_channels) - MAX_NEW_CHANNELS) + max(0, len(new_backups) - MAX_NEW_BACKUPS)
    if truncated:
        reasons["over the per-run probe limit; retried next run"] += truncated
    new_channels = new_channels[:MAX_NEW_CHANNELS]
    new_backups = new_backups[:MAX_NEW_BACKUPS]

    # The stream validator's immutable baseline must include the intentional
    # policy cleanup/role normalization above, but must be captured before any
    # newly discovered rows are inserted. Otherwise the validator mistakes
    # permitted queue normalization for mutation of owner-curated playlist rows.
    baseline_path = os.environ.get("IPTV_DISCOVERY_BASELINE", "").strip()
    if baseline_path:
        Path(baseline_path).parent.mkdir(parents=True, exist_ok=True)
        Path(baseline_path).write_text(discovery_baseline_text(original), encoding="utf-8")

    lines = original.replace("\r", "").splitlines()
    registry_indexes = [i for i, line in enumerate(lines)
                        if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(registry_indexes) != 1:
        raise SystemExit("Expected exactly one Playlist Studio category registry; refusing discovery write.")
    registry_index = registry_indexes[0]
    try:
        registry = json.loads(lines[registry_index].split(":", 1)[1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Invalid Playlist Studio category registry; refusing discovery write: {exc}")
    if not isinstance(registry, list) or not all(q in registry for q in ("New Channels", "New Backups")):
        raise SystemExit("Permanent playlist registry must already contain New Channels and New Backups; refusing to rewrite it.")
    new_channel_rows = []
    for country, a, name, url in new_channels:
        new_channel_rows.extend([queue_extinf(a, name, "New Channels", country)])
        new_channel_rows.extend(a.get("_discovery-player-options", []))
        new_channel_rows.append(url)
    new_backup_rows = []
    for country, a, name, url in new_backups:
        new_backup_rows.extend([queue_extinf(a, name, "New Backups", country)])
        new_backup_rows.extend(a.get("_discovery-player-options", []))
        new_backup_rows.append(url)
    # Modify only the two discovery queues; do not sort or normalize old records.
    lines = insert_queue_rows(lines, "New Channels", new_channel_rows, registry)
    lines = insert_queue_rows(lines, "New Backups", new_backup_rows, registry)

    # The permanent category registry is read-only during discovery.
    PLAYLIST.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    report = [
        "# IPTV Channel Discovery", "",
        f"Generated: **{datetime.now(BD_TZ).isoformat(timespec='seconds')}** (Asia/Dhaka)", "",
        f"- Sources: {len(SOURCES)} independent country, regional, language, and curated playlist feeds. Supplemental sources are candidate indexes only; country and genre policy is revalidated per channel.",
        "- Source-provided VLC HTTP referrer/origin/user-agent options are preserved only when syntactically valid; cookies, arbitrary directives and DRM options are never imported.",
        "- Automated playback verification is mandatory before queue insertion. Only positively verified playable media may enter New Channels or New Backups; dead, inconclusive, blocked, or timed-out probes are excluded.",
        "- **Every new candidate, including Bangladesh candidates, requires independent country proof: a country-coded channel ID or the same exact stream URL/name/country claim on at least two independent source hosts. A tvg-country label or source-feed label alone is never proof.**",
        "- Bangladesh channels of all genres are eligible; religious channels must be positively verified as Islamic. Indian and Pakistani candidates must meet the existing positive genre gate and exclusions; no prohibited category is relaxed.",
        "- Bangladesh candidates are genre-unrestricted; India and Pakistan candidates are restricted to Movies, Music and Entertainment. All three countries use the same independent country-proof rule; feed labels, tvg-country metadata, diaspora status and language alone never establish country.",
        "- Existing primary, Backup and Review rows are preserved byte-for-byte. Legacy discovery-queue rows without independently verified country identity or compliant channel type are removed; unverified new streams are excluded.",

        "- Existing playlist EXTINF/URL blocks, group assignments, channel numbers and relative order are preserved byte-for-byte.",
        "- New candidates use only authentic matching local /logos/ assets; otherwise the logo field is left blank.",
        "- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.",
        f"- Country-group threshold: **{COUNTRY_THRESHOLD}** legitimate primary identities",
        "- Only newly qualified, country-verified, policy-compliant and playback-verified candidates are appended. Existing New Channels rows are rechecked against permanent bans, country identity, genre policy and channel type before the baseline is protected.",

        f"- New channels: **{len(new_channels)}**",
        f"- New backups: **{len(new_backups)}**",
        f"- Rejected/held candidates: **{rejected}**",
        "- Bangladesh allows all genres; India and Pakistan allow only Movies, Music and Entertainment. Country proof is mandatory for every country.",
        "",
        "## Feed health", "",
        f"- Retrieved: {len(SOURCES) - feed_health['failed']}; failed: {feed_health['failed']}",
        f"- Feed hosts: {len({urlparse(u).netloc for _, u in SOURCES})}",
        f"- Changed since the last recorded run: {feed_health['changed']}; unchanged: {feed_health['unchanged']}",
        "",
        "## Source coverage", "",
        *(f"- {source}: {count}" for source, count in sorted(source_stats.items())),
        "",
        "## Rejection reasons", "",
        *(f"- {r}: {n}" for r, n in sorted(reasons.items())), "",
        "## New Channels", "",
    ]
    report.extend(f"- {name} (source feed: {country}; country evidence: {country_evidence(a)}) — {url}" for country, a, name, url in new_channels)
    report += ["", "## New Backups", ""]
    report.extend(f"- {name} (source feed: {country}) — {url}" for country, _, name, url in new_backups)
    report += ["", "## Existing queue policy cleanup", ""]
    report.extend(f"- Removed {name}: prohibited, permanently banned, or conflicting channel identity." for name in purged_existing)
    if not purged_existing:
        report.append("- None; all existing discovery-queue rows passed the current policy.")

    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Discovery: {len(new_channels)} new channels, {len(new_backups)} new backups, {rejected} rejected; {len(purged_existing)} prohibited/mismatched queue rows purged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
