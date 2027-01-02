#!/usr/bin/env python3
"""Evidence-based stream status. Only a repeated 404/410 means definitively dead."""
from __future__ import annotations
import time, urllib.error, urllib.parse, urllib.request

UA = "Mozilla/5.0 (compatible; BDIX-IPTV-Discovery-Validator/1.0)"


def _get(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*", **headers})
    with urllib.request.urlopen(req, timeout=10) as response:
        return response.geturl(), response.read(262144 if ".m3u8" in url else 4096)


def _attempt(url, headers, fetch, depth=0):
    try:
        final, body = fetch(url, headers)
    except urllib.error.HTTPError as exc:
        expiry = any(k in url.casefold() for k in ("expires=", "exp=", "e="))
        if exc.code in (401, 403) and expiry:
            return "EXPIRED_URL", f"HTTP {exc.code} on a time-limited address"
        if exc.code == 401:
            return "AUTH_REQUIRED", "HTTP 401"
        if exc.code == 403:
            return "GEO_OR_NETWORK_UNCONFIRMED", "HTTP 403"
        if exc.code in (404, 410):
            return "DEFINITIVELY_DEAD", f"HTTP {exc.code}"
        return "TEMPORARY_FAILURE", f"HTTP {exc.code}"
    except Exception as exc:
        return "GEO_OR_NETWORK_UNCONFIRMED", f"no connection: {type(exc).__name__}"
    head = body.lstrip()[:2048].lower()
    if head.startswith((b"<!doctype", b"<html", b"<head")):
        return "INVALID_MEDIA", "HTML page instead of a stream"
    if b"#extm3u" not in head:
        if len(body) >= 376 and body[0] == 0x47 and body[188] == 0x47:
            return "VERIFIED_LIVE", "transport stream data"
        return "INVALID_MEDIA", "not HLS or transport stream"
    text = body.decode("utf-8", "replace")
    uris = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
    if not uris:
        return "INVALID_MEDIA", "playlist lists no media"
    if "#EXT-X-ENDLIST" in text:
        return "INVALID_MEDIA", "finite playlist, not live"
    if "#EXT-X-STREAM-INF" in text:
        if depth >= 2:
            return "INVALID_MEDIA", "variant nesting too deep"
        return _attempt(urllib.parse.urljoin(final, uris[0]), headers, fetch, depth + 1)
    try:
        _, segment = fetch(urllib.parse.urljoin(final, uris[-1]), headers)
    except Exception as exc:
        return "TEMPORARY_FAILURE", f"segment failed: {type(exc).__name__}"
    if not segment or segment.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
        return "TEMPORARY_FAILURE", "segment empty or error page"
    return "VERIFIED_LIVE", "playlist and media segment retrieved"


def check(url, headers=None, attempts=3, fetch=_get, sleep=time.sleep):
    """First live result wins; dead only if every attempt said dead."""
    results = []
    for n in range(attempts):
        if n:
            sleep(2 * n)
        status, reason = _attempt(url, headers or {}, fetch)
        if status in ("VERIFIED_LIVE", "AUTH_REQUIRED", "EXPIRED_URL"):
            return status, reason
        results.append((status, reason))
    live = [r for r in results if r[0] != "DEFINITIVELY_DEAD"]
    return live[-1] if live else results[-1]
