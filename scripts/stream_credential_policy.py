#!/usr/bin/env python3
"""Classification rules for public stream URLs containing access credentials."""
import re
from urllib.parse import parse_qsl, urlsplit

XTREAM_CREDENTIAL_PATH = re.compile(
    r"/live/[^/?#]+/[^/?#]+/[^/?#]+\.ts(?:[?#]|$)", re.I
)
AUTH_QUERY_KEYS = {
    "hdnts", "token", "access_token", "auth_token", "sig", "signature",
    "jwt", "session", "key", "authorization", "auth",
}


def is_xtream_credential_path(url):
    """True only for the Xtream-style /live/account/password/channel.ts form."""
    try:
        return bool(XTREAM_CREDENTIAL_PATH.search(urlsplit(str(url or "")).path))
    except (TypeError, ValueError):
        return False


def query_pairs(url):
    try:
        return [(key.casefold(), value) for key, value in parse_qsl(
            urlsplit(str(url or "")).query, keep_blank_values=True
        )]
    except (TypeError, ValueError):
        return []


def is_static_scn_route_selector(url):
    """The exact token=scn marker is a static route selector, not an auth token."""
    pairs = query_pairs(url)
    token_values = [value for key, value in pairs if key == "token"]
    other_auth = [key for key, _ in pairs if key in AUTH_QUERY_KEYS and key != "token"]
    return (
        len(token_values) == 1
        and token_values[0].casefold() == "scn"
        and not other_auth
    )


def signed_access_query_keys(url):
    """Return true authentication/signature parameter names, never their values."""
    keys = {key for key, _ in query_pairs(url) if key in AUTH_QUERY_KEYS}
    if is_static_scn_route_selector(url):
        keys.discard("token")
    return sorted(keys)


def classify_sensitive_stream_url(url):
    """Classify credential paths before signed query tokens."""
    if is_xtream_credential_path(url):
        return "xtream-credential-path"
    if signed_access_query_keys(url):
        return "signed-access-query"
    return ""


def unquarantined_sensitive_stream_rows(rows):
    """Return sensitive (name, group, URL) rows that are not in Review quarantine."""
    return [row for row in rows if str(row[1] or "").strip() != "Review"]
