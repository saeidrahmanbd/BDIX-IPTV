"""Private EPG source diagnostics must reveal status, never credentials or URLs."""
import os
import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError, URLError
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from epg_coverage import source_error


class PrivateEpgSourceDiagnosticTests(unittest.TestCase):
    def test_http_status_is_visible_without_private_url_or_token(self):
        private_url = "https://m3u4u.com/epg/THIS_IS_A_PRIVATE_TOKEN"
        error = HTTPError(private_url, 403, "Forbidden", hdrs=None, fp=None)
        with patch.dict(os.environ, {"M3U4U_XMLTV_URL": private_url}):
            message = source_error(private_url, error)
        self.assertEqual(message, "HTTPError HTTP 403")
        self.assertNotIn("m3u4u.com", message)
        self.assertNotIn("PRIVATE_TOKEN", message)

    def test_network_error_reports_only_exception_class_for_private_source(self):
        private_url = "https://m3u4u.com/epg/THIS_IS_A_PRIVATE_TOKEN"
        with patch.dict(os.environ, {"M3U4U_XMLTV_URL": private_url}):
            message = source_error(private_url, URLError("connection failed"))
        self.assertEqual(message, "URLError")
        self.assertNotIn("PRIVATE_TOKEN", message)


if __name__ == "__main__":
    unittest.main()
