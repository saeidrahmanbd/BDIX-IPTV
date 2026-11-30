#!/usr/bin/env python3
"""Move credential-bearing stream routes from active/Backup groups to Review.

The URL and channel identity are preserved for owner review. The route is removed
from active/Backup playback groups and any owner channel number is cleared.
"""
import re
import sys
from collections import Counter
from pathlib import Path

from stream_credential_policy import classify_sensitive_stream_url

ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
QUEUE_GROUPS = {"Backup", "Review", "Not Playing", "New Channels", "New Backups", "New Backup"}


def attrs(info):
    return dict(ATTR.findall(info))


def get_url(record):
    return next(
        (line.strip() for line in record[1:]
         if line.strip().startswith(("http://", "https://"))),
        "",
    )


def set_group(info, group):
    pattern = re.compile(r'group-title="[^"]*"')
    if not pattern.search(info):
        return info
    return pattern.sub(f'group-title="{group}"', info, count=1)


def strip_channel_number(info):
    return re.sub(r'\\s+tvg-chno="[^"]*"', "", info, count=1)


def parse_playlist(text):
    preamble, records, current = [], [], None
    for line in text.replace("\\r", "").splitlines():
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


def transform(text):
    preamble, records = parse_playlist(text)
    ordinary, existing_review, quarantined = [], [], []
    reasons = Counter()
    for record in records:
        info = record[0]
        metadata = attrs(info)
        group = metadata.get("group-title", "").strip()
        reason = classify_sensitive_stream_url(get_url(record))
        if reason and group not in QUEUE_GROUPS:
            updated = list(record)
            updated[0] = strip_channel_number(set_group(info, "Review"))
            quarantined.append(updated)
            reasons[reason] += 1
        elif reason and group == "Backup":
            updated = list(record)
            updated[0] = strip_channel_number(set_group(info, "Review"))
            quarantined.append(updated)
            reasons[reason] += 1
        elif group == "Review":
            existing_review.append(record)
        else:
            ordinary.append(record)

    changed = len(quarantined)
    if not changed:
        return text.rstrip() + "\\n", reasons, 0

    # Review is the final canonical group. Existing Review rows keep their
    # relative order; newly quarantined records are appended without touching
    # any ordinary or protected review stream.
    output_records = ordinary + existing_review + quarantined
    flattened = [line for record in output_records for line in record]
    result = "\\n".join(preamble + flattened).rstrip() + "\\n"
    return result, reasons, changed


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("IPTV-Playlist.m3u")
    original = path.read_text(encoding="utf-8-sig")
    updated, reasons, changed = transform(original)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
    print(
        "Credential route quarantine: "
        f"{changed} row(s) moved to Review; "
        f"Xtream paths={reasons['xtream-credential-path']}; "
        f"signed URLs={reasons['signed-access-query']}"
    )


if __name__ == "__main__":
    main()
