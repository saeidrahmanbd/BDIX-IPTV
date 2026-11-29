#!/usr/bin/env python3
"""Regenerate README channel showcase from IPTV-Playlist.m3u."""
from __future__ import annotations
import base64
import mimetypes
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
    ("Pakistani", "🇵🇰 Pakistan"),
    ("International", "🌐 International"),
    ("Documentary & Wildlife", "🌿 Documentary & Wildlife"),
    ("Kids", "🧸 Kids"),
    ("Religious", "🕌 Religious"),
    ("Sports", "🏅 Sports"),
]
RAW_PREFIX = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/"
SHOWCASE_ASSETS = Path("assets/readme-showcase")
FEATURED_CHANNELS = {
    "Bangladesh": [
        "Channel I",
        "G TV",
        "Jamuna TV",
        "NTV",
        "Somoy TV"
    ],
    "Indian Bangla": [
        "Colors Bangla",
        "DD Bangla",
        "Jalsha Movies",
        "Star Jalsha",
        "Zee Bangla"
    ],
    "Indian Movies": [
        "B4U Movies",
        "Colors Cineplex",
        "Goldmines",
        "Sony Max HD",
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
        "Discover Pakistan",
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
    "Documentary & Wildlife": [
        "Animal Planet",
        "BBC Earth",
        "Discovery Bangla",
        "Love Nature",
        "Nat Geo TV"
    ],
    "Kids": [
        "Cartoon Network",
        "Disney Channel",
        "Disney Jr",
        "Nick Bangla",
        "Pogo"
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
        "Star Sports 1",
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
    source_path = Path(str(relative))
    if not source_path.is_file():
        return None

    # Bake a dark canvas into the logo itself. GitHub sanitizes some table
    # styling in README views, so image-level backgrounds render consistently
    # on mobile, desktop, and both light/dark themes.
    source_bytes = source_path.read_bytes()
    mime_type = mimetypes.guess_type(source_path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(source_bytes).decode("ascii")
    digest = __import__("hashlib").sha256(str(relative).encode("utf-8")).hexdigest()[:16]
    wrapper = SHOWCASE_ASSETS / f"{digest}.svg"
    wrapper.parent.mkdir(parents=True, exist_ok=True)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        'width="256" height="192" viewBox="0 0 256 192">'
        '<rect width="256" height="192" rx="14" fill="#252b35"/>'
        '<rect x="1" y="1" width="254" height="190" rx="13" fill="none" stroke="#566171" stroke-width="2"/>'
        f'<image x="12" y="12" width="232" height="168" preserveAspectRatio="xMidYMid meet" '
        f'xlink:href="data:{mime_type};base64,{encoded}"/>'
        '</svg>'
    )
    if not wrapper.exists() or wrapper.read_text(encoding="utf-8") != svg:
        wrapper.write_text(svg, encoding="utf-8", newline="\\n")
    return RAW_PREFIX + wrapper.as_posix()

def build_section(channels):
    counts = Counter(group for group, _, _ in channels)
    lookup = {(group, name): logo for group, name, logo in channels}
    lines = [
        START,
        "## 🖼️ Explore the Channel Collection",
        "",
        "A visual selection of five featured channels from each playlist group.",
        "",
    ]
    for group, label in GROUPS:
        if group not in FEATURED_CHANNELS:
            continue
        total = counts[group]
        if not total:
            continue
        featured = []
        for name in FEATURED_CHANNELS[group]:
            logo = lookup.get((group, name), "")
            safe_url = local_logo_url(logo)
            if safe_url:
                featured.append((name, safe_url))
        if len(featured) != 5:
            raise SystemExit(
                f"Expected 5 verified featured logos for {group}, found {len(featured)}."
            )
        lines.extend([f"### {label}", "", '<table><tr>'])
        for name, safe_url in featured:
            lines.append(
                '<td align="center" valign="middle" bgcolor="#171b24" width="16.66%" '
                'style="padding:12px;">'
                f'<img src="{safe_url}" alt="{name} channel logo" width="128"></td>'
            )
        remaining = max(0, total - len(featured))
        if remaining:
            lines.append(
                '<td align="center" valign="middle" bgcolor="#171b24" width="16.66%">'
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
