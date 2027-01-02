#!/usr/bin/env python3
"""Probe discovery streams and append a fresh final validation summary."""
from __future__ import annotations
import concurrent.futures
import os
import re
import json
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import discover_international_channels as discovery
import discover_bd_in_new_queues as bd_discovery
import international_group_order as international_group_order
import iptv_group_order as iptv_group_order
from stream_url_identity import stream_url_key
import discovery_state

RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
LOGOS = Path("logos")
BD_TZ = ZoneInfo("Asia/Dhaka")
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
NEWS_RE = re.compile(r"\b(?:news|headlines?|current affairs|zee business|aaj tak|times now|ndtv\s*(?:24x7|india|profit|world|marathi|mp-cg|rajasthan|haryana|bihar|assam)|republic|india today|news18|tv9)\b", re.I)
RELIGIOUS_RE = re.compile(r"\b(?:calvary|santvani|sharnam|sharanam|christian|christ|hindu|hinduism|bhakti|bhakthi|sanatan|sikh|gurbani|jinvani|jain|devotional|gospel|bible|jesus|church|temple|prayer|sermon|satsang|aastha|sanskar|jagran|krishna|shiva|ganesh)\b", re.I)
ISLAMIC_RE = re.compile(r"\b(?:islam|islamic|muslim|quran|koran|allah|muhammad|madani|peace tv|huda|noor|deen|ummah|mecca|makkah|madina|mosque|masjid|sunnah|ramadan|adhan|azan)\b", re.I)
INTL_BAD_RE = re.compile(r"\b(?:news|sports?|kids?|children|documentary|wildlife|religious|religion|devotional|adult|radio|podcast|vod|catchup|test|demo|webcam|timeshift|ppv|paramount network|sony canal novelas|tv land drama|usa network|universal comedy|twentyseven(?: hd)?|rtsh shqip|star trek\s*:\s*(?:deep space nine|the next generation|the original series|voyager)|the twilight zone|the wild wild west)\b", re.I)
FASHION_RE = re.compile(r"\bfashion\s*tv\b", re.I)

def now():
    return datetime.now(BD_TZ).isoformat(timespec="seconds")

def attrs(line):
    return dict(ATTR_RE.findall(line))

def display_name(line):
    return line.rsplit(",", 1)[-1].strip()

def parse_playlist(text):
    lines = text.replace("\r", "").splitlines()
    entries, malformed = [], []
    for i, line in enumerate(lines):
        if not line.startswith("#EXTINF:"):
            continue
        j = i + 1
        while j < len(lines):
            candidate = lines[j].strip()
            # M3U player options are metadata for this entry, not a broken URL pair.
            if not candidate or (candidate.startswith("#") and not candidate.startswith("#EXTINF:")):
                j += 1
                continue
            break
        if j >= len(lines) or not lines[j].strip().lower().startswith(("http://", "https://")):
            malformed.append((i, line, lines[j] if j < len(lines) else "<EOF>"))
            continue
        a = attrs(line)
        entries.append({
            "start": i, "end": j, "extinf": line, "url": lines[j].strip(), "block": tuple(lines[i:j + 1]), "block": tuple(lines[i:j + 1]),
            "name": (a.get("tvg-name") or display_name(line)).strip(),
            "display": display_name(line), "group": a.get("group-title", "").strip(),
            "logo": a.get("tvg-logo", "").strip(), "attrs": a
        })
    return lines, entries, malformed


def baseline_entries_preserved(before_entries, current_entries):
    """Require every owner-curated EXTINF/URL block to survive byte-for-byte and in order.

    Intake-queue rows are mutable and may be removed or reclassified during
    discovery. Match protected baseline blocks directly against the complete
    current sequence instead of filtering current rows by URL: URL-only
    filtering can accidentally consume a protected row when an intake row
    shares its URL.
    """
    mutable_queues = {"new channels", "new backup", "new backups"}
    protected_blocks = [
        entry.get("block", (entry["extinf"], entry["url"]))
        for entry in before_entries
        if (entry.get("group") or "").strip().casefold() not in mutable_queues
    ]
    current_blocks = iter(
        entry.get("block", (entry["extinf"], entry["url"]))
        for entry in current_entries
    )
    return all(
        any(candidate == expected for candidate in current_blocks)
        for expected in protected_blocks
    )


def international_group_layout_issues(entries, baseline_entries=()):
    """Validate only the layout introduced by this discovery run.

    Existing playlist groups are owner-curated. Their historical ordering (and
    any pre-existing split blocks) must not be reinterpreted as a discovery
    regression. New queue rows are checked for natural A-Z order using the
    exact same case-insensitive raw-URL tie-breaker as stable_group_order(),
    and a queue receiving new rows must remain one contiguous block.
    """
    baseline_urls = Counter(stream_url_key(entry.get("url", "")) for entry in baseline_entries)
    consumed_urls = Counter()
    new_entries = []
    for entry in entries:
        key = stream_url_key(entry.get("url", ""))
        if consumed_urls[key] < baseline_urls[key]:
            consumed_urls[key] += 1
        else:
            new_entries.append(entry)

    issues = []
    new_groups = {
        (entry.get("group") or "").strip()
        for entry in new_entries
        if (entry.get("group") or "").strip()
    }
    for group in new_groups:
        positions = [
            index for index, entry in enumerate(entries)
            if (entry.get("group") or "").strip() == group
        ]
        if positions and positions != list(range(positions[0], positions[-1] + 1)):
            issues.append(f"International discovery queue group is split across playlist rows: {group}")

    previous_by_group = {}
    protected_order_groups = {"backup", "review"}
    for entry in new_entries:
        group = (entry.get("group") or "").strip()
        if not group or group.casefold() in protected_order_groups:
            continue
        # Match stable_group_order() exactly: natural channel-name order,
        # then case-insensitive raw URL text. stream_url_key() deliberately
        # preserves path/query case for identity safety, so it is NOT a valid
        # ordering tie-breaker and caused false failures for otherwise sorted
        # discovery rows.
        sort_key = (
            tuple(
                int(part) if part.isdigit() else part.casefold()
                for part in re.split(r"(\d+)", entry.get("name", "") or "")
            ),
            (entry.get("url", "") or "").casefold(),
        )
        previous = previous_by_group.get(group)
        if previous is not None and sort_key < previous:
            issues.append(f"International group is not sorted A-Z: {group} (new discovery rows only)")
        previous_by_group[group] = sort_key
    return issues

def stable_group_order(lines):
    """Order channel blocks by registry group and A-Z name within each group."""
    registry_line = next((line for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")), "")
    try:
        registry = json.loads(registry_line.split(":", 1)[1]) if registry_line else []
    except (IndexError, json.JSONDecodeError):
        registry = []
    rank = {str(group).casefold(): index for index, group in enumerate(registry)}
    first = next((i for i, line in enumerate(lines) if line.startswith("#EXTINF:")), len(lines))
    prefix, blocks, current = lines[:first], [], None
    for line in lines[first:]:
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
        else:
            prefix.append(line)
    if current is not None:
        blocks.append(current)
    def natural_name(value):
        return tuple(int(part) if part.isdigit() else part.casefold()
                     for part in re.split(r"(\d+)", value or ""))

    def block_sort_key(block):
        info = block[0]
        group = attrs(info).get("group-title", "").strip()
        name = (attrs(info).get("tvg-name") or info.rsplit(",", 1)[-1]).strip()
        url = next((line.strip() for line in block[1:]
                    if line.strip().startswith(("http://", "https://"))), "")
        return (rank.get(group.casefold(), len(rank)), natural_name(name), url.casefold())

    blocks.sort(key=block_sort_key)
    return prefix + [line for block in blocks for line in block]

def reconcile_international_registry(lines):
    """Refresh the International registry without reordering or rewriting playlist rows."""
    registry_index = next(
        (i for i, line in enumerate(lines)
         if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")),
        None,
    )
    current = []
    if registry_index is not None:
        try:
            current = json.loads(lines[registry_index].split(":", 1)[1])
        except (IndexError, json.JSONDecodeError):
            current = []
    forbidden = international_group_order.FORBIDDEN_GROUPS
    baseline = international_group_order.load_order()
    extras = {
        str(group).strip() for group in current
        if str(group).strip()
        and str(group).strip() not in baseline
        and str(group).strip().casefold() not in forbidden
    }
    present = set()
    for line in lines:
        if line.startswith("#EXTINF:"):
            match = re.search(r'\bgroup-title="([^"]*)"', line)
            if match and match.group(1).strip():
                group = match.group(1).strip()
                if group.casefold() not in forbidden:
                    present.add(group)
    extras.update(present - set(baseline))
    registry = baseline + sorted(extras, key=str.casefold)
    registry_line = "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False)
    if registry_index is None:
        insert_at = next(
            (i + 1 for i, line in enumerate(lines) if line.startswith("#EXTM3U")),
            0,
        )
        lines.insert(insert_at, registry_line)
    else:
        lines[registry_index] = registry_line
    return lines


def classify_response(status, headers, body, url):
    if status in DEAD_STATUSES:
        return "dead", f"HTTP {status}"
    if status in (401, 403, 429) or status >= 500:
        return "unknown", f"HTTP {status}; access/availability could not be confirmed"
    if status not in (200, 206):
        return "unknown", f"HTTP {status}; not conclusive"
    content_type = (headers.get("Content-Type") or headers.get("content-type") or "").lower()
    sample = body.lstrip().lower()
    if b"#extm3u" in sample[:2048]:
        return "verified", "HLS playlist response"
    if ".mpd" in url.lower() and b"<mpd" in sample[:4096]:
        return "verified", "DASH manifest response"
    if any(x in content_type for x in ("mpegurl", "mp2t", "video/", "dash+xml")):
        return "verified", f"media content type: {content_type}"
    if len(body) >= 188 and body[0] == 0x47:
        return "verified", "transport-stream data"
    if sample.startswith((b"<!doctype html", b"<html", b"<head", b'{"error"', b'{"message"', b"access denied")):
        return "dead", "HTTP success returned an HTML/error page, not a TV stream"
    return "unknown", "response did not clearly identify a live media stream"

# Definitive "gone" statuses. A single 404 can come from a transient CDN edge,
# a token-expiry race or a Range-hostile origin, so it is confirmed before a
# candidate is removed (see probe_url).
DEAD_STATUSES = (404, 410)
PROBE_DELAYS = (0, 2, 4)


def _probe_once(url, range_header):
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; BDIX-IPTV-Discovery-Validator/1.0)",
        "Accept": "*/*",
    }
    if range_header:
        headers["Range"] = "bytes=0-4095"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=9) as response:
            body = response.read(4096)
            return classify_response(response.getcode(), response.headers, body, url)
    except urllib.error.HTTPError as exc:
        return classify_response(exc.code, exc.headers or {}, b"", url)
    except (urllib.error.URLError, TimeoutError, socket.timeout, ConnectionError) as exc:
        return "unknown", f"connection could not be confirmed: {type(exc).__name__}"
    except Exception as exc:
        return "unknown", f"probe error: {type(exc).__name__}"


def probe_url(url, delays=PROBE_DELAYS, sleep=time.sleep):
    """Classify one stream URL with confirmation before any removal.

    - Any attempt that yields a verified live media response wins immediately
      (redirects are followed by urllib; the verdict uses the final response).
    - Alternating Range/no-Range attempts separate range-handling defects from
      genuinely missing streams.
    - "dead" is returned only when every attempt returned a definitive dead
      status. Any inconclusive attempt is excluded from discovery queues. Only a verified
      playable response can be published as a new candidate.
    """
    results = []
    for index, delay in enumerate(delays):
        if delay:
            sleep(delay)
        status, reason = _probe_once(url, range_header=(index % 2 == 0))
        if status == "verified":
            return status, reason
        results.append((status, reason))
    if results and all(status == "dead" for status, _ in results):
        return "dead", f"{results[-1][1]} confirmed by {len(results)} independent attempts"
    inconclusive = [reason for status, reason in results if status != "dead"]
    reason = inconclusive[-1] if inconclusive else results[-1][1]
    return "unknown", f"not confirmed dead or live: {reason}"


def norm_key(value):
    value = re.sub(r"\b(?:\d{3,4}p|uhd|fhd|hd|sd|4k)\b", " ", str(value or ""), flags=re.I)
    return re.sub(r"[^a-z0-9]+", "", value.casefold())

def local_logo_path(logo):
    value = str(logo or "").strip()
    if value.startswith("logos/"):
        return Path(value)
    if value.startswith(RAW_BASE):
        relative = urllib.parse.unquote(value[len(RAW_BASE):].split("?", 1)[0].split("#", 1)[0])
        path = Path(relative)
        if not relative or path.is_absolute() or ".." in path.parts:
            return None
        return LOGOS / path
    return None

def find_logo(name):
    """Return a logo only when exactly one authentic local asset matches the full channel name."""
    key = norm_key(name)
    if not key or not LOGOS.exists():
        return None
    matches = [
        path for path in LOGOS.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg"}
        and "unused" not in {part.casefold() for part in path.parts}
        and not discovery.is_blocked_logo_basename(path.name)
        and norm_key(path.stem) == key
    ]
    if len(matches) != 1:
        return None
    return "logos/" + str(matches[0].relative_to(LOGOS)).replace("\\", "/")

def set_logo(extinf, logo):
    if re.search(r'\btvg-logo="[^"]*"', extinf):
        if logo:
            return re.sub(r'\btvg-logo="[^"]*"', lambda _: f'tvg-logo="{logo}"', extinf, count=1)
        return re.sub(r'\s+tvg-logo="[^"]*"', "", extinf, count=1)
    return extinf

def ensure_local_logo(entry):
    logo = entry["logo"]
    path = local_logo_path(logo)
    if path is not None and path.is_file():
        try:
            relative = path.resolve().relative_to(LOGOS.resolve())
        except ValueError:
            relative = None
        if relative is not None:
            local_logo = "logos/" + relative.as_posix()
            if logo != local_logo:
                return set_logo(entry["extinf"], local_logo), True, False
            return entry["extinf"], False, False
    found = find_logo(entry["name"])
    if found:
        return set_logo(entry["extinf"], found), True, False
    if logo:
        return set_logo(entry["extinf"], ""), False, True
    if re.search(r'\btvg-logo=""', entry["extinf"]):
        return set_logo(entry["extinf"], ""), False, True
    # No authentic local logo is a nonessential metadata gap. Keep the candidate
    # in its discovery queue without a logo rather than inventing art or rejecting it.
    return entry["extinf"], False, True

def consolidate_international_country_groups(playlist_path):
    """Reconcile dynamic country groups after stream probes remove dead candidates."""
    p = Path(playlist_path)
    prefix, blocks = discovery.parse(p.read_text(encoding="utf-8-sig"))
    labels = {
        ("pakistani" if code == "PK" else discovery.country_group(code).casefold()): code
        for code in discovery.ISO_CODES
        if code not in {"BD", "IN"}
    }
    dynamic_codes = set(labels.values())
    identities = defaultdict(set)

    # Country-group labels are authoritative for rows already in those groups.
    # New Channels rows count only when country metadata is independently known.
    for block in blocks:
        a = discovery.attrs(block[0])
        group_key = (a.get("group-title") or "").strip().casefold()
        if group_key in labels:
            code = labels[group_key]
        elif group_key == "international":
            code = discovery.country_code(a)
        else:
            continue
        if code not in dynamic_codes:
            continue
        identity = discovery.primary_identity(a, discovery.name_of(block))
        if identity:
            identities[code].add(identity)

    qualified = {
        code for code, channel_ids in identities.items()
        if len(channel_ids) >= discovery.COUNTRY_THRESHOLD
    }
    changes = []
    for block in blocks:
        a = discovery.attrs(block[0])
        old = (a.get("group-title") or "").strip()
        old_key = old.casefold()
        target = None
        if old_key in labels:
            code = labels[old_key]
            if code not in qualified:
                target = "International"
        elif old_key == "international":
            code = discovery.country_code(a)
            if code in qualified:
                target = "Pakistani" if code == "PK" else discovery.country_group(code)
        if target and target != old:
            block[0] = discovery.set_attr(block[0], "group-title", target)
            changes.append((discovery.name_of(block), old, target))

    present_groups = {discovery.attrs(block[0]).get("group-title", "").strip() for block in blocks}
    registry = discovery.category_registry(present_groups)
    rank = {group.casefold(): index for index, group in enumerate(registry)}
    blocks.sort(key=lambda block: (
        rank.get(discovery.attrs(block[0]).get("group-title", "").strip().casefold(), len(rank)),
        discovery.natural_key(discovery.name_of(block)),
        stream_url_key(discovery.url_of(block)),
    ))
    preamble = [line for line in prefix if not line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    header = "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False)
    index = next((i + 1 for i, line in enumerate(preamble) if line.startswith("#EXTM3U")), 0)
    attribution = [
        "#=================================",
        "# Playlist Name: International-Playlist",
        "# Developed by: SAEID RAHMAN",
        "# Facebook: https://www.facebook.com/saeid.rahman.sr",
        "# Email: saeidrahman.mkt@gmail.com",
        f"# Last Updated: {datetime.now(BD_TZ).strftime('%d-%m-%Y')} (BD Time)",
        "#=================================",
    ]
    if preamble[index:index + len(attribution)] == attribution:
        index += len(attribution)
    preamble.insert(index, header)
    output = preamble[:]
    for block in blocks:
        output.extend(block)
    p.write_text("\n".join(output).rstrip() + "\n", encoding="utf-8")
    return changes


def append_section(report_path, heading, body):
    p = Path(report_path)
    original = p.read_text(encoding="utf-8") if p.exists() else "# Discovery report\n"
    if heading == "Stream verification":
        original = re.split(r"\n## (?:Stream verification|Final validation)\b", original, maxsplit=1)[0].rstrip()
    else:
        original = re.split(rf"\n## {re.escape(heading)}\b", original, maxsplit=1)[0].rstrip()
    p.write_text(original + "\n\n## " + heading + "\n\n" + body.rstrip() + "\n", encoding="utf-8")


def consolidate_iptv_queue_blocks(lines):
    """Keep mutable discovery queues contiguous after stream-probe reclassification.

    Only New Channels/New Backups rows are regrouped. Every non-queue block
    remains byte-identical and in its original relative order.
    """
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

    queue_names = {"new channels", "new backup", "new backups"}
    queue_blocks = {"new channels": [], "new backups": []}
    non_queue = []
    first_queue_index = None
    for block in blocks:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        group = attrs(info).get("group-title", "").strip()
        key = group.casefold()
        if key in queue_names:
            if first_queue_index is None:
                first_queue_index = len(non_queue)
            if key == "new channels":
                queue_blocks["new channels"].append(block)
            else:
                if group != "New Backups":
                    block[0] = discovery.set_attr(block[0], "group-title", "New Backups")
                queue_blocks["new backups"].append(block)
        else:
            non_queue.append(block)

    if first_queue_index is None:
        return lines
    grouped = queue_blocks["new channels"] + queue_blocks["new backups"]
    rebuilt = non_queue[:first_queue_index] + grouped + non_queue[first_queue_index:]
    return prefix + [line for block in rebuilt for line in block]


def consolidate_international_queue_blocks(lines, baseline_entries):
    """Append only this run's new Review/Backup rows to their contiguous groups.

    Existing baseline blocks are never rewritten or reordered. Probe results can
    reclassify newly discovered primary rows into Review or Backup in-place;
    move those new blocks to the end of the matching existing group so they do
    not split the permanent category blocks.
    """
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

    # Identify pre-existing rows by their complete EXTINF/options/URL block,
    # not by URL alone. A newly discovered row can reuse a URL already present
    # elsewhere in the owner-curated playlist; URL-count matching would then
    # mistake that new Review/Backup row for a baseline row and leave it in its
    # original primary-group position, splitting the protected Review block.
    baseline_block_counts = Counter(
        tuple(entry.get("block", (entry["extinf"], entry["url"])))
        for entry in baseline_entries
    )
    consumed_blocks = Counter()
    mutable = {"review": [], "backup": []}
    retained = []
    for block in blocks:
        info = next((line for line in block if line.startswith("#EXTINF:")), "")
        block_signature = tuple(block)
        is_baseline = consumed_blocks[block_signature] < baseline_block_counts[block_signature]
        if is_baseline:
            consumed_blocks[block_signature] += 1
        group_key = attrs(info).get("group-title", "").strip().casefold()
        if group_key in mutable and not is_baseline:
            mutable[group_key].append(block)
        else:
            retained.append(block)

    registry_line = next(
        (line for line in prefix if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")),
        "",
    )
    try:
        registry = json.loads(registry_line.split(":", 1)[1]) if registry_line else []
    except (IndexError, json.JSONDecodeError):
        registry = []
    ranks = {str(group).strip().casefold(): index for index, group in enumerate(registry)}

    for group_key in ("review", "backup"):
        additions = mutable[group_key]
        if not additions:
            continue
        existing = [
            index for index, block in enumerate(retained)
            if attrs(next((line for line in block if line.startswith("#EXTINF:")), "")).get(
                "group-title", ""
            ).strip().casefold() == group_key
        ]
        if existing:
            insert_at = existing[-1] + 1
        else:
            if group_key not in ranks:
                raise SystemExit(f"International {group_key.title()} group is absent from its registry.")
            insert_at = len(retained)
            for index, block in enumerate(retained):
                other = attrs(next((line for line in block if line.startswith("#EXTINF:")), "")).get(
                    "group-title", ""
                ).strip().casefold()
                if other not in ranks:
                    raise SystemExit(f"Unregistered International group {other!r}; refusing queue placement.")
                if ranks[other] > ranks[group_key]:
                    insert_at = index
                    break
        retained[insert_at:insert_at] = additions

    return prefix + [line for block in retained for line in block]


def insert_review_hold_blocks(lines, review_hold_blocks):
    """Insert new Review holds into the existing contiguous Review block.

    Discovery may only add rows. Appending a second Review block at EOF can
    split the owner-managed group when trailing playlist rows exist. Insert
    immediately after the current Review block, or at Review's registry rank
    when the group does not yet exist.
    """
    if not review_hold_blocks:
        return lines

    review_starts = [
        index for index, line in enumerate(lines)
        if line.startswith("#EXTINF:")
        and attrs(line).get("group-title", "").strip().casefold() == "review"
    ]
    if review_starts:
        last_review = review_starts[-1]
        insert_at = next(
            (index for index in range(last_review + 1, len(lines))
             if lines[index].startswith("#EXTINF:")),
            len(lines),
        )
    else:
        registry_line = next(
            (line for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")),
            "",
        )
        try:
            registry = json.loads(registry_line.split(":", 1)[1]) if registry_line else []
        except (IndexError, json.JSONDecodeError):
            registry = []
        ranks = {str(group).casefold(): index for index, group in enumerate(registry)}
        if "review" not in ranks:
            raise SystemExit("Review is absent from the permanent category registry; refusing to place discovery holds.")
        review_rank = ranks["review"]
        insert_at = len(lines)
        for index, line in enumerate(lines):
            if not line.startswith("#EXTINF:"):
                continue
            group = attrs(line).get("group-title", "").strip().casefold()
            if group not in ranks:
                raise SystemExit(f"Unregistered playlist group {group!r}; refusing to place discovery holds.")
            if ranks[group] > review_rank:
                insert_at = index
                break

    additions = [line for block in review_hold_blocks for line in block]
    return lines[:insert_at] + additions + lines[insert_at:]


def check_hls_media(url, fetch=None, depth=0):
    """Confirm an HLS playlist leads to retrievable media, following variants."""
    def _fetch(target):
        req = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0 (compatible; BDIX-IPTV-Discovery-Validator/1.0)"})
        with urllib.request.urlopen(req, timeout=9) as response:
            return response.geturl(), response.read(262144 if b".m3u8" in target.encode() else 4096)
    fetch = fetch or _fetch
    try:
        final_url, body = fetch(url)
        text = body.decode("utf-8", "replace")
        uris = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
        if "#EXTM3U" not in text[:2048] or not uris:
            return "unknown", "playlist lists no media"
        if "#EXT-X-ENDLIST" in text:
            return "unknown", "finite (on-demand) playlist, not a live stream"
        if "#EXT-X-STREAM-INF" in text:
            if depth >= 2:
                return "unknown", "variant playlists nest too deeply"
            return check_hls_media(urllib.parse.urljoin(final_url, uris[0]), fetch, depth + 1)
        _, segment = fetch(urllib.parse.urljoin(final_url, uris[-1]))
        if not segment or segment.lstrip().lower().startswith((b"<!doctype", b"<html")):
            return "unknown", "media segment was empty or an error page"
        return "verified", "live HLS playlist and media segment retrieved"
    except Exception as exc:
        return "unknown", f"media segment check failed: {type(exc).__name__}"


def probe_new_iptv_url(url):
    status, reason = probe_url(url)
    if status == "verified" and reason == "HLS playlist response":
        return check_hls_media(url)
    return status, reason


def write_review_file(path, header, entries, held):
    """Unverified candidates for manual checking; never part of a playlist.

    Alternates of a curated primary take its tvg-id so a player shows its EPG.
    """
    skip = {"new channels", "new backup", "new backups", "backup", "backups", "review"}
    ids = {}
    for e in entries:
        if e["group"].casefold() not in skip and e["attrs"].get("tvg-id"):
            for key in bd_discovery.channel_identity_keys(e["attrs"], e["name"]):
                if key.startswith("name:"):
                    ids.setdefault(key, e["attrs"]["tvg-id"])
    rows = [header]
    held = sorted(held, key=lambda item: (item[0]["attrs"].get("tvg-country") != "BD", item[0]["name"].casefold()))
    for e, reason in held:
        keys = bd_discovery.channel_identity_keys(e["attrs"], e["name"])
        tvg_id = next((ids[k] for k in sorted(keys) if k in ids), e["attrs"].get("tvg-id", ""))
        country = e["attrs"].get("tvg-country", "??")
        why = re.sub(r"\s+", " ", reason).replace('"', "'")
        rows.append(f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{e["name"]}" group-title="{country} unverified" x-reason="{why}",{e["name"]}')
        rows.extend(l for l in e["block"][1:-1] if l.startswith("#EXTVLCOPT:"))
        rows.append(e["url"])
    Path(path).write_text("\n".join(rows) + "\n", encoding="utf-8")


def promote_verified_candidates(entries, verified_starts, inconclusive_starts, update_lines, removed_starts=None):
    """Deprecated compatibility shim; production discovery never promotes queue rows."""
    return []


def probe_mode(playlist, report, baseline, mode):
    p = Path(playlist)
    bp = Path(baseline)
    if not p.exists() or not bp.exists():
        raise SystemExit("Playlist or baseline snapshot is missing; no changes made.")
    text = p.read_text(encoding="utf-8-sig")
    before = bp.read_text(encoding="utf-8-sig")
    lines, entries, malformed = parse_playlist(text)
    _, before_entries, before_malformed = parse_playlist(before)
    if not baseline_entries_preserved(before_entries, entries):
        message = "BLOCKER: a pre-existing EXTINF/URL block was modified or disappeared. Reordering complete blocks is allowed; publication is forbidden for content changes."
        append_section(report, "Stream verification", "- Run timestamp: " + now() + "\n- " + message)
        # The report artifact is not visible from the job log; state the reason there too.
        print(message, file=sys.stderr)
        raise SystemExit(1)
    # Pre-existing malformed rows are historical playlist defects, not discovery
    # failures. Only malformed EXTINF/URL pairs introduced by this run block.
    baseline_bad = Counter((item[1], item[2]) for item in before_malformed)
    new_malformed = []
    for item in malformed:
        signature = (item[1], item[2])
        if baseline_bad[signature]:
            baseline_bad[signature] -= 1
        else:
            new_malformed.append(item)
    if new_malformed:
        append_section(
            report,
            "Stream verification",
            f"- Run timestamp: {now()}\n- BLOCKER: {len(new_malformed)} newly introduced malformed EXTINF/URL pair(s); new discovery rows were not published.",
        )
        raise SystemExit(1)

    baseline_urls = {stream_url_key(e["url"]) for e in before_entries}
    queues = {"new channels", "new backup", "new backups"}
    # Probe only rows introduced by this run. Existing New Channels/New Backups
    # entries are owner-curated manual-review history: a transient 403, timeout or
    # provider-side outage must not silently erase a pre-existing candidate.
    # Baseline queue rows that were reclassified by an earlier step are also
    # recognized by URL occurrence and excluded from this run's probe targets.
    baseline_url_counts = Counter(stream_url_key(e["url"]) for e in before_entries)
    baseline_queue_url_counts = Counter(
        stream_url_key(e["url"])
        for e in before_entries
        if (e.get("group") or "").strip().casefold() in queues
    )
    consumed_urls = Counter()
    consumed_queue_urls = Counter()
    targets = []
    for entry in entries:
        key = stream_url_key(entry["url"])
        group = (entry.get("group") or "").strip().casefold()
        if group in queues:
            if consumed_queue_urls[key] < baseline_queue_url_counts[key]:
                consumed_queue_urls[key] += 1
                continue
            targets.append(entry)
        elif consumed_urls[key] < baseline_url_counts[key]:
            consumed_urls[key] += 1
        else:
            targets.append(entry)

    counts = Counter()
    details = []
    remove_starts = set()
    update_lines = {}
    if mode == "iptv":
        seen_new = set()
        for e in targets:
            urlkey = stream_url_key(e["url"])
            if urlkey in seen_new:
                remove_starts.add(e["start"])
                counts["duplicate discovery entries removed"] += 1
                details.append(f"- Removed duplicate newly discovered entry {e['name']} — duplicate stream URL.")
            seen_new.add(urlkey)
    else:
        seen = set()
        for e in targets:
            urlkey = stream_url_key(e["url"])
            if urlkey in seen:
                remove_starts.add(e["start"])
                counts["duplicate discovery entries removed"] += 1
                details.append(f"- Removed duplicate newly discovered entry {e['name']} — duplicate stream URL.")
            seen.add(urlkey)
    probe_targets = [e for e in targets if e["start"] not in remove_starts]
    results = {}
    probe_host_status = Counter()
    probe_host_examples = defaultdict(list)
    verified_starts = set()
    inconclusive_starts = set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        check_media = mode == "iptv" and os.environ.get("IPTV_DISCOVERY_CHECK_MEDIA") == "1"
        probe = probe_new_iptv_url if check_media else probe_url
        futures = {pool.submit(probe, e["url"]): e for e in probe_targets}
        for future in concurrent.futures.as_completed(futures):
            e = futures[future]
            results[e["start"]] = future.result()
    if mode == "iptv":
        discovery_state.record_dead(
            stream_url_key(e["url"]) for e in probe_targets if results[e["start"]][0] == "dead")

    review_path = os.environ.get("IPTV_DISCOVERY_REVIEW_FILE", "").strip()
    if review_path and mode == "iptv":
        header = next((l for l in lines if l.startswith("#EXTM3U")), "#EXTM3U")
        held = [(e, results[e["start"]][1]) for e in probe_targets if results[e["start"]][0] == "unknown"]
        write_review_file(review_path, header, entries, held)

    for e in probe_targets:
        status, reason = results[e["start"]]
        counts[f"stream status: {status}"] += 1
        host = (urllib.parse.urlparse(e["url"]).hostname or "unknown-host").casefold()
        probe_host_status[(host, status)] += 1
        if len(probe_host_examples[(host, status)]) < 3:
            probe_host_examples[(host, status)].append(e["name"])
        if status == "dead":
            # Every probe target is a newly discovered URL. Definitive failures
            # are excluded from the New Channels/New Backups queues.
            if mode == "international":
                remove_starts.add(e["start"])
                counts["definitively dead new candidates removed"] += 1
                details.append(f"- Excluded newly discovered {e['name']} from {e['group']} — {reason}.")
                continue
            # A definitive dead/invalid response removes only an unprotected
            # newly sourced discovery candidate.
            remove_starts.add(e["start"])
            details.append(f"- Removed newly discovered {e['name']} from {e['group']} — {reason}.")
            counts["definitively dead new candidates removed"] += 1
            continue

        if status == "verified":
            counts["verified streams"] += 1
            verified_starts.add(e["start"])
        else:
            inconclusive_starts.add(e["start"])
            if mode == "international":
                # Keep uncertain candidates available, but quarantine them from
                # permanent groups and Backup until a later review/health pass.
                update_lines[e["start"]] = discovery.set_attr(e["extinf"], "group-title", "Review")
                counts["inconclusive new International candidates quarantined in Review"] += 1
                details.append(
                    f"- quarantined in Review: inconclusive International candidate {e['name']} — {reason}."
                )
                continue
            if e["group"].casefold() == "adult":
                # Unverified Adult candidates are not queued for manual testing.
                remove_starts.add(e["start"])
                counts["unverified Adult candidates excluded"] += 1
                details.append(f"- Excluded unverified Adult candidate {e['name']} — probe was inconclusive ({reason}).")
                continue
            # Owner rule: only verified playable streams may enter discovery queues.
            remove_starts.add(e["start"])
            counts["unverified candidates excluded"] += 1
            details.append(
                f"- Excluded {e['name']} from {e['group']} — playback was not verified ({reason})."
            )
            continue

        logo_entry = dict(e)
        logo_entry["extinf"] = update_lines.get(e["start"], e["extinf"])
        new_extinf, localized, unavailable = ensure_local_logo(logo_entry)
        if new_extinf != logo_entry["extinf"]:
            update_lines[e["start"]] = new_extinf
        if localized:
            counts["logos localized to repository assets"] += 1
        if unavailable:
            # Missing authentic artwork is a nonessential metadata gap. Keep
            # verified candidates in their designated queue; never invent art.
            counts["candidates retained without authentic local logo"] += 1
            details.append(
                f"- Kept {e['name']} in {e['group']} without tvg-logo — no authentic local repository asset was available."
            )

    # If a newly discovered primary stream is definitively dead, its surviving
    # alternate must not remain an orphan New Backups row. Promote the first
    # verified alternate to New Channels; subsequent alternates can then refer
    # to that surviving first-time identity. Existing primary rows are untouched.
    if mode == "iptv":
        excluded_groups = {"new channels", "new backup", "new backups", "backup", "backups", "review", "not playing", "adult", "test"}
        represented_keys = set()
        promoted_starts = set()
        for entry in entries:
            if entry["start"] in remove_starts:
                continue
            if entry["group"].casefold() not in excluded_groups:
                represented_keys.update(bd_discovery.channel_identity_keys(entry["attrs"], entry["name"]))
        for entry in entries:
            if entry["start"] in remove_starts or entry["start"] not in verified_starts or entry["group"].casefold() not in {"new backup", "new backups"}:
                continue
            keys = bd_discovery.channel_identity_keys(entry["attrs"], entry["name"])
            if keys and not (keys & represented_keys):
                updated = update_lines.get(entry["start"], entry["extinf"])
                update_lines[entry["start"]] = discovery.set_attr(updated, "group-title", "New Channels")
                promoted_starts.add(entry["start"])
                represented_keys.update(keys)

        # A wider source pool can surface multiple independently reachable URLs
        # for the same first-time channel identity. Keep the first verified row
        # as New Channels and classify subsequent same-identity streams as
        # New Backups. This is a safe alternate-stream relationship, not a
        # second primary identity, and satisfies the queue identity contract.
        seen_new_primary_keys = set(represented_keys)
        target_starts = {target["start"] for target in targets}
        for entry in entries:
            if entry["start"] in remove_starts or entry["start"] not in target_starts or entry["start"] in promoted_starts:
                continue
            current_extinf = update_lines.get(entry["start"], entry["extinf"])
            current_group = attrs(current_extinf).get("group-title", "").strip().casefold()
            if current_group != "new channels":
                continue
            keys = bd_discovery.channel_identity_keys(entry["attrs"], entry["name"])
            if keys & seen_new_primary_keys:
                if keys & represented_keys:
                    update_lines[entry["start"]] = discovery.set_attr(current_extinf, "group-title", "New Backups")
                    counts["duplicate primary candidates reclassified as alternate streams"] += 1
                    details.append(
                        f"- Reclassified duplicate primary candidate {entry['name']} from New Channels to New Backups — the channel already has a represented primary."
                    )
                else:
                    # Its first-time primary is queued in New Channels this run, so the
                    # alternate belongs in New Backups. Orphans are excluded below.
                    update_lines[entry["start"]] = discovery.set_attr(current_extinf, "group-title", "New Backups")
                    counts["new-channel alternates classified as New Backups"] += 1
                    details.append(
                        f"- Classified alternate candidate {entry['name']} as New Backups — its first-time primary is queued in New Channels this run."
                    )
            else:
                seen_new_primary_keys.update(keys)

    if mode == "iptv":
        # A New Backups row survives only if its identity is represented by a
        # surviving primary: a protected primary, or a New Channels row kept
        # this run. Otherwise it would be an orphan alternate, so it is excluded.
        non_primary_groups = {"new backup", "new backups", "backup", "backups", "review", "not playing", "adult", "test"}
        surviving_primary_keys = set()
        for entry in entries:
            if entry["start"] in remove_starts:
                continue
            final_attrs = attrs(update_lines.get(entry["start"], entry["extinf"]))
            if final_attrs.get("group-title", "").strip().casefold() not in non_primary_groups:
                surviving_primary_keys.update(bd_discovery.channel_identity_keys(final_attrs, entry["name"]))
        for e in probe_targets:
            if e["start"] in remove_starts:
                continue
            final_attrs = attrs(update_lines.get(e["start"], e["extinf"]))
            if final_attrs.get("group-title", "").strip().casefold() not in {"new backup", "new backups"}:
                continue
            if not bd_discovery.channel_identity_keys(final_attrs, e["name"]) & surviving_primary_keys:
                remove_starts.add(e["start"])
                counts["alternates without a surviving primary excluded"] += 1
                details.append(f"- Excluded alternate candidate {e['name']} — no surviving primary identity in this run.")

    # Report the final post-reclassification queue groups for both IPTV and
    # International runs. Counting original groups, or limiting these counters
    # to International mode, silently reported zero for successful IPTV probes.
    for e in probe_targets:
        if e["start"] not in verified_starts:
            continue
        final_extinf = update_lines.get(e["start"], e["extinf"])
        final_group = attrs(final_extinf).get("group-title", "").strip().casefold()
        if final_group == "new channels":
            counts["verified primary identities retained in New Channels"] += 1
        elif final_group in {"new backup", "new backups"}:
            counts["verified alternate streams retained in New Backups"] += 1

    remove_indices = set()
    by_start = {e["start"]: e for e in entries}
    review_hold_blocks = []
    for start in remove_starts:
        e = by_start[start]
        remove_indices.update(range(e["start"], e["end"] + 1))
    if mode == "iptv":
        # An unverified new backup must be quarantined in Review, but changing
        # its group-title in place would create a second Review segment between
        # New Backups and the existing Review block at the playlist tail.
        # Move only this run's new hold block to the end of Review. Existing
        # owner-curated blocks remain byte-for-byte and in their original order.
        for start, updated_extinf in update_lines.items():
            entry = by_start[start]
            if attrs(updated_extinf).get("group-title", "").strip().casefold() != "review":
                continue
            if attrs(updated_extinf).get("x-discovery-hold-reason") not in {
                "unverified-backup-stream", "unverified-special-primary",
                "unrepresented-new-channel-alternate",
            }:
                continue
            review_hold_blocks.append([updated_extinf, *lines[entry["start"] + 1:entry["end"] + 1]])
            remove_indices.update(range(entry["start"], entry["end"] + 1))
    new_lines = [update_lines.get(i, line) for i, line in enumerate(lines) if i not in remove_indices]
    if review_hold_blocks:
        new_lines = insert_review_hold_blocks(new_lines, review_hold_blocks)
    if mode == "iptv":
        new_lines = consolidate_iptv_queue_blocks(new_lines)
    if mode == "international":
        new_lines = reconcile_international_registry(new_lines)
        new_lines = consolidate_international_queue_blocks(new_lines, before_entries)
    # Re-check the reconstructed playlist, not just the input snapshot. This
    # catches accidental loss or rewriting of owner-curated blocks during
    # Review insertion, queue cleanup, or future block assembly changes.
    new_text = "\n".join(new_lines).rstrip() + "\n"
    if p.name == "IPTV-Playlist.m3u":
        if "#PLAYLIST-STUDIO-CATEGORIES:" in new_text:
            # Minimal validation fixtures may carry a reduced registry. Enforce the
            # canonical contract only when the playlist declares the exact contract.
            if iptv_group_order.extract_registry(new_text) == iptv_group_order.load_order():
                iptv_group_order.validate_text(new_text)
    _, reconstructed_entries, _ = parse_playlist(new_text)
    if not baseline_entries_preserved(before_entries, reconstructed_entries):
        append_section(
            report,
            "Stream verification",
            "- Run timestamp: " + now()
            + "\n- BLOCKER: playlist reconstruction changed or removed a pre-existing EXTINF/URL block; publication is forbidden.",
        )
        raise SystemExit(1)
    p.write_text(new_text, encoding="utf-8")
    report_body = [
        f"- Run timestamp: {now()}",
        f"- Mode: {mode}",
        f"- New discovery entries probed: {len(probe_targets)}",
        f"- Verified live media responses: {counts['verified streams']}",
        f"- Verified first-time identities retained in New Channels: {counts['verified primary identities retained in New Channels']}",
        f"- Verified alternate streams retained in New Backups: {counts['verified alternate streams retained in New Backups']}",
        f"- Inconclusive candidates excluded from discovery queues: {counts['unverified candidates excluded']}",
        f"- Inconclusive new International candidates excluded from automatic queues: {counts['inconclusive new International candidates excluded']}",
        f"- Alternate streams classified as New Backups (primary queued this run): {counts['new-channel alternates classified as New Backups']}",
        f"- Alternates excluded because no surviving primary identity remained: {counts['alternates without a surviving primary excluded']}",
        f"- Unverified Adult candidates excluded: {counts['unverified Adult candidates excluded']}",
        f"- Unverified candidates excluded before manual-queue insertion: {counts['unverified candidates excluded']}",
        f"- Definitively dead new candidates removed: {counts['definitively dead new candidates removed']}",
        f"- Duplicate newly discovered stream entries removed: {counts['duplicate discovery entries removed']}",
        f"- Duplicate primary candidates reclassified as alternate streams: {counts['duplicate primary candidates reclassified as alternate streams']}",
        "- Existing country groups changed by discovery: 0",
        f"- Probed entries localized to authentic repository logo assets (including entries later removed): {counts['logos localized to repository assets']}",
        f"- Probed entries excluded without authentic local logos: {counts['candidates excluded without authentic local logo']}",
        f"- Probed entries retained without authentic local logos (no placeholder used): {counts['candidates retained without authentic local logo']}",
        "",
        "### Probe results by host",
        *(
            f"- {host}: {status}={count}; examples: {', '.join(probe_host_examples[(host, status)])}"
            for (host, status), count in sorted(probe_host_status.items(), key=lambda item: (-item[1], item[0][0], item[0][1]))
        ),
        "",
        "### Stream probe details",
        *(details[:100] if details else ["- No stream removals or uncertain responses to report."]),
    ]
    append_section(report, "Stream verification", "\n".join(report_body))

def final_mode(playlist, report, baseline, mode):
    p = Path(playlist)
    bp = Path(baseline)
    if not p.exists() or not bp.exists():
        raise SystemExit("Playlist or baseline snapshot is missing.")
    text = p.read_text(encoding="utf-8-sig")
    before = bp.read_text(encoding="utf-8-sig")
    lines, entries, malformed = parse_playlist(text)
    _, before_entries, before_malformed = parse_playlist(before)
    if not baseline_entries_preserved(before_entries, entries):
        append_section(report, "Final validation", "- Run timestamp: " + now() + "\n- Validation status: FAIL\n- BLOCKER: a pre-existing EXTINF/URL block changed or disappeared. Complete-block reordering is allowed.")
        raise SystemExit(1)

    if mode == "iptv":
        # Compare only this run's additions against the exact pre-run snapshot.
        # Legacy malformed rows, duplicates, category order, country metadata,
        # logos and other historical defects must not block manual-review intake.
        # Compare stream URLs rather than the full EXTINF line so local-logo
        # normalization of an existing queue row is not mistaken for a new stream.
        baseline_urls = Counter(stream_url_key(e["url"]) for e in before_entries)
        consumed_urls = Counter()
        new_entries = []
        for entry in entries:
            key = stream_url_key(entry["url"])
            if consumed_urls[key] < baseline_urls[key]:
                consumed_urls[key] += 1
            else:
                new_entries.append(entry)

        baseline_bad = Counter((item[1], item[2]) for item in before_malformed)
        new_malformed = []
        for item in malformed:
            signature = (item[1], item[2])
            if baseline_bad[signature]:
                baseline_bad[signature] -= 1
            else:
                new_malformed.append(item)

        baseline_url_counts = Counter(stream_url_key(e["url"]) for e in before_entries)
        current_url_counts = Counter(stream_url_key(e["url"]) for e in entries)
        new_duplicate_count = sum(
            max(0, count - max(1, baseline_url_counts[url]))
            for url, count in current_url_counts.items()
        )

        errors = []
        validator_outcome = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME", "success").casefold()
        if validator_outcome != "success":
            errors.append(f"queue URL validator result: {validator_outcome}")
        if new_malformed:
            errors.append(f"{len(new_malformed)} newly introduced malformed EXTINF/URL pair(s)")
        if new_duplicate_count:
            errors.append(f"{new_duplicate_count} newly introduced duplicate stream URL occurrence(s)")

        wrong_queue = [
            entry["name"] for entry in new_entries
            if entry["group"].casefold() not in {"new channels", "new backup", "new backups"}
            and not (
                entry["group"].casefold() == "review"
                and entry["attrs"].get("x-discovery-hold-reason") in {
                    "unverified-backup-stream",
                    "unverified-special-primary",
                    "unrepresented-new-channel-alternate",
                }
            )
        ]
        if wrong_queue:
            errors.append(
                "new candidates must remain in New Channels/New Backups or use an approved Review hold: "
                + ", ".join(wrong_queue[:20])
            )

        missing_logo = 0
        nonlocal_logo = 0
        country_warning = 0
        for entry in new_entries:
            logo_path = local_logo_path(entry["logo"])
            if logo_path is None or not logo_path.is_file():
                missing_logo += 1
                if mode == "international":
                    errors.append(f"new International candidate lacks an authentic local logo: {entry['name']}")
                if entry["logo"]:
                    nonlocal_logo += 1
                    errors.append(f"new candidate has a non-local logo reference: {entry['name']}")

            declared = (entry["attrs"].get("tvg-country") or "").strip().upper()
            id_countries = {
                match.group(1).upper()
                for value in (entry["attrs"].get("tvg-id", ""), entry["attrs"].get("channel-id", ""))
                if (match := re.search(r"\.([a-z]{2})(?:@|$)", value.strip(), re.I))
            }
            if declared not in {"BD", "IN", "PK"} or (
                len(id_countries) != 1 or not id_countries.issubset({"BD", "IN", "PK"})
                or declared not in id_countries
            ):
                # New Channels and New Backups are manual-review queues, not
                # active primary groups. Keep uncertain country claims visible
                # as warnings here; promotion into permanent groups remains
                # prohibited until the owner verifies the country evidence.
                country_warning += 1

        queue_policy_issues = []
        queue_groups = {"new channels", "new backup", "new backups"}
        queue_logo_issues = []
        for entry in new_entries:
            if entry["group"].casefold() in queue_groups and entry["logo"]:
                logo_path = local_logo_path(entry["logo"])
                if logo_path is None or not logo_path.is_file():
                    queue_logo_issues.append(
                        f"Discovery queue row has a non-local or broken logo reference: {entry['name']}"
                    )
        errors.extend(queue_logo_issues)

        def identity_keys(entry):
            return bd_discovery.channel_identity_keys(entry["attrs"], entry["name"])

        represented = [
            identity_keys(entry) for entry in entries
            if entry["group"].casefold() not in queue_groups
            and entry["group"].casefold() not in {"review", "backup", "backups", "adult"}
            and identity_keys(entry)
        ]
        new_channel_rows = [
            entry for entry in entries
            if entry["group"].casefold() == "new channels" and entry in new_entries
        ]
        backup_represented = represented + [identity_keys(entry) for entry in new_channel_rows if identity_keys(entry)]
        backup_identity_issues = []
        for index, entry in enumerate(new_channel_rows):
            keys = identity_keys(entry)
            if any(keys & other for other in represented):
                backup_identity_issues.append(
                    f"New Channels identity is already represented elsewhere: {entry['name']}"
                )
            for earlier in new_channel_rows[:index]:
                if keys & identity_keys(earlier):
                    backup_identity_issues.append(
                        f"Duplicate primary identity in New Channels: {entry['name']}"
                    )
                    break
        for entry in new_entries:
            if entry["group"].casefold() in {"new backup", "new backups"}:
                keys = identity_keys(entry)
                if not any(keys & other for other in backup_represented):
                    backup_identity_issues.append(
                        f"New Backups row has no already-represented channel identity: {entry['name']}"
                    )
        errors.extend(backup_identity_issues)

        for entry in new_entries:
            if entry["group"].casefold() not in queue_groups:
                continue
            foreign_country = bd_discovery.explicit_foreign_country(entry["attrs"], entry["name"])
            if foreign_country:
                queue_policy_issues.append(
                    f"Out-of-scope queue row: {entry['name']} (explicit country {foreign_country} is outside Bangladesh/India)"
                )
                continue
            if not bd_discovery.is_indian_discovery_candidate(entry["attrs"], entry["name"]):
                continue
            reason = bd_discovery.prohibited_channel(
                entry["attrs"], entry["name"], "IN", discovery=True, iptv_discovery=True
            )
            if reason:
                queue_policy_issues.append(
                    f"Prohibited Indian queue row: {entry['name']} ({reason}) in {entry['group']}"
                )
        errors.extend(queue_policy_issues)

        status = "PASS" if not errors else "FAIL"
        body = [
            f"- Run timestamp: {now()}",
            f"- Validation status: {status}",
            f"- New manual-review candidates retained: {len(new_entries)}",
            f"- New malformed EXTINF/URL pairs: {len(new_malformed)}",
            f"- New duplicate stream URL occurrences: {new_duplicate_count}",
            f"- New candidates missing an authentic local logo: {missing_logo} (warning only)",
            f"- New candidates with non-local logo references: {nonlocal_logo} (warning only)",
            f"- New candidates with country metadata requiring manual review: {country_warning} (warning only)",
            f"- New candidates outside New Channels/New Backups or approved Review holds: {len(wrong_queue)}",
            f"- Out-of-scope/prohibited Indian rows remaining in New Channels/New Backups: {len(queue_policy_issues)}",
            f"- Discovery queue rows with non-local/broken logos: {len(queue_logo_issues)}",
            f"- New Backup identity/duplicate-primary issues: {len(backup_identity_issues)}",
            "- Existing unrelated playlist defects and incomplete nonessential country metadata do not block discovery.",
            "- International discovery retains only verified Movies/Music first-time identities in New Channels and verified alternates in New Backups; dead or inconclusive new streams are excluded. Existing permanent groups and legacy Review rows are preserved.",
        ]
        if errors:
            body += ["", "### Blockers", *(f"- {error}" for error in errors[:100])]
        append_section(report, "Final validation", "\n".join(body))
        print("\n".join(body))
        return

    baseline_url_counts = Counter(stream_url_key(e["url"]) for e in before_entries)
    consumed_urls = Counter()
    new_entries = []
    for entry in entries:
        key = stream_url_key(entry["url"])
        if consumed_urls[key] < baseline_url_counts[key]:
            consumed_urls[key] += 1
        else:
            new_entries.append(entry)
    groups = []
    for e in entries:
        if e["group"] and e["group"] not in groups:
            groups.append(e["group"])
    errors = []
    protected_guard_outcome = os.environ.get("PROTECTED_GUARD_OUTCOME", "success").casefold()
    if protected_guard_outcome != "success":
        errors.append(f"protected stream guard result: {protected_guard_outcome}")

    obsolete_groups = {"new channels", "new backup", "new backups"}
    remaining_queues = [e["name"] for e in entries if e["group"].casefold() in obsolete_groups]
    if remaining_queues:
        errors.append("obsolete International discovery queue rows remain: " + ", ".join(remaining_queues[:20]))
    def identity(entry):
        return discovery.primary_identity(entry["attrs"], entry["name"])
    registry_line = next((line for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")), "")
    try:
        category_registry = json.loads(registry_line.split(":", 1)[1]) if registry_line else []
    except (IndexError, json.JSONDecodeError):
        category_registry = []
    if any(str(group).strip().casefold() in obsolete_groups for group in category_registry):
        errors.append("International registry still contains obsolete discovery queue categories")
    primary_groups = {"bangladesh", "indian bangla", "indian movies", "indian music",
                      "indian entertainment", "pakistani", "international"}
    primary_groups.update(group.casefold() for group in category_registry)
    represented = [
        discovery.identity_index_keys(e["attrs"], e["name"])
        for e in entries
        if discovery.identity_index_keys(e["attrs"], e["name"])
        and e["group"].casefold()
        not in {"backup", "backups", "review", "not playing", "test", "adult", *obsolete_groups}
    ]
    new_primary_ids = set()
    for entry in new_entries:
        group_key = entry["group"].casefold()
        key = identity(entry)
        if group_key == "review":
            continue
        if group_key in obsolete_groups:
            errors.append(f"New International discovery row remains in obsolete queue: {entry['name']}")
            continue
        if group_key in {"backup", "backups"}:
            backup_keys = discovery.identity_index_keys(entry["attrs"], entry["name"])
            if not backup_keys or not any(backup_keys & primary_keys for primary_keys in represented):
                errors.append(f"New Backup row has no represented primary identity: {entry['name']}")
            continue
        if group_key not in primary_groups:
            errors.append(f"New International discovery row has an unapproved destination: {entry['name']} in {entry['group']}")
            continue
        if not key:
            errors.append(f"New International primary has no stable channel identity: {entry['name']}")
        elif key in new_primary_ids:
            errors.append(f"Duplicate new International primary identity: {entry['name']}")
        new_primary_ids.add(key)
    for entry in new_entries:
        group_key = entry["group"].casefold()
        if group_key in {"review", *obsolete_groups}:
            continue
        if group_key in {"backup", "backups"}:
            # Backup rows are alternates, not independent channel discoveries.
            # Their identity must already match a represented permanent primary
            # (checked above); the primary owns the country/genre policy.
            continue
        policy_attrs = dict(entry["attrs"])
        policy_attrs["group-title"] = "International"
        target, reason, verified_country = discovery.discovery_eligibility(
            policy_attrs, entry["name"], allow_legacy_group=True
        )
        if target is None:
            errors.append(f"New International primary/alternate violates Movies/Music policy: {entry['name']} — {reason or 'not eligible'}")
            continue
        if target == "Fashion TV":
            if entry["group"].casefold() != "fashion tv":
                errors.append(f"New Fashion TV identity must be placed in Fashion TV: {entry['name']}")
        else:
            genre = discovery.infer_genre(policy_attrs, entry["name"])
            declared_genre = (entry["attrs"].get("tvg-content") or "").strip()
            if genre not in {"Movies", "Music"} or declared_genre.casefold() != genre.casefold():
                errors.append(f"New International row must declare verified Movies/Music tvg-content: {entry['name']}")
        if verified_country not in discovery.ISO_CODES:
            errors.append(f"New International row has unknown country evidence: {entry['name']}")
    ordering_ok = True
    required = ["International permanent group order"]
    baseline_url_counts = Counter(stream_url_key(e["url"]) for e in before_entries)
    url_counts = Counter(stream_url_key(e["url"]) for e in entries)
    duplicate_count = sum(max(0, count - max(1, baseline_url_counts[url])) for url, count in url_counts.items())
    if duplicate_count:
        errors.append(f"{duplicate_count} duplicate stream URLs remain")
    if mode == "international":
        errors.extend(international_group_layout_issues(new_entries, []))
        try:
            baseline_order = international_group_order.load_order()
            if category_registry[:len(baseline_order)] == baseline_order:
                international_group_order.validate_order(category_registry, groups)
            else:
                expected_present_order = [group for group in category_registry if group in set(groups)]
                ordering_ok = groups == expected_present_order
        except SystemExit as exc:
            ordering_ok = False
            errors.append(f"International permanent group-order contract: {exc}")
        if not ordering_ok and not any(
            error.startswith("International permanent group-order contract:")
            for error in errors
        ):
            errors.append("International groups must follow the permanent International category registry order")
    # Final validation evaluates only rows introduced since the baseline snapshot.
    candidates = new_entries
    missing_logo = 0
    external_logo = 0
    policy_issues = []
    for e in candidates:
        if mode == "international" and e["group"].casefold() in {"review", "new channels", "new backups", "new backup"}:
            continue
        logo = e["logo"]
        if not logo:
            # A missing authentic logo is reported, but never replaced with a
            # placeholder and never used as a reason to discard a valid candidate.
            missing_logo += 1
        else:
            path = local_logo_path(logo)
            if path is None or not path.is_file():
                external_logo += 1
                errors.append(f"non-local logo reference for {e['name']}")
        attrs = e["attrs"]
        country = (attrs.get("tvg-country") or "").upper()
        if mode == "iptv" and not country:
            country = (attrs.get("x-discovery-source-country") or "").strip().upper()
        if not country:
            for ident in (attrs.get("tvg-id", ""), attrs.get("channel-id", "")):
                m = re.search(r"\.([a-z]{2})(?:@|$)", ident, re.I)
                if m:
                    country = m.group(1).upper()
                    break
        indian_identity = bd_discovery.is_indian_discovery_candidate(attrs, e["name"])
        if mode == "iptv" and indian_identity:
            reason = bd_discovery.prohibited_channel(attrs, e["name"], "IN", discovery=True, iptv_discovery=True)
            if reason:
                policy_issues.append(f"Indian prohibited category: {e['name']} ({reason})")
        elif mode == "international":
            group_key = e["group"].casefold()
            if group_key in {"review", "new channels", "new backups", "new backup"}:
                continue
            if group_key in {"backup", "backups"}:
                # Backup identity matching is checked above against represented
                # primaries. Alternate provider labels do not define a new
                # channel genre; the represented primary owns that policy.
                continue
            else:
                policy_attrs = dict(attrs)
                policy_attrs["group-title"] = "International"
                target, reason, _ = discovery.discovery_eligibility(policy_attrs, e["name"], allow_legacy_group=True)
                if target is None:
                    policy_issues.append(f"Movies/Music discovery policy: {e['name']} ({reason or 'not eligible'})")
                else:
                    genre = discovery.infer_genre(policy_attrs, e["name"])
                    if (attrs.get("tvg-content") or "").strip().casefold() != genre.casefold():
                        policy_issues.append(f"International primary has incorrect or missing genre metadata: {e['name']}")
    if mode == "international":
        _, threshold_blocks = discovery.parse(text)
        # Discovery is append-only: unchanged legacy threshold violations in
        # owner-curated country groups must not block new queue intake. Reject
        # only a new or worsened threshold violation relative to the snapshot.
        baseline_threshold_blocks = [list(entry.get("block", ())) for entry in before_entries]
        policy_issues.extend(
            discovery.country_group_threshold_issues(
                threshold_blocks, baseline_threshold_blocks
            )
        )
    if policy_issues:
        errors.extend(policy_issues)
    status = "PASS" if not errors else "FAIL"
    body = [
        f"- Run timestamp: {now()}",
        f"- Validation status: {status}",
        f"- M3U entries parsed: {len(entries)}",
        f"- Malformed EXTINF/URL pairs: {len(malformed)}",
        f"- Duplicate stream URLs: {duplicate_count}",
        f"- {'/'.join(required)} ordering: {'passed' if ordering_ok else 'failed'}",
        f"- Discovery entries missing a logo (left blank rather than using a placeholder): {missing_logo}",
        f"- Non-local discovery logo references: {external_logo}",
        f"- Geography/content policy issues: {len(policy_issues)}",
        "- Existing non-discovery entries were not removed by the stream-validation step.",
    ]
    if mode == "international":
        body += [
            "- Verified first-time identities are assigned to permanent country/genre groups; verified alternates are assigned to Backup.",
            "- Inconclusive new streams are retained in Review; definitive dead streams are excluded.",
            "- New permanent-group entries in this run: " + str(sum(1 for e in new_entries if e["group"].casefold() not in {"backup", "backups", "review"})),
            "- New Backup entries in this run: " + str(sum(1 for e in new_entries if e["group"].casefold() in {"backup", "backups"})),
            "- New Review entries in this run: " + str(sum(1 for e in new_entries if e["group"].casefold() == "review")),
        ]
    if errors:
        body += ["", "### Blockers", *(f"- {e}" for e in errors[:100])]
    append_section(report, "Final validation", "\n".join(body))
    print("\n".join(body))

def main():
    if len(sys.argv) != 6 or sys.argv[1] not in {"probe", "finalize"}:
        raise SystemExit("Usage: validate_discovery_run.py <probe|finalize> <playlist> <report> <baseline> <iptv|international>")
    action, playlist, report, baseline, mode = sys.argv[1:]
    if mode not in {"iptv", "international"}:
        raise SystemExit("Mode must be iptv or international.")
    if action == "probe":
        probe_mode(playlist, report, baseline, mode)
    else:
        final_mode(playlist, report, baseline, mode)

if __name__ == "__main__":
    main()
