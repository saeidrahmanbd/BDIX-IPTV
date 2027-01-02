import sys, unittest, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stream_status as s
import bd_alternative_research as r


def run(outcome, url="http://h/a.m3u8"):
    def fetch(u, headers):
        if isinstance(outcome, int):
            raise urllib.error.HTTPError(u, outcome, "x", {}, None)
        if isinstance(outcome, Exception):
            raise outcome
        return u, outcome.get(u, b"")
    return s.check(url, fetch=fetch, sleep=lambda _: None)[0]


class Status(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(run(404), "DEFINITIVELY_DEAD")
        self.assertEqual(run(403), "GEO_OR_NETWORK_UNCONFIRMED")
        self.assertEqual(run(503), "TEMPORARY_FAILURE")
        self.assertEqual(run(401), "AUTH_REQUIRED")
        self.assertEqual(run(403, "http://h/a.m3u8?expires=1"), "EXPIRED_URL")
        self.assertEqual(run(TimeoutError()), "GEO_OR_NETWORK_UNCONFIRMED")
        self.assertEqual(run({"http://h/a.m3u8": b"<html>"}), "INVALID_MEDIA")
        self.assertEqual(run({"http://h/a.m3u8": b"#EXTM3U\n#EXTINF:4,\ns.ts\n", "http://h/s.ts": b"G" * 400}),
                         "VERIFIED_LIVE")


class State(unittest.TestCase):
    def test_cooldown_expires_and_changes_are_detected(self):
        import os, tempfile
        from datetime import date
        from unittest.mock import patch
        import discovery_state as st
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"IPTV_DISCOVERY_STATE": tmp + "/s.json"}):
            st.record_dead(["http://h/a"], today=date(2027, 1, 1))
            self.assertTrue(st.cooling(st.load(), "http://h/a", today=date(2027, 1, 7)))
            self.assertFalse(st.cooling(st.load(), "http://h/a", today=date(2027, 1, 8)))
        state = {"feeds": {}, "dead": {}}
        row = [({}, "n", "http://h/a")]
        self.assertEqual(st.record_feed(state, "f", row, None), "changed")
        self.assertEqual(st.record_feed(state, "f", row, None), "unchanged")
        self.assertEqual(st.record_feed(state, "f", [], "boom"), "failed")


class Identity(unittest.TestCase):
    def test_aliases_are_explicit_and_similar_names_stay_apart(self):
        self.assertEqual(r.key("Somoy News TV (1080p)"), r.key("Somoy TV"))
        self.assertNotEqual(r.key("Sananda"), r.key("Sananda TV"))

    def test_tokens_and_credentials_are_unsafe(self):
        self.assertFalse(r.safe("http://h/live/u/p/1.ts"))
        self.assertFalse(r.safe("http://h/a.m3u8?token=1"))


if __name__ == "__main__":
    unittest.main()


def test_bd_research_identity_and_portal_links():
    import bd_alternative_research as r
    d = r.d
    assert d.has_account_credentials("http://h.example/live.ts?uid=1&deviceMac=00:11")
    assert d.has_account_credentials("https://h.example/index.m3u8?e=2077050299&s=abc")
    assert r.identity({}, "Global TV", "https://cdn.example.mn/a.m3u8", None) == "foreign"
    assert r.identity({"tvg-id": "News24.al"}, "News 24", "https://h.example.com/a.m3u8", None) == "foreign"
    assert r.identity({}, "n-tv", "https://h.example.com/a.m3u8", "Bangladesh") == "foreign"
    assert r.identity({"group-title": "Bangla"}, "NTV", "https://h.example.com/a.m3u8", None) == "bd"
    assert r.identity({}, "NTV", "https://h.example.com/a.m3u8", None) == "name-only"
