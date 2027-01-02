#!/usr/bin/env python3
"""Restore protected review queues while allowing narrowly authorized migrations.

Backup and Not Playing records are restored from the snapshot, except for exact,
allowlisted channel removals and exact-URL Backup migrations. Exact primary-to-Review
quarantines and credential-bearing routes to Review are retained; every other protected stream remains protected.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

try:
    # Package imports are used by the regression suite; direct imports are used
    # when GitHub Actions executes this file as a standalone script.
    from .permanent_removals import (
        AUTHORIZED_ORPHAN_BACKUP_REMOVALS,
        AUTHORIZED_DUPLICATE_BACKUP_REMOVALS,
        PERMANENTLY_REMOVED_NAMES,
        PERMANENTLY_REMOVED_IDS,
        AUTHORIZED_PRIMARY_CHANNEL_REMOVALS,
        AUTHORIZED_DEAD_DISCOVERY_QUEUE_REMOVALS,
    )
    from .stream_url_identity import stream_url_key
    from .stream_credential_policy import classify_sensitive_stream_url
except ImportError:  # pragma: no cover - direct workflow execution
    from permanent_removals import (
        AUTHORIZED_ORPHAN_BACKUP_REMOVALS,
        AUTHORIZED_DUPLICATE_BACKUP_REMOVALS,
        PERMANENTLY_REMOVED_NAMES,
        PERMANENTLY_REMOVED_IDS,
        AUTHORIZED_PRIMARY_CHANNEL_REMOVALS,
        AUTHORIZED_DEAD_DISCOVERY_QUEUE_REMOVALS,
    )
    from stream_url_identity import stream_url_key
    from stream_credential_policy import classify_sensitive_stream_url
from urllib.parse import urlsplit

SNAPSHOT = Path("/tmp/iptv-protected-review.m3u")
BASELINE = Path("/tmp/iptv-playlist-baseline.json")
PLAYLIST = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("IPTV-Playlist.m3u")
LOGOS = Path("logos")
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
PROTECTED = {"Backup", "Review", "Not Playing"}
ORDER = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International", "Documentaries",
    "Kids", "Religious", "Backup", "New Channels", "New Backups", "Review",
]
PRIMARY_GROUPS = set(ORDER) - {"Backup", "Review", "New Channels", "New Backups"}
ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


def attrs(info: str) -> dict[str, str]:
    return dict(ATTR.findall(info))


def set_attr(info: str, key: str, value: str) -> str:
    pattern = re.compile(rf'{re.escape(key)}="[^"]*"')
    if pattern.search(info):
        return pattern.sub(f'{key}="{value}"', info, count=1)
    return info.replace("#EXTINF:-1 ", f'#EXTINF:-1 {key}="{value}" ', 1)


def remove_attr(info: str, key: str) -> str:
    return re.sub(rf'\s+{re.escape(key)}="[^"]*"', "", info, count=1)


def group_of(info: str) -> str:
    return attrs(info).get("group-title", "").strip()


def display_name(info: str | dict[str, str]) -> str:
    """Return a channel label from either an EXTINF row or its parsed attributes."""
    if isinstance(info, dict):
        return (info.get("tvg-name") or info.get("name") or "").strip()
    a = attrs(info)
    return (a.get("tvg-name") or info.rsplit(",", 1)[-1]).strip()


def normalize_name(value: str) -> str:
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = re.sub(r"\b(?:backup|hd|fhd|uhd|sd|4k|1080p|720p|576p|480p|360p)\b", " ", value)
    return re.sub(r"[^a-z0-9]+", "", value)

AUTHORIZED_BACKUP_MIGRATIONS = {
    # Channel identity AND exact stream URL are required; a changed endpoint is
    # not automatically promoted.
    "7xpunjabi": ("https://cdn2.in/7xPunjabihls/live.m3u8", "Indian Music"),
    "7smusic": ("https://fta.ektv.in/live/771/master.m3u8", "Indian Music"),
    "beinsports1": ("http://s.only4.tv/5588/index.m3u8", "Sports"),
    "beinsports2": ("http://190.83.9.222:8000/play/ca129", "Sports"),
    "ptvsports": ("https://live.msnetworks.net/ptv-sports/master.m3u8", "Sports"),
    "sananda": ("http://115.187.41.216:8080/hls/sanandatv/index.m3u8", "Indian Bangla"),
    "tsports": ("http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/130714.ts", "Sports"),
    "timetelevision": ("https://app.ncare.live/live-orgin/timetvusa.stream/playlist.m3u8", "International"),
    "zeebangla": ("http://rgkkw.live:80/live/1Aoen7elp5/IgMJ60tmAa/98881.ts", "Indian Bangla"),
    "banglacinema": ("http://103.151.60.162:2122/play/a02m/index.m3u8", "Indian Movies"),
    "fashionone": ("https://b01c02nl.mediatriple.net/videoonlylive/mtkgeuihrlfwlive/u_stream_5c9e2ee6997cb_1/playlist.m3u8", "International"),
    "ptvsports": ("http://103.135.253.32:8080/PTV-SPORTS/tracks-v1a1/mono.m3u8", "Pakistani"),
    "starsportsselect1": [
        ("http://103.135.253.32:8080/STAR-SPORTS-SELECT-1/index.m3u8", "Sports"),
        ("http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/7.m3u8", "Sports"),
    ],
    "b4ukadak": ("https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "Indian Entertainment"),
    "islamictv": ("https://drk6xq0vhn.gpcdn.net/hls/islamic_tv.m3u8", "Bangladesh"),
    "manoranjantv": ("https://fta.ektv.in/live/23/master.m3u8", "Indian Entertainment"),
    "onlymusic": ("https://livestream.unlimitedcdn.com/onlymusic/index.m3u8", "Indian Music"),
    "rajdhanitv": ("https://drk6xq0vhn.gpcdn.net/hls/rajdhani_tv.m3u8", "Bangladesh"),
    "satv": ("https://nkafmbewiff.gpcdn.net/tile_3/master.m3u8", "Bangladesh"),
    "channel52": ("http://str24.l9574.com/503.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
    "comedycentral": ("https://tvsen3.aynaott.com/5fUWDMxZ/index.m3u8", "International"),
    "cricbuzz": ("http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/2494.ts", "Sports"),
    "peacetvbangla": ("https://dzkyvlfyge.erbvr.com/PeaceTvBangla/index.m3u8", "Religious"),
    "rdssocialtv": ("https://tvsen6.aynaott.com/RDSSocialTV/index.m3u8", "International"),
    "sonysportsten1": ("https://drk6xq0vhn.gpcdn.net/hls/sony_ten_1_j5wk9mr2xp7tq3v.m3u8", "Sports"),
    "sonysportsten2": ("https://drk6xq0vhn.gpcdn.net/hls/sony_ten_2_r6bv1yn8pk4wm9q.m3u8", "Sports"),
    "sonysportsten5": ("https://drk6xq0vhn.gpcdn.net/hls/sony_ten_5_n3tm7xp2lv9fd8z.m3u8", "Sports"),
    "tencricket": ("https://drk6xq0vhn.gpcdn.net/hls/ten_cricket_hd.m3u8", "Sports"),
    # Only verified, reachable Indian feed; all old Review alternatives remain quarantined.
    "animalplanet": ("https://vodzong.mjunoon.tv:8087/streamtest/Animal-Planet-158-3/playlist.m3u8", "Documentaries"),
    # Repeated non-geographic failures: keep the exact failed alternates in Review.
    "jatv": ("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/jtvbd12.stream/tracks-v1a1/mono.m3u8", "Review"),
    "ddyadagiri": ("https://fta.ektv.in/live/678/master.m3u8", "Review"),
    "gtv": ("https://app.ncare.live/live-orgin/gazibdz.stream/live-orgin/gazibdz.stream/chunks.m3u8", "Review"),
    "sangeetbangla": ("https://tvsen6.aynaott.com/hT5jHczt/tracks-v1a1/mono.ts.m3u8", "Review"),
}
AUTHORIZED_MIGRATION_SOURCE_GROUPS = {
    "7xpunjabi": "Backup",
    "banglacinema": "Backup",
    "fashionone": "Backup",
    "ptvsports": "Backup",
    "starsportsselect1": "Backup",
    "channel52": "Not Playing",
    "animalplanet": "Backup",
    "jatv": "Backup",
    "ddyadagiri": "Backup",
    "gtv": "Backup",
    "sangeetbangla": "Backup",
}

# An explicitly reviewed active-to-Backup move. This is intentionally narrow:
# the normalized channel identity, original category, and exact URL must match.
AUTHORIZED_PRIMARY_TO_BACKUP_MIGRATIONS = {
    "younghollywood": (
        "https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg00143-younghollywoodl-younghollywood-xiaomi/playlist.m3u8",
        "International",
    ),
}

AUTHORIZED_PRIMARY_TO_REVIEW_MIGRATIONS = {
    # Repeated 404/504 failures confirmed in the latest health-history snapshot.
    "jatv": ("https://dish.porosh.com.bd/hls/jtvnews.m3u8", "Bangladesh"),
    "kiddomatix": ("https://cc-le0kohm4qt3mk.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-le0kohm4qt3mk/OTM/OTM_KiddoMatix-SCTE_SAMSUNG/playlist.m3u8", "Kids"),
    "channel24": ("https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8", "Bangladesh"),
    "zbcartoon": ("https://server.zillarbarta.com/zbcatun/video.m3u8", "Kids"),
    # Owner-approved quarantine of orphan Backup identities with no primary channel.
    "atnnews": ("https://tvsen6.aynaott.com/da6WMXAks547t/index.m3u8", "Backup"),
    "banglavision": ("https://tvsen5.aynaott.com/tgUzrtunAF/index.m3u8", "Backup"),
    "channel52": ("https://tvsen6.aynaott.com/channel52zdfg/index.m3u8", "Backup"),
    "ntv": ("https://tvsen5.aynaott.com/xV4jEfdbtuSTRB/index.m3u8", "Backup"),

}

AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS = {
    # Owner-approved identity restorations from the December 2026 discovery audit.
    "b4ubhojpuri": ("https://mumt05.tangotv.in/87NeALx2B4UBHOJPURI/index.m3u8", "Review", "Indian Movies"),
    "keralatodaytv": ("https://live.skystream.in/live/krlatoday/index.m3u8", "Review", "Indian Entertainment"),
    "zeebangla": ("https://livetv.shamon-cable.net:8443/ZEE-Bangla/index.m3u8", "Review", "Indian Bangla"),
    "sindhtv": ("https://samitaorigin.tangotv.in/SINDHTV/SAMITAORIGIN/index.m3u8", "Review", "Pakistani"),
    "metv": ("http://103.175.242.10:8080/metv/index.m3u8", "Review", "Bangladesh"),
    # Reachable streams with verified identities; restore them to their proper groups.
    "shikortvcanada": (
        "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/shikortv.stream/tracks-v1a1/mono.m3u8",
        "Review",
        "Bangladesh",
    ),
    "tentvprime": (
        "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/primetv.stream/tracks-v1a1/mono.m3u8",
        "Review",
        "Indian Bangla",
    ),
    "ptvsports": (
        "http://103.16.24.4:8083/4.m3u8",
        "Review",
        "Sports",
    ),
    "bbcworld": (
        "https://tvsen1.aynaott.com/shn6jGTk/index.m3u8",
        "Review",
        "International",
    ),
    "tvoneuk": (
        "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/tvoneuksni.stream/tracks-v1a1/mono.m3u8",
        "Review",
        "Religious",
    ),
}


def is_authorized_primary_to_review_migration(
    info: str, url: str, original_group: str
) -> bool:
    """Allow exact policy moves and sensitive primary/Backup routes into Review."""
    source_group = original_group.strip()
    if group_of(info) != "Review":
        return False
    if source_group in (PRIMARY_GROUPS | {"Backup"}) and classify_sensitive_stream_url(url):
        # Credential/token routes are quarantined by classification, not by
        # storing their raw URLs in a permanent allowlist.
        return True
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_PRIMARY_TO_REVIEW_MIGRATIONS.get(key)
    if not rule:
        return False
    expected_url, expected_source_group = rule
    return (
        source_group == expected_source_group
        and stream_url_key(url) == stream_url_key(expected_url)
    )



def is_authorized_primary_to_backup_migration(
    info: str, url: str, original_group: str
) -> bool:
    """Allow only a reviewed exact-URL migration from a primary group to Backup."""
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_PRIMARY_TO_BACKUP_MIGRATIONS.get(key)
    if not rule:
        return False
    expected_url, expected_source_group = rule
    return (
        group_of(info) == "Backup"
        and original_group.strip() == expected_source_group
        and stream_url_key(url) == stream_url_key(expected_url)
    )



AUTHORIZED_PRIMARY_GROUP_MIGRATIONS = {
    "dhoommusic": ("https://fta.ektv.in/live/378/master.m3u8", "Indian Bangla", "Indian Music"),
    "sangeetbangla": ("https://mumt05.tangotv.in/87NeALx2SANGEETBANGLA/index.m3u8", "Indian Bangla", "Indian Music"),
    "zbmusic": ("https://server.zillarbarta.com/zbmusic/index.m3u8", "Indian Bangla", "Indian Music"),
    "snbcinema": ("http://103.182.83.246/hls/snbcinema.m3u8", "Indian Bangla", "Indian Movies"),
    "zbcinema": ("https://server.zillarbarta.com/ZBCINEMA/index.m3u8", "Indian Bangla", "Indian Movies"),
    "zeebanglacinema": ("https://drk6xq0vhn.gpcdn.net/hls/zee_bangla_cinema_e7kn3tv8qp5lx2z.m3u8", "Indian Bangla", "Indian Movies"),
    "sonymovies": ("https://a-cdn.klowdtv.com/live1/smc_720p/chunks.m3u8", "International", "Indian Movies"),
    "starmovies": ("http://tv.cloudcdn.me:80/live.ts?channelId=198&uid=4166&deviceMac=00%3A1A%3A79%3AF3%3A9F%3AF5", "International", "Indian Movies"),

    "bestactiontv": ("https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/9a4a5412-ca99-48d3-9013-d1811b95b9d2/manifest.m3u8", "Indian Movies", "International"),
    "moviesnow": ("http://27.124.71.27/Movies_Now/index.m3u8", "Indian Movies", "International"),
    "sonymovies": ("https://a-cdn.klowdtv.com/live1/smc_720p/chunks.m3u8", "Indian Movies", "International"),
    "starmovies": ("http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/98842.ts", "Indian Movies", "International"),
}

def authorized_primary_group_migration_target(info: str, url: str, original_group: str) -> str | None:
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_PRIMARY_GROUP_MIGRATIONS.get(key)
    if not rule:
        return None
    expected_url, source_group, target_group = rule
    return target_group if (
        original_group.strip() == source_group
        and group_of(info) == target_group
        and stream_url_key(url) == stream_url_key(expected_url)
    ) else None

def authorized_review_to_primary_target(
    info: str, url: str, original_group: str
) -> str | None:
    """Return a target only for an exact, reviewed Review-to-primary migration."""
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS.get(key)
    if not rule:
        return None
    expected_url, expected_source_group, target_group = rule
    if (
        original_group.strip() != expected_source_group
        or group_of(info) != target_group
        or stream_url_key(url) != stream_url_key(expected_url)
    ):
        return None
    return target_group



# Exact owner-authorized direct additions are pinned by channel identity,
# canonical IDs, exact URL and destination group.
AUTHORIZED_DIRECT_PRIMARY_ADDITIONS = {
    "btvchattogram": ("https://drk6xq0vhn.gpcdn.net/hls/btv_ctg_720/index.m3u8", "BTVChattogram.bd", "Bangladesh"),
    "starnews": ("https://owrcovcrpy.gpcdn.net/bpk-tv/1710/output/index.m3u8", "StarNews.bd@SD", "Bangladesh"),
    "channel24": ("https://tvsen6.aynaott.com/ebbynsyhdbxc/index.m3u8", "Channel24.bd", "Bangladesh"),
}


def authorized_direct_primary_addition(info: str, url: str, target_group: str) -> bool:
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_DIRECT_PRIMARY_ADDITIONS.get(key)
    if not rule:
        return False
    expected_url, expected_id, expected_group = rule
    meta = attrs(info)
    return (
        group_of(info) == target_group == expected_group
        and url.strip() == expected_url
        and meta.get("tvg-id", "").strip() == expected_id
        and meta.get("channel-id", "").strip() == expected_id
    )


AUTHORIZED_DIRECT_BACKUP_ADDITIONS = {
    "zeebangla": ("https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8", "ZeeBangla.in@HD"),
    "arydigital": ("https://live.incableinternet.com/ary-digital/master.m3u8", "ary.digital.pk"),
    "peacetvbangla": ("https://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v3a1/mono.m3u8", "PeaceTVBangla.ae"),
    "tensports": ("https://cdn4.mjunoon.tv:8087/streamtest/157-3M/chunks.m3u8", "TenSports.pk"),
}


def is_authorized_direct_backup_addition(info: str, url: str) -> bool:
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_DIRECT_BACKUP_ADDITIONS.get(key)
    if not rule:
        return False
    expected_url, expected_id = rule
    meta = attrs(info)
    return (
        group_of(info) == "Backup"
        and url.strip() == expected_url
        and meta.get("tvg-id", "").strip() == expected_id
        and meta.get("channel-id", "").strip() == expected_id
    )


AUTHORIZED_REVIEW_TO_BACKUP_MIGRATIONS = {
    "ddkashir": "https://cdn.pishow.tv/ott/live/16/master.m3u8",
    "theqindia": "https://tvsen6.aynaott.com/3PjZZahm/index.m3u8",
}


def authorized_review_to_backup_target(
    info: str, url: str, original_group: str
) -> bool:
    """Authorize only exact Review-to-Backup alternates for represented identities."""
    key = normalize_name(display_name(info))
    expected_url = AUTHORIZED_REVIEW_TO_BACKUP_MIGRATIONS.get(key)
    return bool(
        original_group.strip() == "Review"
        and group_of(info) == "Backup"
        and expected_url
        and stream_url_key(url) == stream_url_key(expected_url)
    )



# Explicit owner-approved one-time Backup promotions for the 2026-12-06 master-playlist curation.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "rupashibanglatv": ("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ruposhibangla.stream/playlist.m3u8", "Bangladesh"),

    "channels": ("https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/channels.stream/live-orgin/channels.stream/playlist.m3u8", "Bangladesh"),
    "ddyadagiri": [
        ("https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/c89fa6d6f5864ac29670d6f91cb7e32a/index.m3u8", "Indian Entertainment"),
        ("https://fta.ektv.in/live/678/master.m3u8", "Review"),
    ],
    "deshbanglatv": ("https://play-gencdn.easypecker.com/gencdn/glaxytv/index.m3u8", "Bangladesh"),
    "eurosport1": ("http://88.212.7.14/live/test_esp1_hevc_tizen/playlist.m3u8", "Sports"),
    "matribhumi": ("https://live.playmax.live/matribhumi/index.m3u8", "Bangladesh"),
    "peacetvenglish": ("https://dzkyvlfyge.erbvr.com/PeaceTvEnglish/tracks-v4a1/mono.m3u8", "Religious"),
    "peacetvurdu": ("https://dzkyvlfyge.erbvr.com/PeaceTvUrdu/tracks-v4a1/mono.m3u8", "Religious"),
    "pitaaramovies": ("https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8?", "Indian Movies"),
    "setantasport": ("http://217.174.225.146/hls/ch004_720/index.m3u8", "Sports"),
    "sport1": ("http://212.102.38.45/live/test_sport1_25p/playlist.m3u8", "Sports"),
    "sport2": ("http://212.102.38.45/live/test_sport_2/playlist.m3u8", "Sports"),
    # Unpaired Backup identities are preserved in Review until verified/promoted.
    "beinsports": [
        ("http://ua.online24.pm/play/1101/350B326FB34F4B8/video.m3u8", "Review"),
        ("https://tvsen6.aynaott.com/beinsports/index.m3u8", "Review"),
    ],
    "channel24": ("https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8", "Review"),
    "choppertown": ("https://linear-11.frequency.stream/dist/glewedtv/11/hls/master/playlist.m3u8", "Review"),
    "radionorbatv": ("https://stream12.xdevel.com/video0s975885-2349/stream/playlist_dvr.m3u8", "Review"),
    "sanandatv": ("http://115.187.41.216:8080/sanandatv.ts", "Review"),
    "tvm3": ("http://livevideo.infomaniak.com/streaming/livecast/tvm3/playlist.m3u8", "Review"),
    "gtv": ("https://app.ncare.live/live-orgin/gazibdz.stream/live-orgin/gazibdz.stream/chunks.m3u8", "Review"),
})

# Owner-approved 2026-12-10 orphan Backup promotions. Exact channel identity + URL required.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "anandatv": ("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8", "Bangladesh"),
    "asiantv": ("https://drk6xq0vhn.gpcdn.net/hls/asian_tv.m3u8", "Bangladesh"),
    "atnbangla": ("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbd-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
    "banglatv": ("https://drk6xq0vhn.gpcdn.net/hls/bangla_tv_hd.m3u8", "Bangladesh"),
    "bijoytv": ("https://drk6xq0vhn.gpcdn.net/hls/bijoy_tv.m3u8", "Bangladesh"),
    "boishakhitv": ("https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8", "Bangladesh"),
    "channeli": ("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channeli-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
    "deshbanglatv": [("https://play-gencdn.easypecker.com/gencdn/glaxytv/index.m3u8", "Bangladesh"), ("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshbanglatv.stream/tracks-v1a1/mono.m3u8", "Bangladesh")],
    "ekattortv": ("https://nkafmbewiff.gpcdn.net/tile_1/master.m3u8", "Bangladesh"),
    "ekhontv": ("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/index.m3u8", "Bangladesh"),
    "ekusheytv": ("http://210.4.72.204/hls-live/livepkgr/_definst_/liveevent/livestream3.m3u8", "Bangladesh"),
    "globaltv": ("http://190.93.224.42/GLOBAL/index.m3u8", "Bangladesh"),
    "jamunatv": ("https://drk6xq0vhn.gpcdn.net/hls/jamuna_tv.m3u8", "Bangladesh"),
    "mohonatv": ("https://drk6xq0vhn.gpcdn.net/hls/mohona_tv.m3u8", "Bangladesh"),
    "mytv": ("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/mytv-up-off.stream/index.m3u8", "Bangladesh"),
    "news24": ("https://amg13643-amg13643c1-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c1-amgplt0016/playlist.m3u8", "Bangladesh"),
    "nexustv": ("https://drk6xq0vhn.gpcdn.net/hls/nexus_tv.m3u8", "Bangladesh"),
    "ntv": ("https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8", "Bangladesh"),
    "somoytv": ("https://tvsen5.aynaott.com/somoytv/tracks-v1a1/mono.m3u8", "Bangladesh"),
    "tsports": ("http://27.124.71.27/T-Sports/index.m3u8", "Bangladesh"),
})

AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({
    "channels": "Backup", "ddyadagiri": "Backup", "deshbanglatv": "Backup",
    "eurosport1": "Backup", "matribhumi": "Backup", "peacetvenglish": "Backup",
    "peacetvurdu": "Backup", "pitaaramovies": "Backup", "setantasport": "Backup",
    "sport1": "Backup", "sport2": "Backup",
    "beinsports": "Backup", "channel24": "Backup", "choppertown": "Backup",
    "radionorbatv": "Backup", "sanandatv": "Backup", "tvm3": "Backup",
    # Exact owner-approved orphan promotions from Backup.
    "anandatv": "Backup",
    "asiantv": "Backup",
    "atnbangla": "Backup",
    "banglatv": "Backup",
    "bijoytv": "Backup",
    "boishakhitv": "Backup",
    "channeli": "Backup",
    "deshbanglatv": "Backup",
    "ekattortv": "Backup",
    "ekhontv": "Backup",
    "ekusheytv": "Backup",
    "globaltv": "Backup",
    "jamunatv": "Backup",
    "mohonatv": "Backup",
    "mytv": "Backup",
    "news24": "Backup",
    "nexustv": "Backup",
    "ntv": "Backup",
    "somoytv": "Backup",
    "tsports": "Backup",
})
AUTHORIZED_NEW_CHANNEL_PROMOTIONS = {
    "acetv": ("https://2-fss-1.streamhoster.com/pl_154/amlst:205432-2055980/playlist.m3u8", "International"),
    "activatv": ("https://streamtv.mediasector.es/hls/activatv/index.m3u8", "International"),
    "avafamily": ("https://familyhls.avatv.live/hls/stream.m3u8", "International"),
    "avangtv": ("https://hls.avang.live/hls/stream.m3u8", "International"),
    "bangbangtv": ("https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/6a98fce2-bf4c-4bfb-91f4-c43851bb3801/manifest.m3u8", "Kids"),
    "barazatv": ("https://eco.streams.ovh:8081/barazatv/playlist.m3u8", "International"),
    "finesttv": ("https://media.finest.tv/hls/live.m3u8", "International"),
    "generationstv": ("https://event.vedge.infomaniak.com/livecast/ik:generation-tv/manifest.m3u8", "International"),
    "htv": ("http://45.171.64.30:6060/play/a012/index.m3u8", "International"),
    "ishtartv": ("https://stream.ishtartv.com/live/iShtarHD/playlist.m3u8", "International"),
    "latinzonetv": ("https://cdn.streamingcpanel.com:3784/live/latinzonetvlive.m3u8", "International"),
    "magictv": ("https://tv.broadcasting.ro/magictv/925f90db-5c88-4190-a53d-5163cdffe6f4.m3u8", "International"),
    "mas23tv": ("https://movil.ejeserver.com/live/mas23tv.m3u8", "International"),
    "nost": ("https://a-cdn.klowdtv.com/live2/nost_720p/playlist.m3u8", "International"),
    "p2mtv": ("https://vdo2.pro-fhi.net:3207/stream/play.m3u8", "International"),
    "paniktv": ("https://livetv.streams.ovh:1936/paniktv/paniktv/playlist.m3u8", "International"),
    "persianakore": ("https://korhls.persiana.live/hls/stream.m3u8", "International"),
    "punjabplus": ("https://punjabplustv.akamaized.net/punjabplustv/master.m3u8", "Indian Entertainment"),
    "rougetv": ("https://rougetv.vedge.infomaniak.com/livecast/rougetv/playlist.m3u8", "International"),
    "spektratv": ("https://cloudvideo.servers10.com:8081/8026/tracks-v1a1/index.m3u8", "International"),
    "surenatv": ("https://vs20.live.opencaster.com/surenatv_187f915a/index.m3u8", "International"),
    "taraftv": ("https://hls02ns.antenaplay.ro/hls/taraf-tv-sd/index.m3u8", "International"),
    "tensionstv": ("https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/9db01cea-0af6-4382-b2c6-e23525f6640d/manifest.m3u8", "International"),
    "tjiltv": ("https://hls-1zdhtxpm-livepush.akamaized.net/live_cdn/nsM12Xw0C1xXdJ/em0Wx71z-ec6EWJb/rewind-3600.m3u8", "International"),
    "tma": ("http://hls.tmacaraibes.com/live/index.m3u8", "International"),
    "tvexitos": ("https://streaming.grupomediosdelnorte.com:19360/tvexitos/tvexitos.m3u8", "International"),
    "urbanotv": ("https://59ef525c24caa.streamlock.net/tvurbano/tvurbano/chunklist_w248233257.m3u8", "International"),
    "venusmedia": ("https://tigocloud.desdeparaguay.net/venusmedia/venusmedia/playlist.m3u8", "International"),
    "zicotv": ("https://gjirafa-video-live.gjirafa.net/gjvideo-live/j3a-n14-2pf-g3s/index.m3u8", "International"),
    # Owner-directed 2026-12-10 exact New Channels promotions.
    "channelwin": ("https://cdn.smartstream.video/smartstream-us/channelwinlive/channelwinlive/playlist.m3u8", "Religious"),
    "citichannelonline": ("http://cloud.logichost.in:1935/live/citi/playlist.m3u8", "Indian Entertainment"),
    "ctv": ("https://stream.ottlive.co.in/ctv/index.m3u8", "Indian Music"),
    "epickids": ("https://cc-t8lqe1o99pszu.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-t8lqe1o99pszu/playlist.m3u8", "Kids"),
    "kasargodvision": ("https://live.skystream.in/live/kasaragodvsn/index.m3u8", "Indian Entertainment"),
    "malabarchannellive": ("http://cloud.logichost.in:1935/live/malabarnews/index.m3u8", "Indian Entertainment"),
    "malappuramcablevision": ("http://cloud.logichost.in:1935/live/mcvlive/playlist.m3u8", "Indian Entertainment"),
    "nvision": ("https://ipcloud.live/nvision/nvisionhd/index.m3u8", "Indian Entertainment"),
    "nantv": ("https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/nantv.stream/live-orgin/nantv.stream/playlist.m3u8", "Bangladesh"),
    "thejunglebook": ("https://cc-4bhi5osabejc9.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-4bhi5osabejc9/junglebook.m3u8", "Kids"),
}


# Owner-approved exact New Channels promotions for the 2026-12-21 queue.
AUTHORIZED_NEW_CHANNEL_PROMOTIONS.update({
    "btv": ("http://85.11.189.178:8080/bTV/index.m3u8", "Bangladesh"),
    "goldmines": ("https://tvsen3.aynaott.com/VamXuQH8/index.m3u8", "Indian Movies"),
    "indywoodtv": ("https://43wrzjnpqoxe-hls-live.wmncdn.net/indywood/indywoodtv/index.m3u8", "Indian Entertainment"),
    "kappatv": ("https://cdn.pishow.tv/ott/live/1123/master.m3u8", "Indian Entertainment"),
    "malabarchannellive": ("http://cloud.logichost.in:1935/live/malabarnews/index.m3u8", "Indian Entertainment"),
    "mntvmusic": ("https://mntv.livebox.co.in/musichls/live.m3u8", "Indian Music"),
    "moviesnow": ("http://27.124.71.27/Movies_Now/index.m3u8", "Indian Movies"),
    "mtvlocal": ("https://mumbai-edge.smartplaytv.in/MTV/index.m3u8", "Indian Entertainment"),
    "nagorik": ("https://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/3802.ts", "Bangladesh"),
    "news21bangla": ("http://103.190.133.68:1935/news21live/live/chunklist_w54225199.m3u8", "Bangladesh"),
    "news21banglatv": ("http://103.190.133.68:1935/news21live/live/playlist.m3u8", "Bangladesh"),
    "zbcinema": ("https://server.zillarbarta.com/ZBCINEMA/index.m3u8", "Indian Movies"),
})

def authorized_new_channel_promotion_target(info: str, url: str, original_group: str) -> str | None:
    """Authorize this owner-directed one-time New Channels -> primary migration."""
    if original_group.strip() != "New Channels":
        return None
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_NEW_CHANNEL_PROMOTIONS.get(key)
    if not rule:
        return None
    expected_url, target_group = rule
    if group_of(info) != target_group or stream_url_key(url) != stream_url_key(expected_url):
        return None
    return target_group




# Exact New Channels -> Review quarantines for uncertain, prohibited, or duplicate candidates.
AUTHORIZED_NEW_CHANNEL_TO_REVIEW_MIGRATIONS = {
    "b4ubhojpuri": ["https://p-tr1.planetcast.in/B4U_Bhojpuri/master.m3u8"],
    "zeebangla": ["https://livetv.shamon-cable.net:8443/ZEE-Bangla/index.m3u8"],
    "30atvclassicmovies": ["https://30a-tv.com/feeds/pzaz/30atvmovies.m3u8"],
    "californiamusicchannel": ["https://cmc-cmctv-cineverse.amagi.tv/playlist.m3u8"],
    "classiccinema": ["https://rpn.bozztv.com/gusa/gusa-classiccinema/index.m3u8"],
    "ddkashir": ["https://cdn.pishow.tv/ott/live/16/master.m3u8"],
    "eettvnot247": ["https://live.streamjo.com/eetlive/eettv.m3u8"],
    "filmriseclassictv": ["https://d2tv4k5moji5m7.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-lu4pzh9l4b57p/master.m3u8"],
    "filmrisewesterns": ["https://dz05z8iljgvbe.cloudfront.net/master.m3u8"],
    "harekrsnamusic": ["https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8"],
    "kcmusic": ["https://rtmp.bmlive.net/bms/kcmusic/index.m3u8"],
    "keralatodaytv": ["https://live.skystream.in/live/krlatoday/index.m3u8"],
    "maverickblackcinema": ["https://maverick-maverick-black-cinema-3-us.roku.wurl.tv/playlist.m3u8"],
    "mimusicapopular": ["http://190.60.32.178:8178/play/a07e/index.m3u8"],
    "movieskpvmld": ["https://2-fss-2.streamhoster.com/pl_120/206858-4412962-1/playlist.m3u8"],
    "nepal1396p": ["https://d1msejlow1t3l4.cloudfront.net/fta/nepal1/chunks.m3u8"],
    "nijamtvkb": ["https://nijamtv.indiamatrix.in/nijamtv/nijamtv.m3u8"],
    "pocketfilms": ["https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/6408f97591ee7861ab0d4839eefdbbee/0.m3u8","https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/e02a0ce5-6c42-4cca-bb53-e5cfecff74a9/0.m3u8"],
    "ptvsports": ["https://live.msnetworks.net/ptv-sports/master.m3u8"],
    "publictvfolkmusic": ["https://publictvtelugu.co.in/publictvfolkmusic_2/video.m3u8"],
    "rvtvfolksongs": ["https://vvsolutions-server14.in/siticablemovies_31/video.m3u8"],
    "tharunmovies": ["https://streaming.livebox.co.in/Tharunmovieshls/live.m3u8"],
    "theq": ["https://tvsen6.aynaott.com/3PjZZahm/index.m3u8"],
    "thikanatv": ["https://5dd3981940faa.streamlock.net:443/thikanatv/thikanatv/playlist.m3u8","https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8","https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/thikanatv.stream/tracks-v1a1/mono.m3u8"],
    "tlc": ["http://rgkkw.live:80/live/1Aoen7elp5/IgMJ60tmAa/36.ts"],
    "zbcartoon": ["https://server.zillarbarta.com/zbcatun/video.m3u8"],
}

def is_authorized_new_channel_to_review_migration(info: str, url: str, original_group: str) -> bool:
    if original_group.strip() != "New Channels" or group_of(info) != "Review":
        return False
    expected_urls = AUTHORIZED_NEW_CHANNEL_TO_REVIEW_MIGRATIONS.get(normalize_name(display_name(info)), [])
    return any(stream_url_key(url) == stream_url_key(expected) for expected in expected_urls)

# Exact owner-approved 2026-12-10 New Backups -> Backup migrations.
AUTHORIZED_NEW_BACKUP_TO_BACKUP_MIGRATIONS = {
    "bhojpuricinema": "https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8",
    "fgnchannel": "https://samitaorigin.tangotv.in/FGNCHANNEL/SAMITAORIGIN/index.m3u8",
    "minimax": "https://vodzong.mjunoon.tv:8087/streamtest/disckids-157-1/playlist.m3u8",
    "olitv": "https://hlslive.olidigital.in/olitv/olitv/index.m3u8",
    "safaritv": "https://fta.ektv.in/live/410/master.m3u8",
    "themovieclub": "https://mumbai-edge.smartplaytv.in/TheMovieClub/index.m3u8",
}

# Exact URLs currently queued for New Backups -> Backup migration.
# Multiple alternate endpoints may share one canonical channel identity.
AUTHORIZED_NEW_BACKUP_TO_BACKUP_MIGRATIONS.update({
    "7smusic": ["https://mumbai-edge.smartplaytv.in/7SMusic/index.m3u8","http://103.175.73.12:8080/live/771/master.m3u8"],
    "9xjhakaas": ["https://d3kdywbtdfbp9z.cloudfront.net/v1/manifest/93ce20f0f52760bf38be911ff4c91ed02aa2fd92/dff423e0-3c82-46d6-9ecb-3baa96b5694a/ec26ed6c-3d9d-47d3-ac70-d23e781adbdf/0.m3u8"],
    "aakaashaath": ["https://samitaorigin.tangotv.in/AAKASHAATH/SAMITAORIGIN/index.m3u8"],
    "alltimemovies": ["http://103.175.73.12:8080/live/54/54_0.m3u8"],
    "asianetcinema": ["https://p-tr1.planetcast.in/asianet/master.m3u8","https://d2de7cj2i2iwkc.cloudfront.net/asianet/master.m3u8"],
    "asianet": ["https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/AsianetHD.m3u8"],
    "asianetmiddleeast": ["https://samitaorigin.tangotv.in/ASIANETMIDDLEEAST/SAMITAORIGIN/index.m3u8","http://103.175.73.12:8080/live/697/master.m3u8"],
    "b4umovies": ["http://103.175.73.12:8080/live/43/43_0.m3u8"],
    "b4umusic": ["https://mumbai-edge.smartplaytv.in/B4uMusic/index.m3u8"],
    "dhoommusic": ["https://da86m1sqpm3o0.cloudfront.net/28072023/smil:dhoom.smil/playlist.m3u8"],
    "durontotv": ["https://livetv.shamon-cable.net:8443/Duronto/index.m3u8"],
    "epicbharat": ["http://103.175.73.12:8080/live/471/master.m3u8"],
    "etvcinema": ["https://d19no2mbkwydgn.cloudfront.net/v1/9f4a4268999d4404bcc570f313620c28/airtAOW5A.m3u8","https://d9cjzj20aa5ed.cloudfront.net/v1/master/9d43eacaed199f8d5883927e7aef514a8a08e108/ETV_CINEMA_H264-5_cloud_in/index.m3u8"],
    "etvmusic": ["https://d7exlqr5z2drf.cloudfront.net/v1/master/9d43eacaed199f8d5883927e7aef514a8a08e108/ETV_ABHIRUCHI_H264-5_cloud-in/index.m3u8","https://diy3vq1irs76a.cloudfront.net/78e9244a64104ef48987207cea0cf20b/index.m3u8"],
    "goldmines": ["https://tvsen6.aynaott.com/hKrngve2/index.m3u8","http://103.175.73.12:8080/live/53/53_0.m3u8","https://fta.ektv.in/live/53/53_0.m3u8"],
    "goldmines2": ["https://samitaorigin.tangotv.in/GOLDMINES2/SAMITAORIGIN/index.m3u8","https://fta.ektv.in/live/46/46_0.m3u8"],
    "goldminesaction": ["https://samitaorigin.tangotv.in/GOLDMINESACTION/SAMITAORIGIN/index.m3u8"],
    "goldminesbollywood": ["https://samitaorigin.tangotv.in/GOLDMINESBOLLYWOOD/SAMITAORIGIN/index.m3u8","https://fta.ektv.in/live/52/52_0.m3u8"],
    "goldminesmovies": ["https://fta.ektv.in/live/51/51_0.m3u8"],
    "gtcpunjabi": ["https://neotv.ottlive.co.in/gtcpunjabi/index.m3u8"],
    "insync": ["http://103.175.73.12:8080/live/160/master.m3u8"],
    "keralavision": ["https://samitaorigin.tangotv.in/KERALAVISION/SAMITAORIGIN/index.m3u8"],
    "mazhavilmanorama": ["https://samitaorigin.tangotv.in/MAZHAVILMANORAMAINT/SAMITAORIGIN/index.m3u8"],
    "mhonemovies": ["https://samitaorigin.tangotv.in/MHONEMOVIE/SAMITAORIGIN/index.m3u8"],
    "moviesphere": ["https://amg00353-lionsgatestudio-moviesphere-xumo-zh5u0.amagi.tv/playlist.m3u8"],
    "pasandtv": ["http://103.175.73.12:8080/live/708/master.m3u8"],
    "peartv": ["http://103.175.73.12:8080/live/695/master.m3u8"],
    "ptcmusic": ["https://cdn.pishow.tv/ott/live/1501/master.m3u8"],
    "publicmovies": ["http://103.175.73.12:8080/live/239/master.m3u8"],
    "sanatvnot247": ["https://galaxyott.live/hls/sanatv.m3u8"],
    "shemaroojosh": ["https://airtelapp.shemaroo.com/shemarooChumbakTV/smil:shemarooChumbakTVadp.smil/playlist.m3u8"],
    "shubhcinematv": ["https://samitaorigin.tangotv.in/SHUBHCINEMA/SAMITAORIGIN/index.m3u8"],
    "sirikannada": ["https://samitaorigin.tangotv.in/SIRIKANNADA/SAMITAORIGIN/index.m3u8"],
    "sonyaath": ["https://drk6xq0vhn.gpcdn.net/hls/sony_c1kn7tv9qm3lx5w_720/index.m3u8"],
    "spondon": ["https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/4f13c5ec-ea4e-4a11-aebe-c03654daf4bd/index.m3u8"],
    "sportoutdoortv": ["https://gto2000-sportoutdoortv-1-it.samsung.wurl.tv/playlist.m3u8"],
    "starjalsha": ["https://yupptvcatchupire.yuppcdn.net/preview/starjalsha/1800.m3u8"],
    "starmovies": ["http://tv.cloudcdn.me:80/live.ts?channelId=198&uid=4166&deviceMac=00%3A1A%3A79%3AF3%3A9F%3AF5"],
    "tsports": ["http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/130714.ts"],
    "teluguone": ["https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/4eda1f4a-c0ee-4273-adfe-17afc51977fc/playlist.m3u8"],
    "themovieclub2": ["https://cc-el8oh7stk6uz8.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-el8oh7stk6uz8/da024f5d-822c-45b6-b087-7bc55fa04ed9/3.m3u8"],
    "timetelevision": ["https://cdn.streamcast.xyz/timetv/index.m3u8"],
    "zeeaction": ["http://103.175.73.12:8080/live/270/master.m3u8"],
})

# Unpaired New Backups identities are promoted only on exact identity + URL.
AUTHORIZED_NEW_BACKUP_ORPHAN_PROMOTIONS = {
    "balleballe": ("https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8", "Indian Music"),
    "steelbirdmusic": ("http://cdn25.live247stream.com/steelbirdmusic/tv/playlist.m3u8", "Indian Music"),
}

def is_authorized_new_backup_to_backup_migration(info: str, url: str, original_group: str) -> bool:
    """Allow only exact owner-approved New Backups alternates to enter Backup."""
    if original_group.strip() != "New Backups" or group_of(info) != "Backup":
        return False
    expected_urls = AUTHORIZED_NEW_BACKUP_TO_BACKUP_MIGRATIONS.get(normalize_name(display_name(info)))
    if not expected_urls:
        return False
    if isinstance(expected_urls, str):
        expected_urls = [expected_urls]
    return any(stream_url_key(url) == stream_url_key(expected) for expected in expected_urls)


def authorized_new_backup_primary_promotion_target(info: str, url: str, original_group: str) -> str | None:
    """Allow an exact, owner-approved unpaired New Backups identity to become primary."""
    if original_group.strip() != "New Backups":
        return None
    rule = AUTHORIZED_NEW_BACKUP_ORPHAN_PROMOTIONS.get(normalize_name(display_name(info)))
    if not rule:
        return None
    expected_url, target_group = rule
    if group_of(info) != target_group or stream_url_key(url) != stream_url_key(expected_url):
        return None
    return target_group


# Owner-directed 2026-12-21 orphan Backup promotions. Each exact endpoint is
# promoted once; remaining alternatives stay in Backup and inherit the active identity.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "7xpunjabi": [
        ("https://cdn2.in/7xPunjabihls/live.m3u8", "Indian Music"),
        ("https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8", "Indian Music"),
    ],
    "espn": ("http://212.5.144.156:8080/espn/index.m3u8", "Sports"),
    "humtv": ("https://drk6xq0vhn.gpcdn.net/hls/hum_tv.m3u8", "Pakistani"),
    "manoranjantv": [
        ("https://fta.ektv.in/live/23/master.m3u8", "Indian Entertainment"),
        ("https://streams.tangotv.in/MANORANJANTV/ORIGIN/index.m3u8", "Indian Entertainment"),
    ],
    "sonyaath": ("https://drk6xq0vhn.gpcdn.net/hls/sony_c1kn7tv9qm3lx5w.m3u8", "Indian Bangla"),
})
AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({
    "7xpunjabi": "Backup",
    "espn": "Backup",
    "humtv": "Backup",
    "manoranjantv": "Backup",
    "sonyaath": "Backup",
})

# Owner-approved 2026-12-17 orphan Backup reconciliation.
# Exact normalized channel identity + exact URL are required by the protection guard.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "discovery": ("https://drk6xq0vhn.gpcdn.net/hls/discovery_hd.m3u8", "Documentaries"),
    "somoytv": [
        ("https://tvsen5.aynaott.com/somoytv/tracks-v1a1/mono.m3u8", "Bangladesh"),
        ("https://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/422.ts", "Bangladesh"),
    ],
    # Pakistani sports are excluded from the master playlist's eligible lineup;
    # keep these orphan feeds in Review rather than promoting them.
    "ptvsports": [
        ("http://103.16.24.4:8083/4.m3u8", "Sports"),
        ("https://live.msnetworks.net/ptv-sports/master.m3u8", "Review"),
    ],
})
AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({
    "discovery": "Backup",
    "somoytv": "Backup",
    "ptvsports": "Backup",
})

# Owner-approved 2026-12-21 orphan Backup promotions. Exact stream URL + normalized identity required.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "goldminesaction": ("https://samitaorigin.tangotv.in/GOLDMINESACTION/SAMITAORIGIN/index.m3u8", "Indian Movies"),
    "goldminesbollywood": ("https://samitaorigin.tangotv.in/GOLDMINESBOLLYWOOD/SAMITAORIGIN/index.m3u8", "Indian Movies"),
    "goldminesmovies": ("https://fta.ektv.in/live/51/51_0.m3u8", "Indian Movies"),
    "starmovies": ("http://tv.cloudcdn.me:80/live.ts?channelId=198&uid=4166&deviceMac=00%3A1A%3A79%3AF3%3A9F%3AF5", "International"),
    "themovieclub2": ("https://cc-el8oh7stk6uz8.akamaized.net/v1/manifest/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-el8oh7stk6uz8/da024f5d-822c-45b6-b087-7bc55fa04ed9/3.m3u8", "Indian Movies"),
})
AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({
    "goldminesaction": "Backup",
    "goldminesbollywood": "Backup",
    "goldminesmovies": "Backup",
    "starmovies": "Backup",
    "themovieclub2": "Backup",
})



# Owner-approved promotion for the sole true orphan. Exact URL, local logo and live probe required.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "rupashibanglatv": (
        "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ruposhibangla.stream/playlist.m3u8",
        "Bangladesh",
    ),
})
AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({"rupashibanglatv": "Backup"})

def authorized_backup_migration_target(info: str | dict[str, str], url: str) -> str | None:
    """Return the target group only for an explicitly allowlisted name + exact URL."""
    key = normalize_name(display_name(info))
    rule = AUTHORIZED_BACKUP_MIGRATIONS.get(key)
    if not rule:
        return None
    rules = rule if isinstance(rule, list) else [rule]
    for expected_url, target_group in rules:
        if stream_url_key(url) == stream_url_key(expected_url):
            return target_group
    return None



def is_permanently_removed(info: str) -> bool:
    # Normalize punctuation and quality suffixes so harmless name variants cannot
    # reintroduce a channel that is explicitly authorized for permanent removal.
    name = normalize_name(display_name(info))
    if name in {normalize_name(candidate) for candidate in PERMANENTLY_REMOVED_NAMES}:
        return True
    identifiers = {
        value.strip().casefold().split("@", 1)[0]
        for key, value in attrs(info).items()
        if key in {"tvg-id", "channel-id"} and value.strip()
    }
    return bool(identifiers & PERMANENTLY_REMOVED_IDS)


def canonical_url_base(url: str) -> str:
    parsed = urlsplit(stream_url_key(url))
    if not parsed.netloc or not parsed.path:
        return ""
    # This helper is used only for the owner-allowlisted Sparkle Movies
    # duplicate endpoint, whose known CDN route is case-insensitive. Do not use
    # it for general stream identity comparisons.
    path = parsed.path.casefold().rstrip("/")
    path = re.sub(r"\.(?:m3u8?|mpd)$", "", path, flags=re.IGNORECASE)
    return parsed.netloc.casefold() + path


def is_authorized_orphan_backup_removal(info: str, url: str) -> bool:
    """Authorize only an exact orphan Backup/New Backups identity and rejected endpoint."""
    a = attrs(info)
    if a.get("group-title", "").strip() not in {"Backup", "New Backups"}:
        return False
    ids = {
        value.strip().casefold()
        for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if value.strip()
    }
    candidate_url = stream_url_key(url)
    return any(
        channel_id in ids and candidate_url == stream_url_key(expected_url)
        for channel_id, expected_url in AUTHORIZED_ORPHAN_BACKUP_REMOVALS.items()
    )


def is_authorized_duplicate_backup(info: str, url: str) -> bool:
    """Allow only exact, reviewed Backup duplicates whose same URL remains primary."""
    if group_of(info) != "Backup":
        return False
    ids = {
        value.strip().casefold()
        for value in (attrs(info).get("tvg-id", ""), attrs(info).get("channel-id", ""))
        if value.strip()
    }
    if any(
        channel_id in ids and stream_url_key(url) == stream_url_key(expected_url)
        for channel_id, expected_url in AUTHORIZED_DUPLICATE_BACKUP_REMOVALS.items()
    ):
        return True
    # Existing one-off duplicate Backup removal remains narrowly allowlisted.
    if normalize_name(display_name(info)) != "sparklemovies":
        return False
    return canonical_url_base(url) == (
        "61fc4f1a40a342daa23f92141853b7b4.mediatailor.us-east-1.amazonaws.com"
        "/v1/master/04fd913bb278d8775298c26fdca9d9841f37601f/"
        "samsung-gb_sparklemovies/playlist"
    )



def is_authorized_primary_channel_removal(info: str, url: str) -> bool:
    """Authorize only the exact owner-selected primary channel row."""
    a = attrs(info)
    channel_ids = {
        value.strip()
        for value in (a.get("tvg-id", ""), a.get("channel-id", ""))
        if value.strip()
    }
    group = a.get("group-title", "").strip()
    return any(
        channel_id in AUTHORIZED_PRIMARY_CHANNEL_REMOVALS
        and group == AUTHORIZED_PRIMARY_CHANNEL_REMOVALS[channel_id][1]
        and stream_url_key(url) == stream_url_key(AUTHORIZED_PRIMARY_CHANNEL_REMOVALS[channel_id][0])
        for channel_id in channel_ids
    )

def is_authorized_dead_discovery_queue_removal(info: str, url: str) -> bool:
    """Allow only the exact queue row independently confirmed dead by discovery probes."""
    a = attrs(info)
    group = a.get("group-title", "").strip()
    identifiers = {
        value.strip().casefold()
        for key, value in a.items()
        if key in {"tvg-id", "channel-id"} and value.strip()
    }
    candidate_url = stream_url_key(url)
    return any(
        channel_id in identifiers
        and group == expected_group
        and candidate_url == stream_url_key(expected_url)
        for channel_id, (expected_url, expected_group)
        in AUTHORIZED_DEAD_DISCOVERY_QUEUE_REMOVALS.items()
    )


def is_authorized_removal(info: str, url: str) -> bool:
    return (
        is_authorized_primary_channel_removal(info, url)
        or is_authorized_dead_discovery_queue_removal(info, url)
        or is_permanently_removed(info)
        or is_authorized_duplicate_backup(info, url)
        or is_authorized_orphan_backup_removal(info, url)
    )

def count_unapproved_removed_url_occurrences(old_entries, current_entries) -> int:
    """Count missing URL occurrences, excluding only exact authorized removals."""
    old_urls = Counter(
        stream_url_key(url)
        for info, url in old_entries
        if url.strip() and not is_authorized_removal(info, url)
    )
    current_urls = Counter(
        stream_url_key(url)
        for _, url in current_entries
        if url.strip()
    )
    return sum(max(0, count - current_urls[url]) for url, count in old_urls.items())


def protected_primary_url_changes(old_entries, current_entries, primary_exceptions):
    """Return unexpected missing primary URLs in the audit's established report format."""
    old_primary_urls = Counter(
        stream_url_key(url)
        for info, url in old_entries
        if (
            url.strip()
            and attrs(info).get("group-title", "").strip() not in primary_exceptions
            and not is_authorized_removal(info, url)
        )
    )
    current_urls = Counter(
        stream_url_key(url)
        for _, url in current_entries
        if url.strip()
    )
    return [
        ("", url, "primary stream URL removed")
        for url, count in old_primary_urls.items()
        if current_urls[url] < count
    ]


def identity_keys(info: str) -> set[str]:
    a = attrs(info)
    keys = set()
    for key in ("tvg-id", "channel-id"):
        value = a.get(key, "").strip().casefold()
        if value:
            keys.add("id:" + value)
    name = normalize_name(display_name(info))
    if name:
        keys.add("name:" + name)
    return keys

def is_duplicate_primary_to_backup_migration(
    info: str, original_group: str, active_identity_keys: set[str]
) -> bool:
    """Keep an alternate feed in Backup only while its same identity stays primary."""
    if group_of(info) != "Backup" or original_group.strip() in PROTECTED:
        return False
    if original_group.strip() in {"Adult", "New Channels", "New Backups", "New Backup"}:
        return False
    return bool(identity_keys(info) & active_identity_keys)


def parse(text: str) -> tuple[list[str], list[list[str]]]:
    preamble: list[str] = []
    records: list[list[str]] = []
    current: list[str] | None = None
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            if current is not None:
                records.append(current)
            current = [line]
        elif current is None:
            preamble.append(line)
        else:
            current.append(line)
    if current is not None:
        records.append(current)
    return preamble, records


def url_of(record: list[str]) -> str:
    return next(
        (line.strip() for line in record[1:]
         if line.strip().lower().startswith(("http://", "https://"))),
        "",
    )


ATTRIBUTE_ORDER = (
    "tvg-id", "tvg-name", "tvg-logo", "tvg-chno",
    "channel-id", "tvg-country", "tvg-language", "group-title",
)


def canonical_extinf(info: str) -> str:
    comma = -1
    quoted = False
    for index, char in enumerate(info):
        if char == '"':
            quoted = not quoted
        elif char == ',' and not quoted:
            comma = index
            break
    if comma < 0:
        return info
    head, display = info[:comma], info[comma:]
    duration = re.match(r"^#EXTINF:\S+", head)
    if not duration:
        return info
    pairs = list(re.finditer(r'([A-Za-z0-9_-]+)="([^"]*)"', head))
    if not pairs:
        return info
    rank = {key: index for index, key in enumerate(ATTRIBUTE_ORDER)}
    found = [(match.group(1), match.group(2), index) for index, match in enumerate(pairs)]
    found.sort(key=lambda item: (rank.get(item[0], len(rank)), item[2]))
    return duration.group(0) + " " + " ".join(
        f'{key}="{value}"' for key, value, _ in found
    ) + display


def serialize(preamble: list[str], records: list[list[str]]) -> str:
    flattened = []
    for record in records:
        for index, line in enumerate(record):
            flattened.append(canonical_extinf(line) if index == 0 else line)
    return "\n".join(preamble + flattened).rstrip() + "\n"


def classify_backup(info: str) -> str:
    """Choose a published category for a Backup-only channel."""
    a = attrs(info)
    name = normalize_name(display_name(info))
    country = a.get("tvg-country", "").strip().upper()
    language = a.get("tvg-language", "").strip().casefold()

    # Explicit destinations for reviewed orphaned streams.
    explicit_group = {
        "7xpunjabi": "Indian Music",
        "banglacinema": "Indian Movies",
        "fashionone": "International",
        "ptvsports": "Pakistani",
        "starsportsselect1": "Sports",
    }.get(name)
    if explicit_group:
        return explicit_group

    sports = (
        "sport", "sports", "espn", "star sports", "ten sports", "tsports",
        "sony sports", "sony ten", "willow", "bein sports", "supersport",
        "cricket", "football"
    )
    kids = (
        "kids", "cartoon", "nickelodeon", "nick", "pogo", "sonic",
        "hungama", "disney junior", "baby tv", "discovery kids"
    )
    religious = (
        "madani", "quran", "quran", "islam", "islamic", "deen", "peace tv",
        "noor", "huda", "ummah", "christian", "church", "gospel"
    )
    documentary = (
        "discovery", "nat geo", "national geographic", "animal planet",
        "wildlife", "history tv", "history channel", "science", "travelxp",
        "documentary"
    )
    movies = (
        "movie", "movies", "cinema", "film", "filmy", "plex", "bollywood",
        "hollywood", "cineplex"
    )
    music = (
        "music", "mtv", "9xm", "mastiii", "b4u music", "songs", "beats"
    )

    def has_any(words: tuple[str, ...]) -> bool:
        return any(normalize_name(word) in name for word in words)

    if has_any(sports):
        return "Sports"
    if has_any(kids):
        return "Kids"
    if has_any(religious):
        return "Religious"
    if has_any(documentary):
        return "Documentaries"

    if country == "BD":
        return "Bangladesh"
    if country == "PK":
        return "Pakistani"
    if country == "IN":
        if language in {"ben", "bn", "bengali"} or any(x in name for x in ("bangla", "bengali", "kolkata")):
            return "Indian Bangla"
        if has_any(movies):
            return "Indian Movies"
        if has_any(music):
            return "Indian Music"
        return "Indian Entertainment"

    if country in {"GB", "CA", "US", "AU", "AE", "SA", "SG", "MY"} and language in {"ben", "bn", "bengali"}:
        return "Bangladesh"
    if has_any(movies):
        return "International"
    return "International"


def assign_primary_number(info: str, used: set[int], next_number: int) -> tuple[str, int]:
    a = attrs(info)
    existing = a.get("tvg-chno", "").strip()
    if existing.isdigit() and int(existing) > 0 and int(existing) not in used:
        used.add(int(existing))
        return info, max(next_number, int(existing) + 1)
    while next_number in used:
        next_number += 1
    info = set_attr(info, "tvg-chno", str(next_number))
    used.add(next_number)
    return info, next_number + 1



def merge_safe_local_logo_repairs(
    current_records: list[list[str]],
    snapshot_records: list[list[str]],
    baseline: list[dict[str, str]],
) -> int:
    """Retain only an existing local-logo repair when a protected row's old asset is missing.

    The channel identity, group, and stream URL are not modified. External and
    placeholder logos are never accepted by this exception.
    """
    current_by_url: dict[str, list[str]] = {}
    for record in current_records:
        url = stream_url_key(url_of(record))
        if url and group_of(record[0]) in PROTECTED:
            current_by_url.setdefault(url, record)

    repairs = 0
    for record in snapshot_records:
        url = stream_url_key(url_of(record))
        candidate = current_by_url.get(url)
        if not candidate or group_of(candidate[0]) != group_of(record[0]):
            continue
        old_logo = attrs(record[0]).get("tvg-logo", "").strip()
        new_logo = attrs(candidate[0]).get("tvg-logo", "").strip()
        if not old_logo.startswith(RAW_BASE) or not new_logo.startswith(RAW_BASE):
            continue
        old_filename = Path(urlsplit(old_logo.split("?", 1)[0]).path).name
        new_filename = Path(urlsplit(new_logo.split("?", 1)[0]).path).name
        if not old_filename or (LOGOS / old_filename).is_file():
            continue
        if not new_filename or new_logo == old_logo or not (LOGOS / new_filename).is_file():
            continue

        record[0] = set_attr(record[0], "tvg-logo", new_logo)
        for item in baseline:
            if (
                stream_url_key(str(item.get("url", ""))) == url
                and str(item.get("group", "")).strip() == group_of(record[0])
            ):
                item["info"] = set_attr(str(item.get("info", "")), "tvg-logo", new_logo)
        repairs += 1
    return repairs

def restore() -> None:
    if not SNAPSHOT.is_file() or not BASELINE.is_file():
        raise SystemExit(
            "ERROR: protected-review snapshot or playlist baseline is missing; "
            "refusing to alter the playlist."
        )

    current_text = PLAYLIST.read_text(encoding="utf-8-sig")
    snapshot_text = SNAPSHOT.read_text(encoding="utf-8")
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    preamble, current_records = parse(current_text)
    _, snapshot_records = parse(snapshot_text)
    unnumbered_groups = {"Backup", "Review", "Not Playing", "New Channels", "New Backups", "New Backup"}
    for record in current_records + snapshot_records:
        if group_of(record[0]) in unnumbered_groups:
            record[0] = remove_attr(record[0], "tvg-chno")
    for item in baseline:
        if str(item.get("group", "")).strip() in unnumbered_groups:
            item["info"] = remove_attr(str(item.get("info", "")), "tvg-chno")
            item["number"] = ""
    queue_groups = {"Backup", "Review", "Not Playing", "New Channels", "New Backups", "New Backup", "Adult"}
    current_active_identity_keys: set[str] = set()
    for record in current_records:
        if group_of(record[0]) not in queue_groups:
            current_active_identity_keys.update(identity_keys(record[0]))

    if any(group_of(record[0]) not in PROTECTED for record in snapshot_records):
        raise SystemExit("ERROR: protected snapshot contains a non-protected group; refusing restore.")

    snapshot_records = [
        record for record in snapshot_records
        if not is_authorized_removal(record[0], url_of(record))
    ]
    repaired_protected_logos = merge_safe_local_logo_repairs(current_records, snapshot_records, baseline)
    snapshot_urls = [stream_url_key(url_of(record)) for record in snapshot_records]
    if any(not url for url in snapshot_urls) or len(snapshot_urls) != len(set(snapshot_urls)):
        raise SystemExit("ERROR: protected snapshot contains a missing or duplicate URL; refusing restore.")
    protected_occurrences_to_restore = Counter(snapshot_urls)

    baseline_by_url: dict[str, dict[str, str]] = {}
    primary_identity_keys: set[str] = set()
    for item in baseline:
        url = str(item.get("url", "")).strip()
        info = str(item.get("info", ""))
        group = str(item.get("group", "")).strip()
        if url:
            key = stream_url_key(url)
            if key in baseline_by_url:
                raise SystemExit(
                    f"ERROR: baseline contains repeated stream URL for {url}; refusing ambiguous restore."
                )
            baseline_by_url[key] = {"url": url, "group": group, "info": info}
        if group in PRIMARY_GROUPS and info and not is_authorized_removal(info, url):
            primary_identity_keys.update(identity_keys(info))

    used_numbers: set[int] = set()
    for record in current_records:
        a = attrs(record[0])
        if group_of(record[0]) in PROTECTED or is_authorized_removal(record[0], url_of(record)):
            continue
        n = a.get("tvg-chno", "").strip()
        if n.isdigit() and int(n) > 0:
            used_numbers.add(int(n))
    for record in snapshot_records:
        a = attrs(record[0])
        if group_of(record[0]) in PROTECTED or is_authorized_removal(record[0], url_of(record)):
            continue
        n = a.get("tvg-chno", "").strip()
        if n.isdigit() and int(n) > 0:
            used_numbers.add(int(n))
    next_number = max(used_numbers, default=0) + 1

    active_records: list[list[str]] = []
    unexpected_backup: list[list[str]] = []
    unexpected_review: list[list[str]] = []
    migrated_backup: list[list[str]] = []
    restored_from_queue = 0
    reclassification_reverted = 0
    migrated_count = 0
    review_promoted_count = 0
    migration_counts: Counter[str] = Counter()
    migrated_urls: set[str] = set()
    permanently_removed_count = 0

    def process_record(record: list[str], from_snapshot: bool = False) -> None:
        nonlocal next_number, restored_from_queue, reclassification_reverted, migrated_count, review_promoted_count, permanently_removed_count
        url = url_of(record)
        if is_authorized_removal(record[0], url):
            permanently_removed_count += 1
            return
        key = stream_url_key(url)
        current_group = group_of(record[0])
        original = baseline_by_url.get(key)

        if original and original["group"] in PROTECTED and protected_occurrences_to_restore[key] > 0:
            target_group = authorized_backup_migration_target(record[0], url)
            migration_source = AUTHORIZED_MIGRATION_SOURCE_GROUPS.get(
                normalize_name(display_name(record[0])), "Backup"
            )
            review_target = authorized_review_to_primary_target(
                record[0], url, original["group"]
            )
            if (
                original["group"] == migration_source
                and target_group
                and current_group == target_group
            ):
                # Keep only a reviewed exact-identity migration out of Backup.
                protected_occurrences_to_restore[key] -= 1
                migrated_urls.add(key)
                migrated_count += 1
                migration_counts[current_group] += 1
            elif review_target and current_group == review_target:
                # A stream proven reachable again leaves Review for its verified group.
                protected_occurrences_to_restore[key] -= 1
                migrated_urls.add(key)
                review_promoted_count += 1
                migration_counts[current_group] += 1
            elif current_group == "Review" and is_authorized_primary_to_review_migration(
                record[0], url, original["group"]
            ):
                # Sensitive Backup routes may be quarantined without exposing
                # their raw credentials in a permanent URL allowlist.
                protected_occurrences_to_restore[key] -= 1
                migrated_urls.add(key)
                migrated_count += 1
                migration_counts["Review"] += 1
            else:
                protected_occurrences_to_restore[key] -= 1
                restored_from_queue += 1
                return

        if original and current_group in PROTECTED and original["group"] not in PROTECTED:
            if not (
                is_authorized_primary_to_backup_migration(record[0], url, original["group"])
                or is_duplicate_primary_to_backup_migration(record[0], original["group"], current_active_identity_keys)
                or (is_authorized_new_backup_to_backup_migration(record[0], url, original["group"]) and bool(identity_keys(record[0]) & primary_identity_keys))
                or is_authorized_primary_to_review_migration(record[0], url, original["group"])
            ):
                record[0] = original["info"]
                current_group = group_of(record[0])
                reclassification_reverted += 1

        if current_group == "Backup":
            # A current Backup record not represented in the snapshot stays in
            # the review queue; routine maintenance must not promote it.
            unexpected_backup.append(record)
        elif current_group in {"Review", "Not Playing"}:
            if current_group == "Not Playing":
                record[0] = set_attr(record[0], "group-title", "Review")
            unexpected_review.append(record)
        else:
            active_records.append(record)

    for record in current_records:
        process_record(record)

    snapshot_backup: list[list[str]] = []
    snapshot_review: list[list[str]] = []
    for record in snapshot_records:
        if is_authorized_removal(record[0], url_of(record)):
            permanently_removed_count += 1
            continue
        group = group_of(record[0])
        if stream_url_key(url_of(record)) in migrated_urls:
            # Do not restore a snapshot copy of any explicitly migrated record.
            continue
        if group == "Backup":
            # Every other Backup entry remains protected and is restored.
            snapshot_backup.append(record)
        elif group in {"Review", "Not Playing"}:
            if group == "Not Playing":
                record[0] = set_attr(record[0], "group-title", "Review")
            snapshot_review.append(record)

    # Canonical order: curated primary groups, Backup, discovery queues, then Review.
    queue_groups = {"New Channels", "New Backups", "New Backup"}
    active_primary = [
        record for record in active_records if group_of(record[0]) not in queue_groups
    ]
    active_queues = [
        record for record in active_records if group_of(record[0]) in queue_groups
    ]
    final_records = (
        active_primary
        + migrated_backup
        + snapshot_backup
        + unexpected_backup
        + active_queues
        + snapshot_review
        + unexpected_review
    )
    new_text = serialize(preamble, final_records)
    if new_text != current_text:
        PLAYLIST.write_text(new_text, encoding="utf-8", newline="\n")

    # These allowlisted removals are explicit user-authorized exceptions. Update
    # temporary safety artifacts by channel identity, while protecting every other
    # stream URL even if it happens to be shared by another record.
    has_authorized_removals = any(
        is_authorized_removal(str(item.get("info", "")), str(item.get("url", "")))
        for item in baseline
    ) or any(is_authorized_removal(record[0], url_of(record)) for record in snapshot_records)
    # Persist safe logo-only metadata repairs to both safety references.
    filtered_baseline = (
        [
            item for item in baseline
            if not is_authorized_removal(str(item.get("info", "")), str(item.get("url", "")))
        ] if has_authorized_removals else baseline
    )
    filtered_snapshot = (
        [
            record for record in snapshot_records
            if not is_authorized_removal(record[0], url_of(record))
        ] if has_authorized_removals else snapshot_records
    )
    BASELINE.write_text(
        json.dumps(filtered_baseline, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    SNAPSHOT.write_text(
        serialize([], filtered_snapshot) if filtered_snapshot else "",
        encoding="utf-8",
    )

    print(
        "Protected review restore: "
        f"snapshot_backup={len(snapshot_backup)} "
        f"snapshot_review={len(snapshot_review)} "
        f"restored_exact={restored_from_queue} "
        f"primary_reclassifications_reverted={reclassification_reverted} "
        f"backup_migrated={migrated_count} "
        f"review_promoted={review_promoted_count} "
        f"migration_groups={dict(sorted(migration_counts.items()))} "
        f"unexpected_backup_retained={len(unexpected_backup)} "
        f"unexpected_review_retained={len(unexpected_review)} "
        f"permanently_removed={permanently_removed_count} "
        f"verified_protected_logo_repairs={repaired_protected_logos}"
    )


AUTHORIZED_REVIEW_TO_PRIMARY_MIGRATIONS["durontotv"] = (
    "https://tvsen5.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.fmp4.m3u8",
    "Review",
    "Kids",
)


# Owner-approved orphan Backup promotions requested on 2027-01-02.
# One primary per channel identity; additional same-ID feeds remain Backup.
AUTHORIZED_BACKUP_MIGRATIONS.update({
    "dhinchaak": ("https://tvsen6.aynaott.com/a2cKGQtB/index.m3u8?e=1784102597&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=18f202477e23fba0f1d6d5e94ac5c4f3", "Indian Movies"),
    "anandatv": [("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8", "Bangladesh"), ("http://live-stream.amarbanglatv.in:8080/hls/sanandatv/index.m3u8", "Bangladesh")],
    "atnbangla": [("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbd-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"), ("https://tvsen5.aynaott.com/xftySRGEbmGTSB/index.m3u8", "Bangladesh")],
    "atnbanglauk": ("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8", "Bangladesh"),
    "channel1": ("https://drk6xq0vhn.gpcdn.net/hls/channel_1_hd.m3u8", "Bangladesh"),
    "channeli": [("https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channeli-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"), ("https://nkafmbewiff.gpcdn.net/tile_5/master.m3u8", "Bangladesh")],
    "dbcnews": ("https://tvsen6.aynaott.com/pF66TkzxfnunGS/index.m3u8", "Bangladesh"),
    "deshtv": ("https://tvsen6.aynaott.com/ryFkXfhmSFDfggA/index.m3u8", "Bangladesh"),
    "ekhontv": [("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/index.m3u8", "Bangladesh"), ("https://tvsen6.aynaott.com/fbgZdfyjudjdjDDFHn56/index.m3u8", "Bangladesh")],
    "etvplus": ("https://yupplivegcpusa.yuppcdn.net/100823/smil:etvplus.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b", "Indian Entertainment"),
    "iqrabangla": ("https://cd198.anystream.uk:9092/iqapp/iq53la/chunks.m3u8", "Religious"),
    "keralavision": ("https://mumt03.tangotv.in/Dsly5z3HKERALAVISION/index.m3u8", "Indian Entertainment"),
    "madanitvbangla": ("https://tvsen7.aynaott.com/MadaniTV/index.m3u8?e=1784102568&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=53ed67e964fe885411421a49f01856fb", "Religious"),
    "musicbangla": ("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/musicbangla2025.stream/playlist.m3u8", "Bangladesh"),
    "mytv": [("http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/mytv-up-off.stream/index.m3u8", "Bangladesh"), ("https://tvsen6.aynaott.com/XMpHxfjAShSDg/index.m3u8", "Bangladesh")],
})
AUTHORIZED_MIGRATION_SOURCE_GROUPS.update({
    "alltimemovies": "Backup",
    "anandatv": "Backup",
    "atnbangla": "Backup",
    "atnbanglauk": "Backup",
    "channel1": "Backup",
    "channeli": "Backup",
    "dbcnews": "Backup",
    "deshtv": "Backup",
    "ekhontv": "Backup",
    "etvplus": "Backup",
    "iqrabangla": "Backup",
    "keralavision": "Backup",
    "madanitvbangla": "Backup",
    "musicbangla": "Backup",
    "mytv": "Backup",
})

if __name__ == "__main__":
    restore()
