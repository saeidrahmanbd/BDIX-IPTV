#!/usr/bin/env python3
"""Audit the existing Main playlist against the India/Pakistan allowlist. Never edits it.

Writes an inventory (before/after) and a proposed patch that moves prohibited
rows to Review. The patch needs owner approval: existing groups are immutable
under automation/policy/policy.json.
"""
from __future__ import annotations
import csv, difflib, re, sys
from collections import Counter
from pathlib import Path

import discover_bd_in_new_queues as d

PROHIBITED_GROUPS = {"News", "Kids", "Sports", "Religious", "Documentaries", "Education", "Lifestyle"}
ALLOWED_GROUPS = {"Indian Movies": "movies", "Indian Music": "music", "Indian Entertainment": "entertainment",
                  "Movies": "movies", "Music": "music", "Entertainment": "entertainment"}
NAME_MARKERS = (("news", r"\bnews\b|samachar"), ("kids", r"\bkids\b|cartoon|\bpogo\b|nick|disney"),
                ("sports", r"\bsports?\b|cricket|kabaddi|pickleball"),
                ("documentary", r"discovery|geographic|history|\btravel|animal planet|docu|safari"),
                ("religious", r"\bqtv\b|bhakti|gurbani|peace tv|hadi|paighan"))
SKIP = {"Review", "New Channels", "New Backups"}


def identity(a, name):
    return (a.get("tvg-id", "").casefold().split("@")[0] or d.canonical_channel_name(name))


def marker(a, name):
    known = d.known_indian_forbidden_category(a, name)
    if known:
        return known
    return next((label for label, pattern in NAME_MARKERS if re.search(pattern, name, re.I)), "")


def classify(a, name, primaries):
    """(verdict, category, evidence) with verdict allowed, prohibited or unresolved."""
    group = a.get("group-title", "")
    own = primaries.get(identity(a, name), group)
    if group in PROHIBITED_GROUPS or own in PROHIBITED_GROUPS:
        where = group if group in PROHIBITED_GROUPS else own
        return "prohibited", where, f"owner group {where}"
    found = marker(a, name)
    if found:
        return "prohibited", found, "channel name or ID"
    if own in ALLOWED_GROUPS:
        return "allowed", ALLOWED_GROUPS[own], f"owner group {own}"
    return "unresolved", own, "no genre evidence; owner decision"


def blocks_of(lines):
    first = next(i for i, line in enumerate(lines) if line.startswith("#EXTINF"))
    blocks = []
    for line in lines[first:]:
        if line.startswith("#EXTINF"):
            blocks.append([])
        blocks[-1].append(line)
    return lines[:first], blocks


def main(out_dir, playlist="IPTV-Playlist.m3u"):
    text = Path(playlist).read_bytes().decode("utf-8")
    lines = text.removesuffix("\n").split("\n")  # any "\r" stays with its line
    prefix, blocks = blocks_of(lines)
    parsed = [(d.parse(block[0] + "\nhttp://x")[0][0], block[0].rsplit(",", 1)[-1].strip()) for block in blocks]
    primaries = {}
    for a, name in parsed:
        if a.get("group-title") not in SKIP | {"Backup"}:
            primaries.setdefault(identity(a, name), a.get("group-title", ""))
    rows, keep, moved = [], [], []
    for block, (a, name) in zip(blocks, parsed):
        group = a.get("group-title", "")
        if d.channel_country(a) not in {"IN", "PK"} and not group.startswith(("Indian", "Pakistani")):
            keep.append(block)
            continue
        verdict, category, evidence = classify(a, name, primaries)
        move = verdict == "prohibited" and group not in SKIP
        after = "Review" if move else group
        rows.append((name, a.get("tvg-id", ""), d.channel_country(a) or "?", group, a.get("tvg-chno", ""),
                     verdict, category, evidence, after))
        if move:
            info = block[0].replace(f'group-title="{group}"', 'group-title="Review"')
            moved.append([re.sub(r'\s+tvg-chno="[^"]*"', "", info), *block[1:]])
        else:
            keep.append(block)
    # Append to the existing Review block so the group stays contiguous.
    last = max(i for i, block in enumerate(keep) if 'group-title="Review"' in block[0])
    proposed = prefix + [line for block in keep[:last + 1] + moved + keep[last + 1:] for line in block]

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "allowlist-inventory.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["channel", "tvg_id", "country", "group_before", "number_before", "verdict",
                         "category", "evidence", "group_after"])
        writer.writerows(rows)
    patch = "".join(difflib.unified_diff([x + "\n" for x in lines], [x + "\n" for x in proposed],
                                         f"a/{playlist}", f"b/{playlist}"))
    (out / "proposed-allowlist-cleanup.patch").write_bytes(patch.encode("utf-8"))
    verdicts = Counter(r[5] for r in rows)
    summary = ["# India and Pakistan allowlist audit", "",
               "The playlist was not changed. The patch moves rows to Review and needs owner approval.", "",
               f"- Rows in scope: {len(rows)}",
               *(f"- {k}: {v}" for k, v in sorted(verdicts.items())),
               f"- Rows the patch would move to Review: {len(moved)}",
               f"- Of those, numbered primary channels losing their number: {sum(bool(r[4]) and r[3] != r[8] for r in rows)}",
               "", "| Group before | Rows | Moved |", "|---|---|---|"]
    for group, count in sorted(Counter(r[3] for r in rows).items()):
        summary.append(f"| {group} | {count} | {sum(r[3] == group and r[8] != group for r in rows)} |")
    (out / "allowlist-audit.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("\n".join(summary))
    return rows


if __name__ == "__main__":
    main(*sys.argv[1:])
