#!/usr/bin/env python3
"""Validate the public BDIX-IPTV website's technical SEO and internal consistency.

Uses only the Python standard library. Network-dependent checks (live HTTP,
Core Web Vitals, Google indexing and search performance) belong in external
monitoring and webmaster tools, not this deterministic repository validator.
"""
from __future__ import annotations

from datetime import date
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://saeidrahmanbd.github.io/BDIX-IPTV/"
SITE_HOST = "saeidrahmanbd.github.io"
SITE_PATH = "/BDIX-IPTV/"
PAGES = {
    "index.html": {"canonical": BASE, "hreflang": {"en": BASE, "bn": BASE + "bangla-iptv.html", "x-default": BASE}},
    "playlists.html": {"canonical": BASE + "playlists.html", "hreflang": {"en": BASE + "playlists.html", "x-default": BASE + "playlists.html"}},
    "playlist-studio.html": {"canonical": BASE + "playlist-studio.html", "hreflang": {"en": BASE + "playlist-studio.html", "x-default": BASE + "playlist-studio.html"}},
    "bangla-iptv.html": {"canonical": BASE + "bangla-iptv.html", "hreflang": {"bn": BASE + "bangla-iptv.html", "en": BASE, "x-default": BASE}},
    "epg-guide.html": {"canonical": BASE + "epg-guide.html", "hreflang": {"en": BASE + "epg-guide.html", "x-default": BASE + "epg-guide.html"}},
    "sports-iptv.html": {"canonical": BASE + "sports-iptv.html", "hreflang": {"en": BASE + "sports-iptv.html", "x-default": BASE + "sports-iptv.html"}},
}
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
INDEXNOW_KEY_FILE = DOCS / "4e1c93ab76d25f0881a4b7c3e9d6205f.txt"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
BLOCK_START = {"address", "article", "aside", "blockquote", "div", "dl", "fieldset", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "nav", "ol", "p", "pre", "section", "table", "ul"}

class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.in_title = False
        self.meta: dict[str, str] = {}
        self.meta_duplicates: set[str] = set()
        self.canonical = ""
        self.og_url = ""
        self.h1_parts: list[list[str]] = []
        self._h1_current: list[str] | None = None
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.image_missing_alt: list[str] = []
        self.images: list[str] = []
        self.links: list[str] = []
        self.nav_depth = 0
        self.nav_links: list[str] = []
        self.hreflang: dict[str, str] = {}
        self.schema_blocks: list[str] = []
        self._schema_current: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        if tag == "nav":
            self.nav_depth += 1
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicate_ids.add(a["id"])
            self.ids.add(a["id"])
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                if key in self.meta:
                    self.meta_duplicates.add(key)
                self.meta[key] = a.get("content", "").strip()
            if a.get("property", "").lower() == "og:url":
                self.og_url = a.get("content", "").strip()
        elif tag == "link":
            rel = set(a.get("rel", "").lower().split())
            if "canonical" in rel:
                self.canonical = a.get("href", "").strip()
            if "alternate" in rel and a.get("hreflang") and a.get("href"):
                self.hreflang[a["hreflang"].lower()] = a["href"].strip()
        elif tag == "h1":
            self._h1_current = []
        elif tag == "img":
            self.images.append(a.get("src", ""))
            if not a.get("alt", "").strip():
                self.image_missing_alt.append(a.get("src", "(unknown image)"))
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._schema_current = []
        if tag in {"a", "area"} and a.get("href"):
            href = a["href"].strip()
            self.links.append(href)
            if self.nav_depth:
                self.nav_links.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == "nav" and self.nav_depth:
            self.nav_depth -= 1
        if tag == "title":
            self.in_title = False
        elif tag == "h1" and self._h1_current is not None:
            self.h1_parts.append(self._h1_current)
            self._h1_current = None
        elif tag == "script" and self._schema_current is not None:
            self.schema_blocks.append("".join(self._schema_current))
            self._schema_current = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self._h1_current is not None:
            self._h1_current.append(data)
        if self._schema_current is not None:
            self._schema_current.append(data)

    @property
    def title(self) -> str:
        return " ".join("".join(self.title_parts).split())

class NestingParser(HTMLParser):
    """Catch common unclosed/misnested tags while allowing standard void tags."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in VOID:
            return
        if tag == "p" and self.stack and self.stack[-1] == "p":
            self.stack.pop()
        if tag == "li" and self.stack and self.stack[-1] == "li":
            self.stack.pop()
        if tag in {"dt", "dd"} and self.stack and self.stack[-1] in {"dt", "dd"}:
            self.stack.pop()
        if tag in {"td", "th"} and self.stack and self.stack[-1] in {"td", "th"}:
            self.stack.pop()
        self.stack.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        return

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID:
            return
        if tag not in self.stack:
            self.errors.append(f"Unexpected closing </{tag}>")
            return
        if self.stack[-1] != tag:
            self.errors.append(f"Misnested </{tag}> while <{self.stack[-1]}> is still open")
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
        if self.stack:
            self.stack.pop()

    def finish(self) -> None:
        if self.stack:
            self.errors.append("Unclosed tags at end of file: " + ", ".join(self.stack[-12:]))

errors = 0
summaries: list[tuple[str, str, str]] = []

def fail(message: str) -> None:
    global errors
    errors += 1
    print(f"ERROR: {message}")

def local_file_for_url(url: str) -> Path | None:
    parsed = urlparse(url)
    if parsed.scheme in {"http", "https"}:
        if parsed.netloc != SITE_HOST or not parsed.path.startswith(SITE_PATH):
            return None
        relative = unquote(parsed.path[len(SITE_PATH):])
    else:
        relative = unquote(parsed.path)
    if not relative or relative.endswith("/"):
        relative += "index.html"
    target = (DOCS / relative).resolve()
    try:
        target.relative_to(DOCS.resolve())
    except ValueError:
        return None
    return target

def check_page(filename: str, config: dict[str, object]) -> None:
    path = DOCS / filename
    if not path.is_file():
        fail(f"Missing public page: docs/{filename}")
        return
    source = path.read_text(encoding="utf-8")
    parser = PageParser()
    parser.feed(source)
    nesting = NestingParser()
    nesting.feed(source)
    nesting.finish()
    for issue in nesting.errors:
        fail(f"docs/{filename} HTML structure: {issue}")

    title = parser.title
    description = parser.meta.get("description", "")
    robots = parser.meta.get("robots", "index,follow").lower()
    canonical = str(config["canonical"])
    if not 25 <= len(title) <= 65:
        fail(f"docs/{filename} title should be 25–65 characters; found {len(title)}.")
    if not 70 <= len(description) <= 160:
        fail(f"docs/{filename} meta description should be 70–160 characters; found {len(description)}.")
    if parser.canonical != canonical:
        fail(f"docs/{filename} canonical mismatch: {parser.canonical!r}")
    required_nav = {"./", "playlists.html", "playlist-studio.html", "bangla-iptv.html", "epg-guide.html", "sports-iptv.html"}
    missing_nav = sorted(required_nav - set(parser.nav_links))
    if missing_nav:
        fail(f"docs/{filename} main navigation is missing canonical landing-page links: {missing_nav}")
    if parser.og_url != canonical:
        fail(f"docs/{filename} og:url must match its canonical URL.")
    if "noindex" in robots:
        fail(f"docs/{filename} is marked noindex.")
    if len(parser.h1_parts) != 1:
        fail(f"docs/{filename} must have exactly one H1; found {len(parser.h1_parts)}.")
    if parser.duplicate_ids:
        fail(f"docs/{filename} has duplicate IDs: {sorted(parser.duplicate_ids)}")
    if parser.image_missing_alt:
        fail(f"docs/{filename} has images without alt text: {parser.image_missing_alt}")
    if parser.meta_duplicates:
        fail(f"docs/{filename} has duplicate metadata keys: {sorted(parser.meta_duplicates)}")

    required = ("og:title", "og:description", "og:image", "og:image:alt",
                "twitter:card", "twitter:title", "twitter:description",
                "twitter:image", "twitter:image:alt")
    for key in required:
        if not parser.meta.get(key):
            fail(f"docs/{filename} is missing {key}.")
    for key in ("og:title", "twitter:title"):
        if parser.meta.get(key) != title:
            fail(f"docs/{filename} {key} must match the HTML title.")
    for key in ("og:description", "twitter:description"):
        if parser.meta.get(key) != description:
            fail(f"docs/{filename} {key} must match the meta description.")
    if parser.hreflang != config["hreflang"]:
        fail(f"docs/{filename} hreflang mismatch. Expected={config['hreflang']}, found={parser.hreflang}")

    if not parser.schema_blocks:
        fail(f"docs/{filename} has no JSON-LD structured data.")
    for index, block in enumerate(parser.schema_blocks, 1):
        try:
            schema = json.loads(block)
            if not isinstance(schema, dict) or schema.get("@context") != "https://schema.org" or not schema.get("@type"):
                fail(f"docs/{filename} JSON-LD block {index} lacks Schema.org context or @type.")
            def inspect_schema(node: object) -> None:
                if isinstance(node, dict):
                    modified = node.get("dateModified")
                    if modified:
                        try:
                            if date.fromisoformat(str(modified)) > date.today():
                                fail(f"docs/{filename} JSON-LD dateModified is in the future: {modified}")
                        except ValueError:
                            fail(f"docs/{filename} has invalid JSON-LD dateModified: {modified}")
                    for value in node.values():
                        inspect_schema(value)
                elif isinstance(node, list):
                    for value in node:
                        inspect_schema(value)
            inspect_schema(schema)
        except json.JSONDecodeError as exc:
            fail(f"docs/{filename} JSON-LD block {index} is invalid: {exc}")

    for href in parser.links:
        if href.startswith(("mailto:", "tel:", "javascript:")):
            continue
        if href.startswith("#"):
            if unquote(href[1:]) not in parser.ids:
                fail(f"docs/{filename} has broken in-page link: {href}")
            continue
        parsed = urlparse(href)
        if parsed.scheme and parsed.scheme not in {"http", "https"}:
            continue
        if parsed.scheme in {"http", "https"} and parsed.netloc != SITE_HOST:
            continue
        target = local_file_for_url(href)
        if target is not None and not target.exists():
            fail(f"docs/{filename} has broken local link: {href}")
    for src in parser.images:
        target = local_file_for_url(src)
        if target is not None and not target.exists():
            fail(f"docs/{filename} has broken local image: {src}")

    summaries.append((filename, title, description))
    print(f"OK: {filename} — {title}")

for name, config in PAGES.items():
    check_page(name, config)

for label, values in (("title", [x[1].casefold() for x in summaries]),
                      ("meta description", [x[2].casefold() for x in summaries])):
    if len(values) != len(set(values)):
        fail(f"Public pages must have unique {label} values.")

try:
    tree = ET.parse(DOCS / "sitemap.xml")
    url_nodes = tree.findall(".//sm:url", SITEMAP_NS)
    locs = [node.findtext("sm:loc", default="", namespaces=SITEMAP_NS).strip() for node in url_nodes]
    expected = {str(config["canonical"]) for config in PAGES.values()}
    if set(locs) != expected or len(locs) != len(expected):
        fail(f"sitemap.xml must contain each canonical page exactly once. Missing={sorted(expected-set(locs))}, extra={sorted(set(locs)-expected)}")
    for node in url_nodes:
        lastmod = node.findtext("sm:lastmod", default="", namespaces=SITEMAP_NS).strip()
        if lastmod:
            try:
                if date.fromisoformat(lastmod) > date.today():
                    fail(f"sitemap.xml has future lastmod: {lastmod}")
            except ValueError:
                fail(f"sitemap.xml has invalid lastmod: {lastmod}")
    print(f"OK: sitemap.xml — {len(locs)} canonical pages")
except (ET.ParseError, OSError) as exc:
    fail(f"sitemap.xml is missing or invalid: {exc}")

try:
    text_urls = {line.strip() for line in (DOCS / "sitemap.txt").read_text(encoding="utf-8").splitlines() if line.strip()}
    expected = {str(config["canonical"]) for config in PAGES.values()}
    if text_urls != expected:
        fail(f"sitemap.txt URLs differ from canonical pages. Missing={sorted(expected-text_urls)}, extra={sorted(text_urls-expected)}")
    else:
        print(f"OK: sitemap.txt — {len(text_urls)} canonical pages")
except OSError as exc:
    fail(f"sitemap.txt is missing: {exc}")

try:
    key = INDEXNOW_KEY_FILE.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[a-fA-F0-9]{8,128}", key):
        fail("IndexNow key file must contain an 8–128 character hexadecimal key.")
    else:
        print("OK: IndexNow verification key file")
except OSError as exc:
    fail(f"IndexNow key file is missing: {exc}")

if errors:
    print(f"\nSEO validation failed with {errors} error(s).")
    sys.exit(1)
print("\nSEO validation passed.")
