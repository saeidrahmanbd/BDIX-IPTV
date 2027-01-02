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
        self.assertEqual(run(403, "http://h/a.m3u8?expires=1000000000"), "EXPIRED_URL")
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


class Media(unittest.TestCase):
    PLAYLIST = b"#EXTM3U\n#EXTINF:4,\ns.ts\n"

    def segment(self, data, playlist=None):
        return run({"http://h/a.m3u8": playlist or self.PLAYLIST, "http://h/s.ts": data})

    def test_malformed_hls(self):
        for body in (b"#EXTM3U\n", b"#EXTM3U\nnotes.txt\n",
                     b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\n", b"{\"error\": \"#EXTM3U\"}"):
            self.assertEqual(run({"http://h/a.m3u8": body}), "INVALID_MEDIA", body)

    def test_html_error_payloads_and_invalid_segments(self):
        self.assertEqual(run({"http://h/a.m3u8": b"\n<!DOCTYPE html><title>403</title>"}), "INVALID_MEDIA")
        self.assertEqual(self.segment(b"<html>denied</html>"), "TEMPORARY_FAILURE")
        self.assertEqual(self.segment(b"Access denied " * 100), "INVALID_MEDIA")
        self.assertEqual(self.segment(b"\x00" * 4096), "INVALID_MEDIA")
        self.assertEqual(self.segment(b"G" * 100), "INVALID_MEDIA")

    def test_plausible_containers(self):
        self.assertEqual(self.segment(b"\x00\x00\x00\x18ftypiso6" + b"\x00" * 64), "VERIFIED_LIVE")
        self.assertEqual(self.segment(b"ID3\x04" + b"\x00" * 64), "VERIFIED_LIVE")

    def test_encrypted_and_drm(self):
        aes = b'#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="k"\n#EXTINF:4,\ns.ts\n'
        drm = b'#EXTM3U\n#EXT-X-KEY:METHOD=SAMPLE-AES,URI="k"\n#EXTINF:4,\ns.ts\n'
        self.assertEqual(self.segment(b"\x9a" * 4096, aes), "GEO_OR_NETWORK_UNCONFIRMED")
        self.assertEqual(self.segment(b"\x9a" * 4096, drm), "AUTH_REQUIRED")

    def test_second_variant_is_tried(self):
        master = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\nmissing.m3u8\n#EXT-X-STREAM-INF:BANDWIDTH=2\nb.m3u8\n"

        def fetch(url, headers):
            pages = {"http://h/a.m3u8": master, "http://h/b.m3u8": self.PLAYLIST, "http://h/s.ts": b"G" * 400}
            if url not in pages:
                raise urllib.error.HTTPError(url, 404, "x", {}, None)
            return url, pages[url]

        self.assertEqual(s.check("http://h/a.m3u8", fetch=fetch, sleep=lambda _: None)[0], "VERIFIED_LIVE")

    def test_redirects(self):
        self.assertEqual(run(302), "INVALID_MEDIA")

        def fetch(url, headers):
            pages = {"http://h/a.m3u8": ("http://cdn/x/index.m3u8", self.PLAYLIST),
                     "http://cdn/x/s.ts": ("http://cdn/x/s.ts", b"G" * 400)}
            return pages[url]

        self.assertEqual(s.check("http://h/a.m3u8", fetch=fetch)[0], "VERIFIED_LIVE")

    def test_expiry_needs_an_exact_parameter(self):
        self.assertIsNone(s.expiry_time("http://h/a.m3u8?type=1000000000&name=x"))
        self.assertEqual(run(403, "http://h/a.m3u8?hdnts=exp=1000000000~hmac=x"), "EXPIRED_URL")
        self.assertEqual(run(403, "http://h/a.m3u8?e=4000000000"), "GEO_OR_NETWORK_UNCONFIRMED")

    def test_one_missing_response_is_not_permanent(self):
        seen = []

        def fetch(url, headers):
            seen.append(url)
            raise urllib.error.HTTPError(url, 404 if len(seen) < 3 else 503, "x", {}, None)

        self.assertEqual(s.check("http://h/a.m3u8", fetch=fetch, sleep=lambda _: None)[0], "TEMPORARY_FAILURE")


class ManualList(unittest.TestCase):
    def test_short_names_need_an_id_match(self):
        self.assertEqual(r.identity_level("ntv", "", "NTV.bd", "bd"), "name only")
        self.assertEqual(r.identity_level("ntv", "NTV.bd@SD", "NTV.bd", "bd"), "ID match")
        self.assertEqual(r.identity_level("ekusheytv", "", "EkusheyTV.bd", "bd"), "Bangladesh context")

    def test_duplicate_paths_and_expiring_links(self):
        urls = ["http://a/x/ntv/index.m3u8", "http://b/x/ntv/index.m3u8", "http://c/live/index.m3u8",
                "http://d/live/index.m3u8"]
        self.assertEqual(r.duplicate_paths(urls), [[0, 1]])
        self.assertFalse(r.safe("http://h/a.m3u8?expires=4000000000"))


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
