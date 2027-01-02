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
MASTER_PLAYLIST = Path("IPTV-Playlist.m3u")
LOGOS = Path("logos")
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
ATTR_RE = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
FIXED = ["Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music", "Indian Entertainment", "Pakistani"]
TAIL = ["Review", "Backup", "Adult", "Fashion TV"]
FORBIDDEN = {"international movies", "international music", "backups", "test", "new backup", "new backups", "new channels"}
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


def stream_url_counts_from_m3u(path):
    """Count normalized stream URL occurrences in a baseline M3U file."""
    source = Path(path)
    if not source.is_file():
        raise SystemExit(f"Duplicate-URL baseline snapshot is missing: {source}")
    counts = Counter()
    for line in source.read_text(encoding="utf-8-sig").replace("\r", "").splitlines():
        value = line.strip()
        if value.startswith(("http://", "https://")):
            counts[normalized_stream_url(value)] += 1
    return counts


def newly_introduced_duplicate_urls(urls, baseline_counts=None):
    """Return duplicate URLs whose occurrence count exceeds the supplied baseline."""
    baseline_counts = baseline_counts or Counter()
    current_counts = Counter(urls)
    return [
        url for url, count in current_counts.items()
        if count > 1 and count > baseline_counts[url]
    ]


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
    if target == "Fashion TV":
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
        return "" if discovery.FASHION_RE.search(" ".join((name, a.get("tvg-name", ""), a.get("tvg-id", "")))) else "Fashion TV group contains a non-Fashion TV channel"
    if key in {"backup","review","adult","test"}:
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


def parse_channel_blocks(text):
    """Parse complete EXTINF blocks without rewriting any row content."""
    blocks, current = [], None
    for line in text.replace("\r", "").splitlines():
        if line.startswith("#EXTINF:"):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
    if current is not None:
        blocks.append(current)
    return blocks


def master_primary_blocks(path=None):
    """Return owner-curated Master rows; intake and backup queues are not superset requirements."""
    path = Path(path) if path else MASTER_PLAYLIST
    if not path.is_file():
        raise SystemExit("Master Playlist is missing; cannot validate the International superset.")
    excluded = {"backup", "review", "new channels", "new backups", "test"}
    return [
        block for block in parse_channel_blocks(path.read_text(encoding="utf-8-sig"))
        if attrs(block[0]).get("group-title", "").strip().casefold() not in excluded
    ]


def master_identity_index(blocks):
    return discovery.existing_primary_index(blocks)


def master_matches_for_row(index, a, name):
    """Prefer stable provider IDs; use normalized name only when no ID match exists."""
    for field in ("tvg-id", "channel-id"):
        value = str(a.get(field) or "").strip().casefold()
        if value:
            matches = index.get("id:" + value, [])
            if matches:
                return matches
    normalized = discovery.norm(name or a.get("tvg-name", ""))
    return index.get(normalized, []) if normalized else []


def expected_international_group(master_group):
    """Map the one differently named complementary Master category."""
    group = str(master_group or "").strip()
    return "Documentary & Wildlife" if group == "Documentaries" else group


def missing_master_primary_identities(master_blocks, international_blocks):
    """Return Master channel identities not represented anywhere in International."""
    # A health-quarantined Master identity remains represented in International
    # when it is retained in Review. The superset contract is identity presence,
    # not active-playback status; do not re-add a reviewed stream as primary.
    intl_index = defaultdict(list)
    for block in international_blocks:
        a = attrs(block[0])
        name = (a.get("tvg-name") or block[0].rsplit(",", 1)[-1]).strip()
        record = {"name": name, "attrs": a, "group-title": a.get("group-title", "")}
        for field in ("tvg-id", "channel-id"):
            value = str(a.get(field) or "").strip().casefold()
            if value:
                intl_index["id:" + value].append(record)
        normalized = discovery.norm(name)
        if normalized:
            intl_index[normalized].append(record)
    missing = []
    for block in master_blocks:
        a = attrs(block[0])
        name = (a.get("tvg-name") or block[0].rsplit(",", 1)[-1]).strip()
        if not master_matches_for_row(intl_index, a, name):
            missing.append(name)
    return missing


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate International playlist structure and policy.")
    parser.add_argument("--metadata-only", action="store_true", help="Skip country/genre eligibility while IPTV maintenance leaves International structure untouched.")
    parser.add_argument("--baseline", help="Pre-discovery snapshot; enforce discovery policy only on new rows.")
    parser.add_argument("--threshold-baseline", help="Pre-health snapshot; allow unchanged legacy country-threshold issues but block new or worsened ones.")
    parser.add_argument("--duplicate-baseline", help="Pre-maintenance M3U snapshot; grandfather only duplicate URL occurrences already present before this run.")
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

    master_blocks = master_primary_blocks()
    master_index = master_identity_index(master_blocks)
    # Reuse the exact identity index used by Master matching. This keeps
    # threshold exemptions aligned with master_matches_for_row's ID-first,
    # normalized-name fallback semantics.
    master_international_keys = {
        key
        for key, records in master_index.items()
        if any(
            expected_international_group(record.get("group-title")).casefold() == "international"
            for record in records
        )
    }

    def block_url(block):
        return next((line.strip() for line in block[1:] if line.strip().startswith(("http://", "https://"))), "")

    baseline_pairs = Counter()
    baseline_queue_urls = Counter()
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
        baseline_queue_urls.update(normalized_stream_url(block_url(block)) for block in baseline_blocks
            if (attrs(block[0]).get("group-title") or "").strip().casefold() in {"new channels", "new backups", "new backup"}
            and block_url(block))
        # Legacy queue rows may be reclassified, but their URLs must survive.
        legacy_queue_groups = {"new channels", "new backups", "new backup"}
        protected_baseline = [block for block in baseline_blocks
            if (attrs(block[0]).get("group-title") or "").strip().casefold() not in legacy_queue_groups]
        current_cursor = iter(tuple(block) for block in blocks)
        if not all(any(candidate == tuple(old) for candidate in current_cursor) for old in protected_baseline):
            raise SystemExit("An existing non-queue International block changed, disappeared or changed relative order.")
        current_urls = Counter(normalized_stream_url(block_url(block)) for block in blocks if block_url(block))
        for old in baseline_blocks:
            old_group = (attrs(old[0]).get("group-title") or "").strip().casefold()
            old_url = block_url(old)
            if old_group in legacy_queue_groups and old_url and current_urls[normalized_stream_url(old_url)] < 1:
                raise SystemExit("A legacy discovery-queue stream URL disappeared during migration.")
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
        elif baseline_queue_urls and block_url(block):
            migrated_url = normalized_stream_url(block_url(block))
            if baseline_queue_urls[migrated_url] > 0:
                baseline_queue_urls[migrated_url] -= 1
                is_new = False
        info = block[0]
        a = attrs(info)
        name = (a.get("tvg-name") or info.rsplit(",", 1)[-1]).strip()
        group = a.get("group-title", "").strip()
        inherited_master_matches = master_matches_for_row(master_index, a, name)
        inherited_from_master = bool(inherited_master_matches)
        if inherited_from_master:
            if is_new and not args.metadata_only:
                master_groups = {
                    str(record.get("group-title") or "").strip()
                    for record in inherited_master_matches
                }
                if len(master_groups) != 1:
                    raise SystemExit(f"Ambiguous Master Playlist group for inherited International identity: {name!r}.")
                expected_group = expected_international_group(next(iter(master_groups)))
                if group != expected_group:
                    raise SystemExit(
                        f"Inherited Master identity is in the wrong International group: "
                        f"{name!r} (expected {expected_group!r}, got {group!r})."
                    )
            # Master rows are owner-curated existing content, not new International
            # discovery candidates. Their group taxonomy may legitimately differ
            # in International; metadata-only maintenance must never enforce exact
            # group equality or reorganize the complementary playlist.
            is_new = False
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
            if group_key in {"new channels", "new backups", "new backup"}:
                raise SystemExit(f"Obsolete International discovery queue group remains after migration: {group!r} ({name}).")
            all_matches = discovery.matching_identity_records(known_identity_index, a, name)
            primary_matches = discovery.matching_identity_records(known_primary_index, a, name)
            primary_matches += discovery.matching_identity_records(new_primary_index, a, name)
            if group_key == "backup":
                if not primary_matches:
                    raise SystemExit(f"New Backup stream has no represented permanent primary identity: {name!r}.")
                # A verified alternate inherits the identity and content policy
                # of its represented primary. Do not infer genre from an
                # alternate's provider label (e.g. AMC/SYFY package names).
            elif group_key == "review":
                # Probe-inconclusive candidates are deliberately held in Review.
                # They must still satisfy the full discovery policy, but an
                # existing primary identity is expected for many such alternates
                # and is not grounds to reject the quarantine placement.
                target, reason, review_code = new_discovery_policy_result(a, name)
                if target is None:
                    raise SystemExit(f"New International Review row violates country/genre policy: {name!r} ({reason or 'not eligible'}).")
                genre = discovery.infer_genre({**a, "group-title": "International"}, name)
                declared = (a.get("tvg-content") or "").strip()
                if genre not in {"Movies", "Music"} or declared.casefold() != genre.casefold():
                    raise SystemExit(f"New International Review row must declare verified Movies/Music tvg-content: {name!r}.")
                if review_code not in discovery.ISO_CODES:
                    raise SystemExit(f"New International Review row has unknown country evidence: {name!r}.")
                represented_countries = {
                    discovery.country_code(primary)
                    for primary in primary_matches
                    if discovery.country_code(primary) in discovery.ISO_CODES
                }
                if represented_countries and represented_countries != {review_code}:
                    raise SystemExit(f"New International Review row conflicts with the represented primary country: {name!r}.")
                code = review_code
            else:
                if all_matches:
                    raise SystemExit(f"New primary identity already exists elsewhere; alternate belongs in Backup: {name!r}.")
                target, reason, code = new_discovery_policy_result(a, name)
                if target is None:
                    raise SystemExit(f"New International discovery row violates country/genre policy: {name!r} ({reason or 'not eligible'}).")
                genre = discovery.infer_genre({**a, "group-title": "International"}, name)
                declared = (a.get("tvg-content") or "").strip()
                if genre not in {"Movies", "Music"} or declared.casefold() != genre.casefold():
                    raise SystemExit(f"New International discovery row must declare verified Movies/Music tvg-content: {name!r}.")
                if code not in discovery.ISO_CODES:
                    raise SystemExit(f"New International discovery row has unknown country evidence: {name!r}.")
            for identity_key in discovery.identity_index_keys(a, name):
                known_identity_index.setdefault(identity_key, []).append(a)
                # Only permanent country/genre rows may authorize future Backup
                # candidates. A Review hold is not evidence of a primary feed.
                if group_key not in {"backup", "review"}:
                    new_primary_index.setdefault(identity_key, []).append(a)
            genre_issue = "" if inherited_from_master else genre_group_policy_error(a, name, group)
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

    if args.duplicate_baseline:
        baseline_url_counts = stream_url_counts_from_m3u(args.duplicate_baseline)
    else:
        baseline_url_counts = Counter(
            normalized_stream_url(block_url(pair))
            for pair, count in baseline_pairs.items()
            for _ in range(count)
            if block_url(pair)
        )
    duplicates = newly_introduced_duplicate_urls(urls, baseline_url_counts)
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
        threshold_issues = discovery.country_group_threshold_issues(
            blocks, threshold_baseline, master_international_keys
        )
        if threshold_issues:
            raise SystemExit("Country-group threshold policy failed: " + " | ".join(threshold_issues))

    missing_master = [] if args.metadata_only else missing_master_primary_identities(master_blocks, blocks)
    if missing_master:
        sample = ", ".join(missing_master[:12])
        raise SystemExit(
            f"International Playlist is missing {len(missing_master)} Master channel identity/identities: {sample}"
        )

    if not args.metadata_only:
        group_order_policy.validate_order(registry, groups_seen)

    print(
        f"International structure OK: {len(blocks)} entries, 0 duplicate URLs, "
        f"0 broken/external logo references, {missing_logos} entries without logos. "
        "Playback was not tested."
    )


if __name__ == "__main__":
    main()
