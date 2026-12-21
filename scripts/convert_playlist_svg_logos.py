#!/usr/bin/env python3
"""Convert only SVG logos referenced by IPTV-Playlist.m3u and update tvg-logo URLs."""
from pathlib import Path
import re
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = ROOT / "IPTV-Playlist.m3u"
LOGO_DIR = ROOT / "logos"
URL_RE = re.compile(r'(tvg-logo=")([^"]+\.svg)(")', re.IGNORECASE)

text = PLAYLIST.read_text(encoding="utf-8")
matches = list(URL_RE.finditer(text))
sources = sorted({match.group(2) for match in matches})
if not sources:
    raise SystemExit("No playlist-referenced SVG logos found; refusing an empty conversion.")

converted = {}
for url in sources:
    rel = url.split("/logos/", 1)[-1]
    if rel == url or "/" in rel or "\\" in rel:
        raise SystemExit(f"Unexpected logo URL path: {url}")
    source = LOGO_DIR / rel
    target = source.with_suffix(".png")
    if not source.is_file():
        raise SystemExit(f"Referenced SVG does not exist: {source}")
    cairosvg.svg2png(url=str(source), write_to=str(target), output_width=512, output_height=512)
    if not target.is_file() or target.stat().st_size < 100:
        raise SystemExit(f"PNG conversion failed or produced invalid output: {target}")
    converted[url] = url[:-4] + ".png"

updated = URL_RE.sub(lambda m: m.group(1) + converted[m.group(2)] + m.group(3), text)
if updated == text:
    raise SystemExit("Playlist metadata was not changed despite SVG references.")
PLAYLIST.write_text(updated, encoding="utf-8", newline="\n")

# Validate every converted reference resolves to a PNG and no referenced SVG remains.
for old, new in converted.items():
    rel = new.split("/logos/", 1)[-1]
    target = LOGO_DIR / rel
    if not target.is_file():
        raise SystemExit(f"Updated playlist points to missing PNG: {target}")
if URL_RE.search(updated):
    raise SystemExit("An SVG logo reference remains in IPTV-Playlist.m3u.")

print(f"Converted {len(converted)} playlist-referenced SVG logos:")
for old, new in converted.items():
    print(f"{old} -> {new}")
