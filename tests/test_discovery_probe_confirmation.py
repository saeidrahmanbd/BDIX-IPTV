"""Probe confirmation: 404 is not proof of a dead stream on its own.

These tests run the real probe_url against a local HTTP server, so redirects,
Range handling and transient failures are exercised end to end without any
network access.
"""
import http.server
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_discovery_run as validation  # noqa: E402

HLS = b"#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-STREAM-INF:BANDWIDTH=800000\nvariant.m3u8\n"


class _Server:
    """Serves scripted responses per path; records every request's headers."""

    def __init__(self, script, range_hostile=()):
        self.script = {k: list(v) for k, v in script.items()}
        self.range_hostile = set(range_hostile)
        self.seen = []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                outer.seen.append((self.path, self.headers.get("Range")))
                if self.path in outer.range_hostile:
                    # Origin rejects Range requests but serves the playlist without it.
                    if self.headers.get("Range"):
                        step = ("status", 404, b"")
                    else:
                        step = ("status", 200, HLS)
                else:
                    queue = outer.script.get(self.path)
                    step = queue.pop(0) if queue else ("status", 404, b"")
                kind = step[0]
                if kind == "status":
                    self.send_response(step[1])
                    self.send_header("Content-Type", "text/plain")
                    self.send_header("Content-Length", str(len(step[2])))
                    self.end_headers()
                    self.wfile.write(step[2])
                elif kind == "redirect":
                    self.send_response(302)
                    self.send_header("Location", step[1])
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                elif kind == "hang":
                    import time
                    time.sleep(step[1])

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return f"http://127.0.0.1:{self.httpd.server_address[1]}"

    def __exit__(self, *exc):
        self.httpd.shutdown()
        self.httpd.server_close()


NO_SLEEP = lambda _seconds: None  # noqa: E731


class ProbeConfirmationTests(unittest.TestCase):
    def test_persistent_404_is_confirmed_dead(self):
        with _Server({"/gone.m3u8": [("status", 404, b"")] * 3}) as base:
            status, reason = validation.probe_url(base + "/gone.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "dead")
        self.assertIn("confirmed by 3 independent attempts", reason)

    def test_transient_404_then_live_stream_is_verified(self):
        # A single 404 from a CDN edge must not remove a live channel.
        with _Server({"/live.m3u8": [("status", 404, b""), ("status", 200, HLS)]}) as base:
            status, _ = validation.probe_url(base + "/live.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "verified")

    def test_range_hostile_origin_is_verified_without_range(self):
        # Origin returns 404 whenever a Range header is sent, but serves the
        # playlist normally without it. The alternating attempts must find it.
        with _Server({}, range_hostile=["/range.m3u8"]) as base:
            status, _ = validation.probe_url(base + "/range.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "verified")

    def test_mixed_404_and_timeout_is_not_removed(self):
        # An inconclusive attempt means the candidate is kept for review,
        # never deleted as dead.
        script = {"/flaky.m3u8": [("status", 404, b""), ("status", 503, b""), ("status", 404, b"")]}
        with _Server(script) as base:
            status, _ = validation.probe_url(base + "/flaky.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "unknown")

    def test_redirect_is_followed_to_live_playlist(self):
        script = {
            "/old.m3u8": [("redirect", "/moved/live.m3u8")],
            "/moved/live.m3u8": [("status", 200, HLS)],
        }
        with _Server(script) as base:
            status, _ = validation.probe_url(base + "/old.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "verified")

    def test_forbidden_stays_inconclusive_not_dead(self):
        with _Server({"/geo.m3u8": [("status", 403, b"")] * 3}) as base:
            status, _ = validation.probe_url(base + "/geo.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "unknown")

    def test_html_error_page_with_200_is_dead(self):
        html = b"<!doctype html><html>not a stream</html>"
        with _Server({"/fake.m3u8": [("status", 200, html)] * 3}) as base:
            status, _ = validation.probe_url(base + "/fake.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "dead")

    def test_connection_failure_is_inconclusive_not_dead(self):
        # Nothing listening on the port: a connection failure, never a 404.
        import socket
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        status, _ = validation.probe_url(f"http://127.0.0.1:{port}/x.m3u8", sleep=NO_SLEEP)
        self.assertEqual(status, "unknown")


if __name__ == "__main__":
    unittest.main()
