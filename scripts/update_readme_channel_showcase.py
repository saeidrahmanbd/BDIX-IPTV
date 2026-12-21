#!/usr/bin/env python3
"""Regenerate README channel showcase from IPTV-Playlist.m3u.
Featured logos are curated for clarity on the standard light README background.
"""
from __future__ import annotations
import re
from collections import Counter
from pathlib import Path, PurePosixPath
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
    ("Pakistani", "🇵🇰 Pakistani"),
    ("Sports", "🏅 Sports"),
    ("International", "🌐 International"),
    ("Documentaries", "🌿 Documentaries"),
    ("Kids", "🧸 Kids"),
    ("Religious", "🕌 Religious"),
]
RAW_PREFIX = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/"
FEATURED_CHANNELS = {
    "Bangladesh": [
        "Ananda TV",
        "Channel I",
        "G TV",
        "Bangla Vision",
        "Somoy TV"
    ],
    "Indian Bangla": [
        "Aakaash Aath",
        "DD Bangla",
        "Jalsha Movies",
        "Star Jalsha",
        "Zee Bangla"
    ],
    "Indian Movies": [
        "B4U Movies",
        "Colors Cineplex",
        "Goldmines",
        "Sony Max",
        "Zee Cinema"
    ],
    "Indian Music": [
        "9XM",
        "B4U Music",
        "Mastiii",
        "Music India",
        "Zoom"
    ],
    "Indian Entertainment": [
        "Asianet",
        "Colors",
        "Sony Entertainment TV",
        "Star Plus",
        "Zee TV"
    ],
    "Pakistani": [
        "Ary Digital",
        "Bol Entertainment",
        "KTN TV",
        "Green Entertainment",
        "Hum TV"
    ],
    "International": [
        "BBC World",
        "CNN",
        "HBO 2",
        "Sony Movies",
        "Trace Urban"
    ],
    "Documentaries": [
        "Animal Planet",
        "BBC Earth",
        "WildEarth",
        "Love Nature",
        "Nat Geo TV"
    ],
    "Kids": [
        "Duronto TV",
        "Disney Channel",
        "Disney Jr",
        "Green Gold TV",
        "WOW Kidz Hindi"
    ],
    "Religious": [
        "Al Quran Al Kareem TV",
        "Al Sunnah Al Nabawiyah",
        "Iqra Bangla",
        "Peace TV Bangla",
        "Quran TV"
    ],
    "Sports": [
        "beIN SPORTS",
        "ESPN",
        "Sony Sports Ten 1",
        "Star Sports 1 Hindi",
        "T Sports"
    ]
}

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
    prefix = "/saeidrahmanbd/BDIX-IPTV/main/"
    if parsed.netloc != "raw.githubusercontent.com" or not parsed.path.startswith(prefix):
        return None
    relative = PurePosixPath(parsed.path[len(prefix):])
    if ".." in relative.parts or not relative.parts or relative.parts[0] != "logos":
        return None
    if not Path(str(relative)).is_file():
        return None
    # Use original artwork directly; featured channels are curated for visibility on white.
    return RAW_PREFIX + relative.as_posix()

def build_section(channels):
    counts = Counter(group for group, _, _ in channels)
    lines = [
        START,
        "## 🖼️ Explore the Channel Collection",
        "",
        "A curated visual selection from the Master Playlist's principal groups. Featured artwork is checked against locally hosted logo files, and the remaining-channel counts are regenerated automatically from the current playlist.",
        "",
    ]
    for group, label in GROUPS:
        if group not in FEATURED_CHANNELS:
            continue
        total = counts[group]
        if not total:
            continue
        featured = []
        seen_names = set()
        seen_urls = set()

        def add_candidate(name: str, logo: str) -> bool:
            if name in seen_names or len(featured) >= 5:
                return False
            safe_url = local_logo_url(logo)
            if not safe_url or safe_url in seen_urls:
                return False
            featured.append((name, safe_url))
            seen_names.add(name)
            seen_urls.add(safe_url)
            return True

        # Try the curated selections first, but don't let a stale/missing local
        # file for one featured row break the entire README refresh. If needed,
        # choose the next verified local artwork from this same playlist group.
        for name in FEATURED_CHANNELS[group]:
            for candidate_group, candidate_name, logo in channels:
                if candidate_group == group and candidate_name == name:
                    if add_candidate(candidate_name, logo):
                        break
        if len(featured) < 5:
            for candidate_group, candidate_name, logo in channels:
                if candidate_group == group:
                    add_candidate(candidate_name, logo)
                if len(featured) >= 5:
                    break

        if len(featured) != 5:
            missing = [name for name in FEATURED_CHANNELS[group] if name not in seen_names]
            raise SystemExit(
                f"Expected 5 verified local logos for {group}, found {len(featured)}; "
                f"unresolved curated selections: {', '.join(missing)}."
            )
        # GitHub strips style attributes, so spacing comes from a smaller logo
        # inside an equal-width cell and the table is centered with align.
        lines.extend([f"### {label}", "", '<div align="center">', '<table><tr>'])
        for name, safe_url in featured:
            lines.append(
                '<td align="center" valign="middle" width="16.66%">'
                f'<img src="{safe_url}" alt="{name} channel logo" width="104"></td>'
            )
        remaining = max(0, total - len(featured))
        if remaining:
            lines.append(
                '<td align="center" valign="middle" width="16.66%">'
                f'<strong>+{remaining}</strong><br>'
                'more channels</td>'
            )
        lines.extend(["</tr></table>", "</div>", ""])
    lines.extend([
        "[Browse all channel artwork](logos/)",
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
