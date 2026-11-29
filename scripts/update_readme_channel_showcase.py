#!/usr/bin/env python3
"""Regenerate README channel showcase from IPTV-Playlist.m3u."""
from __future__ import annotations
import re
from collections import Counter
from pathlib import PurePosixPath
from urllib.parse import urlparse

PLAYLIST = "IPTV-Playlist.m3u"
README = "README.md"
START = "<!-- CHANNEL_SHOWCASE:START -->"
END = "<!-- CHANNEL_SHOWCASE:END -->"
GROUPS = [
    ("Bangladesh", "🇧🇩 Bangladesh"),
    ("Indian Bangla", "🇮🇳 Indian Bangla"),
    ("Indian Movies", "🇮🇳 Indian Movies"),
    ("Indian Music", "🇮🇳 Indian Music"),
    ("Indian Entertainment", "🇮🇳 Indian Entertainment"),
    ("Pakistani", "🇵🇰 Pakistan"),
    ("International", "🌐 International"),
    ("Documentary & Wildlife", "🌿 Documentary & Wildlife"),
    ("Kids", "🧸 Kids"),
    ("Religious", "🕌 Religious"),
    ("Sports", "🏅 Sports"),
]
RAW_PREFIX = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/"

def parse_channels(text: str):
    channels = []
    for line in text.splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        group = re.search(r'group-title="([^"]+)"', line)
        logo = re.search(r'tvg-logo="([^"]+)"', line)
        name = line.split(",", 1)[1].strip() if "," in line else "Channel"
        if group:
            channels.append((group.group(1), name, logo.group(1) if logo else ""))
    return channels

def local_logo_url(url: str) -> str | None:
    parsed = urlparse(url)
    prefix = "/BDIX-IPTV/main/"
    if parsed.netloc != "raw.githubusercontent.com" or not parsed.path.startswith(prefix):
        return None
    relative = PurePosixPath(parsed.path[len(prefix):])
    if ".." in relative.parts or not relative.parts or relative.parts[0] != "logos":
        return None
    return RAW_PREFIX + str(relative)

def build_section(channels):
    counts = Counter(group for group, _, _ in channels)
    lines = [
        START,
        "## 🖼️ Explore the Channel Collection",
        "",
        "A visual preview of the channel groups in the main playlist. Logo samples and remaining-channel counts are generated from the current IPTV playlist.",
        "",
    ]
    for group, label in GROUPS:
        items = [(name, logo) for item_group, name, logo in channels if item_group == group]
        if not items:
            continue
        total = counts[group]
        lines.extend([f"### {label} · {total} channels", "", "<table><tr>"])
        for name, logo in items[:4]:
            safe_url = local_logo_url(logo)
            if safe_url:
                cell = (f'<td align="center" valign="middle" bgcolor="#20252b" width="20%">'
                        f'<img src="{safe_url}" alt="{name} channel logo" width="104" height="84"></td>')
            else:
                cell = ('<td align="center" valign="middle" bgcolor="#20252b" width="20%">'
                        '<strong><span style="color:#ffffff">Logo pending</span></strong></td>')
            lines.append(cell)
        remaining = max(0, total - min(4, len(items)))
        if remaining:
            lines.append(
                '<td align="center" valign="middle" bgcolor="#20252b" width="20%">'
                f'<strong><span style="color:#ffffff">+{remaining}</span></strong><br>'
                '<span style="color:#ffffff">more channels</span></td>'
            )
        lines.extend(["</tr></table>", ""])
    lines.extend([
        "[Browse the complete main playlist](IPTV-Playlist.m3u) · [Browse all channel artwork](logos/)",
        END,
    ])
    return "\n".join(lines)

def main():
    with open(PLAYLIST, encoding="utf-8") as source:
        channels = parse_channels(source.read())
    with open(README, encoding="utf-8") as source:
        readme = source.read()
    generated = build_section(channels)
    if START in readme and END in readme:
        pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
        updated, count = pattern.subn(lambda _: generated, readme, count=1)
        if count != 1:
            raise SystemExit("Could not uniquely replace README channel showcase.")
    else:
        anchor = "## 🚀 Quick Start"
        if anchor not in readme:
            raise SystemExit("README insertion anchor not found: " + anchor)
        updated = readme.replace(anchor, generated + "\n\n---\n\n" + anchor, 1)
    if updated != readme:
        with open(README, "w", encoding="utf-8", newline="\n") as target:
            target.write(updated)
        print("README channel showcase regenerated.")
    else:
        print("README channel showcase is already current.")

if __name__ == "__main__":
    main()
