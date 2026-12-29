# Owner-approved post-repair Review/Backup reconciliation run (2026-12-02).
#!/usr/bin/env python3
"""Daily International playlist stream monitor and three-day retirement policy."""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
import re
import socket
import ssl
import time
import unicodedata
from collections import Counter, defaultdict

import reorganize_international_playlist as international_policy
from stream_url_identity import stream_endpoint_family_key
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

PLAYLIST = Path("International-Playlist.m3u")
MASTER_PLAYLIST = Path("IPTV-Playlist.m3u")
HISTORY = Path("reports/international-stream-health-history.json")
REPORT = Path("reports/international-stream-health.md")
RETIRED_ENDPOINTS_FILE = Path("config/discovery-retired-endpoints.json")
REVIEW = "Review"
FAILURE_LIMIT = 3
INCONCLUSIVE_REVIEW_LIMIT = 3
WORKERS = 48
TIMEOUT = 8
RETRIES = 2
READ_BYTES = 8192
DEFINITIVE_HTTP = {404, 410}
INCONCLUSIVE_HTTP = set(range(400, 600)) - DEFINITIVE_HTTP
SECRET_QUERY = {
    "token", "access_token", "refresh_token", "sig", "signature", "jwt",
    "session", "key", "api_key", "apikey", "authorization", "auth",
    "client_secret", "hdnts", "expires", "e", "username", "user",
    "password", "passwd", "pass",
}
ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')


def attrs(info):
    return dict(ATTR.findall(info))


def name_of(info):
    a = attrs(info)
    return (a.get("tvg-name") or info.rsplit(",", 1)[-1]).strip()


def group_of(info):
    return attrs(info).get("group-title", "").strip()


def set_group(info, group):
    p = re.compile(r'(\bgroup-title=")[^"]*(")')
    if p.search(info):
        return p.sub(lambda m: m.group(1) + group + m.group(2), info, count=1)
    return re.sub(r"^(#EXTINF:\S+)", lambda m: m.group(1) + f' group-title="{group}"', info, count=1)

def set_original_group(info, group):
    """Retain the source group when health moves a row into Review."""
    p = re.compile(r'(\bx-original-group=")[^"]*(")')
    if p.search(info):
        return p.sub(lambda m: m.group(1) + group + m.group(2), info, count=1)
    return re.sub(
        r"^(#EXTINF:\S+)",
        lambda m: m.group(1) + f' x-original-group="{group}"',
        info,
        count=1,
    )


def parse(text):
    pre, blocks, current = [], [], None
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is None:
            pre.append(line)
        else:
            current.append(line)
    if current is not None:
        blocks.append(current)
    return pre, blocks


def urls(block):
    return [s.strip() for s in block[1:] if s.strip().startswith(("http://", "https://"))]


def master_primary_stream_urls(master_text=None):
    """Return exact stream URLs still protected by the owner's Master primary playlist."""
    if master_text is None:
        if not MASTER_PLAYLIST.is_file():
            return set()
        master_text = MASTER_PLAYLIST.read_text(encoding="utf-8-sig")
    _, master_blocks = parse(master_text)
    excluded = {"backup", "review", "new channels", "new backup", "new backups"}
    return {
        url
        for block in master_blocks
        if group_of(block[0]).casefold() not in excluded
        for url in urls(block)
    }


def master_primary_identity_keys(master_text=None):
    """Return stable IDs and normalized names for every Master primary identity."""
    if master_text is None:
        if not MASTER_PLAYLIST.is_file():
            return set()
        master_text = MASTER_PLAYLIST.read_text(encoding="utf-8-sig")
    _, master_blocks = parse(master_text)
    excluded = {"backup", "review", "new channels", "new backup", "new backups"}
    keys = set()
    for block in master_blocks:
        a = attrs(block[0])
        if group_of(block[0]).casefold() in excluded:
            continue
        for field in ("tvg-id", "channel-id"):
            value = str(a.get(field) or "").strip().casefold()
            if value:
                keys.add("id:" + value)
        normalized = norm_name(name_of(block[0]))
        if normalized:
            keys.add("name:" + normalized)
    return keys


def norm_name(s):
    s = unicodedata.normalize("NFKD", str(s or "")).casefold()
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "", s)


def stream_key(info, url):
    """Fingerprint a stream without persisting signed URL or credentials."""
    p = urlsplit(url.strip())
    host = (p.hostname or "").casefold()
    try:
        port = p.port
    except ValueError:
        port = None
    netloc = host + (f":{port}" if port else "")
    path = re.sub(
        r"(?i)(/(?:live|movie|series|timeshift)/)[^/]+/[^/]+/",
        r"\1{user}/{password}/",
        p.path,
    )
    query = sorted(
        (k.casefold(), v) for k, v in parse_qsl(p.query, keep_blank_values=True)
        if k.casefold() not in SECRET_QUERY
    )
    safe = urlunsplit((p.scheme.casefold(), netloc, path, urlencode(query), ""))
    a = attrs(info)
    identity = "|".join((
        (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold(),
        a.get("tvg-country", "").strip().upper(),
        norm_name(name_of(info)),
        safe,
    ))
    return hashlib.sha256(identity.encode()).hexdigest()


def headers_for(block):
    a = attrs(block[0])
    h = {
        "User-Agent": a.get("http-user-agent") or "BDIX-IPTV-International-Health/1.0",
        "Accept": "*/*",
        "Range": f"bytes=0-{READ_BYTES - 1}",
        "Connection": "close",
    }
    if a.get("http-referrer"):
        h["Referer"] = a["http-referrer"]
    if a.get("http-origin"):
        h["Origin"] = a["http-origin"]
    for line in block[1:]:
        m = re.match(r"^\s*#EXTVLCOPT:http-(user-agent|referrer|origin)=(.*)$", line, re.I)
        if m:
            h[{"user-agent": "User-Agent", "referrer": "Referer", "origin": "Origin"}[m.group(1).lower()]] = m.group(2).strip()
    return h


def fetch(url, headers):
    try:
        req = Request(url, headers=headers)
        with urlopen(req, timeout=TIMEOUT) as r:
            return {
                "kind": "response", "status": int(getattr(r, "status", 200) or 200),
                "data": r.read(READ_BYTES), "type": str(r.headers.get("Content-Type", "")),
                "url": str(r.geturl()),
            }
    except HTTPError as e:
        return {"kind": "http", "status": e.code, "data": b"", "type": ""}
    except URLError as e:
        why = e.reason
        if isinstance(why, socket.gaierror):
            label = "DNS"
        elif isinstance(why, ssl.SSLError):
            label = "TLS"
        elif isinstance(why, (TimeoutError, socket.timeout)):
            label = "Timeout"
        elif isinstance(why, (ConnectionError, ConnectionResetError, ConnectionRefusedError)):
            label = "Connection"
        else:
            label = "Network"
        return {"kind": "network", "status": 0, "data": b"", "type": "", "error": label}
    except (TimeoutError, socket.timeout):
        return {"kind": "network", "status": 0, "data": b"", "type": "", "error": "Timeout"}
    except ssl.SSLError:
        return {"kind": "network", "status": 0, "data": b"", "type": "", "error": "TLS"}
    except Exception:
        return {"kind": "network", "status": 0, "data": b"", "type": "", "error": "Other"}


def http_state(status):
    return "fail" if int(status) in DEFINITIVE_HTTP else "inconclusive"


def probe_resource(url, headers, depth=0):
    r = fetch(url, headers)
    if r["kind"] == "http":
        return {"state": http_state(r["status"]), "status": r["status"], "reason": f"HTTP {r['status']}", "type": r["type"], "bytes": 0}
    if r["kind"] == "network":
        return {"state": "inconclusive", "status": 0, "reason": r.get("error", "Network"), "type": "", "bytes": 0}
    status, data, ctype = r["status"], r["data"], (r["type"] or "").casefold()
    if status >= 400:
        return {"state": http_state(status), "status": status, "reason": f"HTTP {status}", "type": ctype, "bytes": len(data)}
    if not data:
        return {"state": "inconclusive", "status": status, "reason": "Empty response; not proof of a dead stream", "type": ctype, "bytes": 0}
    sample = data.lstrip(b"\xef\xbb\xbf \t\r\n")
    low = sample[:1024].lower()
    if low.startswith((b"<!doctype html", b"<html", b"<head", b"<body")) or "text/html" in ctype or "application/json" in ctype or "text/json" in ctype:
        return {"state": "inconclusive", "status": status, "reason": "HTML/JSON response may be an access restriction, not media", "type": ctype, "bytes": len(data)}
    if any(x in low for x in (b"access denied", b"unauthorized", b"forbidden", b"stream unavailable", b"channel offline")):
        return {"state": "inconclusive", "status": status, "reason": "Access-restricted/provider-denial response", "type": ctype, "bytes": len(data)}

    final_url = r.get("url", url)
    final_path = urlsplit(final_url).path.casefold()
    hls = sample.startswith(b"#EXTM3U") or "mpegurl" in ctype or final_path.endswith(".m3u8")
    if hls:
        if depth >= 2:
            return {"state": "inconclusive", "status": status, "reason": "HLS nesting limit; media status unconfirmed", "type": ctype, "bytes": len(data)}
        lines = sample.decode("utf-8", "replace").splitlines()
        resources = [s.strip() for s in lines if s.strip() and not s.lstrip().startswith("#")]
        if not resources:
            return {"state": "inconclusive", "status": status, "reason": "HLS manifest has no accessible media resources", "type": ctype, "bytes": len(data)}
        inconclusive = None
        last_failure = None
        for item in resources[:2]:
            target = urljoin(final_url, item)
            if urlsplit(target).scheme.casefold() not in {"http", "https"}:
                continue
            child = probe_resource(target, headers, depth + 1)
            if child["state"] == "ok":
                return {"state": "ok", "status": child["status"], "reason": "HLS media segment reachable", "type": child["type"] or ctype, "bytes": child["bytes"]}
            if child["state"] == "inconclusive":
                inconclusive = child
            else:
                last_failure = child
        return inconclusive or last_failure or {"state": "inconclusive", "status": status, "reason": "No media segment could be conclusively checked", "type": ctype, "bytes": len(data)}

    if "dash+xml" in ctype or sample[:256].lstrip().startswith(b"<?xml"):
        if b"<MPD" in sample[:4096] and (b"<Segment" in sample or b"<BaseURL" in sample):
            return {"state": "ok", "status": status, "reason": "DASH manifest reachable", "type": ctype, "bytes": len(data)}
        if "dash+xml" in ctype:
            return {"state": "inconclusive", "status": status, "reason": "Invalid/unrecognized DASH manifest; endpoint status inconclusive", "type": ctype, "bytes": len(data)}
    return {"state": "ok", "status": status, "reason": "Media bytes received", "type": ctype, "bytes": len(data)}


def probe(url, headers):
    result = {"state": "fail", "status": 0, "reason": "No probe result", "type": "", "bytes": 0}
    for attempt in range(RETRIES):
        result = probe_resource(url, headers)
        if result["state"] in {"ok", "inconclusive"}:
            return result
        if attempt + 1 < RETRIES:
            time.sleep(0.7)
    return result


def validate_probe_batch(results):
    """Abort a scan that cannot prove any stream is reachable.

    A runner-wide routing/DNS/TLS outage must never turn into thousands of
    false Review labels. This gate runs before the playlist/history is changed.
    """
    total = len(results)
    reachable = sum(item.get("state") == "ok" for item in results)
    failures = sum(item.get("state") == "fail" for item in results)
    if total >= 100 and reachable == 0:
        raise SystemExit(
            "Safety stop: zero media streams were reachable in this batch; "
            "the runner/network may be restricted. Playlist and failure history were not changed."
        )
    if total >= 100 and failures >= int(total * 0.80) and reachable < int(total * 0.02):
        raise SystemExit(
            "Safety stop: the scan shows a repository-wide reachability anomaly "
            "(at least 80% hard failures and under 2% reachable). "
            "Playlist and failure history were not changed."
        )


def load_history():
    if not HISTORY.is_file():
        return {"schema_version": 1, "entries": {}, "removed": []}
    try:
        x = json.loads(HISTORY.read_text(encoding="utf-8"))
    except Exception:
        x = {}
    return {
        "schema_version": 1,
        "entries": x.get("entries", {}) if isinstance(x, dict) and isinstance(x.get("entries"), dict) else {},
        "removed": x.get("removed", []) if isinstance(x, dict) and isinstance(x.get("removed"), list) else [],
    }


def sync_retired_endpoint_families(history, path=None):
    """Publish SHA-256 endpoint-family tombstones for discovery to exclude.

    Only hashes are stored: signed URLs, credentials and query strings never
    enter the shared retirement registry.
    """
    target = Path(path) if path is not None else RETIRED_ENDPOINTS_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file():
        data = json.loads(target.read_text(encoding="utf-8"))
    else:
        data = {"version": 1, "description": "Endpoint-family hashes retired by International stream health; manual review is required to clear a tombstone.", "endpoint_keys": []}
    hashes = set(data.get("endpoint_family_sha256", []))
    for record in history.get("removed", []):
        value = record.get("endpoint_family_sha256")
        if isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value):
            hashes.add(value)
    data["endpoint_family_sha256"] = sorted(hashes)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(hashes)

def validate_metadata_preservation(before_text, after_text, removed_urls):
    """Ensure health automation changes grouping only, never channel metadata.

    A stream URL may intentionally be shared by a primary row and a quarantined
    Review identity. Compare URL occurrences as multisets and pair each retained
    row by its complete non-group metadata and stream payload.
    """
    _, before_blocks = parse(before_text)
    _, after_blocks = parse(after_text)

    def by_url(blocks):
        result = defaultdict(list)
        for block in blocks:
            stream_urls = urls(block)
            if len(stream_urls) != 1:
                raise ValueError(f"Expected one stream URL for {name_of(block[0])!r}")
            result[stream_urls[0]].append(block)
        return dict(result)

    def metadata_signature(block):
        values = attrs(block[0])
        values.pop("group-title", None)
        values.pop("x-original-group", None)
        payload = tuple(line.strip() for line in block[1:] if line.strip())
        return tuple(sorted(values.items())), payload

    before = by_url(before_blocks)
    after = by_url(after_blocks)
    if set(after) - set(before):
        raise ValueError("Health automation unexpectedly added stream rows")
    actually_removed = {stream_url for stream_url in before if not after.get(stream_url)}
    if actually_removed != set(removed_urls):
        raise ValueError("Removed stream rows do not match the three-day retirement decisions")

    for stream_url, old_blocks in before.items():
        new_blocks = after.get(stream_url, [])
        expected_count = 0 if stream_url in removed_urls else len(old_blocks)
        if len(new_blocks) != expected_count:
            raise ValueError(f"Health automation changed the number of rows sharing stream URL: {stream_url}")
        unmatched = list(old_blocks)
        for new_block in new_blocks:
            signature = metadata_signature(new_block)
            match_index = next(
                (index for index, old_block in enumerate(unmatched)
                 if metadata_signature(old_block) == signature),
                None,
            )
            if match_index is None:
                old_name = name_of(old_blocks[0][0]) if old_blocks else stream_url
                raise ValueError(f"Health automation changed channel metadata/logo or stream directives for {old_name!r}")
            unmatched.pop(match_index)

def validate_rendered_playlist(playlist_text):
    """Validate safe playlist structure and the canonical International category order."""
    preamble, blocks = parse(playlist_text)
    registry_lines = [
        line for line in preamble
        if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
    ]
    if len(registry_lines) != 1:
        raise ValueError(f"Expected one category registry; found {len(registry_lines)}")
    registry = json.loads(registry_lines[0].split(":", 1)[1])
    if not isinstance(registry, list) or len(registry) != len(set(registry)):
        raise ValueError("Category registry must contain unique category names")
    baseline = international_policy.group_order_policy.load_order()
    has_permanent_contract = registry[:len(baseline)] == baseline
    if any(str(group).strip().casefold() == "new backup" for group in registry):
        raise ValueError("International registry must not contain the invalid singular New Backup group")
    if has_permanent_contract:
        if REVIEW not in registry:
            raise ValueError("Review must remain in the permanent International registry")

    seen_urls = {}
    seen_groups = []
    rank = {group: index for index, group in enumerate(registry)}
    for block in blocks:
        group = group_of(block[0])
        if not group or group not in rank:
            raise ValueError(f"Missing/unregistered category for {name_of(block[0])!r}: {group!r}")
        if not seen_groups or group != seen_groups[-1]:
            seen_groups.append(group)
        stream_urls = urls(block)
        if len(stream_urls) != 1:
            raise ValueError(f"Expected one HTTP(S) URL for {name_of(block[0])!r}; found {len(stream_urls)}")
        stream_url = stream_urls[0]
        previous_rows = seen_urls.setdefault(stream_url, [])
        original_group = attrs(block[0]).get("x-original-group", "").strip()
        # Permit one active row plus one Review-queue row to share a provider
        # URL. Also permit two Review rows only when exactly one is a newly
        # quarantined former primary (marked with x-original-group); this is a
        # legitimate first-day health transition, not two owner-curated rows.
        if previous_rows:
            if len(previous_rows) >= 2:
                raise ValueError(f"Duplicate stream URL for {name_of(block[0])!r}")
            previous = previous_rows[0]
            if group == REVIEW and previous["group"] == REVIEW:
                if bool(original_group) == bool(previous["original_group"]):
                    raise ValueError(f"Duplicate stream URL for {name_of(block[0])!r}")
            elif group != REVIEW and previous["group"] != REVIEW:
                raise ValueError(f"Duplicate stream URL for {name_of(block[0])!r}")
        previous_rows.append({"group": group, "original_group": original_group})

    expected_groups = [group for group in registry if group in set(seen_groups)]
    if seen_groups != expected_groups:
        raise ValueError("Playlist groups do not follow the registered category order")
    if has_permanent_contract:
        international_policy.group_order_policy.validate_order(registry, seen_groups)
    return True


def render_playlist(preamble, blocks):
    idx = next((i for i, line in enumerate(preamble) if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")), None)
    if idx is None:
        raise ValueError("Missing #PLAYLIST-STUDIO-CATEGORIES registry; no playlist changes written")
    registry = json.loads(preamble[idx].split(":", 1)[1])
    if not isinstance(registry, list):
        raise ValueError("Playlist category registry is not a list")
    if any(str(g).strip().casefold() == "new backup" for g in registry):
        raise ValueError("International registry contains the invalid singular New Backup group")
    if REVIEW not in registry:
        pos = next((i for i, g in enumerate(registry) if g == "Backup"), len(registry))
        registry.insert(pos, REVIEW)
    # Keep queue provenance through the health pass. The full policy-aware
    # organizer runs immediately afterwards and needs the original queue class
    # to distinguish first-time candidates from alternate streams.
    legacy_queues = {"new channels", "new backups", "new backup"}
    for block in blocks:
        source_group = group_of(block[0]).strip()
        if source_group.casefold() in legacy_queues:
            marker = re.compile(r'(\bx-original-group=")[^"]*(")')
            if marker.search(block[0]):
                block[0] = marker.sub(lambda m: m.group(1) + source_group + m.group(2), block[0], count=1)
            else:
                block[0] = re.sub(r"^(#EXTINF:\S+)", lambda m: m.group(1) + f' x-original-group="{source_group}"', block[0], count=1)
            block[0] = set_group(block[0], REVIEW)
    registry = [g for g in registry if str(g).strip().casefold() not in legacy_queues]
    # Preserve the permanent International registry exactly. Newly materialized
    # country groups are appended after the complete baseline.
    present_groups = {group_of(block[0]) for block in blocks if group_of(block[0])}
    registry = international_policy.group_order_policy.merge_order(set(registry) | present_groups)
    preamble[idx] = "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False)
    # Preserve existing row order within each group; no global alphabetical rewrite.
    grouped = {group: [] for group in registry}
    for block in blocks:
        grouped.setdefault(group_of(block[0]), []).append(block)
    ordered_blocks = [block for group in registry for block in grouped.get(group, [])]
    return "\n".join(preamble + [line for b in ordered_blocks for line in b]).rstrip() + "\n"



def _row_identity_keys(info: str, country: str) -> set[tuple[str, str, str]]:
    """Stable channel identity keys for duplicate-primary detection."""
    a = attrs(info)
    name_key = international_policy.channel_key(name_of(info))
    keys = {("name", country, name_key)} if name_key else set()
    for field in ("tvg-id", "channel-id"):
        value = (a.get(field) or "").strip().casefold().split("@", 1)[0]
        if value:
            keys.add(("id", country, value))
    return keys


def _primary_identity_state(blocks):
    """Index existing primary identities and non-BD/IN country-group counts."""
    primary_keys: set[tuple[str, str, str]] = set()
    country_ids: dict[str, set[str]] = defaultdict(set)
    excluded = {"backup", "backups", "not playing", "review",
                "new channels", "new backup", "new backups"}
    for block in blocks:
        group = group_of(block[0])
        if group.casefold() in excluded:
            continue
        a = attrs(block[0])
        name = name_of(block[0])
        country = international_policy.country_code(a, group, name)
        if not country or country == "ZZ":
            continue
        primary_keys.update(_row_identity_keys(block[0], country))
        is_country_group = (
            group == "International"
            or (country == "PK" and group == "Pakistani")
            or international_policy.country_from_group(group) == country
        )
        if group.casefold() != "adult" and country not in {"BD", "IN"} and is_country_group:
            country_ids[country].add(international_policy.channel_key(name))
    return primary_keys, country_ids


def _review_recovery_target(info: str, original_group: str,
                            primary_keys: set[tuple[str, str, str]],
                            country_ids: dict[str, set[str]]) -> str | None:
    """Classify a working Review stream into a permanent group or Backup."""
    original_key = (original_group or "").strip().casefold()
    # Legacy Not Playing rows were renamed to the manual Review holding group.
    # A successful probe must not silently promote owner-held rows out of Review.
    if original_key == "not playing":
        return REVIEW

    a = attrs(info)
    name = name_of(info)
    if original_key in {"new channels", "new backup", "new backups"}:
        # These queues are explicitly owner/manual-review destinations.
        # A successful health probe is diagnostic and never promotes them.
        return REVIEW
    context_group = original_group if original_group and original_group.casefold() != REVIEW.casefold() else "International"
    country = international_policy.country_code(a, context_group, name)
    # A stream with trusted primary-group provenance should return to that
    # same curated group. New-discovery eligibility must not be reapplied to
    # an established channel that was moved to Review only for health reasons.
    primary_groups = {str(group).casefold() for group in international_policy.FIXED}
    primary_groups.update(
        str(group).casefold() for group in international_policy.TAIL
        if str(group).casefold() not in {"review", "new channels", "new backups", "backup"}
    )
    primary_groups.update(
        str(group).casefold()
        for group in international_policy.discovery.COUNTRY_NAMES.values()
    )
    primary_groups.update({"international movies", "international music"})
    if original_key in primary_groups:
        target = original_group.strip()
        # The stream checker has independently verified that this endpoint works.
        # Its recorded original primary group is trusted owner-curated provenance.
        # Do not reapply the stricter NEW-discovery eligibility filter here: that
        # filter previously quarantined legacy groups such as Australia, Qatar,
        # Religious and Documentary & Wildlife, emptying categories the owner curated.
        identity_keys = _row_identity_keys(info, country)
        if identity_keys & primary_keys:
            return "Backup"
        primary_keys.update(identity_keys)
        name_key = international_policy.channel_key(name)
        if target.casefold() != "adult" and country not in {"BD", "IN", "ZZ"} and (
            target.casefold() == "international"
            or target.casefold() == "pakistani"
            or international_policy.country_from_group(target) == country
        ):
            country_ids[country].add(name_key)
        return target

    if not country or country == "ZZ":
        return None

    # A manually staged Review row without a trusted former primary group
    # still has to pass current discovery eligibility. This keeps prohibited
    # or unclassifiable candidates from being promoted just because a URL
    # responds successfully.
    eligible_target, eligibility_reason, _ = international_policy.discovery.discovery_eligibility(a, name)
    if not eligible_target or eligibility_reason:
        return None
    target, kind, reason = international_policy.classify(
        a, name, context_group, country, promote_backup=True
    )
    if reason or not target or target == "Review":
        return None
    # "Backup" with no inferred primary/genre kind is the organizer's
    # quarantine outcome for an out-of-policy or unclassifiable channel, not
    # proof that a working Review row is a valid alternate stream.
    if target == "Backup" and kind is None:
        return None

    name_key = international_policy.channel_key(name)
    identity_keys = _row_identity_keys(info, country)
    if target != "Backup" and identity_keys & primary_keys:
        return "Backup"

    # Country-specific groups require five unique primary identities. Review
    # rows and Backup alternates do not count; the recovered channel itself does.
    if target == "__FOREIGN__":
        candidates = set(country_ids.get(country, set()))
        if name_key:
            candidates.add(name_key)
        target = (
            international_policy.discovery.country_group(country)
            if len(candidates) >= international_policy.discovery.COUNTRY_THRESHOLD
            else "International"
        ) or "International"
    elif target == "Pakistani":
        candidates = set(country_ids.get("PK", set()))
        if name_key:
            candidates.add(name_key)
        if len(candidates) < international_policy.discovery.COUNTRY_THRESHOLD:
            target = "International"

    if target not in {"Backup", "Review"}:
        primary_keys.update(identity_keys)
        if target != "Adult" and country not in {"BD", "IN"} and (
            target == "International"
            or target == "Pakistani"
            or international_policy.country_from_group(target) == country
        ):
            country_ids[country].add(name_key)
    return target


def apply_results(text, results, history, check_date, protected_master_urls=None, protected_master_identity_keys=None):
    pre, blocks = parse(text)
    if len(results) != len(blocks):
        raise ValueError("Probe-result count differs from playlist-entry count")
    url_counts = Counter(
        entry_urls[0]
        for block in blocks
        if len(entry_urls := urls(block)) == 1
    )
    active_urls = {
        entry_urls[0]
        for block in blocks
        if group_of(block[0]).casefold() != REVIEW.casefold()
        and len(entry_urls := urls(block)) == 1
    }
    if protected_master_urls is None:
        protected_master_urls = master_primary_stream_urls()
    protected_master_urls = set(protected_master_urls)
    if protected_master_identity_keys is None:
        protected_master_identity_keys = master_primary_identity_keys()
    protected_master_identity_keys = set(protected_master_identity_keys)
    today = date.fromisoformat(check_date)
    yesterday = (today - timedelta(days=1)).isoformat()
    entries = history.setdefault("entries", {})
    removed_log = history.setdefault("removed", [])
    output, events, removed_urls = [], [], set()
    primary_keys, country_ids = _primary_identity_state(blocks)

    for block, result in zip(blocks, results):
        entry_urls = urls(block)
        if len(entry_urls) != 1:
            raise ValueError(f"Expected exactly one stream URL for {name_of(block[0])!r}")
        info, url = block[0], entry_urls[0]
        key, a, current = stream_key(info, url), attrs(info), group_of(info)
        name = name_of(info)
        row_identity_keys = {
            "id:" + str(a.get(field) or "").strip().casefold()
            for field in ("tvg-id", "channel-id")
            if str(a.get(field) or "").strip()
        }
        normalized_identity = norm_name(name)
        if normalized_identity:
            row_identity_keys.add("name:" + normalized_identity)
        master_owned = url in protected_master_urls or bool(row_identity_keys & protected_master_identity_keys)
        state = result.get("state", "inconclusive")
        if state not in {"ok", "fail", "inconclusive"}:
            state = "inconclusive"
        rec = entries.get(key)
        if not isinstance(rec, dict) or rec.get("removed"):
            rec = {
                "name": name,
                "tvg_id": a.get("tvg-id") or a.get("channel-id", ""),
                "country": a.get("tvg-country", ""),
                "original_group": current,
                "auto_review": False,
                "consecutive_failures": 0,
                "consecutive_inconclusive": 0,
                "last_checked_date": "",
                "last_status": "",
                "removed": False,
            }
            entries[key] = rec


        action = "unchanged"
        # Adult is a protected collection, not a health-retirement queue. Also
        # recognize rows previously moved from Adult to Review by older code.
        protected_adult = (
            current.casefold() == "adult"
            or (
                current.casefold() == REVIEW.casefold()
                and str(rec.get("original_group", "")).casefold() == "adult"
            )
        )
        protected_discovery_queue = (
            current.casefold() in {"new channels", "new backup", "new backups"}
            or (
                current.casefold() == REVIEW.casefold()
                and str(rec.get("original_group", "")).casefold() in {"new channels", "new backup", "new backups"}
            )
        )
        # A successful probe of a row that is still in Review may be
        # re-evaluated on the same Bangladesh date. This is essential when a
        # policy/recovery fix is deployed after an earlier same-day health run:
        # it must not strand a verified stream merely because the old code
        # already recorded today's successful probe. Failures and inconclusive
        # results remain idempotent and never advance twice on the same date.
        if rec.get("last_checked_date") == check_date and not (
            state == "ok" and current.casefold() == REVIEW.casefold() and not protected_discovery_queue
        ):
            action = "already-checked-today"
        else:
            previous_date, previous_status = rec.get("last_checked_date", ""), rec.get("last_status", "")
            if protected_discovery_queue:
                # Discovery queues and rows previously held from them remain
                # manual-review destinations; health never promotes or retires them.
                if current.casefold() in {"new channels", "new backup", "new backups"}:
                    rec["original_group"] = current
                rec["consecutive_failures"] = 0
                rec["consecutive_inconclusive"] = 0
                rec["auto_review"] = False
                rec["last_status"] = state
                if state == "ok":
                    rec["last_ok_date"] = check_date
                elif state == "fail":
                    rec["last_failure_date"] = check_date
                # Legacy queue rows are rendered into Review below, so the
                # event must describe their effective published destination.
                action = "manual-queue-review-preserved"
            elif protected_adult:
                # Keep Adult-origin rows present and out of Review regardless of
                # probe outcome. Health results remain diagnostic only.
                if current.casefold() == REVIEW.casefold():
                    info = set_group(info, "Adult")
                    current = "Adult"
                    action = "restored-protected-adult"
                rec["original_group"] = "Adult"
                rec["consecutive_failures"] = 0
                rec["consecutive_inconclusive"] = 0
                rec["auto_review"] = False
                rec["last_status"] = state
                if state == "ok":
                    rec["last_ok_date"] = check_date
                elif state == "fail":
                    rec["last_failure_date"] = check_date
                action = action if action == "restored-protected-adult" else "protected-adult-diagnostic"
            elif (
                current.casefold() == "not playing"
                or (
                    current.casefold() == REVIEW.casefold()
                    and str(rec.get("original_group", "")).casefold() == "not playing"
                )
            ):
                # Legacy owner-held rows are now labelled Review. Keep them there,
                # exempt from automatic retirement or promotion; health is diagnostic.
                info = set_group(info, REVIEW)
                current = REVIEW
                rec["original_group"] = "Not Playing"
                rec["consecutive_failures"] = 0
                rec["consecutive_inconclusive"] = 0
                rec["auto_review"] = False
                rec["last_status"] = state
                if state == "ok":
                    rec["last_ok_date"] = check_date
                elif state == "fail":
                    rec["last_failure_date"] = check_date
                action = "owner-review-preserved"
            elif state == "ok":
                if current.casefold() == REVIEW.casefold():
                    if url in active_urls:
                        # Never promote a Review row onto a URL that is already
                        # advertised by another active row. Keep it in Review
                        # until that active row is removed or the URL changes.
                        action = "shared-url-retained-in-review"
                    else:
                        original = rec.get("original_group", "")
                        target = _review_recovery_target(info, original, primary_keys, country_ids)
                        if target and target.casefold() != REVIEW.casefold():
                            info = set_group(info, target)
                            current = target
                            action = "restored-to-backup" if target == "Backup" else "restored-to-primary"
                rec["consecutive_failures"] = 0
                rec["consecutive_inconclusive"] = 0
                rec["auto_review"] = False
                rec["last_status"] = "ok"
                rec["last_ok_date"] = check_date
            elif state == "fail":
                streak = int(rec.get("consecutive_failures", 0))
                streak = streak + 1 if previous_date == yesterday and previous_status == "fail" else 1
                rec["consecutive_failures"] = streak
                rec["consecutive_inconclusive"] = 0
                if current.casefold() != REVIEW.casefold():
                    rec["original_group"] = current
                    rec["auto_review"] = True
                    if url_counts.get(url, 0) > 1:
                        info = set_original_group(info, current)
                    info = set_group(info, REVIEW)
                    current = REVIEW
                    action = "moved-to-review"
                if streak >= FAILURE_LIMIT:
                    if master_owned:
                        # The owner-curated Master playlist is the source of truth
                        # for shared streams. Keep its exact URL represented in
                        # International even after repeated definitive failures.
                        rec["removed"] = False
                        action = "master-stream-retained-in-review"
                    else:
                        rec["removed"] = True
                        rec["removed_date"] = check_date
                        action = "removed-after-three-failed-days"
                rec["last_status"] = "fail"
                rec["last_failure_date"] = check_date
            else:
                # An inconclusive result never advances the destructive
                # three-definitive-failure retirement streak. However, a stream
                # that cannot be verified on three consecutive Bangladesh
                # dates must leave Primary/Backup and enter Review so it is not
                # advertised as active indefinitely.
                streak = int(rec.get("consecutive_inconclusive", 0))
                streak = streak + 1 if previous_date == yesterday and previous_status == "inconclusive" else 1
                rec["consecutive_inconclusive"] = streak
                rec["consecutive_failures"] = 0
                if current.casefold() != REVIEW.casefold() and streak >= INCONCLUSIVE_REVIEW_LIMIT:
                    rec["original_group"] = current
                    rec["auto_review"] = True
                    info = set_original_group(info, current)
                    info = set_group(info, REVIEW)
                    current = REVIEW
                    action = "moved-to-review-after-inconclusive-streak"
                else:
                    action = "inconclusive-streak"
                rec["last_status"] = "inconclusive"
            rec["last_checked_date"] = check_date

        rec["name"] = name
        rec["tvg_id"] = a.get("tvg-id") or a.get("channel-id", "")
        rec["country"] = a.get("tvg-country", "")
        event = {
            # Stable one-way identity for internal reconciliation; never publish
            # raw stream URLs or credentials in reports/history.
            "stream_key": key,
            "name": name,
            "tvg_id": rec.get("tvg_id", ""),
            "original_group": rec.get("original_group", current),
            "group_before": group_of(block[0]),
            "group_after": current,
            "state": state,
            "streak": int(rec.get("consecutive_failures", 0)),
            "action": action,
            "status": int(result.get("status", 0) or 0),
            "reason": str(result.get("reason", "")),
        }
        if action == "removed-after-three-failed-days":
            removed_urls.add(url)
            removed_log.append({
                "name": name, "tvg_id": rec.get("tvg_id", ""),
                "original_group": rec.get("original_group", ""),
                "removed_date": check_date, "consecutive_failures": rec["consecutive_failures"],
                "endpoint_family_sha256": hashlib.sha256(stream_endpoint_family_key(url).encode("utf-8")).hexdigest(),
            })
            events.append(event)
            continue
        block[0] = info
        output.append(block)
        events.append(event)

    history["schema_version"] = 1
    history["entries"] = entries
    history["removed"] = removed_log[-1000:]
    updated_text = render_playlist(pre, output)
    validate_metadata_preservation(text, updated_text, removed_urls)
    validate_rendered_playlist(updated_text)
    return updated_text, history, events


def validate_recovery_accounting(source_text, updated_text, events, report):
    """Reconcile successful Review recoveries against playlist deltas and report rows."""
    recovery_actions = {
        "restored-to-primary", "restored-to-backup",
    }
    protected_actions = {"restored-protected-adult"}
    retired_actions = {"removed-after-three-failed-days"}

    def group_index(playlist_text):
        # A stable stream fingerprint can legitimately occur on multiple rows
        # (for example, an owner-maintained alternate row). Preserve row counts
        # instead of collapsing the playlist into a one-value-per-key dictionary.
        _, parsed = parse(playlist_text)
        index = {}
        for block in parsed:
            entry_urls = urls(block)
            if len(entry_urls) != 1:
                raise ValueError("Recovery accounting requires exactly one URL per row")
            key = stream_key(block[0], entry_urls[0])
            index.setdefault(key, Counter())[group_of(block[0]).casefold()] += 1
        return index

    before, after = group_index(source_text), group_index(updated_text)
    recovered_events = [e for e in events if e.get("action") in recovery_actions]
    protected_events = [e for e in events if e.get("action") in protected_actions]
    retired_events = [e for e in events if e.get("action") in retired_actions]

    # Review recoveries leave Review but retain their playlist row. Retirement
    # removes a row entirely and may occur on a row that was already back in a
    # primary group (for example, after an owner/policy restoration). Reconcile
    # those two kinds of delta separately instead of requiring every retired row
    # to have been in Review in the immediately preceding playlist snapshot.
    review_departures_by_key = {}
    removed_rows_by_key = {}
    before_totals = {key: sum(groups.values()) for key, groups in before.items()}
    after_totals = {key: sum(groups.values()) for key, groups in after.items()}
    for key, groups in before.items():
        review_departed = groups.get(REVIEW.casefold(), 0) - after.get(key, Counter()).get(REVIEW.casefold(), 0)
        if review_departed > 0:
            review_departures_by_key[key] = review_departed
        removed = before_totals.get(key, 0) - after_totals.get(key, 0)
        if removed > 0:
            removed_rows_by_key[key] = removed

    recovered_destinations = Counter((e.get("stream_key"), str(e.get("group_after", "")).casefold()) for e in recovered_events)
    protected_destinations = Counter((e.get("stream_key"), "adult") for e in protected_events)
    for event in recovered_events:
        if event.get("state") != "ok":
            raise ValueError("A reported recovered stream does not have a successful media probe")
        if str(event.get("group_before", "")).casefold() != REVIEW.casefold():
            raise ValueError("A reported recovered stream did not originate in Review")
        key = event.get("stream_key")
        destination = str(event.get("group_after", "")).casefold()
        if not key or before.get(key, Counter()).get(REVIEW.casefold(), 0) == 0:
            raise ValueError("A reported recovered stream was not in Review before the run")
        if not destination or destination == REVIEW.casefold() or after.get(key, Counter()).get(destination, 0) < recovered_destinations[(key, destination)]:
            raise ValueError("A reported recovery destination does not match the published playlist")

    for event in protected_events:
        key = event.get("stream_key")
        if not key or before.get(key, Counter()).get(REVIEW.casefold(), 0) == 0:
            raise ValueError("A protected Adult restoration is missing from the before/after playlist")
        if after.get(key, Counter()).get("adult", 0) < protected_destinations[(key, "adult")]:
            raise ValueError("A protected Adult restoration does not match the playlist change")

    retired_counts = Counter()
    retired_from_review = Counter()
    for event in retired_events:
        key = event.get("stream_key")
        if not key or before_totals.get(key, 0) == 0:
            raise ValueError("A retired stream does not match the playlist removal")
        if event.get("state") != "fail" or int(event.get("streak", 0) or 0) < FAILURE_LIMIT:
            raise ValueError("A retired stream lacks three consecutive definitive failures")
        retired_counts[key] += 1
        if str(event.get("group_before", "")).casefold() == REVIEW.casefold():
            retired_from_review[key] += 1
        if removed_rows_by_key.get(key, 0) < retired_counts[key]:
            raise ValueError("A retired stream does not match the playlist removal")

    # Every Review departure must be explained by a verified recovery, a
    # protected Adult restoration, or a retirement of a row that was in Review.
    review_event_counts = Counter(e.get("stream_key") for e in recovered_events + protected_events)
    review_event_counts.update(retired_from_review)
    if any(not key or count > review_departures_by_key.get(key, 0) for key, count in review_event_counts.items()):
        raise ValueError("Review playlist changes are not fully accounted for")
    if sum(review_departures_by_key.values()) != sum(review_event_counts.values()):
        raise ValueError("Review playlist changes are not fully accounted for")

    # Every disappeared row must have a matching three-day retirement event.
    if sum(removed_rows_by_key.values()) != sum(retired_counts.values()):
        raise ValueError("Playlist row removals are not fully accounted for")

    metric = f"- Restored from Review to primary/Backup: **{len(recovered_events)}**"
    if metric not in report:
        raise ValueError("Published recovery total does not match the recovery event count")
    section = report.split("## Recovered streams", 1)
    if len(section) != 2:
        raise ValueError("Published report is missing the Recovered streams section")
    listed = section[1].split("\n## ", 1)[0]
    report_rows = []
    for line in listed.splitlines():
        match = re.fullmatch(r"- \*\*(.*?)\*\* — restored to \*\*(.*?)\*\*", line.strip())
        if match:
            report_rows.append((match.group(1), match.group(2)))
    expected_rows = [(e["name"], e["group_after"]) for e in recovered_events]
    if Counter(report_rows) != Counter(expected_rows):
        raise ValueError("Published recovered-stream list does not match verified recovery events")
    return {"recovered": len(recovered_events), "protected_restored": len(protected_events), "retired": len(retired_events)}


def reconcile_published_recovery_report(playlist_text, report_text, history):
    """Align the recovery report with final policy destinations after playlist reorganization."""
    date_match = re.search(r"- Bangladesh check date: \*\*(\d{4}-\d{2}-\d{2})\*\*", report_text)
    if not date_match:
        raise ValueError("Published health report is missing its Bangladesh check date")
    check_date = date_match.group(1)
    section = report_text.split("## Recovered streams", 1)
    if len(section) != 2:
        raise ValueError("Published report is missing the Recovered streams section")
    tail = section[1]
    next_heading = "\n## Removed after three consecutive failed days"
    if next_heading not in tail:
        raise ValueError("Published report is missing the Removed section after recovery rows")
    body, remainder = tail.split(next_heading, 1)
    rows = []
    for line in body.splitlines():
        match = re.fullmatch(r"- \*\*(.*?)\*\* — restored to \*\*(.*?)\*\*", line.strip())
        if match:
            rows.append((match.group(1), match.group(2)))

    _, blocks = parse(playlist_text)
    available = defaultdict(Counter)
    for block in blocks:
        entry_urls = urls(block)
        if len(entry_urls) != 1:
            continue
        key = stream_key(block[0], entry_urls[0])
        record = history.get("entries", {}).get(key, {})
        if record.get("last_status") != "ok" or record.get("last_ok_date") != check_date:
            continue
        available[norm_name(name_of(block[0]))][group_of(block[0])] += 1

    restored, retained = [], []
    for name, previous_group in rows:
        candidates = available[norm_name(name)]
        if not candidates:
            raise ValueError(f"Recovered report row has no successful final playlist row: {name}")
        destination = None
        if candidates[previous_group] > 0:
            destination = previous_group
        else:
            non_review = sorted(
                group for group, count in candidates.items()
                if count > 0 and group.casefold() != REVIEW.casefold()
            )
            if non_review:
                destination = non_review[0]
            elif candidates[REVIEW] > 0:
                retained.append(name)
                candidates[REVIEW] -= 1
                continue
        if destination is None:
            raise ValueError(f"Recovered report row cannot be reconciled to a final destination: {name}")
        restored.append((name, destination))
        candidates[destination] -= 1

    # Rows that were already policy-ineligible when the successful probe ran
    # never appear in the ordinary "Recovered streams" list. Include them in
    # the explicit policy-retained section so the report accounts for every
    # successful Review recheck, not only rows that were briefly restored.
    retained_counts = Counter(norm_name(name) for name in retained)
    for block in blocks:
        if group_of(block[0]).casefold() != REVIEW.casefold():
            continue
        entry_urls = urls(block)
        if len(entry_urls) != 1:
            continue
        key = stream_key(block[0], entry_urls[0])
        record = history.get("entries", {}).get(key, {})
        original_group = str(record.get("original_group") or "").strip()
        if (
            record.get("last_status") == "ok"
            and record.get("last_ok_date") == check_date
            and original_group
            and original_group.casefold() != REVIEW.casefold()
        ):
            name = name_of(block[0])
            normalized = norm_name(name)
            if retained_counts[normalized] > 0:
                retained_counts[normalized] -= 1
                continue
            retained.append(name)
            retained_counts[normalized] += 1

    lines = ["", *([f"- **{name}** — restored to **{group}**" for name, group in restored] or ["None."])]
    if retained:
        lines += ["", "## Successfully probed; retained in Review by policy", ""]
        lines += [
            f"- **{name}** — probe succeeded; retained in **Review** under playlist policy"
            for name in retained
        ]
    replacement = "## Recovered streams\n" + "\n".join(lines) + next_heading + remainder
    metric_pattern = re.compile(
        r"(?m)^- Restored from Review to primary/Backup: \*\*\d+\*\*$"
    )
    if not metric_pattern.search(section[0]):
        raise ValueError("Published recovery total is missing during policy reconciliation")
    prefix = metric_pattern.sub(
        f"- Restored from Review to primary/Backup: **{len(restored)}**",
        section[0],
        count=1,
    )
    return prefix + replacement


def validate_published_recovery_report(playlist_text, report_text, history):
    """Validate recovery rows against the final post-reorganization playlist and probe history."""
    date_match = re.search(r"- Bangladesh check date: \*\*(\d{4}-\d{2}-\d{2})\*\*", report_text)
    if not date_match:
        raise ValueError("Published health report is missing its Bangladesh check date")
    check_date = date_match.group(1)
    section = report_text.split("## Recovered streams", 1)
    if len(section) != 2:
        raise ValueError("Published report is missing the Recovered streams section")
    body = section[1].split("\n## ", 1)[0]
    rows = []
    for line in body.splitlines():
        match = re.fullmatch(r"- \*\*(.*?)\*\* — restored to \*\*(.*?)\*\*", line.strip())
        if match:
            rows.append((match.group(1), match.group(2)))
    metric = f"- Restored from Review to primary/Backup: **{len(rows)}**"
    if metric not in report_text:
        raise ValueError("Published recovery total does not match its recovered-stream list")

    _, blocks = parse(playlist_text)
    final_rows = Counter()
    for block in blocks:
        name, group = name_of(block[0]), group_of(block[0])
        entry_urls = urls(block)
        if len(entry_urls) != 1:
            continue
        key = stream_key(block[0], entry_urls[0])
        record = history.get("entries", {}).get(key, {})
        if record.get("last_status") == "ok" and record.get("last_ok_date") == check_date:
            final_rows[(name, group)] += 1
    for row in rows:
        if final_rows[row] <= 0:
            raise ValueError(
                f"Recovered report row is absent from the final playlist or lacks a successful probe: {row[0]}"
            )
        final_rows[row] -= 1

    retained_section = report_text.split("## Successfully probed; retained in Review by policy", 1)
    if len(retained_section) == 2:
        retained_body = retained_section[1].split("\n## ", 1)[0]
        retained_names = []
        for line in retained_body.splitlines():
            match = re.fullmatch(r"- \*\*(.*?)\*\* — probe succeeded; retained in \*\*Review\*\* under playlist policy", line.strip())
            if match:
                retained_names.append(match.group(1))
        review_rows = Counter()
        for block in blocks:
            if group_of(block[0]).casefold() != REVIEW.casefold():
                continue
            entry_urls = urls(block)
            if len(entry_urls) != 1:
                continue
            key = stream_key(block[0], entry_urls[0])
            record = history.get("entries", {}).get(key, {})
            if record.get("last_status") == "ok" and record.get("last_ok_date") == check_date:
                review_rows[norm_name(name_of(block[0]))] += 1
        for name in retained_names:
            key = norm_name(name)
            if review_rows[key] <= 0:
                raise ValueError(f"Policy-retained recovery row is absent from Review or lacks a successful probe: {name}")
            review_rows[key] -= 1
    return len(rows)


def stream_url_inventory_sha256(playlist_text):
    """Fingerprint exact stream URL rows while ignoring mutable M3U metadata."""
    stream_urls = sorted(
        line.strip() for line in playlist_text.splitlines()
        if line.strip().startswith(("http://", "https://"))
    )
    return hashlib.sha256("\\n".join(stream_urls).encode("utf-8")).hexdigest()


def build_report(events, history, check_date, generated, total, playlist_sha256=None, stream_inventory_sha256=None):
    ok = sum(e["state"] == "ok" for e in events)
    failures = [e for e in events if e["state"] == "fail"]
    uncertain = [e for e in events if e["state"] == "inconclusive"]
    moved = [e for e in events if e["action"] in {"moved-to-review", "moved-to-review-after-inconclusive-streak"}]
    inconclusive_moved = [e for e in events if e["action"] == "moved-to-review-after-inconclusive-streak"]
    recovered = [e for e in events if e["action"] in {"restored", "restored-to-primary", "restored-to-backup"}]
    removed = [e for e in events if e["action"] == "removed-after-three-failed-days"]
    master_retained = [e for e in events if e["action"] == "master-stream-retained-in-review"]
    flagged = sum(1 for r in history["entries"].values() if r.get("auto_review") and not r.get("removed"))
    inconclusive_reasons = Counter(
        (e.get("reason") or (f"HTTP {e['status']}" if e.get("status") else "Unspecified"))
        for e in uncertain
    )
    inconclusive_statuses = Counter(
        str(e["status"]) for e in uncertain if int(e.get("status", 0) or 0) > 0
    )
    lines = [
        "# International Stream Health", "",
        f"- Generated: **{generated}**",
        f"- Bangladesh check date: **{check_date}**",
        *([f"- International-Playlist.m3u SHA-256: **{playlist_sha256}**"] if playlist_sha256 else []),
        *([f"- Stream URL inventory SHA-256: **{stream_inventory_sha256}**"] if stream_inventory_sha256 else []),
        f"- Playlist rows checked: **{total}**",
        f"- Reachable media streams: **{ok}**",
        f"- Definitive failures today: **{len(failures)}**",
        f"- Inconclusive checks: **{len(uncertain)}**",
        f"- Newly moved to Review: **{len(moved)}**",
        f"- Moved to Review after three consecutive inconclusive days: **{len(inconclusive_moved)}**",
        f"- Restored from Review to primary/Backup: **{len(recovered)}**",
        f"- Removed after three consecutive failed days: **{len(removed)}**",
        f"- Master-owned streams retained in Review after three failures: **{len(master_retained)}**",
        f"- Automatically flagged rows still under Review: **{flagged}**", "",
        "## Rules", "",
        "- First definitive failed day: move the row to Review; all metadata and its logo stay intact.",
        "- A successful later check reclassifies a Review row to its eligible primary category; a working alternate whose identity already has a primary is placed in Backup.",
        "- Third consecutive definitive failed Bangladesh calendar day: remove the stream row, except exact URLs still present in the Master primary playlist; those remain in Review to preserve Master–International parity.",
        "- Third consecutive inconclusive Bangladesh calendar day: move a Primary/Backup stream to Review without deleting it; inconclusive checks never advance the definitive-failure retirement streak.",
        "- A working Review row that is not eligible under the country/genre policy remains in Review.",
        "- Reruns on the same Bangladesh date do not increase the streak; a missed day restarts it.",
        "- Only HTTP 404/410 are definitive HTTP failures. All other HTTP errors, access-denial pages, empty responses, DNS/TLS/timeouts and connection failures are inconclusive and never advance the three-day retirement streak.",
        "- HLS validation checks a media segment rather than relying only on a manifest HTTP 200. Raw stream URLs and credentials are not stored in the report/history.", "",
        "## Newly marked Review", "",
    ]
    lines += [f"- **{e['name']}** — prior group: {e['group_before']} — {e['reason'] or e['status']}" for e in moved] or ["None."]
    lines += ["", "## Failed streams still under Review", ""]
    pending = [e for e in failures if e["action"] != "removed-after-three-failed-days"]
    lines += [f"- **{e['name']}** — {e['streak']}/3 consecutive days — {e['reason'] or e['status']}" for e in pending] or ["None."]
    lines += ["", "## Recovered streams", ""]
    lines += [f"- **{e['name']}** — restored to **{e['group_after']}**" for e in recovered] or ["None."]
    lines += ["", "## Removed after three consecutive failed days", ""]
    lines += [f"- **{e['name']}** — former group: **{e['original_group']}**" for e in removed] or ["None."]
    lines += ["", "## Inconclusive reason summary", ""]
    lines += [f"- **{reason}** — {count}" for reason, count in inconclusive_reasons.most_common()] or ["None."]
    if inconclusive_statuses:
        lines += ["", "### HTTP status breakdown", ""]
        lines += [f"- **HTTP {status}** — {count}" for status, count in sorted(inconclusive_statuses.items(), key=lambda item: int(item[0]))]
    lines += ["", "## Inconclusive checks", ""]
    lines += [f"- **{e['name']}** — HTTP {e['status']} — {e['reason'] or 'inconclusive'}" if e["status"] else f"- **{e['name']}** — {e['reason'] or 'inconclusive'}" for e in uncertain] or ["None."]
    return "\n".join(lines) + "\n"


def main():
    if not PLAYLIST.is_file():
        raise SystemExit("International-Playlist.m3u missing; refusing to proceed")
    text = PLAYLIST.read_text(encoding="utf-8-sig")
    _, blocks = parse(text)
    if not blocks:
        raise SystemExit("International playlist is empty; refusing to proceed")
    targets = []
    for block in blocks:
        u = urls(block)
        if len(u) != 1:
            raise SystemExit(f"Expected one HTTP URL for {name_of(block[0])!r}; found {len(u)}. No changes made.")
        targets.append((u[0], headers_for(block)))

    results = [None] * len(targets)
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(probe, u, h): i for i, (u, h) in enumerate(targets)}
        for future in concurrent.futures.as_completed(futures):
            i = futures[future]
            try:
                results[i] = future.result()
            except Exception:
                results[i] = {"state": "inconclusive", "status": 0, "reason": "Unexpected probe exception"}
    if any(result is None for result in results):
        raise SystemExit("Incomplete probe run; no playlist changes written")

    check_date = datetime.now(ZoneInfo("Asia/Dhaka")).date().isoformat()
    validate_probe_batch(results)
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    updated, history, events = apply_results(text, results, load_history(), check_date)
    retired_endpoint_hashes = sync_retired_endpoint_families(history)
    final_playlist_sha256 = hashlib.sha256(updated.encode("utf-8")).hexdigest()
    final_stream_inventory_sha256 = stream_url_inventory_sha256(updated)
    report = build_report(
        events, history, check_date, generated, len(blocks),
        final_playlist_sha256, final_stream_inventory_sha256,
    )
    accounting = validate_recovery_accounting(text, updated, events, report)
    # Publish only after playlist/report/event reconciliation succeeds.
    PLAYLIST.write_text(updated, encoding="utf-8")
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    HISTORY.write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(report, encoding="utf-8")
    print(
        "International stream health: "
        f"checked={len(blocks)} "
        f"ok={sum(e['state']=='ok' for e in events)} "
        f"failed={sum(e['state']=='fail' for e in events)} "
        f"inconclusive={sum(e['state']=='inconclusive' for e in events)} "
        f"reviewed={sum(e['action'] in {'moved-to-review', 'moved-to-review-after-inconclusive-streak'} for e in events)} "
        f"recovered={accounting['recovered']} "
        f"protected_restored={accounting['protected_restored']} "
        f"removed={accounting['retired']}"
    )


if __name__ == "__main__":
    main()
