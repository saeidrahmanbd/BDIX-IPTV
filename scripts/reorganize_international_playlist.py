#!/usr/bin/env python3
"""Reorganize International-Playlist.m3u with strict naming, country and content rules."""
# Regression: apply Indian exclusions before preserving curated destination groups.
# Manual recovery marker: rerun orphan Backup migration after audit-policy update.
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
import unicodedata
import urllib.parse
import sys
import os
import discover_international_channels as discovery
import discover_bd_in_new_queues as bd_policy
import international_group_order as group_order_policy
import validate_international_playlist as international_validator
from stream_url_identity import stream_url_key

PLAYLIST = Path("International-Playlist.m3u")
MASTER_PLAYLIST = Path("IPTV-Playlist.m3u")
LOGOS = Path("logos")
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
FIXED = ["Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music", "Indian Entertainment", "Pakistani"]
TAIL = ["News", "Fashion TV", "Documentary & Wildlife", "Kids", "Religious", "Sports", "Adult", "Review", "Backup"]
BACKUP_GROUPS = {"backup", "backups", "new backup", "new backups"}  # legacy queue aliases are migrated into Backup
# Permanent owner-curated categories are protected from the stricter new-discovery policy.
CURATED_PRIMARY_GROUPS = set(group_order_policy.load_order()) - {"International", "Review", "Backup", "New Channels", "New Backups"}
# Review and Backup rows are protected from unapproved removal; legacy discovery queues are migrated.
PROTECTED_GROUPS = {"backup", "backups", "not playing", "review"}
INDIAN_GROUPS = {"Indian Bangla", "Indian Movies", "Indian Music", "Indian Entertainment"}
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
NEWS_RE = re.compile(r"\b(news|newsroom|breaking news|headlines?|news\s*24|24\s*news|noticias|notizie|nachrichten|haber|khabar|akhbar|nieuws|actualit[eé]s?|informativo|news\s*tv|tv\s*news|cnbc|cnn|bloomberg|reuters|euronews|france\s*24|al\s*jazeera|msnbc|fox\s*news|sky\s*news|bbc\s*(?:news|world)|abc\s*news|nbc\s*news|dw\s*news|rt\s*news|ndtv|aaj\s*tak|times\s*now|news\s*18|news\s*nation|republic\s*(?:tv|bharat)|india\s*today|tv9|dd\s*news|atn\s*news|dbc\s*news|somoy\s*tv|jamuna\s*tv|channel\s*24|ekattor\s*tv|ekh[oó]n\s*tv|independent\s*tv|wion)\b", re.I)
NON_ISLAM_RE = re.compile(r"\b(christian|christ|gospel|bible|church|catholic|evangel(?:ical)?|orthodox|3abn|three\s*angels|hindu|hinduism|bhakti|bhakthi|sanatan|sikh|gurbani|guru\s*bani|jain|buddh(?:a|ist|ism)?|temple|mandir|devotional|aarti|satsang|aastha|prarthana|darshan|worship|sermon|zoroastrian|ministry|dharma|krishna|shiva|ganesh|hanuman|bhagwan|vedic|bhagavad|gita|mantra|deity|holy\s*mass|shrine|calvary|god\s*tv|daystar|tbn|cbn|ewtn|sonlife|trinity|shalom|enlace|vida\s*tv|dios|jesus|christ\s*tv)\b", re.I)
ISLAM_RE = re.compile(r"\b(islam(?:ic)?|muslim|quran|qur'an|koran|sunnah|sunna|mecca|makkah|madina|madinah|medina|masjid|mosque|azan|adhan|ramadan|hajj|ummah|allah|muhammad|mohammad|madani|iqra|peace\s*tv|kaaba|kabah|haramain|huda\s*tv|hidayat\s*tv|takbeer|al\s*huda|saudi\s*quran|quran\s*kareem|qtv|deen\s*tv|madina\s*live)\b", re.I)
MOVIE_RE = re.compile(r"\b(movie|movies|cinema|film|films|bollywood|hollywood|aflam|cine|cineplex|ciné|thriller|horror|western|star\s*movies|sony\s*max|zee\s*cinema|b4u\s*movies|jalsha\s*movies|movieplex|fxm|epix|hbo\b|amc\b|ifc\b|turner\s*classic\s*movies|tcm\b|screenpix|cinemax|starz|shemaroo\s*bollywood|goldmines|pictures|movie\s*sphere|moviesphere|filmrise|cinevault|gravitas|kino\b|a?media\s*hit|dom\s*kino|film\+|cine\+|filmua|enterfilm|bolt\b|cinemaraton|cinewow|scream[in]*|persiana\s*cinema|moviestar|rakuten\s*tv.*movies?|cin[eé]\s*nanar|cine\s*western)\b", re.I)
MUSIC_RE = re.compile(r"\b(music|musix|musica|musique|tunes|xite|v2beat|trace\s*urban|kronehit|cmc\s*tv|eu\s*music|ua\s*music|arabica\s*tv|epic\s*music|totalmusic|vevo|qello\s*concerts|concerts|mtv|vh1|now\s*(?:70s|80s|rock|90s)|4music|music\s*box|8xm|9xm|9x\s*(?:jalwa|jhakaas|tashan)|stingray|zoom\s*music|star\s*music|afrobeats|dance\s*tv|melody|sangeet|ptc\s*music|ary\s*music|joo\s*music|balle\s*balle|fuse|axs\s*tv|california\s*music\s*channel|radio|fm\b|ocko|atomic\s*tv|impact\s*tv|fomix|qmusic|canal\s*musica|clap\s*tv)\b", re.I)
DOC_RE = re.compile(r"\b(documentary|documentaries|wildlife|animal\s*planet|nat\s*geo|national\s*geographic|bbc\s*earth|discovery(?:\s*(?:channel|science|turbo|world|life|investigation|family))?|history\s*(?:channel|tv)?|smithsonian|nature|love\s*nature|wild\s*earth|science\s*channel|inwild|inwonder|investigation\s*discovery|destination\s*america|american\s*heroes\s*channel|motortrend|powernation|food\s*network|cooking\s*channel|crime\s*and\s*investigation)\b", re.I)
KIDS_RE = re.compile(r"\b(kids?|children|cartoon|baby\s*shark|disney\s*(?:jr|junior|channel|xd)|nick(?:elodeon)?(?:\s*jr|\s*junior|\s*toons)?|pogo|pbs\s*kids|toongoggles?|toonami|teletubbies|doraemon|discovery\s*kids|mr\s*bean\s*animated|strawberry\s*shortcake|smurf(?:s)?\s*tv|duck\s*tv|zoo\s*moo|boomerang|spacetoon|kartoon|lego\s*channel|caillou|jungle\s*book|moonbug|retrocrush|pop\s*kids|tinypop|yugioh|yu-gi-oh|ebs\s*kids|trt\s*cocuk)\b", re.I)
SPORTS_RE = re.compile(r"\b(sports?|football|soccer|basketball|tennis|cricket|golf|racing|motorsport|fight|boxing|wrestling|ufc|esports?|arena\s*sport|league|espn|fox\s*sports|bein\s*sport|sky\s*sports|eurosport|nba|nfl|nhl|mlb|fifa|olympic|horse\s*racing|willow|ten\s*sports|sony\s*sports|star\s*sports|sport\s*tv|sport1|setanta|sportitalia|motorvision|real\s*madrid\s*tv)\b", re.I)
ADULT_RE = re.compile(r"\b(adult|xxx|porn|erotic|redlight|playboy|penthouse|hustler|brazzers|dorcel|blue\s*hustler|satisfaction|sexy|babes|private\s*tv|desire\s*tv|passion\s*tv|hot\s*adult)\b", re.I)
FASHION_RE = re.compile(r"\bfashion\s*tv\b", re.I)
GENERAL_OUT_OF_SCOPE_RE = re.compile(r"\b(servus\s*tv|star\s*channel|warner\s*(?:channel|tv)|persiana\s*(?:family|iranian|korea|plus)|nile\s*drama|mbc\s*\+?\s*drama|groovy\s*tv|mci\s*television|general\s*entertainment|variety\s*channel)\b", re.I)
# Legacy discovery queue rows are migrated directly under the permanent-group policy, the same rule
# validate_international_playlist.py enforces there. Legacy country groups keep the narrower rule
# above on purpose: the validator preserves legacy country-group entries, so widening it would
# delete entries nobody asked to remove.
QUEUE_GROUPS = {"new channels", "new backup", "new backups"}
MANUAL_NEWS = {"rplus", "rplusnews", "rplusnews24x7"}
MANUAL_COUNTRY = {"rajdhanitv": "BD", "sonimax": "IN", "sonimax2": "IN", "asiansonimax2": "IN", "shemaroobollywood": "IN"}
MANUAL_GROUP = {"sonimax": "Indian Movies", "sonimax2": "Indian Movies", "asiansonimax2": "Indian Movies", "shemaroobollywood": "Indian Movies"}
# Exact channel identity verified by TRAI/Tata Play as Lifestyle/Knowledge & Lifestyle,
# not a news service despite the NDTV brand prefix.
MANUAL_LIFESTYLE_GROUP = {"ndtvgoodtimes.in@sd": "Indian Entertainment"}
# Exact known religious branding that must never be relabelled as Music by source metadata.
NON_ISLAMIC_RELIGIOUS_EXACT = {"hopechannelproyectoja"}
COUNTRY_NAME_BY_NORMALIZED = {
    re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().casefold()): code
    for code, name in discovery.COUNTRY_NAMES.items()
}
for alias, code in {"uk":"GB", "usa":"US", "unitedstatesofamerica":"US", "czechia":"CZ", "czechrepublic":"CZ", "southkorea":"KR", "northkorea":"KP", "uae":"AE", "macedonia":"MK", "northmacedonia":"MK", "thenetherlands":"NL"}.items():
    COUNTRY_NAME_BY_NORMALIZED[alias] = code

def attrs(line):
    return dict(ATTR_RE.findall(line))

def split_info(line):
    quoted = False
    escaped = False
    for i, char in enumerate(line):
        if char == '"' and not escaped:
            quoted = not quoted
        if char == "," and not quoted:
            return line[:i], line[i + 1:]
        if char == "\\" and not escaped:
            escaped = True
        else:
            escaped = False
    return line, ""

def normalize_key(value):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    value = "".join(c for c in value if not unicodedata.combining(c))
    value = re.sub(r"\b(?:backup|uhd|fhd|hd|sd|4k|8k|hevc|h\.?265|\d{3,4}\s*[pi])\b", " ", value)
    return re.sub(r"[^a-z0-9]+", "", value)

def clean_name(value):
    value = str(value or "").replace('"', "").strip()
    value = re.sub(r"\b(?:geo[\s-]?blocked|geo[\s-]?block|not\s*24/7|not\s*24\s*/\s*7|not\s*24h|not\s*24\s*hours)\b", " ", value, flags=re.I)
    value = re.sub(r"[\[(]\s*\d{3,4}\s*[pi]\s*[\])]", " ", value, flags=re.I)
    value = re.sub(r"\b\d{3,4}\s*[pi]\b", " ", value, flags=re.I)
    value = re.sub(r"[\[(]\s*(?:UHD|FHD|HD(?:\+)?|SD|4K|8K|HEVC|H\.?265)\s*[\])]", " ", value, flags=re.I)
    value = re.sub(r"\s+\b(?:UHD|FHD|HD(?:\+)?|SD|4K|8K|HEVC|H\.?265)\b\s*$", " ", value, flags=re.I)
    value = re.sub(r"\s*\[(?:test|demo|placeholder|sample)\]\s*", " ", value, flags=re.I)
    return re.sub(r"\s+", " ", value).strip(" \t\r\n-–|,.")

def channel_key(name):
    key = normalize_key(clean_name(name))
    if key in {"rajdhani", "rajdhanitv", "rajdhanitvsd"}:
        return "rajdhanitv"
    # These spellings/region labels are known alternate names for the same
    # channel identity. Normalize them before duplicate streams are routed to Backup.
    aliases = {
        "rupasibangla": "ruposhibangla",
        "ruposhibangla": "ruposhibangla",
        "mastiii": "mastiii",
        "musicmastii": "mastiii",
        "discoverychannel": "discoverychannel",
        "discoverychanneleast": "discoverychannel",
        "disneychannelindia": "disneychannelin",
        "disneychannelin": "disneychannelin",
        "animalplanet": "animalplanet",
        "animalplanetindia": "animalplanet",
        # TLC India is a regional stream/variant of the TLC primary channel.
        "tlcindia": "tlc",
        # Zee Anmol TV is also listed by providers as Anmol TV; keep one identity.
        "anmoltv": "zeeanmoltv",
        "zeeanmol": "zeeanmoltv",
        "zeeanmoltv": "zeeanmoltv",
    }
    return aliases.get(key, key)

def country_from_group(group):
    key = normalize_key(group)
    return next((cc for cc, name in discovery.COUNTRY_NAMES.items() if normalize_key(name) == key), None)

def country_code(a, group, name):
    key = channel_key(name)
    if key in MANUAL_COUNTRY:
        return MANUAL_COUNTRY[key]
    ident = (a.get("tvg-id") or a.get("channel-id") or "").strip()
    parts = ident.split("@")
    if len(parts) > 1:
        variant = re.sub(r"[^a-z0-9]+", "", parts[-1].casefold())
        if variant in COUNTRY_NAME_BY_NORMALIZED:
            return COUNTRY_NAME_BY_NORMALIZED[variant]
    match = re.search(r"\.([a-z]{2})(?:@[^.]*)?$", ident, re.I)
    if match and match.group(1).upper() in discovery.ISO_CODES:
        return discovery.ALIASES.get(match.group(1).upper(), match.group(1).upper())
    raw = (a.get("tvg-country") or "").split(";")[0].split(",")[0].strip().upper()
    if raw in discovery.ISO_CODES:
        return discovery.ALIASES.get(raw, raw)
    if group == "Bangladesh":
        return "BD"
    if group in INDIAN_GROUPS:
        return "IN"
    if group == "Pakistani":
        return "PK"
    return country_from_group(group) or "ZZ"

def parse_playlist(text):
    preamble, blocks, current = [], [], None
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is None:
            preamble.append(line)
        else:
            current.append(line)
            if line.strip().startswith(("http://", "https://")):
                blocks.append(current)
                current = None
    if current is not None:
        blocks.append(current)
    return preamble, blocks

def merge_new_rows_preserving_baseline(
    baseline_text: str, organized_text: str, discovery_input_text: str | None = None
) -> str:
    """Restore the immutable baseline and merge only rows introduced by discovery.

    When the post-discovery/pre-organization snapshot is supplied, its URL
    difference from the baseline is the authoritative candidate allow-list.
    Organizer output may legitimately omit or rewrite legacy rows while
    classifying them; those edits are discarded and the original baseline
    blocks are restored byte-for-byte. Only candidate URLs present in both the
    discovery snapshot and organizer output can be appended.
    """
    baseline_preamble, baseline_blocks = parse_playlist(baseline_text)
    _, organized_blocks = parse_playlist(organized_text)
    baseline_counts = Counter(
        stream_url_key(url_of(block)) for block in baseline_blocks if url_of(block)
    )
    remaining = baseline_counts.copy()
    candidate_counts = None
    if discovery_input_text is not None:
        _, discovery_blocks = parse_playlist(discovery_input_text)
        candidate_counts = Counter(
            stream_url_key(url_of(block)) for block in discovery_blocks if url_of(block)
        )
        for key, count in baseline_counts.items():
            candidate_counts[key] = max(0, candidate_counts[key] - count)

    new_blocks = []
    for block in organized_blocks:
        url = url_of(block)
        key = stream_url_key(url) if url else ""
        if key and remaining[key] > 0:
            remaining[key] -= 1
        elif key and (candidate_counts is None or candidate_counts[key] > 0):
            new_blocks.append(block)
            if candidate_counts is not None:
                candidate_counts[key] -= 1

    missing = {key: count for key, count in remaining.items() if count}
    if missing and candidate_counts is None:
        raise SystemExit(
            "Immutable International baseline rows were removed or had their URLs changed; "
            "refusing to publish organizer output without a discovery-input allow-list."
        )

    baseline_groups = [
        str(attrs(split_info(block[0])[0]).get("group-title") or "").strip()
        for block in baseline_blocks
    ]
    new_groups = [
        str(attrs(split_info(block[0])[0]).get("group-title") or "").strip()
        for block in new_blocks
    ]
    if any(not group for group in baseline_groups + new_groups):
        raise SystemExit("Cannot merge International discovery rows with missing group-title.")
    all_groups = set(baseline_groups) | set(new_groups)
    registry_lines = [line for line in baseline_preamble if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(registry_lines) != 1:
        raise SystemExit("Immutable International baseline must contain exactly one category registry.")
    try:
        baseline_registry = json.loads(registry_lines[0].split(":", 1)[1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Immutable International baseline has an invalid category registry: {exc}")
    if not isinstance(baseline_registry, list):
        raise SystemExit("Immutable International baseline category registry must be a list.")
    category_order = group_order_policy.merge_order(set(baseline_registry) | all_groups)
    baseline_seen = []
    for group in baseline_groups:
        if not baseline_seen or baseline_seen[-1] != group:
            if group in baseline_seen:
                raise SystemExit(f"Immutable International baseline already has a split group: {group}")
            baseline_seen.append(group)
    group_order_policy.validate_order(category_order, baseline_seen)

    base_by_group = defaultdict(list)
    new_by_group = defaultdict(list)
    for group, block in zip(baseline_groups, baseline_blocks):
        base_by_group[group].append(block)
    for group, block in zip(new_groups, new_blocks):
        new_by_group[group].append(block)

    merged_blocks = []
    for group in category_order:
        merged_blocks.extend(base_by_group.get(group, []))
        merged_blocks.extend(new_by_group.get(group, []))

    header = list(baseline_preamble)
    registry_line = "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(category_order, ensure_ascii=False)
    registry_indexes = [i for i, line in enumerate(header) if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(registry_indexes) != 1:
        raise SystemExit("Immutable International baseline must contain exactly one category registry.")
    header[registry_indexes[0]] = registry_line
    return "\n".join(header + [line for block in merged_blocks for line in block]).rstrip() + "\n"


def url_of(block):
    return next((line.strip() for line in block[1:] if line.strip().startswith(("http://", "https://"))), "")

def playlist_url_counts(text):
    """Count canonical stream URLs in a playlist snapshot."""
    _, blocks = parse_playlist(text)
    return Counter(
        stream_url_key(url_of(block)) for block in blocks if url_of(block)
    )

def validate_no_new_duplicate_urls(final_urls, baseline_url_counts=None):
    """Reject duplicates introduced by this run while preserving baseline duplicates."""
    baseline_url_counts = baseline_url_counts or {}
    final_counts = Counter(final_urls)
    introduced = {
        key: count - max(1, int(baseline_url_counts.get(key, 0)))
        for key, count in final_counts.items()
        if count > max(1, int(baseline_url_counts.get(key, 0)))
    }
    if introduced:
        sample = ", ".join(f"{key} (+{count})" for key, count in list(introduced.items())[:5])
        raise SystemExit(f"New duplicate stream URLs introduced by reorganization: {sample}")
    return True

def local_logo_path(logo):
    logo = str(logo or "").strip()
    if logo.startswith(RAW_BASE):
        rel = urllib.parse.unquote(logo[len(RAW_BASE):].split("?", 1)[0].split("#", 1)[0])
    elif logo.startswith("logos/"):
        rel = urllib.parse.unquote(logo[len("logos/"):].split("?", 1)[0].split("#", 1)[0])
    else:
        return None
    if not rel or Path(rel).is_absolute() or ".." in Path(rel).parts or "unused" in {p.casefold() for p in Path(rel).parts}:
        return None
    path = LOGOS / rel
    try:
        path.resolve().relative_to(LOGOS.resolve())
    except (OSError, RuntimeError, ValueError):
        return None
    # These two channel-specific fallback assets were explicitly owner-approved
    # and retained in the repository. Keep the generic-placeholder blocklist
    # strict for every other generated-fallback basename.
    approved_legacy = {
        "generated-fallback-sky-cinema-comedy.png",
        "generated-fallback-sky-cinema-drama.png",
    }
    if not path.is_file() or (
        discovery.is_blocked_logo_basename(path.name)
        and path.name.casefold() not in approved_legacy
    ):
        return None
    return path


def exact_local_logo_path(name):
    """Use a repository asset only when its filename exactly matches the channel identity."""
    key = channel_key(name)
    if not key or not LOGOS.is_dir():
        return None
    matches = [
        path for path in LOGOS.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg"}
        and "unused" not in {part.casefold() for part in path.parts}
        and not discovery.is_blocked_logo_basename(path.name)
        and channel_key(path.stem) == key
    ]
    return matches[0] if len(matches) == 1 else None

def infer_kind(name, group, a):
    if re.match(r"FTV\.uz\b", str(a.get("tvg-id") or ""), re.I):
        return "music"
    hint = (a.get("tvg-content") or "").strip().casefold()
    if hint in {"movie", "movies", "film", "films"}:
        return "movie"
    if hint in {"music", "musics"}:
        return "music"
    # Channel IDs can provide reliable genre evidence when names are non-Latin.
    inferred = discovery.infer_genre(a, name)
    if inferred == "Movies":
        return "movie"
    if inferred == "Music":
        return "music"
    group_key = str(group or "").strip().casefold()
    if group_key == "international movies":
        return "movie"
    if group_key == "international music":
        return "music"
    if MOVIE_RE.search(name):
        return "movie"
    if MUSIC_RE.search(name):
        return "music"
    if country_from_group(group):
        return None
    return None

def is_adult_channel(a, name, group):
    """Recognize Adult rows and known Adult streams that have been stranded in Backup."""
    group_key = str(group or "").strip().casefold()
    content_key = re.sub(r"[^a-z0-9]+", "", str(a.get("tvg-content") or "").casefold())
    ident = (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
    joined = f"{name} {a.get('tvg-name', '')} {ident}"
    known_backup_keys = {
        "evilangel", "pinkerotic2", "pinkerotic3", "pinkerotic5", "pinkerotic7", "pinkerotic8",
    }
    return (
        group_key in {"adult", "xxx", "adult movies"}
        or content_key in {"adult", "xxx", "porn", "adultentertainment"}
        or ".xxx" in ident
        or channel_key(name) in known_backup_keys
        or bool(ADULT_RE.search(joined))
    )


def classify(a, name, group, country, promote_backup=False):
    """Apply regional policy to legacy rows without promoting manual-review queues."""
    group = str(group or "").strip()
    group_key = group.casefold()
    # Normalize accidental ISO-3166 alpha-2 group titles (for example "DO")
    # to their canonical country names before preserving/reorganizing rows.
    if group_key.upper() in discovery.ISO_CODES:
        group = discovery.country_group(group_key.upper()) or group
        group_key = group.casefold()
    key = channel_key(name)
    joined = f"{name} {a.get('tvg-name', '')} {a.get('tvg-id', '')} {a.get('channel-id', '')} {a.get('group-title', '')}"
    if re.search(r"\b(?:radio station|radio|fm radio|am radio)\b", joined, re.I) or group_key == "radio":
        return None, None, "test/VOD/non-TV name"
    # Legacy queue rows must reach the policy-aware migration block below.
    # New Channels require country/genre and local-logo evidence; New Backups
    # require a matching primary or are quarantined in Review.

    # Known religious identities must never be relabelled as Music by provider metadata.
    # Other already-curated owner groups remain protected; new/International candidates
    # are checked against the strict Movies/Music discovery policy below.
    if key in NON_ISLAMIC_RELIGIOUS_EXACT:
        return "Review", None, None

    # NDTV Good Times is a lifestyle channel, not an NDTV news service.
    # Its inherited "News" group and the broad NDTV regex are both misleading.
    channel_identity = (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
    if country == "IN" and key == "ndtvgoodtimes" and channel_identity in MANUAL_LIFESTYLE_GROUP:
        return MANUAL_LIFESTYLE_GROUP[channel_identity], None, None

    # Adult is a protected curated category. Clearly identified Adult orphans
    # are recovered only in the explicit orphan-promotion pass.
    ident = (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
    content_key = re.sub(r"[^a-z0-9]+", "", str(a.get("tvg-content") or "").casefold())
    # Restore unmistakably Adult-coded alternates to the curated Adult group.
    # Generic names alone must never reclassify an ordinary Backup stream.
    explicit_adult_backup = group_key in BACKUP_GROUPS and (
        ".xxx" in ident or content_key in {"adult", "xxx", "porn", "adultentertainment"}
    )
    if group_key in {"adult", "xxx", "adult movies"} or explicit_adult_backup or (promote_backup and is_adult_channel(a, name, group)):
        return "Adult", None, None

    # Health-flagged rows remain in Review until the stream checker clears them.
    if group_key == "review":
        return "Review", infer_kind(name, group, a), None

    # Travelxp India is an explicit, owner-approved exception to legacy-group preservation.
    # Keep it quarantined under the India content policy.
    if country == "IN" and key in {"travelxp", "travelxphd", "travelxpenglish", "travelxpbangla"}:
        return "Review", None, None

    prohibited = re.compile(r"\b(?:education(?:al)?|knowledge|business|finance|financial|farming|agriculture|agri)\b", re.I)

    # Apply International's Indian News/Religious/Documentary/Education exclusions
    # before curated-group preservation. Otherwise a prohibited legacy row (e.g. TV9
    # Bangla or Discovery Turbo) can remain active merely because it sits in a fixed group.
    if country == "IN" and (
        NEWS_RE.search(joined)
        or discovery.NEWS_NAME_RE.search(joined)
        or discovery.NEWS_BRAND_RE.search(joined)
        or group_key == "news"
        or NON_ISLAM_RE.search(joined)
        or ISLAM_RE.search(joined)
        or discovery.RELIGIOUS_RE.search(joined)
        or discovery.ISLAMIC_RE.search(joined)
        or group_key in {"religious", "religion", "faith", "devotional"}
        or DOC_RE.search(joined)
        or group_key in {"documentary & wildlife", "documentary and wildlife"}
        or prohibited.search(joined + " " + group + " " + str(a.get("tvg-content", "")))
    ):
        return "Review", None, None

    # Enforce India's explicit exclusions even inside owner-curated primary groups.
    # The curated-group exemption protects permitted legacy genres (notably Kids/Sports);
    # it must never let Indian news or religious/education/business/farming services
    # bypass the country policy. Keep prohibited rows quarantined in Review.
    if country == "IN":
        indian_policy_text = " ".join((
            joined, a.get("tvg-name", ""), a.get("tvg-content", ""), group,
        ))
        indian_prohibited = re.compile(
            r"\\b(?:education(?:al)?|knowledge|business|finance|financial|farming|agriculture|agri)\\b",
            re.I,
        )
        if (
            NEWS_RE.search(indian_policy_text)
            or group_key == "news"
            or NON_ISLAM_RE.search(indian_policy_text)
            or ISLAM_RE.search(indian_policy_text)
            or discovery.RELIGIOUS_RE.search(indian_policy_text)
            or group_key == "religious"
            or DOC_RE.search(indian_policy_text)
            or group_key == "documentary & wildlife"
            or indian_prohibited.search(indian_policy_text)
        ):
            return "Review", None, None

    # Discovery eligibility is for newly discovered candidates and true orphan Backup
    # promotions. Never reclassify an already-curated primary group merely because its
    # genre is not eligible for new discovery (e.g. Australia sports or Qatar sports).
    # Preserve Not Playing as an owner-controlled holding group as well.
    if group in CURATED_PRIMARY_GROUPS:
        return group, infer_kind(name, group, a), None

    if not name or re.fullmatch(r"(?:\d+|n/?a|unknown|test|demo|sample|placeholder|new channel|unnamed|no name|not available)", name, re.I):
        return None, None, "non-real/test channel"
    if discovery.BAD_NAME_RE.search(name):
        return None, None, "test/VOD/non-TV name"

    # Country policy precedes genre grouping: Bangladesh/Pakistan are unrestricted;
    # India has its own exclusions; every other country is Movies/Music only.
    if group_key in QUEUE_GROUPS:
        # Legacy International queue rows are migrated once: alternate identities
        # join Backup; first-time eligible identities go directly to permanent groups.
        if group_key in {"new backup", "new backups"}:
            return "Backup", infer_kind(name, group, a), None
        queue_attrs = dict(a)
        queue_attrs["group-title"] = "International"
        target, reason, code = discovery.discovery_eligibility(queue_attrs, name)
        if target is None:
            return "Review", None, None
        if target == "Adult":
            return "Adult", None, None
        if target == "Fashion TV":
            if local_logo_path(a.get("tvg-logo", "")) is None:
                return "Review", None, None
            return "Fashion TV", None, None
        genre = discovery.infer_genre(queue_attrs, name)
        kind = "movie" if genre == "Movies" else "music" if genre == "Music" else None
        if not kind or local_logo_path(a.get("tvg-logo", "")) is None:
            return "Review", kind, None
        if code == "BD":
            return "Bangladesh", kind, None
        if code == "IN":
            return ("Indian Movies" if kind == "movie" else "Indian Music"), kind, None
        return "__FOREIGN__", kind, None

    # Existing alternates remain Backup unless the dedicated orphan-promotion pass
    # has proved that no primary identity exists.
    if group_key == "not playing":
        return "Review", infer_kind(name, group, a), None
    if group_key in BACKUP_GROUPS and not promote_backup:
        # Defer eligibility until the identity pass distinguishes a genuine
        # alternate from an orphan that should be promoted to primary.
        return "Backup", infer_kind(name, group, a), None
    if country == "BD" or group == "Bangladesh":
        return "Bangladesh", infer_kind(name, group, a), None
    if country == "PK" or group == "Pakistani":
        return "Pakistani", infer_kind(name, group, a), None

    if country == "IN" or group in INDIAN_GROUPS:
        if (NEWS_RE.search(joined) or group_key == "news" or NON_ISLAM_RE.search(joined)
                or ISLAM_RE.search(joined) or discovery.RELIGIOUS_RE.search(joined)
                or group_key == "religious" or DOC_RE.search(joined)
                or group_key == "documentary & wildlife"
                or prohibited.search(joined + " " + group + " " + str(a.get("tvg-content", "")))):
            return "Review", None, None
        if KIDS_RE.search(joined) or group_key == "kids":
            return "Kids", None, None
        if SPORTS_RE.search(joined) or group_key == "sports":
            return "Sports", None, None
        if group == "Indian Bangla" or re.search(r"\b(?:bengali|bangla)\b", f"{a.get('tvg-language','')} {name}", re.I):
            return "Indian Bangla", None, None
        kind_hint = infer_kind(name, group, a)
        if group == "Indian Movies" or MOVIE_RE.search(joined) or kind_hint == "movie":
            return "Indian Movies", None, None
        if group == "Indian Music" or MUSIC_RE.search(joined) or kind_hint == "music":
            return "Indian Music", None, None
        return "Indian Entertainment", None, None

    # Fashion TV is a protected legacy group, not a new-discovery exception.
    # New candidates are filtered by discovery_eligibility in the queue branch above.
    if group_key == "fashion tv":
        if discovery.FASHION_RE.search(joined):
            return "Fashion TV", None, None
        return "Review", None, None

    # Unknown country or an ineligible/ambiguous foreign genre is quarantined.
    if country not in discovery.ISO_CODES:
        return "Review", None, None
    policy_attrs = dict(a)
    policy_attrs["group-title"] = "International"
    policy_attrs["tvg-country"] = country
    target, reason, verified_country = discovery.discovery_eligibility(
        policy_attrs, name, allow_legacy_group=True
    )
    if target is None or verified_country != country:
        return "Review", None, None
    if target == "Adult":
        return "Adult", None, None
    genre = discovery.infer_genre(policy_attrs, name)
    kind = "movie" if genre == "Movies" else "music" if genre == "Music" else infer_kind(name, group, a)
    if not kind:
        return "Review", None, None
    return "__FOREIGN__", kind, None

def set_extinf(block, name, group, country, content_kind, keep_logo, is_queue=False):
    left, _ = split_info(block[0])
    for key in ("group-title", "tvg-name", "tvg-logo", "tvg-content", "tvg-country", "tvg-chno", "http-user-agent", "http-referrer", "x-original-group"):
        left = re.sub(rf'\s+{re.escape(key)}="[^"]*"', "", left)
    fields = [left.rstrip()]
    if isinstance(keep_logo, str) and keep_logo.startswith("logos/"):
        fields.append(f'tvg-logo="{keep_logo}"')
    elif keep_logo is True:
        original_path = local_logo_path(attrs(block[0]).get("tvg-logo", ""))
        if original_path is not None:
            local_ref = "logos/" + original_path.relative_to(LOGOS).as_posix()
            fields.append(f'tvg-logo="{local_ref}"')
    if country in discovery.ISO_CODES:
        fields.append(f'tvg-country="{country}"')
    # Keep the original content type while a failed stream is in Review.
    original_content = attrs(block[0]).get("tvg-content", "").strip()
    if group in {"Review", "Adult"} and original_content:
        fields.append(f'tvg-content="{original_content}"')
    # Pakistan is not genre-restricted; retain a content tag only when one is known.
    elif content_kind and (is_queue or group == "Pakistani" or group not in FIXED + TAIL):
        tag = "Movies" if content_kind == "movie" else "Music"
        fields.append(f'tvg-content="{tag}"')
    fields.append(f'group-title="{group}"')
    fields.append(f'tvg-name="{name}"')
    return " ".join(field for field in fields if field).replace("  ", " ").strip() + "," + name

def register_primary_id(seen_primary_ids, row):
    """Register a primary tvg-id, returning false when its identity is ambiguous."""
    a = row.get("a") or {}
    channel_id = (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
    if not channel_id:
        return True
    previous = seen_primary_ids.get(channel_id)
    if previous and previous.get("key") != row.get("key"):
        return False
    seen_primary_ids.setdefault(channel_id, row)
    return True

def register_primary_identity(row, by_name, by_id, ambiguous_ids):
    """Register a primary identity; remove all indexes when its tvg-id collides."""
    if row.get("group") == "Review":
        return False
    identity = (row.get("country"), row.get("key"))
    channel_id = (row.get("a", {}).get("tvg-id") or row.get("a", {}).get("channel-id") or "").strip().casefold()
    if channel_id and channel_id in ambiguous_ids:
        return False
    if channel_id and channel_id in by_id:
        previous = by_id[channel_id]
        previous_identity = (previous.get("country"), previous.get("key"))
        if previous_identity != identity:
            ambiguous_ids.add(channel_id)
            by_id.pop(channel_id, None)
            for indexed_identity, indexed_row in list(by_name.items()):
                indexed_id = (indexed_row.get("a", {}).get("tvg-id") or indexed_row.get("a", {}).get("channel-id") or "").strip().casefold()
                if indexed_id == channel_id:
                    by_name.pop(indexed_identity, None)
            return False
    by_name.setdefault(identity, row)
    if channel_id:
        by_id.setdefault(channel_id, row)
    return True


def build_primary_identity_indexes(primary):
    """Index non-Review primaries; remove tvg-ids reused by different identities."""
    by_name, by_id, ambiguous_ids = {}, {}, set()
    for row in primary:
        register_primary_identity(row, by_name, by_id, ambiguous_ids)
    return by_name, by_id, ambiguous_ids


def find_primary_match(row, by_name, by_id, ambiguous_ids):
    """Find a non-Review primary by canonical name or unique, non-conflicting tvg-id."""
    channel_id = (row.get("a", {}).get("tvg-id") or row.get("a", {}).get("channel-id") or "").strip().casefold()
    if channel_id and channel_id in ambiguous_ids:
        return None
    name_match = by_name.get((row.get("country"), row.get("key")))
    if name_match:
        return name_match
    id_match = by_id.get(channel_id) if channel_id else None
    if id_match:
        # A stable, unique provider ID plus the same normalized channel name
        # is stronger identity evidence than inconsistent country metadata.
        # Keep that alternate in Backup; the primary's country remains
        # authoritative. Never use a cross-country ID match when names differ.
        if (
            id_match.get("country") == row.get("country")
            or id_match.get("key") == row.get("key")
        ):
            return id_match
    return None


def retain_matching_backup_alternate(row, primary):
    """Keep a real alternate in Backup and inherit the matched primary's local metadata."""
    row["group"] = "Backup"
    row["content_kind"] = primary.get("content_kind") or primary.get("kind") or row.get("kind")
    if not row.get("keep_logo"):
        row["keep_logo"] = primary.get("keep_logo") or ""
    return row


RECONCILE_BASELINE_ENV = "INTERNATIONAL_RECONCILE_BASELINE"
COUNTRY_GROUPS_REFUSAL = ("Country-group reconciliation requires a separate immutable International playlist baseline. " f"Set {RECONCILE_BASELINE_ENV} to a pre-run snapshot. No playlist was written.")


def load_protection_baseline(path_text, env_name, require_entries=True):
    path = Path(path_text)
    if not path.is_file():
        raise SystemExit(f"{env_name} points to a missing file; no playlist was written.")
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise SystemExit(f"{env_name} snapshot is unreadable ({error}); no playlist was written.")
    if not text.strip() or not text.lstrip().startswith("#EXTM3U"):
        raise SystemExit(f"{env_name} is not a valid M3U snapshot; no playlist was written.")
    try:
        if PLAYLIST.is_file() and PLAYLIST.samefile(path):
            raise SystemExit(f"{env_name} must be a separate pre-run copy; no playlist was written.")
    except OSError:
        pass
    if require_entries and not any(url_of(b) for b in parse_playlist(text)[1]):
        raise SystemExit(f"{env_name} contains no channel entries; no playlist was written.")
    return text


def existing_primary_stream_keys(text):
    _, blocks = parse_playlist(text)
    excluded = BACKUP_GROUPS | {"review", "adult"} | QUEUE_GROUPS
    return {stream_url_key(url_of(b)) for b in blocks if b and b[0].startswith("#EXTINF:") and url_of(b) and attrs(b[0]).get("group-title", "").strip().casefold() not in excluded}


def existing_backup_stream_keys(text):
    _, blocks = parse_playlist(text)
    return {stream_url_key(url_of(b)) for b in blocks if b and b[0].startswith("#EXTINF:") and url_of(b) and attrs(b[0]).get("group-title", "").strip().casefold() in BACKUP_GROUPS}


def resolve_country_groups_protection():
    path = os.environ.get(RECONCILE_BASELINE_ENV, "").strip()
    if not path:
        raise SystemExit(COUNTRY_GROUPS_REFUSAL)
    return load_protection_baseline(path, RECONCILE_BASELINE_ENV)


def natural_key(value):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    return tuple((1, int(item)) if item.isdigit() else (0, item) for item in re.split(r"(\d+)", value))

def reconcile_country_groups_only(playlist_path=PLAYLIST, baseline_text=None):
    """Reconcile country thresholds and quarantine obsolete discovery queues.

    This narrow mode is used by International health after stream removals and
    Review recovery. It never counts queue rows as primary identities; legacy
    New Channels/New Backups rows are moved intact to Review so the published
    playlist cannot retain obsolete queue groups. Backup, Review and Adult rows
    are never counted toward the five-identity threshold.
    """
    playlist_path = Path(playlist_path)
    if baseline_text is None:
        raise SystemExit(COUNTRY_GROUPS_REFUSAL)
    if not playlist_path.is_file():
        raise SystemExit("International-Playlist.m3u is missing; refusing country-group reconciliation.")
    original = playlist_path.read_text(encoding="utf-8-sig")
    preamble, blocks = parse_playlist(original)
    committed_primary_keys = existing_primary_stream_keys(baseline_text)
    committed_backup_keys = existing_backup_stream_keys(baseline_text)
    # Legacy discovery queues are not part of country-threshold reconciliation.
    # Leave their identity-aware migration to the full reorganization path.
    registry_indices = [
        index for index, line in enumerate(preamble)
        if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
    ]
    if len(registry_indices) != 1:
        raise SystemExit(f"Expected one category registry; found {len(registry_indices)}.")
    registry_index = registry_indices[0]
    try:
        registry = json.loads(preamble[registry_index].split(":", 1)[1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Invalid International category registry: {exc}") from exc
    if not isinstance(registry, list):
        raise SystemExit("International category registry must be a list.")

    registry = [
        group for group in registry
        if str(group).strip().casefold() not in QUEUE_GROUPS
    ]

    country_labels = {
        ("pakistani" if code == "PK" else discovery.country_group(code).casefold()): code
        for code in discovery.ISO_CODES
        if code not in {"BD", "IN"} and discovery.country_group(code)
    }
    identities = defaultdict(set)
    row_codes = {}
    master_targets = {}
    master_blocks = (
        international_validator.master_primary_blocks(MASTER_PLAYLIST)
        if MASTER_PLAYLIST.is_file() else []
    )
    master_index = international_validator.master_identity_index(master_blocks)
    for index, block in enumerate(blocks):
        if not block or not block[0].startswith("#EXTINF:"):
            continue
        a = attrs(block[0])
        group = str(a.get("group-title") or "").strip()
        group_key = group.casefold()
        name = clean_name(a.get("tvg-name") or split_info(block[0])[1])
        if group_key == "adult":
            continue

        # Master-owned identities must retain their exact complementary group.
        # Country metadata alone must never move an owner-curated International
        # row (for example Cumbia Mix) into a country group.
        master_matches = international_validator.master_matches_for_row(master_index, a, name)
        if master_matches:
            master_groups = {
                international_validator.expected_international_group(record.get("group-title"))
                for record in master_matches
            }
            if len(master_groups) != 1:
                raise SystemExit(
                    f"Ambiguous Master Playlist group for inherited International identity: {name!r}."
                )
            master_target = next(iter(master_groups))
            master_targets[index] = master_target
            master_country_code = country_labels.get(master_target.casefold())
            if master_country_code and discovery.counts_toward_country_group(master_target, master_country_code):
                identity = discovery.primary_identity(a, name)
                if identity:
                    identities[master_country_code].add(identity)
                    row_codes[index] = master_country_code
            continue

        # Review is normally excluded from country thresholds, but a row that
        # exactly matches a Master primary identity must still be eligible for
        # restoration to its owner-defined complementary group.
        if group_key == "review":
            continue

        if group_key in country_labels:
            code = country_labels[group_key]
        elif group_key == "international":
            code = discovery.country_code(a)
        else:
            continue
        if code not in discovery.ISO_CODES or code in {"BD", "IN"} or not discovery.country_group(code):
            continue
        if not discovery.counts_toward_country_group(group, code):
            continue
        identity = discovery.primary_identity(a, name)
        if identity:
            identities[code].add(identity)
            row_codes[index] = code

    qualifying = {
        code for code, names in identities.items()
        if len(names) >= discovery.COUNTRY_THRESHOLD
    }
    baseline_url_totals = Counter(stream_url_key(url_of(b)) for b in parse_playlist(baseline_text)[1] if url_of(b))
    current_url_totals = Counter(stream_url_key(url_of(b)) for b in blocks if url_of(b))
    if any(total > max(1, baseline_url_totals[key]) for key, total in current_url_totals.items()):
        raise SystemExit("New exact duplicate stream URL in country-group reconciliation; refusing to write.")
    master_stream_keys = {stream_url_key(url_of(b)) for b in master_blocks if url_of(b)}
    committed = committed_primary_keys | committed_backup_keys
    seen = set()
    demoted = set()
    for index, block in enumerate(blocks):
        if not block or not block[0].startswith("#EXTINF:"):
            continue
        a = attrs(block[0]); group = str(a.get("group-title") or "").strip().casefold()
        if (
            group in BACKUP_GROUPS
            or group == "adult"
            or group in QUEUE_GROUPS
            or (group == "review" and index not in master_targets)
        ):
            continue
        key = stream_url_key(url_of(block))
        if index not in row_codes and index not in master_targets:
            continue
        name = clean_name(a.get("tvg-name") or split_info(block[0])[1])
        identity = discovery.primary_identity(a, name)
        if key in committed:
            if identity and index in row_codes: seen.add((row_codes[index], identity))
            continue
        if index in master_targets:
            if key not in master_stream_keys: demoted.add(index)
            continue
        if identity:
            identity_key = (row_codes[index], identity)
            if identity_key in seen: demoted.add(index)
            else: seen.add(identity_key)
    changes = 0
    for index, block in enumerate(blocks):
        if block and block[0].startswith("#EXTINF:"):
            current_group = str(attrs(block[0]).get("group-title") or "").strip()
            if current_group.casefold() in QUEUE_GROUPS:
                pattern = re.compile(r'(\bgroup-title=")[^"]*(")')
                if not pattern.search(block[0]):
                    raise SystemExit("Cannot safely quarantine a legacy International discovery queue row without group-title.")
                block[0] = pattern.sub(lambda match: match.group(1) + "Review" + match.group(2), block[0], count=1)
                changes += 1
                continue
        if not block or not block[0].startswith("#EXTINF:"):
            continue
        current = str(attrs(block[0]).get("group-title") or "").strip()
        if current.casefold() == "adult" or (
            current.casefold() == "review" and index not in master_targets
        ):
            continue
        if index in demoted and current.casefold() not in BACKUP_GROUPS:
            pattern = re.compile(r'(\bgroup-title=")[^"]*(")')
            if not pattern.search(block[0]):
                raise SystemExit("Cannot safely demote a duplicate-source row without group-title; no playlist was written.")
            block[0] = pattern.sub(lambda match: match.group(1) + "Backup" + match.group(2), block[0], count=1)
            changes += 1
            continue
        master_target = master_targets.get(index)
        if master_target:
            if master_target != current:
                pattern = re.compile(r'(\bgroup-title=")[^"]*(")')
                if not pattern.search(block[0]):
                    raise SystemExit(
                        f"Cannot safely restore Master group for {clean_name(attrs(block[0]).get('tvg-name') or split_info(block[0])[1])!r}."
                    )
                block[0] = pattern.sub(lambda match: match.group(1) + master_target + match.group(2), block[0], count=1)
                changes += 1
            continue
        code = row_codes.get(index)
        if not code:
            continue
        current_key = current.casefold()
        if current_key == "international" and code in qualifying:
            target = "Pakistani" if code == "PK" else discovery.country_group(code)
        elif current_key in country_labels and code not in qualifying:
            target = "International"
        else:
            continue
        if target and target != current:
            pattern = re.compile(r'(\bgroup-title=")[^"]*(")')
            if not pattern.search(block[0]):
                raise SystemExit(f"Cannot safely update missing group-title for {clean_name(attrs(block[0]).get('tvg-name') or split_info(block[0])[1])!r}.")
            block[0] = pattern.sub(lambda match: match.group(1) + target + match.group(2), block[0], count=1)
            changes += 1

    if not changes:
        print("Country-group threshold reconciliation: no changes required; playlist left untouched.")
        return 0

    present_groups = {
        str(attrs(block[0]).get("group-title") or "").strip()
        for block in blocks if block and block[0].startswith("#EXTINF:")
    }
    registry = group_order_policy.merge_order(set(registry) | present_groups)
    preamble[registry_index] = "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False)
    rank = {group: index for index, group in enumerate(registry)}
    # Python's stable sort consolidates groups while preserving the original
    # relative order of every row within its destination group.
    blocks.sort(key=lambda block: rank.get(
        str(attrs(block[0]).get("group-title") or "").strip(), len(rank)
    ))
    seen_groups = []
    for block in blocks:
        group = str(attrs(block[0]).get("group-title") or "").strip()
        if group and (not seen_groups or seen_groups[-1] != group):
            seen_groups.append(group)
    group_order_policy.validate_order(registry, seen_groups)
    updated = "\n".join(preamble + [line for block in blocks for line in block]).rstrip() + "\n"
    playlist_path.write_text(updated, encoding="utf-8")
    print(json.dumps({
        "country_group_threshold_reconciliation": "PASS",
        "rows_reassigned": changes,
        "qualifying_countries": sorted(qualifying),
        "legacy_queues_quarantined": True,
        "protected_backup_review_adult_rows_preserved": True,
    }, ensure_ascii=False))
    return changes


DISCOVERY_BASELINE_ENV = "INTERNATIONAL_DISCOVERY_BASELINE"
DISCOVERY_INPUT_ENV = "INTERNATIONAL_DISCOVERY_INPUT"
UNPROTECTED_REFUSAL = ("Full International reorganization requires an immutable pre-run baseline. " f"Set {RECONCILE_BASELINE_ENV}, or set both {DISCOVERY_BASELINE_ENV} and {DISCOVERY_INPUT_ENV}. No playlist was written.")


def resolve_full_mode_protection():
    reconcile_path = os.environ.get(RECONCILE_BASELINE_ENV, "").strip()
    discovery_path = os.environ.get(DISCOVERY_BASELINE_ENV, "").strip()
    input_path = os.environ.get(DISCOVERY_INPUT_ENV, "").strip()
    if discovery_path:
        if not input_path:
            raise SystemExit(f"{DISCOVERY_BASELINE_ENV} is set without {DISCOVERY_INPUT_ENV}; no playlist was written.")
        load_protection_baseline(discovery_path, DISCOVERY_BASELINE_ENV)
        load_protection_baseline(input_path, DISCOVERY_INPUT_ENV, require_entries=False)
    if reconcile_path:
        load_protection_baseline(reconcile_path, RECONCILE_BASELINE_ENV)
    if not reconcile_path and not discovery_path:
        raise SystemExit(UNPROTECTED_REFUSAL)


def main():
    resolve_full_mode_protection()
    if not PLAYLIST.is_file():
        raise SystemExit("International-Playlist.m3u is missing; refusing to create it.")
    original = PLAYLIST.read_text(encoding="utf-8-sig")
    preamble, blocks = parse_playlist(original)
    # For health/manual reorganization, compare against the exact current input.
    # Discovery supplies an earlier immutable snapshot below and overrides this.
    baseline_url_counts = playlist_url_counts(original)
    protection_path = os.environ.get(RECONCILE_BASELINE_ENV, "").strip() or os.environ.get(DISCOVERY_BASELINE_ENV, "").strip()
    protection_text = load_protection_baseline(protection_path, RECONCILE_BASELINE_ENV if os.environ.get(RECONCILE_BASELINE_ENV) else DISCOVERY_BASELINE_ENV)
    reconcile_primary_keys = existing_primary_stream_keys(protection_text)
    # Migrate legacy discovery queues under the normal eligibility and identity safeguards.
    staged, removed, preserved = [], Counter(), Counter()
    names_normalized = malformed_options = invalid_logos = 0
    # Master is the owner-curated source of truth. Build its identity index
    # before classification so inherited rows cannot be discarded by broad
    # name/genre heuristics during full reorganization.
    master_blocks = (
        international_validator.master_primary_blocks(MASTER_PLAYLIST)
        if MASTER_PLAYLIST.is_file() else []
    )
    master_index = international_validator.master_identity_index(master_blocks)

    for block in blocks:
        if not block or not block[0].startswith("#EXTINF:"):
            removed["malformed entry"] += 1
            continue
        left, display = split_info(block[0])
        a0 = attrs(left)
        options = {key: a0[key] for key in ("http-user-agent", "http-referrer") if a0.get(key)}
        for option in options:
            left = re.sub(rf'\s+{re.escape(option)}="[^"]*"', "", left)
        a = attrs(left)
        raw_name = a.get("tvg-name") or display
        name = clean_name(raw_name)
        if channel_key(name) == "rajdhanitv":
            name = "Rajdhani TV"
        group = a.get("group-title", "").strip()
        # Health monitoring temporarily moves discovery queues to Review. Recover
        # their explicit provenance so this full organizer can still apply the
        # correct primary-vs-alternate migration policy.
        source_group = (a.get("x-original-group") or group).strip()
        country = country_code(a, source_group, name)
        url = url_of(block)
        if not url:
            removed["missing stream URL"] += 1
            continue
        if not name:
            removed["empty name"] += 1
            continue
        names_normalized += int(name != str(raw_name or "").strip())
        malformed_options += int(bool(options))
        target, kind, reason = classify(a, name, source_group, country)
        master_matches = international_validator.master_matches_for_row(master_index, a, name)
        if master_matches:
            master_groups = {
                international_validator.expected_international_group(record.get("group-title"))
                for record in master_matches
            }
            if len(master_groups) != 1:
                raise SystemExit(
                    f"Ambiguous Master Playlist group for inherited International identity: {name!r}."
                )
            # Preserve every Master identity in its complementary International
            # category. Discovery-only genre restrictions and broad classifier
            # exclusions must never delete owner-curated inherited rows.
            target = next(iter(master_groups))
            reason = None
        if country not in {"BD", "IN", "PK"} and kind in {"Movies", "Music"}:
            # Preserve evidence-backed genre metadata required by foreign policy validation.
            a["tvg-content"] = kind
        is_protected = source_group.casefold() in PROTECTED_GROUPS
        if reason and is_protected:
            preserved[reason] += 1
            target, kind, reason = "Backup", infer_kind(name, group, a), None
        if reason:
            removed[reason] += 1
            continue
        logo = a.get("tvg-logo", "")
        local_logo = local_logo_path(logo) or exact_local_logo_path(name)
        invalid_logos += int(bool(logo) and local_logo_path(logo) is None and local_logo is None)
        local_logo_ref = ("logos/" + local_logo.relative_to(LOGOS).as_posix()) if local_logo else ""
        extras = [line for line in block[1:] if line.strip()
                  and not line.strip().startswith(("http://", "https://"))
                  and not re.match(r"#EXTVLCOPT:http-(?:user-agent|referrer)=", line.strip(), re.I)]
        staged.append({
            "block": block, "a": a, "name": name, "key": channel_key(name),
            "group": target, "original_group": source_group, "country": country, "kind": kind, "content_kind": kind,
            "url": url, "options": options, "extras": extras, "keep_logo": local_logo_ref,
            "was_backup": source_group.casefold() in BACKUP_GROUPS or is_protected,
            "was_review": group.casefold() == "review" and not a.get("x-original-group"),
            "was_protected": is_protected,
            "existing_primary": stream_url_key(url) in reconcile_primary_keys,
            "identity": (a.get("tvg-id") or a.get("channel-id") or channel_key(name)).strip().casefold(),
        })

    primary = [row for row in staged if not row["was_backup"]]
    backup_rows = [row for row in staged if row["was_backup"]]

    # A Backup is an alternate only when the same channel identity has a primary.
    # Promote eligible orphans before calculating country counts. Review and
    # Not Playing remain protected holding groups.
    # Review rows are never primary identities. A reused tvg-id shared by
    # different channel identities is ambiguous and cannot authorize Backup.
    identity_primary, primary_ids, ambiguous_primary_ids = build_primary_identity_indexes(primary)

    original_backup_rows_count = len(backup_rows)
    remaining_backup_rows = []
    promoted_orphans = 0
    matched_backup_alternates = 0
    orphan_backup_candidates = 0
    unresolved_orphans_retained = 0
    ineligible_backup_rows_reviewed = 0
    preexisting_review_rows_preserved = 0
    protected_rows_quarantined = 0
    adult_orphans_restored = 0
    for row in backup_rows:
        original_group = str(row["original_group"] or "").strip().casefold()
        if row["group"] == "Review":
            if row.get("was_review"):
                preexisting_review_rows_preserved += 1
            else:
                protected_rows_quarantined += 1
            primary.append(row)
            continue
        if row.get("was_review"):
            remaining_backup_rows.append(row)
            continue
        if original_group not in {"backup", "backups", "new backup", "new backups"}:
            remaining_backup_rows.append(row)
            continue
        channel_id = (row["a"].get("tvg-id") or row["a"].get("channel-id") or "").strip().casefold()
        match = find_primary_match(row, identity_primary, primary_ids, ambiguous_primary_ids) or next(
            (
                candidate for candidate in primary
                if candidate["country"] == row["country"] and candidate["key"] == row["key"]
                and candidate["group"] != "Review"
            ),
            None,
        )
        if is_adult_channel(row["a"], row["name"], row["original_group"]):
            # Explicitly Adult-coded Backup rows belong in Adult even when a
            # matching Adult primary exists; keep both stream URLs but normalize
            # their category rather than leaving Adult feeds mixed into Backup.
            orphan_backup_candidates += 1
            row["group"] = "Adult"
            row["kind"] = "Adult"
            row["content_kind"] = "Adult"
            row["was_backup"] = False
            row["promoted_orphan"] = True
            primary.append(row)
            register_primary_identity(row, identity_primary, primary_ids, ambiguous_primary_ids)
            promoted_orphans += 1
            adult_orphans_restored += 1
            continue
        if match:
            # Once an identity has an eligible, non-Review primary, every verified
            # alternate belongs in Backup. Do not re-run new-discovery genre policy
            # against the alternate stream; inherit the primary's local logo/content.
            retain_matching_backup_alternate(row, match)
            matched_backup_alternates += 1
            remaining_backup_rows.append(row)
            continue
        orphan_backup_candidates += 1
        candidate_attrs = dict(row["a"])
        inferred_kind = row.get("kind") or infer_kind(row["name"], row["original_group"], row["a"])
        if row["country"] not in {"BD", "IN", "PK"} and inferred_kind in {"movie", "music"}:
            candidate_attrs["tvg-content"] = "Movies" if inferred_kind == "movie" else "Music"
        candidate_attrs["group-title"] = "International"
        if original_group in {"new backup", "new backups"}:
            eligible_target, eligibility_reason, _ = discovery.discovery_eligibility(candidate_attrs, row["name"])
            if eligible_target is None:
                row["group"] = "Review"
                row["was_backup"] = False
                row["promoted_orphan"] = False
                primary.append(row)
                unresolved_orphans_retained += 1
                ineligible_backup_rows_reviewed += 1
                continue
        target, kind, reason = classify(
            candidate_attrs, row["name"], row["original_group"], row["country"], promote_backup=True
        )
        if reason or target in {None, "Backup", "Review"}:
            unresolved_orphans_retained += 1
            # A true orphan that cannot be proven eligible is quarantined, not
            # silently retained in Backup or counted as a primary promotion.
            row["group"] = "Review"
            row["was_backup"] = False
            row["promoted_orphan"] = False
            primary.append(row)
            ineligible_backup_rows_reviewed += 1
            continue
        row["group"] = target
        row["kind"] = kind
        row["content_kind"] = kind
        row["was_backup"] = False
        row["promoted_orphan"] = True
        primary.append(row)
        register_primary_identity(row, identity_primary, primary_ids, ambiguous_primary_ids)
        promoted_orphans += 1

    backup_rows = remaining_backup_rows

    # Pakistan is subject to the same five-unique-primary-identity rule as
    # every country except Bangladesh and India. Backup alternates never count.
    country_identities = defaultdict(set)
    for row in primary:
        if row["country"] not in discovery.ISO_CODES:
            continue
        is_foreign_bucket = row["group"] == "__FOREIGN__"
        is_pakistani_bucket = row["country"] == "PK" and row["group"] == "Pakistani"
        country_group = discovery.country_group(row["country"])
        is_existing_country_group = bool(country_group) and row["group"] == country_group
        if is_foreign_bucket or is_pakistani_bucket or is_existing_country_group:
            country_identities[row["country"]].add(row["key"])

    qualifying_countries = {
        cc for cc, ids in country_identities.items()
        if cc not in {"BD", "IN"} and len(ids) >= discovery.COUNTRY_THRESHOLD
    }
    for row in primary:
        if row["group"] == "__FOREIGN__":
            if row["country"] == "PK":
                row["group"] = "Pakistani" if "PK" in qualifying_countries else "International"
            else:
                row["group"] = (
                    discovery.country_group(row["country"])
                    if row["country"] in qualifying_countries else "International"
                )
            if not row["group"]:
                row["group"] = "International"
        elif row["country"] == "PK" and row["group"] == "Pakistani":
            if "PK" not in qualifying_countries:
                row["group"] = "International"
        else:
            # Existing foreign country groups are subject to the same minimum
            # of five distinct primary channel identities as newly discovered
            # groups. Reconcile them after health removals and Review recovery;
            # Backup/Review rows are not in primary and cannot inflate counts.
            canonical_country_group = discovery.country_group(row["country"])
            if (
                row["country"] not in {"BD", "IN"}
                and canonical_country_group
                and row["group"] == canonical_country_group
                and row["country"] not in qualifying_countries
            ):
                row["group"] = "International"
    group_order = group_order_policy.merge_order({row["group"] for row in primary})
    group_rank = {group: index for index, group in enumerate(group_order)}
    primary.sort(key=lambda row: (group_rank.get(row["group"], len(group_rank)), natural_key(row["name"]), stream_url_key(row["url"])))
    identity_primary = {}
    for row in primary:
        identity_primary.setdefault((row["country"], row["key"]), row)
    output, seen_urls = [], set()
    seen_primary_ids = {}
    existing_primary_rows = [row for row in primary if row.get("existing_primary")]
    seen_channels = {(row["country"], row["key"]) for row in existing_primary_rows}
    for row in existing_primary_rows:
        register_primary_id(seen_primary_ids, row)

    def emit(row, group, as_backup=False):
        url_key = stream_url_key(row["url"])
        if url_key in seen_urls:
            removed["exact duplicate URL"] += 1
            return
        target = group
        ident = (row["country"], row["key"])
        if group in {"Adult", "Review"}:
            # Quarantined rows never become Backup merely because two uncertain
            # candidates share a name or tvg-id; Backup requires a real primary.
            target = group
        elif row.get("existing_primary") and not as_backup:
            # A committed primary is immutable during routine reconciliation.
            target = group
        elif not as_backup:
            if ident in seen_channels:
                target = "Backup"
                removed["duplicate channel stream moved to Backup"] += 1
            else:
                # Name-based deduplication handles alternate spellings. This second
                # guard catches a tvg-id reused for a genuinely different channel.
                if not register_primary_id(seen_primary_ids, row):
                    # Conflicting IDs cannot safely be exposed as primary entries.
                    # Quarantine the ambiguous row rather than aborting the whole
                    # maintenance transaction or publishing a misleading EPG ID.
                    target = "Review"
                    removed["ambiguous channel ID moved to Review"] += 1
                else:
                    seen_channels.add(ident)
        seen_urls.add(url_key)
        content_kind = row.get("content_kind") or row.get("kind")
        ext = set_extinf(row["block"], row["name"], target, row["country"], content_kind,
                         row["keep_logo"], is_queue=False)
        extras = list(row["extras"])
        for option, value in row["options"].items():
            directive = f"#EXTVLCOPT:{option}={value}"
            extras = [line for line in extras if not line.strip().casefold().startswith(f"#extvlcopt:{option}=")]
            extras.append(directive)
        output.append({"group": target, "name": row["name"], "key": row["key"], "url": row["url"],
                       "block": [ext, *extras, row["url"]]})

    for row in primary:
        emit(row, row["group"])
    for row in backup_rows:
        if row.get("was_review"):
            emit(row, "Review", as_backup=True)
            continue
        match = find_primary_match(row, identity_primary, primary_ids, ambiguous_primary_ids) or next(
            (
                candidate for candidate in primary
                if candidate["country"] == row["country"] and candidate["key"] == row["key"]
                and candidate["group"] != "Review"
            ),
            None,
        )
        if match:
            retain_matching_backup_alternate(row, match)
            emit(row, "Backup", as_backup=True)
        else:
            # Backup is never a holding category for an orphan. Keep the stream
            # available for owner review, but quarantine it until a real primary
            # identity is established.
            row["group"] = "Review"
            emit(row, "Review", as_backup=True)
            ineligible_backup_rows_reviewed += 1

    present = {row["group"] for row in output}
    category_order = group_order_policy.merge_order(present)
    category_rank = {group: index for index, group in enumerate(category_order)}
    output.sort(key=lambda row: (category_rank.get(row["group"], len(category_rank)), natural_key(row["name"]), stream_url_key(row["url"])))

    header = [line for line in preamble if line and not line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    name_index = next((i for i, line in enumerate(header) if line.startswith("#PLAYLIST-STUDIO-NAME:")), None)
    if name_index is None:
        raise SystemExit("Playlist name header is missing; refusing to write.")
    header.insert(name_index + 1, "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(category_order, ensure_ascii=False))
    new_text = "\n".join(header + [line for row in output for line in row["block"]]) + "\n"

    baseline_path = Path(os.environ.get("INTERNATIONAL_DISCOVERY_BASELINE", ""))
    if str(baseline_path) and baseline_path.is_file():
        baseline_text = baseline_path.read_text(encoding="utf-8-sig")
        baseline_url_counts = playlist_url_counts(baseline_text)
        discovery_input_value = os.environ.get("INTERNATIONAL_DISCOVERY_INPUT", "").strip()
        discovery_input_path = Path(discovery_input_value) if discovery_input_value else None
        if discovery_input_path is not None and not discovery_input_path.is_file():
            raise SystemExit("International discovery-input snapshot is missing; refusing an unscoped merge.")
        discovery_input_text = (
            discovery_input_path.read_text(encoding="utf-8-sig")
            if discovery_input_path is not None else None
        )
        new_text = merge_new_rows_preserving_baseline(
            baseline_text, new_text, discovery_input_text
        )

    _, final_blocks = parse_playlist(new_text)
    final_urls, groups_seen, group_counts = [], [], Counter()
    last_group = None
    for block in final_blocks:
        a = attrs(split_info(block[0])[0])
        name = a.get("tvg-name") or split_info(block[0])[1]
        group = a.get("group-title", "").strip()
        url = url_of(block)
        if not group or not url:
            raise SystemExit(f"Malformed final entry: {name}")
        if group != last_group:
            if group in groups_seen:
                raise SystemExit(f"Category group is split: {group}")
            groups_seen.append(group)
            last_group = group
        if re.search(r"\b\d{3,4}\s*[pi]\b|\bgeo[\s-]?blocked\b|\bnot\s*24/7\b", name, re.I):
            raise SystemExit(f"Name was not normalized: {name}")
        if a.get("tvg-logo") and local_logo_path(a["tvg-logo"]) is None:
            raise SystemExit(f"Invalid or external logo reference: {name}")
        if group.casefold() in {"new channels", "new backup", "new backups"}:
            raise SystemExit(f"Obsolete International discovery queue group remains: {group!r} ({name})")
        final_urls.append(stream_url_key(url))
        group_counts[group] += 1
    validate_no_new_duplicate_urls(final_urls, baseline_url_counts)
    group_order_policy.validate_order(category_order, groups_seen)

    PLAYLIST.write_text(new_text, encoding="utf-8")
    report = [
        "# International Playlist Organization Audit", "",
        f"- Entries before: {len(blocks)}", f"- Entries after: {len(final_blocks)}",
        f"- Channel names normalized: {names_normalized}",
        f"- Malformed HTTP options moved into VLC directives: {malformed_options}",
        f"- Invalid/external logo references removed: {invalid_logos}",
        f"- Exact duplicate URLs omitted: {removed['exact duplicate URL']}",
        f"- Additional same-channel streams moved to Backup: {removed['duplicate channel stream moved to Backup']}",
        f"- Backup, Review and protected holding rows examined: {original_backup_rows_count}",
        f"- Pre-existing Review rows preserved: **{preexisting_review_rows_preserved}**",
        f"- Protected/legacy rows quarantined in Review: **{protected_rows_quarantined}**",
        f"- Matching alternate streams retained in Backup: {matched_backup_alternates}",
        f"- True orphan Backup rows evaluated: {orphan_backup_candidates}",
        f"- Eligible orphan Backup rows promoted to primary: {promoted_orphans}",
        f"- Clearly identified Adult orphans restored to Adult: {adult_orphans_restored}",
        f"- Ineligible/unclassified orphan Backup rows retained: {unresolved_orphans_retained}",
        f"- Unverified orphan Backup rows quarantined in Review: **{ineligible_backup_rows_reviewed}**",
        "- Bangladesh and Pakistan use fixed country groups and accept all genres; India uses fixed Indian groups, excludes News/Religious/Education/Knowledge/Business/Finance/Farming, and permits Kids/Sports.",
        "- All other countries are Movies/Music only. A dedicated non-fixed country group requires at least five unique primary identities; Backup and Review never count.",
        "- Legacy Fashion TV and Adult entries remain protected; new Fashion TV discoveries are not eligible. Ineligible, ambiguous and unknown-country rows are quarantined in Review.",
        "- Matching alternates remain in Backup only when their identity matches a non-Review primary; true orphan Backup candidates must pass the current country/genre policy before promotion.",
        "- Adult rows are preserved in Adult; clearly identified Adult orphans are restored to Adult rather than filtered by foreign genre rules.",
        "- No discovery queues are used: first-time candidates enter permanent groups directly and alternates enter Backup.",
        "- Retained stream URLs are preserved; playback/availability was not tested.", "",
        "## Removal summary", "", *[f"- {reason}: {count}" for reason, count in sorted(removed.items())], "",
        "## Protected Backup/Review/Not Playing entries preserved (policy would have removed them)", "",
        *[f"- {reason}: {count}" for reason, count in sorted(preserved.items())], "",
        "## Category counts", "",
        *[f"- {group}: {count}" for group, count in sorted(group_counts.items(), key=lambda item: category_rank[item[0]])], ""
    ]
    Path("reports").mkdir(exist_ok=True)
    Path("reports/international-playlist-audit.md").write_text("\n".join(report), encoding="utf-8")
    print(json.dumps({"before": len(blocks), "after": len(final_blocks), "removed": dict(removed),
                      "normalized_names": names_normalized, "malformed_http_options_moved": malformed_options,
                      "duplicate_urls": removed["exact duplicate URL"],
                      "duplicate_channels_moved_to_backup": removed["duplicate channel stream moved to Backup"],
                      "backup_alternates_retained": matched_backup_alternates,
                      "orphan_backup_candidates": orphan_backup_candidates,
                      "promoted_orphans": promoted_orphans,
                      "unresolved_orphans_retained": unresolved_orphans_retained,
                      "ineligible_backup_rows_reviewed": ineligible_backup_rows_reviewed,
                      "preexisting_review_rows_preserved": preexisting_review_rows_preserved,
                      "protected_rows_quarantined": protected_rows_quarantined,
                      "groups": dict(group_counts)}, ensure_ascii=False))

if __name__ == "__main__":
    if "--country-groups-only" in sys.argv[1:]:
        # Reconciliation reports the number of reassigned rows for diagnostics;
        # that count is not a process failure code (e.g. 4 rows != exit status 4).
        reconcile_country_groups_only(PLAYLIST, baseline_text=resolve_country_groups_protection())
        raise SystemExit(0)
    main()
