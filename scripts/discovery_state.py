#!/usr/bin/env python3
"""Feed health, change detection and a retry cooldown for dead links.

Persisted only when IPTV_DISCOVERY_STATE names a file. Links are stored as
hashes. Only a confirmed-dead result starts a cooldown; temporary, blocked and
timed-out links are retried on the next run.
"""
from __future__ import annotations
import hashlib, json, os
from datetime import date, timedelta
from pathlib import Path

COOLDOWN_DAYS = 7


def _path():
    value = os.environ.get("IPTV_DISCOVERY_STATE", "").strip()
    return Path(value) if value else None


def _digest(text):
    return hashlib.sha256(str(text).encode()).hexdigest()[:20]


def load():
    path = _path()
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path and path.exists() else {}
    except (OSError, ValueError):
        data = {}
    return {"feeds": data.get("feeds", {}), "dead": data.get("dead", {})}


def save(state):
    path = _path()
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def record_feed(state, url, entries, error, today=None):
    today = (today or date.today()).isoformat()
    feed = state["feeds"].setdefault(url, {})
    if error:
        feed["consecutive_failures"] = feed.get("consecutive_failures", 0) + 1
        return "failed"
    digest = _digest("\n".join(sorted(item[2] for item in entries)))
    changed = digest != feed.get("digest")
    feed.update(digest=digest, records=len(entries), last_success=today, consecutive_failures=0)
    if changed:
        feed["last_changed"] = today
    return "changed" if changed else "unchanged"


def cooling(state, url_key, today=None):
    seen = state["dead"].get(_digest(url_key))
    return bool(seen) and (today or date.today()) - date.fromisoformat(seen) < timedelta(days=COOLDOWN_DAYS)


def record_dead(url_keys, today=None):
    if not _path():
        return
    now = today or date.today()
    state = load()
    state["dead"] = {k: v for k, v in state["dead"].items()
                     if now - date.fromisoformat(v) < timedelta(days=COOLDOWN_DAYS)}
    state["dead"].update({_digest(k): now.isoformat() for k in url_keys})
    save(state)
