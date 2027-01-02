#!/usr/bin/env python3
"""Evidence-based stream status. Only a repeated 404/410 means definitively dead."""
from __future__ import annotations
import re, time, urllib.error, urllib.parse, urllib.request

UA = "Mozilla/5.0 (compatible; BDIX-IPTV-Discovery-Validator/1.0)"


SEGMENT_BYTES = 4096
MAX_VARIANTS = 3
EXPIRY_KEYS = {"e", "exp", "expires", "expiry", "expire", "validto", "wsabstime"}


def expiry_time(url):
    """Latest-known expiry epoch named by the address, or None. Parameter names are matched exactly."""
    query = urllib.parse.urlparse(url).query
    times = []
    for key, value in urllib.parse.parse_qsl(query):
        if key.casefold() in EXPIRY_KEYS and re.fullmatch(r"\d{10}", value):
            times.append(int(value))
        times += [int(t) for t in re.findall(r"(?:^|~|&)exp=(\d{10})", value)]
    return min(times) if times else None


def media_kind(data):
    """Name the container the first bytes look like, or "" for anything else."""
    for offset in range(min(188, max(len(data) - 376, 0))):
        if data[offset] == data[offset + 188] == data[offset + 376] == 0x47:
            return "MPEG-TS"
    if data[4:8] in (b"ftyp", b"styp", b"moof", b"sidx"):
        return "fragmented MP4"
    if data[:3] == b"ID3" or (len(data) > 188 and data[0] == 0xFF and data[1] & 0xF6 in (0xF0, 0xF2)):
        return "packed audio"
    return ""


def _get(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*", **headers})
    with urllib.request.urlopen(req, timeout=10) as response:
        return response.geturl(), response.read(262144 if ".m3u8" in url else SEGMENT_BYTES)


def _is_html(body):
    return body.lstrip()[:200].lower().startswith((b"<!doctype", b"<html", b"<head", b"<body"))


def _attempt(url, headers, fetch, depth=0):
    expires = expiry_time(url)
    if expires and expires <= time.time():
        return "EXPIRED_URL", "the expiry time in the address has passed"
    try:
        final, body = fetch(url, headers)
    except urllib.error.HTTPError as exc:
        if 300 <= exc.code < 400:
            return "INVALID_MEDIA", "redirect loop or too many redirects"
        if exc.code in (401, 403) and expires:
            return "GEO_OR_NETWORK_UNCONFIRMED", f"HTTP {exc.code} on a time-limited address"
        if exc.code == 401:
            return "AUTH_REQUIRED", "HTTP 401"
        if exc.code == 403:
            return "GEO_OR_NETWORK_UNCONFIRMED", "HTTP 403"
        if exc.code in (404, 410):
            return "DEFINITIVELY_DEAD", f"HTTP {exc.code}"
        return "TEMPORARY_FAILURE", f"HTTP {exc.code}"
    except Exception as exc:
        return "GEO_OR_NETWORK_UNCONFIRMED", f"no connection: {type(exc).__name__}"
    if expiry_time(final) and expiry_time(final) <= time.time():
        return "EXPIRED_URL", "redirected to an expired address"
    if _is_html(body):
        return "INVALID_MEDIA", "HTML page instead of a stream"
    if not body.lstrip(b"\xef\xbb\xbf \r\n\t").startswith(b"#EXTM3U"):
        kind = media_kind(body)
        return ("VERIFIED_LIVE", f"{kind} data") if kind else ("INVALID_MEDIA", "not HLS or media data")
    text = body.decode("utf-8", "replace")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    uris = [line for line in lines if not line.startswith("#")]
    if "#EXT-X-ENDLIST" in text:
        return "INVALID_MEDIA", "finite playlist, not live"
    variants = [lines[i + 1] for i, line in enumerate(lines[:-1])
                if line.startswith("#EXT-X-STREAM-INF") and not lines[i + 1].startswith("#")]
    if "#EXT-X-STREAM-INF" in text:
        if not variants:
            return "INVALID_MEDIA", "master playlist lists no variant"
        if depth >= 2:
            return "INVALID_MEDIA", "variant nesting too deep"
        results = []
        for variant in variants[:MAX_VARIANTS]:
            result = _attempt(urllib.parse.urljoin(final, variant), headers, fetch, depth + 1)
            if result[0] == "VERIFIED_LIVE":
                return result
            results.append(result)
        alive = [r for r in results if r[0] != "DEFINITIVELY_DEAD"]
        if alive:
            return alive[-1]
        # Unchecked renditions may still work.
        return results[-1] if len(variants) <= MAX_VARIANTS else ("TEMPORARY_FAILURE", "checked variants are missing")
    if not uris or "#EXTINF" not in text:
        return "INVALID_MEDIA", "playlist lists no media segments"
    if re.search(r"#EXT-X-KEY:[^\n]*(SAMPLE-AES|KEYFORMAT=\"(?!identity))", text):
        return "AUTH_REQUIRED", "DRM-protected segments"
    try:
        _, segment = fetch(urllib.parse.urljoin(final, uris[-1]), headers)
    except Exception as exc:
        return "TEMPORARY_FAILURE", f"segment failed: {type(exc).__name__}"
    if not segment or _is_html(segment):
        return "TEMPORARY_FAILURE", "segment empty or error page"
    if re.search(r"#EXT-X-KEY:[^\n]*METHOD=AES-128", text):
        return "GEO_OR_NETWORK_UNCONFIRMED", "encrypted segments; content cannot be checked"
    kind = media_kind(segment)
    if not kind:
        return "INVALID_MEDIA", "segment is not recognizable media"
    return "VERIFIED_LIVE", f"live playlist and {kind} segment"


def inspect(url, headers=None, fetch=_get):
    """One attempt: (status, reason)."""
    return _attempt(url, headers or {}, fetch)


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
