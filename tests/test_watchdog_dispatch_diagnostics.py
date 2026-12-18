"""Watchdog dispatch failures must be explicit, diagnosable and secret-free."""
import io
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import discovery_schedule_guard as guard  # noqa: E402

SECRET = "ghs_SUPERSECRETVALUE123"


def _forbidden(detail):
    return HTTPError(
        url="https://api.github.com/x",
        code=403,
        msg="Forbidden",
        hdrs={},
        fp=io.BytesIO(detail.encode("utf-8")),
    )


class DispatchDiagnosticsTests(unittest.TestCase):
    def _client(self, source):
        with patch.dict(os.environ, {"WATCHDOG_TOKEN_SOURCE": source}):
            return guard.GitHubActions("saeidrahmanbd/BDIX-IPTV", SECRET)

    def test_integration_403_names_github_token_source_and_hides_value(self):
        client = self._client("github-token")
        err = _forbidden('{"message":"Resource not accessible by integration"}')
        with patch.object(guard, "urlopen", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                client.dispatch("new-channel-discovery.yml")
        message = str(ctx.exception)
        self.assertIn("HTTP 403", message)
        self.assertIn("github-token credential", message)
        self.assertIn("workflow_dispatch", message)
        self.assertNotIn(SECRET, message)

    def test_secret_token_source_is_reported_as_secret(self):
        client = self._client("secret")
        err = _forbidden('{"message":"Resource not accessible by personal access token"}')
        with patch.object(guard, "urlopen", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                client.dispatch("international-channel-discovery.yml")
        self.assertIn("secret credential", str(ctx.exception))
        self.assertNotIn(SECRET, str(ctx.exception))

    def test_refused_dispatch_is_not_mistaken_for_a_rate_limit(self):
        client = self._client("github-token")
        err = _forbidden('{"message":"Resource not accessible by integration"}')
        with patch.object(guard, "urlopen", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                client.dispatch("new-channel-discovery.yml")
        self.assertFalse(guard.is_rate_limit_error(ctx.exception))

    def test_real_rate_limit_still_classified_as_rate_limit(self):
        client = self._client("github-token")
        err = _forbidden("API rate limit exceeded for installation ID 1.")
        with patch.object(guard, "urlopen", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                client.dispatch("new-channel-discovery.yml")
        self.assertTrue(guard.is_rate_limit_error(ctx.exception))

    def test_successful_dispatch_sends_no_error(self):
        client = self._client("secret")

        class _Ok:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self):
                return b""

        with patch.object(guard, "urlopen", return_value=_Ok()):
            client.dispatch("new-channel-discovery.yml")


if __name__ == "__main__":
    unittest.main()
