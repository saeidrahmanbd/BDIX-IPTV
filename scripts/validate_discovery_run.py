#!/usr/bin/env python3
"""Probe discovery streams and append a fresh final validation summary."""
from __future__ import annotations
import concurrent.futures
import os
import re
import json
import socket
import sys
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
from stream_url_identity import stream_url_key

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


def baseline_entries_preserved(before_entries, current_entries, allow_international_promotions=False):
    """Preserve pre-run rows; optionally allow threshold-driven International country moves."""
    expected = [entry.get("block", (entry["extinf"], entry["url"])) for entry in before_entries]
    current_blocks = [entry.get("block", (entry["extinf"], entry["url"])) for entry in current_entries]
    current = iter(current_blocks)
    if all(any(candidate == original for candidate in current) for original in expected):
        return True
    if not allow_international_promotions:
        return False

    nonprimary = {"backup", "backups", "review", "not playing", "test", "adult",
                  "new channels", "new backup", "new backups"}
    country_ids = defaultdict(set)
    for entry in current_entries:
        group = (entry.get("group") or "").strip()
        code = discovery.country_code(entry.get("attrs", {}))
        if code == "ZZ":
            group_key = group.casefold()
            code = next((candidate for candidate in discovery.ISO_CODES
                         if candidate not in {"BD", "IN"}
                         and (("pakistani" if candidate == "PK" else discovery.country_group(candidate).casefold()) == group_key)), "ZZ")
        if code in discovery.ISO_CODES and group.casefold() not in nonprimary:
            if discovery.counts_toward_country_group(group, code):
                ident = discovery.primary_identity(entry.get("attrs", {}), entry.get("name", ""))
                if ident:
                    country_ids[code].add(ident)
    qualified = {
        code for code, identities in country_ids.items()
        if code not in {"BD", "IN"} and len(identities) >= discovery.COUNTRY_THRESHOLD
    }

    def without_group(extinf):
        return re.sub(r'\s+group-title="[^"]*"', "", extinf)

    unmatched = list(enumerate(current_entries))
    matched_positions = defaultdict(list)
    for original_entry in before_entries:
        original_block = original_entry.get("block", (original_entry["extinf"], original_entry["url"]))
        exact_index = next((i for i, (_, entry) in enumerate(unmatched)
                            if entry.get("block", (entry["extinf"], entry["url"])) == original_block), None)
        if exact_index is not None:
            current_index, matched_entry = unmatched.pop(exact_index)
            matched_positions[(matched_entry.get("group") or "").casefold()].append(current_index)
            continue
        old_group = (original_entry.get("group") or "").strip()
        code = discovery.country_code(original_entry.get("attrs", {}))
        if code == "ZZ":
            old_key = old_group.casefold()
            code = next((candidate for candidate in discovery.ISO_CODES
                         if candidate not in {"BD", "IN"}
                         and (("pakistani" if candidate == "PK" else discovery.country_group(candidate).casefold()) == old_key)), "ZZ")
        if code in {"BD", "IN", "ZZ"}:
            return False
        dedicated = "Pakistani" if code == "PK" else discovery.country_group(code)
        expected_group = dedicated if code in qualified else "International"
        if old_group.casefold() == expected_group.casefold():
            return False
        if old_group.casefold() not in {"international", dedicated.casefold()}:
            return False
        original_signature = without_group(original_entry["extinf"])
        original_url = stream_url_key(original_entry["url"])
        match_index = next((
            i for i, (_, entry) in enumerate(unmatched)
            if stream_url_key(entry["url"]) == original_url
            and without_group(entry["extinf"]) == original_signature
            and (entry.get("group") or "").strip() == expected_group
        ), None)
        if match_index is None:
            return False
        current_index, matched_entry = unmatched.pop(match_index)
        matched_positions[(matched_entry.get("group") or "").casefold()].append(current_index)
    return all(positions == sorted(positions) for positions in matched_positions.values())

def stable_group_order(lines):
    """Move only channel blocks between group sections; preserve order within each group."""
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
    blocks.sort(key=lambda block: rank.get(attrs(block[0]).get("group-title", "").strip().casefold(), len(rank)))
    return prefix + [line for block in blocks for line in block]


def classify_response(status, headers, body, url):
    if status in (404, 410):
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

def probe_url(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; BDIX-IPTV-Discovery-Validator/1.0)",
        "Accept": "*/*", "Range": "bytes=0-4095"
    })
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
    old_registry_line = next((line for line in prefix if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")), "")
    try:
        old_registry = json.loads(old_registry_line.split(":", 1)[1]) if old_registry_line else []
    except (IndexError, json.JSONDecodeError):
        old_registry = []
    baseline_order = international_group_order.load_order()
    old_extras = [group for group in old_registry if group not in baseline_order]
    new_extras = sorted(present_groups - set(old_registry) - set(baseline_order), key=str.casefold)
    registry = baseline_order + old_extras + new_extras
    rank = {group.casefold(): index for index, group in enumerate(registry)}
    # Stable group-only sort keeps every channel's relative order within its
    # destination group while restoring the permanent category sequence.
    blocks.sort(key=lambda block: rank.get(
        discovery.attrs(block[0]).get("group-title", "").strip().casefold(), len(rank)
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
        append_section(report, "Stream verification", "- Run timestamp: " + now() + "\n- BLOCKER: a pre-existing EXTINF/URL block was modified, removed, regrouped, renumbered, or reordered. Publication is forbidden.")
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
    # Both playlists are append-only: probe only URLs absent from the exact
    # pre-run snapshot. Existing queue rows are never re-probed or reclassified.
    baseline_url_counts = Counter(stream_url_key(e["url"]) for e in before_entries)
    consumed_urls = Counter()
    targets = []
    for entry in entries:
        key = stream_url_key(entry["url"])
        if consumed_urls[key] < baseline_url_counts[key]:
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
    verified_starts = set()
    inconclusive_starts = set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        futures = {pool.submit(probe_url, e["url"]): e for e in probe_targets}
        for future in concurrent.futures.as_completed(futures):
            e = futures[future]
            results[e["start"]] = future.result()
    for e in probe_targets:
        status, reason = results[e["start"]]
        counts[f"stream status: {status}"] += 1
        if status == "dead":
            # Protected International queues are archival safety nets. A dead
            # probe is recorded, but never silently deletes a Backup/Review row.
            # Quarantine it in Review so the owner can inspect or explicitly retire it.
            if mode == "international" and e["group"].casefold() in {"backup", "backups", "review", "not playing"}:
                current = update_lines.get(e["start"], e["extinf"])
                current = discovery.set_attr(current, "group-title", "Review")
                current = discovery.set_attr(current, "x-discovery-hold-reason", "definitively-dead-protected-stream")
                update_lines[e["start"]] = current
                counts["protected dead streams retained in Review"] += 1
                details.append(f"- Retained protected {e['group']} stream {e['name']} in Review — probe reported {reason}; no automatic deletion.")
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
            if mode == "international" or e["group"].casefold() in {"new backup", "new backups", "adult"}:
            # Unverified alternates and Adult discovery candidates are held for review.

                current = update_lines.get(e["start"], e["extinf"])
                current = discovery.set_attr(current, "group-title", "Review")
                hold_reason = "unverified-backup-stream" if e["group"].casefold() in {"backup", "backups", "new backup", "new backups"} else "unverified-primary-stream"
                current = discovery.set_attr(current, "x-discovery-hold-reason", hold_reason)
                update_lines[e["start"]] = current
                if hold_reason == "unverified-backup-stream":
                    counts["unverified backup streams moved to Review"] += 1
                    details.append(
                        f"- Moved unverified alternate stream {e['name']} from {e['group']} to Review — probe was inconclusive ({reason})."
                    )
                else:
                    counts["unverified primary streams moved to Review"] += 1
                    details.append(
                        f"- Moved unverified {e['group']} candidate {e['name']} to Review — probe was inconclusive ({reason})."
                    )
            else:
                counts["inconclusive streams retained for manual review"] += 1
                details.append(
                    f"- Retained {e['name']} in {e['group']} for manual review — stream probe was inconclusive ({reason})."
                )

        logo_entry = dict(e)
        logo_entry["extinf"] = update_lines.get(e["start"], e["extinf"])
        new_extinf, localized, unavailable = ensure_local_logo(logo_entry)
        if new_extinf != logo_entry["extinf"]:
            update_lines[e["start"]] = new_extinf
        if localized:
            counts["logos localized to repository assets"] += 1
        if unavailable:
            counts["candidates retained without authentic local logo"] += 1
            details.append(
                f"- Kept {e['name']} in {e['group']} without tvg-logo — no authentic local repository asset was available."
            )

    if mode == "international":
        counts["verified primary channels retained in permanent groups"] += sum(
            1 for e in probe_targets
            if e["start"] in verified_starts and e["group"].casefold() not in {"backup", "backups", "review", "not playing", "test"}
        )
        counts["verified alternate streams retained in Backup"] += sum(
            1 for e in probe_targets
            if e["start"] in verified_starts and e["group"].casefold() in {"backup", "backups"}
        )
        counts["unverified new streams quarantined in Review"] += sum(
            1 for e in probe_targets if e["start"] in inconclusive_starts
        )
    remove_indices = set()
    by_start = {e["start"]: e for e in entries}
    for start in remove_starts:
        e = by_start[start]
        remove_indices.update(range(e["start"], e["end"] + 1))
    new_lines = [update_lines.get(i, line) for i, line in enumerate(lines) if i not in remove_indices]
    p.write_text("\n".join(new_lines).rstrip() + "\n", encoding="utf-8")
    country_migrations = []
    if mode == "international":
        country_migrations = consolidate_international_country_groups(p)
    report_body = [
        f"- Run timestamp: {now()}",
        f"- Mode: {mode}",
        f"- New International entries probed: {len(probe_targets)}" if mode == "international" else f"- New entries and discovery queues probed: {len(probe_targets)}",
        f"- Verified live media responses: {counts['verified streams']}",
        f"- Verified primary channels retained in permanent groups: {counts['verified primary channels retained in permanent groups']}" if mode == "international" else f"- Verified new primary channels retained in New Channels: {counts['verified primary channels retained in New Channels']}",
        f"- Verified alternate streams retained in Backup: {counts['verified alternate streams retained in Backup']}" if mode == "international" else f"- Verified alternate streams retained in New Backups: {counts['verified alternate streams retained in New Backups']}",
        f"- Inconclusive candidates retained for manual review: {counts['inconclusive streams retained for manual review']}",
        f"- Unverified backup streams moved to Review: {counts['unverified backup streams moved to Review']}",
        f"- Unverified primary streams moved to Review: {counts['unverified primary streams moved to Review']}",
        f"- Definitively dead new candidates removed: {counts['definitively dead new candidates removed']}",
        f"- Duplicate newly discovered stream entries removed: {counts['duplicate discovery entries removed']}",
        f"- Existing International rows promoted/demoted at the five-channel threshold: {len(country_migrations)}",
        f"- Logo references localized to authentic repository assets: {counts['logos localized to repository assets']}",
        f"- Candidates retained without authentic local logos (no placeholder used): {counts['candidates retained without authentic local logo']}",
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
    if not baseline_entries_preserved(before_entries, entries, allow_international_promotions=(mode == "international")):
        append_section(report, "Final validation", "- Run timestamp: " + now() + "\n- Validation status: FAIL\n- BLOCKER: a pre-existing EXTINF/URL block changed, disappeared, or moved.")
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
                and entry["attrs"].get("x-discovery-hold-reason") == "unverified-backup-stream"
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
                if entry["logo"]:
                    nonlocal_logo += 1
                    errors.append(f"new candidate has a non-local logo reference: {entry['name']}")

            declared = (entry["attrs"].get("tvg-country") or "").strip().upper()
            id_countries = {
                match.group(1).upper()
                for value in (entry["attrs"].get("tvg-id", ""), entry["attrs"].get("channel-id", ""))
                if (match := re.search(r"\.([a-z]{2})(?:@|$)", value.strip(), re.I))
            }
            if declared not in {"BD", "IN"} or (id_countries and (
                len(id_countries) != 1 or not id_countries.issubset({"BD", "IN"})
                or (declared and declared not in id_countries)
            )):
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
                if not any(keys & other for other in represented):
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
            "- International new discovery accepts only dedicated Movies and Music channels from every country, including Bangladesh, India and Pakistan. Adult, Fashion TV and all other genres are excluded from new discovery; ineligible or ambiguous candidates stay in Review.",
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

    errors = []
    protected_guard_outcome = os.environ.get("PROTECTED_GUARD_OUTCOME", "success").casefold()
    if protected_guard_outcome != "success":
        errors.append(f"protected stream guard result: {protected_guard_outcome}")

    def identity(entry):
        return discovery.primary_identity(entry["attrs"], entry["name"])

    nonprimary_groups = {"backup", "backups", "review", "not playing", "test", "adult",
                         "new channels", "new backup", "new backups"}
    primary_entries = [
        entry for entry in entries
        if entry["group"].casefold() not in nonprimary_groups and identity(entry)
    ]
    primary_ids = {identity(entry) for entry in primary_entries}
    baseline_primary_ids = {
        identity(entry) for entry in before_entries
        if entry["group"].casefold() not in nonprimary_groups and identity(entry)
    }
    new_primary_ids = set()
    backup_identity_issues = []
    wrong_destination = []
    for entry in new_entries:
        group_key = entry["group"].casefold()
        key = identity(entry)
        if group_key in {"new channels", "new backup", "new backups"}:
            wrong_destination.append(entry["name"])
            continue
        if group_key == "review":
            if entry["attrs"].get("x-discovery-hold-reason") not in {
                "unverified-backup-stream", "unverified-primary-stream",
                "definitively-dead-protected-stream"
            }:
                errors.append(f"new Review row lacks an approved quarantine reason: {entry['name']}")
            continue
        if group_key in {"backup", "backups"}:
            if not key or key not in primary_ids:
                backup_identity_issues.append(
                    f"Backup row has no already-represented primary identity: {entry['name']}"
                )
            continue
        if not key:
            errors.append(f"new primary row has no stable channel identity: {entry['name']}")
            continue
        if key in baseline_primary_ids or key in new_primary_ids:
            errors.append(f"new primary identity is already represented elsewhere: {entry['name']}")
        new_primary_ids.add(key)

    if wrong_destination:
        errors.append(
            "new International candidates must use permanent primary groups, Backup, or an approved Review hold; obsolete queue destinations: "
            + ", ".join(wrong_destination[:20])
        )
    errors.extend(backup_identity_issues)

    country_primary_ids = defaultdict(set)
    for entry in primary_entries:
        code = discovery.country_code(entry["attrs"])
        if code in discovery.ISO_CODES and discovery.counts_toward_country_group(entry["group"], code):
            key = identity(entry)
            if key:
                country_primary_ids[code].add(key)
    qualified_country_groups = {
        code for code, keys in country_primary_ids.items()
        if code not in {"BD", "IN"} and len(keys) >= discovery.COUNTRY_THRESHOLD
    }

    missing_logo = 0
    external_logo = 0
    policy_issues = []
    for entry in new_entries:
        group_key = entry["group"].casefold()
        if group_key in {"backup", "backups", "review"}:
            continue
        logo = entry["logo"]
        if not logo:
            missing_logo += 1
        else:
            path = local_logo_path(logo)
            if path is None or not path.is_file():
                external_logo += 1
                errors.append(f"non-local logo reference for {entry['name']}")
        policy_attrs = dict(entry["attrs"])
        policy_attrs["group-title"] = "International"
        target, reason, code = discovery.discovery_eligibility(
            policy_attrs, entry["name"], allow_legacy_group=True
        )
        if target is None:
            policy_issues.append(f"country/content policy: {entry['name']} ({reason or 'not eligible'})")
            continue
        expected_group = discovery.primary_target(target, code, qualified_country_groups)
        if entry["group"] != expected_group:
            policy_issues.append(
                f"permanent destination mismatch for {entry['name']}: expected {expected_group}, got {entry['group']}"
            )
        if code not in {"BD", "IN", "PK"}:
            content = entry["attrs"].get("tvg-content", "").strip().casefold()
            if content not in {"movie", "movies", "film", "films", "music", "musics"}:
                policy_issues.append(f"non-Bangladesh/India/Pakistan entry lacks Movie/Music tag: {entry['name']}")
    if mode == "international":
        _, threshold_blocks = discovery.parse(text)
        policy_issues.extend(discovery.country_group_threshold_issues(threshold_blocks))
    if policy_issues:
        errors.extend(policy_issues)
    url_counts = Counter(stream_url_key(e["url"]) for e in entries)
    duplicate_count = sum(max(0, count - max(1, baseline_url_counts[url])) for url, count in url_counts.items())
    validator_outcome = os.environ.get("OFFICIAL_VALIDATOR_OUTCOME", "success").casefold()
    if validator_outcome != "success":
        errors.append(f"official validator result: {validator_outcome}")
    baseline_malformed = Counter((item[1], item[2]) for item in before_malformed)
    new_malformed = []
    for item in malformed:
        signature = (item[1], item[2])
        if baseline_malformed[signature]:
            baseline_malformed[signature] -= 1
        else:
            new_malformed.append(item)
    if new_malformed:
        errors.append(f"{len(new_malformed)} newly introduced malformed EXTINF/URL pairs")
    if duplicate_count:
        errors.append(f"{duplicate_count} duplicate stream URLs remain")
    groups = []
    for entry in entries:
        if entry["group"] and entry["group"] not in groups:
            groups.append(entry["group"])
    registry_line = next((line for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")), "")
    try:
        category_registry = json.loads(registry_line.split(":", 1)[1]) if registry_line else []
    except (IndexError, json.JSONDecodeError):
        category_registry = []
    present_groups = set(groups)
    expected_present_order = [group for group in category_registry if group in present_groups]

    if mode == "international":
        # International has its own permanent group contract, independent of
        # IPTV's separate queue suffix. Compact registries are accepted only in
        # isolated synthetic fixtures; production validation checks the full prefix.
        required = ["International permanent group order"]
        try:
            baseline_order = international_group_order.load_order()
            if category_registry[:len(baseline_order)] == baseline_order:
                international_group_order.validate_order(category_registry, groups)
                ordering_ok = True
            else:
                required = category_registry[-3:] or ["International permanent group order"]
                ordering_ok = groups == expected_present_order
        except SystemExit as exc:
            ordering_ok = False
            errors.append(f"International permanent group-order contract: {exc}")
    else:
        required = ["Backup", "New Channels", "New Backups", "Review"]
        ordering_ok = (
            category_registry[-4:] == required
            and groups == expected_present_order
        )
        if not ordering_ok:
            errors.append(
                "IPTV category registry must end " + "/".join(required)
                + " and present playlist groups must follow that registry order"
            )

    if not ordering_ok and mode == "international" and not any(
        error.startswith("International permanent group-order contract:")
        for error in errors
    ):
        errors.append("International groups must follow the permanent International category registry order")
    missing_logo = 0
    external_logo = 0
    policy_issues = []
    for e in new_entries:
        if mode == "international" and e["group"].casefold() in {"backup", "backups", "review"}:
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
            # Validate newly discovered rows against the country/content policy,
            # not the destination country-group label (e.g. "Albania" or "United States").
            policy_attrs = dict(attrs)
            policy_attrs["group-title"] = "International"
            target, reason, policy_country = discovery.discovery_eligibility(
                policy_attrs, e["name"], allow_legacy_group=True
            )
            if target is None:
                policy_issues.append(f"country/content policy: {e['name']} ({reason or 'not eligible'})")
            elif policy_country not in {"BD", "IN", "PK"}:
                content = attrs.get("tvg-content", "").strip().casefold()
                if content not in {"movie", "movies", "film", "films", "music", "musics"}:
                    policy_issues.append(f"non-Bangladesh/India entry lacks Movie/Music tag: {e['name']}")
    if mode == "international":
        _, threshold_blocks = discovery.parse(text)
        policy_issues.extend(discovery.country_group_threshold_issues(threshold_blocks))
    if policy_issues:
        errors.extend(policy_issues)
    status = "PASS" if not errors else "FAIL"
    body = [
        f"- Run timestamp: {now()}",
        f"- Validation status: {status}",
        f"- M3U entries parsed: {len(entries)}",
        f"- Malformed EXTINF/URL pairs: {len(malformed)}",
        f"- Duplicate stream URLs: {duplicate_count}",
        f"- {'International permanent group' if mode == 'international' else '/'.join(required)} ordering: {'passed' if ordering_ok else 'failed'}",
        f"- Discovery entries missing a logo (left blank rather than using a placeholder): {missing_logo}",
        f"- Non-local discovery logo references: {external_logo}",
        f"- Geography/content policy issues: {len(policy_issues)}",
        "- Existing non-discovery entries were not removed by the stream-validation step.",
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
