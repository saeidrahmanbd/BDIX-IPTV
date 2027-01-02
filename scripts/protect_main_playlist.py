#!/usr/bin/env python3
"""Protect the owner-curated IPTV playlist during metadata-only maintenance."""
from __future__ import annotations
import json
import hashlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from restore_protected_review import (authorized_primary_group_migration_target, authorized_backup_migration_target, authorized_review_to_primary_target, authorized_review_to_backup_target, authorized_new_channel_promotion_target, authorized_new_backup_primary_promotion_target, is_authorized_new_backup_to_backup_migration, is_authorized_new_channel_to_review_migration, is_authorized_primary_to_review_migration, is_authorized_removal, authorized_direct_primary_addition, is_authorized_direct_backup_addition)
from stream_credential_policy import classify_sensitive_stream_url

ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
CATEGORY_ORDER = [
    "Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music",
    "Indian Entertainment", "Pakistani", "Sports", "International", "Documentaries",
    "Kids", "Religious", "Backup", "New Channels", "New Backups", "Review",
]
PRIMARY_GROUPS = set(CATEGORY_ORDER[:11])
DISCOVERY_GROUPS = {"New Channels", "New Backups"}


def attrs(info: str) -> dict[str, str]:
    return dict(ATTR.findall(info))


def records(path: Path):
    result = []
    current = None

    def finish():
        if current is None or not current["url"]:
            return
        meta = attrs(current["info"])
        current["group"] = meta.get("group-title", "").strip()
        current["number"] = meta.get("tvg-chno", "").strip()
        current["name"] = meta.get("tvg-name") or current["info"].rsplit(",", 1)[-1].strip()
        current["ids"] = {
            value.strip().casefold()
            for value in (meta.get("tvg-id", ""), meta.get("channel-id", ""))
            if value.strip()
        }
        result.append(dict(current))

    for line in path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").splitlines():
        if line.startswith("#EXTINF:"):
            finish()
            current = {"info": line, "url": ""}
        elif current is not None and line.strip().lower().startswith(("http://", "https://")) and not current["url"]:
            current["url"] = line.strip()
    finish()
    return result


def category_registry(playlist: Path):
    lines = [
        line for line in playlist.read_text(encoding="utf-8-sig").splitlines()
        if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
    ]
    if len(lines) != 1:
        return None
    try:
        return json.loads(lines[0].split(":", 1)[1])
    except ValueError:
        return None


def primary_identity_conflicts(rows):
    names_by_feed_id = defaultdict(set)
    for row in rows:
        if row.get("group") not in PRIMARY_GROUPS:
            continue
        name_key = re.sub(r"[^a-z0-9]+", "", str(row.get("name", "")).casefold())
        for identity in row.get("ids", set()):
            # Quality suffixes are part of an IPTV feed identity:
            # SonyMax.in@HD and SonyMax.in@SD are separate services.
            names_by_feed_id[identity].add(name_key)
    return {
        identity: sorted(names)
        for identity, names in sorted(names_by_feed_id.items())
        if len(names) > 1
    }

def identity_keys(row):
    keys = {"id:" + value for value in row.get("ids", set()) if value}
    name_key = re.sub(r"[^a-z0-9]+", "", str(row.get("name", "")).casefold())
    if name_key:
        keys.add("name:" + name_key)
    return keys

def _diagnostic_row(row, position):
    """Return a credential-safe row summary suitable for a CI artifact."""
    url = str(row.get("url", ""))
    return {
        "position": position,
        "name": str(row.get("name", "")),
        "group": str(row.get("group", "")),
        "channel_number": str(row.get("number", "")),
        "ids": sorted(str(value) for value in row.get("ids", []) if value),
        "url_sha256": hashlib.sha256(url.encode("utf-8")).hexdigest(),
    }


def build_preservation_diagnostics(before, expected_rows, after, expected, actual,
                                   failures, unexpected_rows, old_order, new_order):
    """Explain preservation failures without exposing credential-bearing URLs."""
    missing = expected - actual
    extra_existing = (actual - expected) & Counter({url: count for url, count in actual.items() if url in expected})
    after_positions = defaultdict(list)
    for position, row in enumerate(after, start=1):
        after_positions[str(row.get("url", ""))].append((position, row))

    missing_rows = []
    near_matches = []
    for position, row in enumerate(expected_rows, start=1):
        url = str(row.get("url", ""))
        if missing[url] <= 0:
            continue
        missing[url] -= 1
        missing_rows.append(_diagnostic_row(row, position))
        row_keys = identity_keys(row)
        candidates = []
        for after_position, current in enumerate(after, start=1):
            if row_keys & identity_keys(current):
                candidates.append(_diagnostic_row(current, after_position))
        near_matches.append({
            "missing_baseline_row": _diagnostic_row(row, position),
            "same_identity_or_name_rows_after": candidates[:10],
        })

    first_order_mismatch = None
    if not (expected - actual):
        limit = min(len(old_order), len(new_order))
        mismatch = next((i for i in range(limit) if old_order[i] != new_order[i]), None)
        if mismatch is not None:
            def hash_url(url):
                return hashlib.sha256(str(url).encode("utf-8")).hexdigest()
            first_order_mismatch = {
                "index_zero_based": mismatch,
                "expected_url_sha256": hash_url(old_order[mismatch]),
                "actual_url_sha256": hash_url(new_order[mismatch]),
                "expected_context_sha256": [hash_url(x) for x in old_order[max(0, mismatch-3):mismatch+4]],
                "actual_context_sha256": [hash_url(x) for x in new_order[max(0, mismatch-3):mismatch+4]],
            }

    return {
        "schema_version": 1,
        "url_values_redacted": True,
        "counts": {
            "baseline_rows": len(before),
            "expected_preserved_rows": len(expected_rows),
            "actual_rows": len(after),
            "expected_unique_urls": len(expected),
            "actual_unique_urls": len(actual),
            "missing_url_occurrences": sum((expected - actual).values()),
            "extra_existing_url_occurrences": sum(extra_existing.values()),
        },
        "failure_messages": list(failures),
        "missing_preexisting_rows": missing_rows,
        "same_identity_or_name_candidates_after": near_matches,
        "unexpected_new_rows": list(unexpected_rows),
        "order_check": {
            "status": "skipped_due_to_missing_preexisting_url" if (expected - actual) else (
                "failed" if first_order_mismatch else ("passed" if old_order == new_order else "length_mismatch")
            ),
            "expected_rows_compared": len(old_order),
            "actual_rows_compared": len(new_order),
            "first_mismatch": first_order_mismatch,
        },
    }


def snapshot(playlist: Path, state: Path):
    rows = records(playlist)
    payload = {
        "rows": [
            {"url": row["url"], "group": row["group"], "number": row["number"],
             "ids": sorted(row["ids"]), "name": row["name"], "info": row["info"]}
            for row in rows
        ],
        "category_registry": category_registry(playlist),
        # Existing identity/name collisions are baseline debt. Preserve them,
        # but never allow routine maintenance to introduce additional conflicts.
        "identity_conflicts": primary_identity_conflicts(rows),
    }
    state.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Protected {len(rows)} existing IPTV rows and exact stream URL occurrences.")


def verify(playlist: Path, state: Path):
    saved = json.loads(state.read_text(encoding="utf-8"))
    before, after = saved["rows"], records(playlist)
    failures = []

    # Existing owner-assigned numbers are immutable. Blank primary numbers may
    # be filled only after the previous maximum, sequentially in the original
    # playlist row order. This implements the workflow's documented
    # fill-missing-only exception without authorizing renumbering or queue edits.
    baseline_primary_numbers = [
        int(str(row.get("number", "")).strip())
        for row in before
        if str(row.get("group", "")).strip() in PRIMARY_GROUPS
        and str(row.get("number", "")).strip().isdigit()
        and int(str(row.get("number", "")).strip()) > 0
    ]
    baseline_primary_max = max(baseline_primary_numbers, default=0)
    blank_primary_fills = []
    for old_row in before:
        old_group = str(old_row.get("group", "")).strip()
        if old_group not in PRIMARY_GROUPS or str(old_row.get("number", "")).strip():
            continue
        matches = [
            row for row in after
            if str(row.get("url", "")) == str(old_row.get("url", ""))
            and str(row.get("group", "")).strip() == old_group
        ]
        if len(matches) == 1:
            number = str(matches[0].get("number", "")).strip()
            if number:
                blank_primary_fills.append((str(old_row.get("url", "")), number))
    expected_fill_numbers = [
        str(baseline_primary_max + index + 1)
        for index in range(len(blank_primary_fills))
    ]
    valid_blank_primary_fills = (
        {
            (url, number)
            for url, number in blank_primary_fills
        }
        if [number for _, number in blank_primary_fills] == expected_fill_numbers
        else set()
    )

    current_registry = category_registry(playlist)
    expected_registry = list(saved.get("category_registry") or [])
    # A one-time migration from the legacy registry to the owner-approved
    # queue order is permitted. Once canonical, routine runs preserve row order.
    registry_migration = current_registry == CATEGORY_ORDER and expected_registry != CATEGORY_ORDER
    if current_registry != CATEGORY_ORDER:
        failures.append("The Playlist Studio category registry does not match the canonical owner-approved order.")

    # The owner rejects duplicate stream URLs. A Backup occurrence may be
    # removed only when the exact same URL and exact channel ID remain in a
    # primary group; the unique URL itself is never removed.
    primary_url_ids = {
        (str(row["url"]), identity)
        for row in after if row.get("group") in PRIMARY_GROUPS
        for identity in row.get("ids", [])
    }
    allowed_duplicate_backup_removals = [
        row for row in before
        if row.get("group") == "Backup"
        and row.get("ids")
        and any((str(row["url"]), identity) in primary_url_ids for identity in row["ids"])
        and not any(
            current.get("group") == "Backup"
            and str(current["url"]) == str(row["url"])
            and bool(set(current.get("ids", [])) & set(row["ids"]))
            for current in after
        )
        # A row promoted under an exact Backup migration rule is the same
        # occurrence moving groups, not a duplicate Backup copy being removed.
        and not any(
            str(current["url"]) == str(row["url"])
            and str(current.get("group", "")).strip()
                == authorized_backup_migration_target(current.get("info", ""), str(row["url"]))
            for current in after
        )
    ]
    allowed_indexes = set()
    remaining = list(allowed_duplicate_backup_removals)
    for index, row in enumerate(before):
        if row in remaining:
            allowed_indexes.add(index)
            remaining.remove(row)

    # Exact, owner-authorized removals from discovery queues are allowed only
    # when the stored name/IDs/group and URL match the central removal policy.
    for index, row in enumerate(before):
        group = str(row.get("group", "")).strip()
        if group not in DISCOVERY_GROUPS | {"Review"}:
            continue
        identifiers = sorted(str(value) for value in row.get("ids", []) if value)
        id_attrs = " ".join(
            f'{key}="{identifiers[i]}"'
            for i, key in enumerate(("tvg-id", "channel-id"))
            if i < len(identifiers)
        )
        info = str(row.get("info") or (
            f'#EXTINF:-1 {id_attrs} tvg-name="{row.get("name", "")}" '
            f'group-title="{group}",{row.get("name", "")}'
        ))
        if is_authorized_removal(info, str(row.get("url", ""))):
            allowed_indexes.add(index)
            continue

        if group == "New Channels" and any(
            str(current.get("url", "")) == str(row.get("url", ""))
            and is_authorized_new_channel_to_review_migration(
                str(current.get("info", "")), str(row.get("url", "")), group
            )
            for current in after
        ):
            allowed_indexes.add(index)
            continue

        if group in DISCOVERY_GROUPS:
            # Reuse the discovery writer's exact policy to distinguish a
            # prohibited queue cleanup from accidental candidate loss.
            from discover_bd_in_new_queues import purge_forbidden_existing_queue_rows
            one_row = "#EXTM3U\n" + info + "\n" + str(row.get("url", "")) + "\n"
            _, removed = purge_forbidden_existing_queue_rows(one_row)
            # A policy-invalid row is an authorized deletion only when its
            # URL actually disappears. If the same stream is migrated to a
            # permitted group, keep it in the baseline so exact migration
            # rules—not deletion exceptions—must authorize that move.
            url_still_present = any(str(current.get("url", "")) == str(row.get("url", "")) for current in after)
            if removed and not url_still_present:
                allowed_indexes.add(index)

    expected_rows = [row for index, row in enumerate(before) if index not in allowed_indexes]
    expected = Counter(str(row["url"]) for row in expected_rows)
    actual = Counter(str(row["url"]) for row in after)
    missing = expected - actual
    if missing:
        failures.append(f"{sum(missing.values())} pre-existing URL occurrence(s) disappeared or were replaced.")
    if any(url in expected for url in (actual - expected)):
        failures.append("An additional occurrence of a pre-existing URL was added.")

    # Exclude only explicit security quarantines from the stream-row order lock.
    after_groups_by_url = defaultdict(set)
    for row in after:
        after_groups_by_url[str(row["url"])].add(str(row.get("group", "")).strip())
    after_by_url = defaultdict(list)
    for row in after:
        after_by_url[str(row["url"])].append(row)
    moved_to_review = set()
    for row in expected_rows:
        url = str(row["url"])
        old_group = str(row.get("group", "")).strip()
        if "Review" not in after_groups_by_url.get(url, set()):
            continue
        authorized_policy_quarantine = any(
            is_authorized_primary_to_review_migration(str(new_row.get("info", "")), url, old_group)
            for new_row in after_by_url.get(url, [])
        )
        if (classify_sensitive_stream_url(url) or authorized_policy_quarantine) and (
            old_group == "Backup" or old_group in PRIMARY_GROUPS
        ):
            moved_to_review.add(url)
    # An exact owner-approved Backup promotion is the only non-security
    # migration that may move an existing row into its canonical primary block.
    # Exclude only those exact promoted URLs from the relative-order lock; every
    # other pre-existing stream must retain its relative position.
    approved_backup_promotions = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() != "Backup":
            continue
        for new_row in after_by_url.get(url, []):
            target = authorized_backup_migration_target(new_row.get("info", ""), url)
            if target and str(new_row.get("group", "")).strip() == target:
                approved_backup_promotions.add(url)
    approved_new_channel_promotions = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() != "New Channels":
            continue
        for new_row in after_by_url.get(url, []):
            target = authorized_new_channel_promotion_target(new_row.get("info", ""), url, "New Channels")
            if target and str(new_row.get("group", "")).strip() == target:
                approved_new_channel_promotions.add(url)
    approved_new_backup_to_backup = set()
    approved_new_backup_primary_promotions = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() != "New Backups":
            continue
        for new_row in after_by_url.get(url, []):
            if is_authorized_new_backup_to_backup_migration(new_row.get("info", ""), url, "New Backups") and str(new_row.get("group", "")).strip() == "Backup":
                approved_new_backup_to_backup.add(url)
            target = authorized_new_backup_primary_promotion_target(new_row.get("info", ""), url, "New Backups")
            if target and str(new_row.get("group", "")).strip() == target:
                approved_new_backup_primary_promotions.add(url)
    approved_review_to_primary = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() != "Review":
            continue
        for new_row in after_by_url.get(url, []):
            target = authorized_review_to_primary_target(new_row.get("info", ""), url, "Review")
            if target and str(new_row.get("group", "")).strip() == target:
                approved_review_to_primary.add(url)
    approved_review_to_backup = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() != "Review":
            continue
        for new_row in after_by_url.get(url, []):
            if (
                str(new_row.get("group", "")).strip() == "Backup"
                and authorized_review_to_backup_target(new_row.get("info", ""), url, "Review")
            ):
                approved_review_to_backup.add(url)
    active_identity_keys = set()
    for row in after:
        if row.get("group") in PRIMARY_GROUPS:
            active_identity_keys.update(identity_keys(row))

    # A verified Backup alternate may replace an existing primary stream. The
    # old primary then moves to Backup; both exact URLs are authorized swaps.
    # Exclude the old-primary occurrence from the global order lock as well.
    approved_primary_group_migrations = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        old_group = str(old_row.get("group", "")).strip()
        if old_group not in PRIMARY_GROUPS:
            continue
        for new_row in after_by_url.get(url, []):
            new_group = str(new_row.get("group", "")).strip()
            if (
                new_group in PRIMARY_GROUPS
                and authorized_primary_group_migration_target(
                    new_row.get("info", ""), url, old_group
                ) == new_group
            ):
                approved_primary_group_migrations.add(url)

    approved_primary_to_backup = set()
    for old_row in expected_rows:
        url = str(old_row["url"])
        if str(old_row.get("group", "")).strip() not in PRIMARY_GROUPS:
            continue
        for new_row in after_by_url.get(url, []):
            if (
                str(new_row.get("group", "")).strip() == "Backup"
                and bool(identity_keys(new_row) & active_identity_keys)
            ):
                approved_primary_to_backup.add(url)
    order_exceptions = (
        moved_to_review | approved_backup_promotions | approved_primary_group_migrations
        | approved_primary_to_backup | approved_review_to_primary | approved_review_to_backup
        | approved_new_channel_promotions | approved_new_backup_to_backup
        | approved_new_backup_primary_promotions
    )
    old_order = [
        str(row["url"]) for row in expected_rows
        if str(row["url"]) not in order_exceptions
    ]
    new_order = [
        str(row["url"]) for row in after
        if str(row["url"]) in expected and str(row["url"]) not in order_exceptions
    ]
    if registry_migration:
        rank = {group: index for index, group in enumerate(CATEGORY_ORDER)}
        observed_ranks = [rank.get(row["group"], -1) for row in after]
        if -1 in observed_ranks or observed_ranks != sorted(observed_ranks):
            failures.append("The one-time migration did not produce canonical category block order.")
    elif not missing and new_order != old_order:
        failures.append("Pre-existing stream rows were reordered or removed.")

    old_by_url, new_by_url = defaultdict(list), defaultdict(list)
    for row in expected_rows:
        old_by_url.setdefault(str(row["url"]), []).append(row)
    for row in after:
        new_by_url.setdefault(str(row["url"]), []).append(row)

    for url, old_rows in old_by_url.items():
        new_rows = new_by_url.get(url, [])
        if len(old_rows) != len(new_rows):
            continue
        for old, new in zip(old_rows, new_rows):
            old_group = str(old.get("group", "")).strip()
            new_group = str(new.get("group", "")).strip()
            promotion_target = authorized_backup_migration_target(new.get("info", ""), url)
            primary_reclassification = authorized_primary_group_migration_target(new.get("info", ""), url, old_group) == new_group
            review_promotion = old_group == "Review" and authorized_review_to_primary_target(new.get("info", ""), url, old_group) == new_group
            review_to_backup = (
                old_group == "Review" and new_group == "Backup"
                and authorized_review_to_backup_target(new.get("info", ""), url, old_group)
                and bool(identity_keys(new) & active_identity_keys)
            )
            backup_promotion = old_group == "Backup" and new_group in PRIMARY_GROUPS and promotion_target == new_group
            duplicate_backup = (
                old_group in PRIMARY_GROUPS and new_group == "Backup"
                and bool(identity_keys(new) & active_identity_keys)
            )
            new_channel_promotion = (
                old_group == "New Channels" and new_group in PRIMARY_GROUPS
                and authorized_new_channel_promotion_target(new.get("info", ""), url, old_group) == new_group
            )
            new_backup_to_backup = (
                old_group == "New Backups" and new_group == "Backup"
                and is_authorized_new_backup_to_backup_migration(new.get("info", ""), url, old_group)
                and bool(identity_keys(new) & active_identity_keys)
            )
            new_backup_primary_promotion = (
                old_group == "New Backups" and new_group in PRIMARY_GROUPS
                and authorized_new_backup_primary_promotion_target(new.get("info", ""), url, old_group) == new_group
            )
            backup_to_review = (
                old_group == "Backup" and new_group == "Review"
                and bool(classify_sensitive_stream_url(url))
            )
            authorized_primary_to_review = (
                old_group in PRIMARY_GROUPS and new_group == "Review"
                and (
                    bool(classify_sensitive_stream_url(url))
                    or is_authorized_primary_to_review_migration(new.get("info", ""), url, old_group)
                )
            )
            category_rename_migration = (
                registry_migration
                and old_group == "Documentary & Wildlife"
                and new_group == "Documentaries"
            )
            migration_allowed = primary_reclassification or review_promotion or review_to_backup or backup_promotion or duplicate_backup or new_channel_promotion or new_backup_to_backup or new_backup_primary_promotion or backup_to_review or authorized_primary_to_review or category_rename_migration
            if old_group != new_group and not migration_allowed:
                failures.append(f"Unapproved existing group change for {new['name']}: {old_group} -> {new_group}.")
            old_number = str(old.get("number", "")).strip()
            new_number = str(new.get("number", "")).strip()
            queue_groups = {"Backup", "Review", "Not Playing", "New Channels", "New Backups"}
            if old_number and old_number != new_number:
                review_quarantine_number = (
                    new_group == "Review" and not new_number
                    and (backup_to_review or authorized_primary_to_review)
                )
                if not (
                    (migration_allowed and old_group in PRIMARY_GROUPS and new_group == "Backup" and not new_number)
                    or (old_group in queue_groups and new_group == old_group and not new_number)
                    or review_quarantine_number
                ):
                    failures.append(f"Existing channel number changed for {new['name']}.")
            elif not old_number and new_number:
                valid_promotion_number = (
                    (backup_promotion or review_promotion or new_channel_promotion or new_backup_primary_promotion)
                    and new_number.isdigit() and int(new_number) > 0
                )
                valid_blank_primary_fill = (
                    old_group in PRIMARY_GROUPS
                    and new_group == old_group
                    and (url, new_number) in valid_blank_primary_fills
                )
                # Existing numbers are immutable. A blank primary value may be
                # backfilled only as the next sequential number after the previous
                # maximum; the group, stream URL and row order remain unchanged.
                if not (valid_promotion_number or valid_blank_primary_fill):
                    failures.append(f"Invalid number fill for {new['name']}: {new_number!r}.")

    before_conflicts = saved.get("identity_conflicts", {})
    after_conflicts = primary_identity_conflicts(after)
    for identity, names in after_conflicts.items():
        new_names = set(names) - set(before_conflicts.get(identity, []))
        if new_names:
            failures.append(
                f"New primary identity/name conflict for {identity!r}: {', '.join(sorted(new_names))}."
            )

    unexpected_rows = []
    for url in set(actual) - set(expected):
        if actual[url] != 1:
            failures.append("A new discovery URL is duplicated.")
        for row in new_by_url[url]:
            explicit_review_hold = (
                row["group"] == "Review"
                and re.search(
                    r'\bx-discovery-hold-reason="(?:unverified-backup-stream|unverified-special-primary|unrepresented-new-channel-alternate)"',
                    str(row.get("info", "")),
                    re.I,
                )
            )
            # The only newly-added rows permitted outside manual-review queues
            # are exact, owner-approved New Backups migrations. An alternate may
            # enter Backup only when its represented primary identity remains
            # present; the sole orphan promotion is exact name+URL+target allowlisted.
            row_keys = identity_keys(row)
            # A matching exact row must exist in the original New Backups queue;
            # matching an allowlisted display name and URL alone is not authority
            # to inject a new primary/Backup entry directly.
            baseline_new_backup = any(
                str(old.get("url", "")) == url
                and str(old.get("group", "")).strip() == "New Backups"
                and bool(identity_keys(old) & row_keys)
                for old in before
            )
            represented_primary = any(
                candidate is not row
                and candidate.get("group") in PRIMARY_GROUPS
                and bool(identity_keys(candidate) & row_keys)
                for candidate in after
            )
            new_backup_to_backup = (
                baseline_new_backup
                and row.get("group") == "Backup"
                and is_authorized_new_backup_to_backup_migration(
                    str(row.get("info", "")), url, "New Backups"
                )
                and represented_primary
                and not str(row.get("number", "")).strip()
            )
            new_backup_primary = (
                baseline_new_backup
                and row.get("group") in PRIMARY_GROUPS
                and authorized_new_backup_primary_promotion_target(
                    str(row.get("info", "")), url, "New Backups"
                ) == row.get("group")
                and str(row.get("number", "")).strip().isdigit()
                and int(str(row.get("number", "")).strip()) > 0
            )
            existing_primary_identity = any(
                candidate is not row
                and candidate.get("group") in PRIMARY_GROUPS
                and bool(identity_keys(candidate) & row_keys)
                for candidate in after
            )
            direct_primary = (
                row.get("group") in PRIMARY_GROUPS
                and authorized_direct_primary_addition(
                    str(row.get("info", "")), url, str(row.get("group", ""))
                )
                and str(row.get("number", "")).strip().isdigit()
                and int(str(row.get("number", "")).strip()) > 0
                and not existing_primary_identity
            )
            direct_backup = (
                row.get("group") == "Backup"
                and is_authorized_direct_backup_addition(str(row.get("info", "")), url)
                and represented_primary
                and not str(row.get("number", "")).strip()
            )
            if row["group"] not in DISCOVERY_GROUPS and not explicit_review_hold and not new_backup_to_backup and not new_backup_primary and not direct_primary and not direct_backup:
                failures.append(f"New row outside manual queues: {row['name']} ({row['group']}).")
                unexpected_rows.append({
                    "name": str(row.get("name", "")),
                    "group": str(row.get("group", "")),
                    "ids": sorted(str(value) for value in row.get("ids", []) if value),
                    "number": str(row.get("number", "")),
                    "url_sha256": hashlib.sha256(url.encode("utf-8")).hexdigest(),
                    "matching_baseline_identities": [
                        {
                            "name": str(old.get("name", "")),
                            "group": str(old.get("group", "")),
                            "url_sha256": hashlib.sha256(str(old.get("url", "")).encode("utf-8")).hexdigest(),
                        }
                        for old in before
                        if identity_keys(old) & row_keys
                    ],
                })
            if explicit_review_hold and str(row.get("number", "")).strip():
                failures.append(f"New Review hold must not have a channel number: {row['name']}.")

    if failures:
        debug_path = Path("reports/discovery-owner-protection-debug.json")
        debug_path.parent.mkdir(parents=True, exist_ok=True)
        diagnostics = build_preservation_diagnostics(
            before, expected_rows, after, expected, actual, failures,
            unexpected_rows, old_order, new_order,
        )
        debug_path.write_text(
            json.dumps(diagnostics, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        for item in failures[:30]:
            print(f"::error::{item}", file=sys.stderr)
        raise SystemExit(f"IPTV owner-protection gate failed with {len(failures)} issue(s).")
    print(
        f"IPTV owner-protection passed: {len(expected_rows)} protected URL occurrences, row order, "
        "group assignments and primary channel numbers preserved; exact duplicate Backup copies may be removed only when the same URL and ID remain primary."
    )


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in {"snapshot", "verify"}:
        raise SystemExit("Usage: protect_main_playlist.py snapshot|verify PLAYLIST STATE.json")
    action, playlist, state = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    snapshot(playlist, state) if action == "snapshot" else verify(playlist, state)


if __name__ == "__main__":
    main()
