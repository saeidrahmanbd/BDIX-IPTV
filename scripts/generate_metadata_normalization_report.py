#!/usr/bin/env python3
"""Regenerate a read-only, current-state metadata report from the published playlist."""
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

PLAYLIST = Path("IPTV-Playlist.m3u")
REPORT = Path("reports/metadata-normalization.md")
ACTIVE_GROUPS = {"Bangladesh", "Indian Bangla", "Indian Movies", "Indian Music", "Indian Entertainment", "Pakistani", "International", "Documentary & Wildlife", "Kids", "Religious", "Sports"}
REVIEW_GROUPS = {"Backup", "Review", "Not Playing", "New Channels", "New Backups"}
ATTR = re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
RAW_BASE = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
LOGOS = Path("logos")


def parse_rows(text):
    rows, current = [], None
    for line in text.splitlines():
        if line.startswith("#EXTINF:"):
            current = {"info": line, "url": ""}
        elif current is not None and line.strip().startswith(("http://", "https://")):
            current["url"] = line.strip()
            current["meta"] = dict(ATTR.findall(current["info"]))
            rows.append(current)
            current = None
    return rows


def resolve_repository_logo(logo, logos_root=LOGOS):
    """Resolve repository-local and raw.githubusercontent.com logo references safely.

    A raw GitHub URL into this repository's /logos directory is a local asset
    reference too. External URLs are deliberately not treated as broken local
    files. Traversal and paths escaping the logo root are reported as invalid.
    """
    value = str(logo or "").strip()
    if not value:
        return "missing", None

    if value.startswith(RAW_BASE):
        relative = value[len(RAW_BASE):]
    elif value.startswith("logos/"):
        relative = value[len("logos/"):]
    else:
        if value.startswith(("http://", "https://")):
            return "external", None
        return "invalid", None

    relative = unquote(urlsplit(relative).path).lstrip("/")
    candidate_part = Path(relative)
    if not relative or candidate_part.is_absolute() or ".." in candidate_part.parts:
        return "invalid", None

    root = Path(logos_root).resolve()
    try:
        candidate = (root / candidate_part).resolve()
    except (OSError, RuntimeError, ValueError):
        return "invalid", None
    if candidate == root or root not in candidate.parents:
        return "invalid", None
    return "repository", candidate


def logo_reference_counts(rows, logos_root=LOGOS):
    """Return accurate repository, broken, external and invalid logo counts."""
    counts = {"repository": 0, "broken": 0, "external": 0, "invalid": 0}
    for row in rows:
        logo = row.get("meta", {}).get("tvg-logo", "").strip()
        kind, path = resolve_repository_logo(logo, logos_root)
        if kind == "repository":
            counts["repository"] += 1
            if path is None or not path.is_file():
                counts["broken"] += 1
        elif kind == "external":
            counts["external"] += 1
        elif kind == "invalid":
            counts["invalid"] += 1
    return counts


def main():
    raw = PLAYLIST.read_bytes()
    rows = parse_rows(raw.decode("utf-8-sig"))
    active = [r for r in rows if r["meta"].get("group-title", "").strip() in ACTIVE_GROUPS]
    review = [r for r in rows if r["meta"].get("group-title", "").strip() in REVIEW_GROUPS]
    missing_chno = sum(not r["meta"].get("tvg-chno", "").strip() for r in active)
    missing_logo = sum(not r["meta"].get("tvg-logo", "").strip() for r in rows)
    missing_country = sum(not r["meta"].get("tvg-country", "").strip() for r in active)
    missing_language = sum(not r["meta"].get("tvg-language", "").strip() for r in active)
    logo_counts = logo_reference_counts(rows, LOGOS)

    digest = hashlib.sha256(raw).hexdigest()
    lines = [
        "# Playlist Metadata Normalization", "",
        f"Generated: **{datetime.now(timezone.utc).isoformat(timespec='seconds')}**",
        f"Source playlist SHA-256: **{digest}**", "",
        "Read-only snapshot of the current playlist. It does not apply or imply any metadata changes.", "",
        f"- Complete EXTINF entries: **{len(rows)}**",
        f"- Active primary entries: **{len(active)}**",
        f"- Backup / Review / discovery review entries: **{len(review)}**",
        f"- Active entries missing tvg-chno: **{missing_chno}**",
        f"- Active entries missing tvg-country: **{missing_country}**",
        f"- Active entries missing tvg-language: **{missing_language}**",
        f"- Entries missing tvg-logo: **{missing_logo}**",
        f"- Local repository logo references: **{logo_counts['repository']}**",
        f"- Broken local logo references: **{logo_counts['broken']}**",
        f"- External logo references: **{logo_counts['external']}**",
        f"- Invalid / unsafe logo references: **{logo_counts['invalid']}**", "",
    ]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Current metadata report: {len(rows)} entries; playlist SHA-256 {digest}")


if __name__ == "__main__":
    main()
