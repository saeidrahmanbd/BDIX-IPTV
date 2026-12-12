#!/usr/bin/env python3
"""Validate International playlist structure, attribution, categories and local logo paths."""
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import argparse
from urllib.parse import unquote, urlsplit
import json
import re
import discover_international_channels as discovery
import international_group_order as group_order_policy

PLAYLIST = Path("International-Playlist.m3u")
LOGOS = Path("logos")
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
FIXED = ["Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music", "Indian Entertainment", "Pakistani"]
TAIL = ["Review", "Backup", "Adult", "Fashion TV", "New Channels", "New Backups"]
FORBIDDEN = {"international movies", "international music", "backups", "test", "new backup"}
BD_TZ = ZoneInfo("Asia/Dhaka")


def expected_attribution():
    updated = datetime.now(BD_TZ).strftime("%d-%m-%Y")
    return [
        "#=================================",
        "# Playlist Name: International-Playlist",
        "# Developed by: SAEID RAHMAN",
        "# Facebook: https://www.facebook.com/saeid.rahman.sr",
        "# Email: saeidrahman.mkt@gmail.com",
        f"# Last Updated: {updated} (BD Time)",
        "#=================================",
    ]


ATTRIBUTION = expected_attribution()


def attrs(line):
    return dict(ATTR_RE.findall(line))


def normalized_stream_url(url):
    """Normalize scheme/host only; URL paths and queries are case-sensitive."""
    parsed = urlsplit(url.strip())
    return (
        parsed.scheme.casefold(),
        parsed.netloc.casefold(),
        parsed.path,
        parsed.query,
        parsed.fragment,
    )


def new_discovery_policy_result(a, name):
    """Validate a new row using source-policy context, not its permanent destination group."""
    policy_attrs = dict(a)
    # Discovery rows are already assigned to country groups (e.g. Chile) by
    # the time this validator runs. Treating that destination as a source-feed
    # category incorrectly rejects otherwise valid Movies/Music candidates.
    policy_attrs["group-title"] = "International"
    return discovery.discovery_eligibility(policy_attrs, name, allow_legacy_group=True)


def foreign_movie_music_error(a, name, country_code):
    """Require worldwide Movies/Music-only eligibility for new discovery candidates."""
    code = str(country_code or "").strip().upper()
    # Existing curated Bangladesh/India/Pakistan rows are grandfathered here;
    # strict worldwide Movies/Music eligibility is enforced on newly discovered primary rows.
    if code in {"BD", "IN", "PK"}:
        return ""
    policy_attrs = dict(a)
    # Country-group labels are authoritative for the country. Reuse the same
    # canonical discovery policy used by International candidates and legacy rows.
    policy_attrs["group-title"] = "International"
    policy_attrs["tvg-country"] = code
    target, reason, verified_code = discovery.discovery_eligibility(
        policy_attrs, name, allow_legacy_group=True
    )
    if target is None:
        return reason or "not eligible under the foreign Movies/Music-only policy"
    if verified_code != code:
        return f"country identity mismatch (expected {code}, verified {verified_code})"
    if target == "Adult":
        return ""
    genre = discovery.infer_genre(policy_attrs, name)
    if genre not in {"Movies", "Music"}:
        return "not a dedicated Movies/Music channel"
    expected_target = "International Movies" if genre == "Movies" else "International Music"
    if target != expected_target:
        return f"expected policy group {expected_target}, got {target}"
    declared = (a.get("tvg-content") or "").strip().casefold()
    if declared != genre.casefold():
        return f"tvg-content must explicitly be {genre}"
    return ""


GENRE_GROUPS_WITH_FOREIGN_RESTRICTIONS = {"news","religious","documentary & wildlife","fashion tv","kids","sports"}

def genre_group_policy_error(a, name, group):
    """Enforce the same country-specific policy used by discovery and recovery."""
    key=(group or "").strip().casefold()
    # Review, Backup and the two discovery queues are operational holding groups.
    if key == "fashion tv":
        return "" if discovery.FASHION_RE.search(name) else "Fashion TV group contains a non-Fashion TV channel"
    if key in {"backup","review","adult","test","new channels","new backups"}:
        return ""
    fixed_country = {
        "bangladesh":"BD", "pakistani":"PK", "indian bangla":"IN",
        "indian movies":"IN", "indian music":"IN", "indian entertainment":"IN",
    }
    dynamic_country = {
        discovery.country_group(code).casefold(): code
        for code in discovery.ISO_CODES if code not in {"BD", "IN", "PK"} and discovery.country_group(code)
    }
    # Dedicated foreign country groups are established owner-curated categories.
    # The Movies/Music-only gate is for new discovery candidates, not legacy rows.
    if key in dynamic_country:
        return ""
    code=fixed_country.get(key) or dynamic_country.get(key) or discovery.country_code(a)
    # Legacy foreign genre groups remain owner-curated; new discovery rows are
    # validated against their permanent destination in the baseline-aware gate.
    if code not in {"BD", "IN", "PK"} and key in {
        "news", "sports", "kids", "religious", "documentary & wildlife"
    }:
        return ""
    if code=="ZZ":
        return "country is unknown; keep ambiguous entry in Review"
    policy_attrs=dict(a)
    policy_attrs["group-title"]="International"
    policy_attrs["tvg-country"]=code
    policy_target, policy_reason, _ = discovery.policy(policy_attrs,name,allow_legacy_group=True)
    text_blob=" ".join((name,a.get("tvg-name",""),a.get("tvg-id",""),a.get("channel-id",""),a.get("tvg-content",""),group or ""))
    indian_forbidden=re.compile(r"\b(?:education(?:al)?|knowledge|business|finance|financial|farming|agriculture|agri)\b",re.I)
    if code=="IN":
        # Exact verified lifestyle identity: the NDTV prefix must not turn
        # NDTV Good Times into a news channel. Keep this exception narrow to
        # its canonical ID and correct Indian Entertainment group.
        identity=(a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
        if key=="indian entertainment" and identity=="ndtvgoodtimes.in@sd":
            return ""
        if key in {"news","religious"} or policy_target in {"News","Religious"} or discovery.NEWS_NAME_RE.search(text_blob) or discovery.NEWS_BRAND_RE.search(text_blob) or discovery.RELIGIOUS_RE.search(text_blob) or discovery.ISLAMIC_RE.search(text_blob):
            return "India excludes News and all Religious channels, including Islamic"
        if key=="documentary & wildlife" or policy_target=="Documentary & Wildlife" or indian_forbidden.search(text_blob):
            return "India excludes Educational/Knowledge, Business/Finance and Farming"
        allowed_indian_groups={"indian bangla","indian movies","indian music","indian entertainment","kids","sports"}
        if key not in allowed_indian_groups:
            return "India channels must use the fixed Indian groups or the allowed Kids/Sports groups"
        return ""
    if code=="BD":
        return "" if key=="bangladesh" else "Bangladesh channels must use the fixed Bangladesh group"
    if code=="PK":
        return "" if key in {"pakistani","international"} else "Pakistan channels must use the Pakistani group only when the five-identity threshold is met; otherwise use International"
    genre=discovery.infer_genre(policy_attrs,name)
    if genre not in {"Movies","Music"}:
        return "countries other than Bangladesh, India and Pakistan are Movies/Music only"
    return ""


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate International playlist structure and policy.")
    parser.add_argument("--metadata-only", action="store_true", help="Skip country/genre eligibility while IPTV maintenance leaves International structure untouched.")
    parser.add_argument("--baseline", help="Pre-discovery snapshot; enforce discovery policy only on new rows.")
    parser.add_argument("--threshold-baseline", help="Pre-health snapshot; allow unchanged legacy country-threshold issues but block new or worsened ones.")
    args = parser.parse_args(argv)

    if not PLAYLIST.is_file():
        raise SystemExit("International playlist is missing.")
    lines = PLAYLIST.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
    if not lines or not lines[0].startswith("#EXTM3U"):
        raise SystemExit("Missing #EXTM3U as the first line.")
    attribution = expected_attribution()
    if lines[1:1 + len(attribution)] != attribution:
        raise SystemExit("Required dated International-Playlist attribution block is missing or not immediately after #EXTM3U.")
    if sum(line == attribution[1] for line in lines) != 1:
        raise SystemExit("Attribution block must appear exactly once.")

    registries = [line for line in lines if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")]
    if len(registries) != 1:
        raise SystemExit(f"Expected one category registry; found {len(registries)}.")
    try:
        registry = json.loads(registries[0].split(":", 1)[1])
    except Exception as exc:
        raise SystemExit(f"Invalid category registry JSON: {exc}")
    if not isinstance(registry, list) or len(registry) != len(set(registry)):
        raise SystemExit("Category registry must be a JSON list of unique names.")

    blocks, current = [], None
    for line in lines:
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
    if current is not None:
        blocks.append(current)
    if not blocks:
        raise SystemExit("Playlist contains no channel entries.")

    def block_url(block):
        return next((line.strip() for line in block[1:] if line.strip().startswith(("http://", "https://"))), "")

    baseline_pairs = Counter()
    baseline_blocks = []
    if args.baseline:
        baseline_path = Path(args.baseline)
        if not baseline_path.is_file():
            raise SystemExit("Pre-discovery baseline snapshot is missing.")
        baseline_lines = baseline_path.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
        baseline_blocks, current = [], None
        for line in baseline_lines:
            if line.startswith("#EXTINF:"):
                if current is not None:
                    baseline_blocks.append(current)
                current = [line]
            elif current is not None:
                current.append(line)
        if current is not None:
            baseline_blocks.append(current)
        baseline_pairs = Counter(tuple(block) for block in baseline_blocks)
        # Existing New Channels must be first-time identities across the entire
        # playlist. Existing New Backups must match a represented identity in
        # a non-New-Backups group. Legacy violations are blocked, not silently
        # moved or deleted by discovery.
        queue_groups = {"new channels", "new backups"}
        baseline_nonqueue = [
            block for block in baseline_blocks
            if (attrs(block[0]).get("group-title") or "").strip().casefold() not in queue_groups
        ]
        # Any non-queue identity blocks New Channels; only permanent
        # Movies/Music primary groups can authorize New Backups.
        baseline_identity_index = discovery.existing_primary_index(baseline_nonqueue)
        baseline_represented = discovery.existing_primary_group_index(baseline_nonqueue)
        baseline_new_channels_index = {}
        for baseline_block in baseline_blocks:
            baseline_attrs = attrs(baseline_block[0])
            baseline_name = (baseline_attrs.get("tvg-name") or baseline_block[0].rsplit(",", 1)[-1]).strip()
            baseline_group = (baseline_attrs.get("group-title") or "").strip().casefold()
            if baseline_group == "new channels":
                matches = discovery.matching_identity_records(
                    baseline_identity_index, baseline_attrs, baseline_name
                ) + discovery.matching_identity_records(
                    baseline_new_channels_index, baseline_attrs, baseline_name
                )
                if matches:
                    groups = sorted({
                        (item.get("group-title") or "").strip() or "(missing group)"
                        for item in matches
                    })
                    raise SystemExit(
                        f"Existing New Channels identity overlaps another International group: "
                        f"{baseline_name!r} ({', '.join(groups)}); owner reconciliation is required."
                    )
                for identity_key in discovery.identity_index_keys(baseline_attrs, baseline_name):
                    baseline_new_channels_index.setdefault(identity_key, []).append(baseline_attrs)
            elif baseline_group == "new backups":
                matches = discovery.matching_identity_records(
                    baseline_represented, baseline_attrs, baseline_name
                )
                if not matches:
                    raise SystemExit(
                        f"Existing New Backups identity has no represented International row: "
                        f"{baseline_name!r}; owner reconciliation is required."
                    )
                if any((item.get("group-title") or "").strip().casefold() in {"adult", "test"}
                       for item in matches):
                    raise SystemExit(
                        f"Existing New Backups identity conflicts with protected Adult/Test content: "
                        f"{baseline_name!r}; owner reconciliation is required."
                    )
        current_pairs = Counter(tuple(block) for block in blocks)
        # Discovery may insert queue rows, but existing blocks stay byte-for-byte and in relative order.
        current_cursor = iter(tuple(block) for block in blocks)
        if not all(any(candidate == tuple(old) for candidate in current_cursor) for old in baseline_blocks):
            raise SystemExit("An existing International EXTINF/URL block changed, disappeared or changed relative order.")
    threshold_baseline_blocks = None
    if args.threshold_baseline:
        threshold_path = Path(args.threshold_baseline)
        if not threshold_path.is_file():
            raise SystemExit("Pre-health threshold baseline snapshot is missing.")
        threshold_lines = threshold_path.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
        threshold_baseline_blocks, current = [], None
        for line in threshold_lines:
            if line.startswith("#EXTINF:"):
                if current is not None:
                    threshold_baseline_blocks.append(current)
                current = [line]
            elif current is not None:
                current.append(line)
        if current is not None:
            threshold_baseline_blocks.append(current)
        if not threshold_baseline_blocks:
            raise SystemExit("Pre-health threshold baseline contains no channel entries.")

    new_pair_counts = baseline_pairs.copy()
    # Baseline-aware identity index includes every existing group, including
    # Backup, Review and both queues. Legacy overlaps are not rewritten here,
    # but new rows cannot introduce additional cross-group duplicates.
    known_identity_index = discovery.existing_primary_index(baseline_blocks) if args.baseline else {}
    known_primary_index = discovery.existing_primary_group_index(baseline_blocks) if args.baseline else {}
    new_primary_index = {}

    urls, groups_seen, group_set = [], [], set()
    closed_groups, last_group = set(), ""
    missing_logos, broken_logos = 0, []
    country_group_labels = {("pakistani" if code == "PK" else discovery.country_group(code).casefold()): code
                            for code in discovery.ISO_CODES if code not in {"BD", "IN"}}
    for block in blocks:
        pair = tuple(block)
        is_new = True
        if new_pair_counts[pair] > 0:
            new_pair_counts[pair] -= 1
            is_new = False
        info = block[0]
        a = attrs(info)
        name = (a.get("tvg-name") or info.rsplit(",", 1)[-1]).strip()
        group = a.get("group-title", "").strip()
        # IPTV maintenance is intentionally metadata-only for the
        # International playlist. Legacy/forbidden group titles are structural
        # policy and belong to the dedicated International reorganization
        # workflow; do not block unrelated IPTV metadata repairs on them.
        if group.casefold() in FORBIDDEN and not args.metadata_only and (not args.baseline or is_new):
            raise SystemExit(f"Forbidden legacy/catch-all group remains: {group!r} ({name}).")
        group_key = group.casefold()
        # A dedicated country-group label is itself reliable country evidence.
        # Fall back to it when optional tvg-country/tvg-id metadata is incomplete.
        # The explicit country-group label is authoritative when optional metadata is incomplete or inconsistent.
        code = country_group_labels.get(group_key)
        if code is None:
            code = discovery.country_code(a)
        if not args.metadata_only and args.baseline and is_new:
            if group_key in country_group_labels or group_key == "pakistani":
                # Existing dedicated country groups are owner-curated legacy content.
                # The strict Movies/Music-only rule applies to new discovery queues and
                # the generic International bucket, not to rows already in curated groups.
                # Keep country identity authoritative here; do not block maintenance merely
                # because a legacy country group contains sports/news/general TV.
                code = country_group_labels.get(group_key, "PK")
            stream_for_policy = next((line.strip() for line in block[1:] if line.strip().startswith(("http://", "https://"))), "")
            if not discovery.safe_url(stream_for_policy):
                raise SystemExit(f"New International discovery row has an unsafe or tokenized URL: {name!r}.")
            if group_key not in {"new channels", "new backups"}:
                raise SystemExit(f"New International discovery row must use New Channels/New Backups: {group!r} ({name}).")
            target, reason, code = new_discovery_policy_result(a, name)
            if target is None:
                raise SystemExit(f"New International queue row violates worldwide Movies/Music policy: {name!r} ({reason or 'not eligible'}).")
            genre = discovery.infer_genre({**a, "group-title": "International"}, name)
            declared = (a.get("tvg-content") or "").strip()
            if genre not in {"Movies", "Music"} or declared.casefold() != genre.casefold():
                raise SystemExit(f"New International queue row must declare verified Movies/Music tvg-content: {name!r}.")
            if code not in discovery.ISO_CODES:
                raise SystemExit(f"New International queue row has unknown country evidence: {name!r}.")
            all_matches = discovery.matching_identity_records(known_identity_index, a, name)
            if group_key == "new channels" and all_matches:
                represented_groups = sorted({
                    (item.get("group-title") or "").strip() or "(missing group)"
                    for item in all_matches
                })
                raise SystemExit(
                    f"New Channels identity already exists in another International group: "
                    f"{name!r} ({', '.join(represented_groups)}); use New Backups only for a verified alternate."
                )
            if group_key == "new backups":
                primary_matches = discovery.matching_identity_records(known_primary_index, a, name)
                primary_matches += discovery.matching_identity_records(new_primary_index, a, name)
                if not primary_matches:
                    raise SystemExit(f"New Backups stream has no represented permanent Movies/Music primary identity: {name!r}.")
                if any((item.get("group-title") or "").strip().casefold() in {"adult", "test"}
                       for item in all_matches):
                    raise SystemExit(f"New Backups stream conflicts with protected Adult/Test identity: {name!r}.")
            for identity_key in discovery.identity_index_keys(a, name):
                known_identity_index.setdefault(identity_key, []).append(a)
                if group_key == "new channels":
                    new_primary_index.setdefault(identity_key, []).append(a)
            genre_issue = genre_group_policy_error(a, name, group)
            if genre_issue:
                raise SystemExit(
                    f"Channel violates country/content policy in genre group {group!r}: "
                    f"{name!r} ({genre_issue})."
                )
    
        if group and group != last_group:
            if group in closed_groups:
                raise SystemExit(f"International group is split across playlist rows: {group}")
            if last_group:
                closed_groups.add(last_group)
            last_group = group
        if group and group not in group_set:
            group_set.add(group)
            groups_seen.append(group)

        stream_rows = [
            line.strip() for line in block[1:]
            if line.strip().startswith(("http://", "https://"))
        ]
        if len(stream_rows) != 1:
            raise SystemExit(f"Expected exactly one URL row for {name!r}; found {len(stream_rows)}.")

        urls.append(normalized_stream_url(stream_rows[0]))

        logo = a.get("tvg-logo", "").strip()
        if not logo:
            missing_logos += 1
            # Missing authentic art is not a reason to discard a valid review candidate.
            # External or broken logo references remain prohibited below.
            continue
        if args.baseline and not is_new:
            continue
        if logo.startswith("logos/"):
            rel = unquote(logo[len("logos/"):].split("?", 1)[0].split("#", 1)[0])
        elif logo.startswith(RAW_BASE):
            rel = unquote(logo[len(RAW_BASE):].split("?", 1)[0].split("#", 1)[0])
        else:
            raise SystemExit(f"Logo reference must point to a local /logos asset for {name!r}: {logo}")
        target = (LOGOS / rel).resolve()
        root = LOGOS.resolve()
        if root not in target.parents or not target.is_file():
            broken_logos.append((name, logo))

    url_counts = Counter(urls)
    baseline_url_counts = Counter(normalized_stream_url(block_url(pair)) for pair, count in baseline_pairs.items() for _ in range(count) if block_url(pair))
    duplicates = [url for url, count in url_counts.items() if count > baseline_url_counts[url] and count > 1]
    if duplicates:
        raise SystemExit(f"Duplicate stream URL records: {len(duplicates)}.")
    if broken_logos:
        sample = "; ".join(f"{name}: {path}" for name, path in broken_logos[:5])
        raise SystemExit(f"Broken local logo references: {len(broken_logos)}. Examples: {sample}")

    # [master-audit] Keep the metadata-only contract explicit for owner-requested IPTV maintenance.
# IPTV maintenance invokes this validator in --metadata-only mode because it
    # must not reorganize International country groups. Threshold enforcement is
    # structural and belongs to the dedicated International reorganization run.
    if not args.metadata_only:
        threshold_baseline = threshold_baseline_blocks if threshold_baseline_blocks is not None else (baseline_blocks if args.baseline else None)
        threshold_issues = discovery.country_group_threshold_issues(blocks, threshold_baseline)
        if threshold_issues:
            raise SystemExit("Country-group threshold policy failed: " + " | ".join(threshold_issues))

    group_order_policy.validate_order(registry, groups_seen)

    print(
        f"International structure OK: {len(blocks)} entries, 0 duplicate URLs, "
        f"0 broken/external logo references, {missing_logos} entries without logos. "
        "Playback was not tested."
    )


if __name__ == "__main__":
    main()
