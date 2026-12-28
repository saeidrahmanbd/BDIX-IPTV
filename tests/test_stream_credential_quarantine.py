import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from stream_credential_policy import (
    classify_sensitive_stream_url,
    is_static_scn_route_selector,
    signed_access_query_keys,
    unquarantined_sensitive_stream_rows,
)
import restore_protected_review as protected_review
import quarantine_credential_streams as quarantine


class StreamCredentialPolicyTests(unittest.TestCase):
    def test_xtream_account_secret_path_is_classified(self):
        self.assertEqual(
            classify_sensitive_stream_url("http://provider.example/live/account123/password456/123.ts"),
            "xtream-credential-path",
        )

    def test_signed_hdnts_parameter_is_classified_without_exposing_value(self):
        url = "https://cdn.example/live.m3u8?hdnts=st=1~exp=1900000000~acl=*~hmac=private"
        self.assertEqual(classify_sensitive_stream_url(url), "signed-access-query")
        self.assertEqual(signed_access_query_keys(url), ["hdnts"])

    def test_static_scn_route_marker_is_not_an_auth_token(self):
        url = "https://cdn.example/live.m3u8?token=scn"
        self.assertTrue(is_static_scn_route_selector(url))
        self.assertEqual(classify_sensitive_stream_url(url), "")

    def test_regular_hls_and_unrelated_query_are_not_classified(self):
        self.assertEqual(
            classify_sensitive_stream_url("https://cdn.example/hls/live/2015525/channel/index.m3u8?width=720"),
            "",
        )

    def test_review_quarantine_is_not_a_publication_blocker(self):
        rows = [
            ("Primary signed", "Sports", "https://cdn.example/live.m3u8?hdnts=opaque"),
            ("Quarantined signed", "Review", "https://cdn.example/live.m3u8?hdnts=opaque"),
            ("Backup credentials", "Backup", "http://provider.example/live/a/b/123.ts"),
        ]
        self.assertEqual(
            unquarantined_sensitive_stream_rows(rows),
            [rows[0], rows[2]],
        )

    def test_sensitive_primary_and_backup_review_migrations_are_authorized(self):
        review_info = '#EXTINF:-1 tvg-name="Credential" group-title="Review",Credential'
        urls = [
            "http://provider.example/live/account123/password456/123.ts",
            "https://cdn.example/live.m3u8?hdnts=opaque",
        ]
        for source_group in ("Sports", "Backup"):
            for url in urls:
                with self.subTest(source_group=source_group, url_type=classify_sensitive_stream_url(url)):
                    self.assertTrue(
                        protected_review.is_authorized_primary_to_review_migration(
                            review_info, url, source_group
                        )
                    )
        self.assertFalse(
            protected_review.is_authorized_primary_to_review_migration(
                review_info, "https://direct.example/live.m3u8", "Sports"
            )
        )
        self.assertFalse(
            protected_review.is_authorized_primary_to_review_migration(
                review_info, urls[0], "New Channels"
            )
        )

    def test_query_keys_are_case_insensitive(self):
        self.assertEqual(
            signed_access_query_keys("https://cdn.example/live.m3u8?HDNTS=opaque"),
            ["hdnts"],
        )


class CredentialStreamQuarantineTests(unittest.TestCase):
    def test_only_sensitive_routes_move_to_review_and_lose_channel_number(self):
        source = (
            "#EXTM3U\n"
            "#PLAYLIST-STUDIO-CATEGORIES:[\"Bangladesh\",\"Sports\",\"Backup\",\"Review\"]\n"
            "#EXTINF:-1 tvg-id=\"a.bd\" tvg-name=\"Direct\" tvg-chno=\"1\" group-title=\"Bangladesh\",Direct\n"
            "https://direct.example/live.m3u8\n"
            "#EXTINF:-1 tvg-id=\"b.bd\" tvg-name=\"Credential\" tvg-chno=\"2\" group-title=\"Bangladesh\",Credential\n"
            "http://provider.example/live/account123/password456/123.ts\n"
            "#EXTINF:-1 tvg-id=\"c.in\" tvg-name=\"Signed\" group-title=\"Backup\",Signed\n"
            "https://cdn.example/live.m3u8?hdnts=opaque\n"
            "#EXTINF:-1 tvg-id=\"d.in\" tvg-name=\"Static Selector\" tvg-chno=\"3\" group-title=\"Sports\",Static Selector\n"
            "https://cdn.example/live.m3u8?token=scn\n"
            "#EXTINF:-1 tvg-id=\"e.in\" tvg-name=\"Existing Review\" group-title=\"Review\",Existing Review\n"
            "https://review.example/live.m3u8\n"
        )
        updated, counts, changed = quarantine.transform(source)
        self.assertEqual(changed, 2)
        self.assertEqual(counts["xtream-credential-path"], 1)
        self.assertEqual(counts["signed-access-query"], 1)
        self.assertIn('tvg-id="b.bd" tvg-name="Credential" group-title="Review"', updated)
        self.assertNotIn('tvg-chno="2"', updated)
        self.assertIn("account123/password456/123.ts", updated)
        self.assertIn('tvg-chno="1"', updated)
        self.assertIn('tvg-chno="3"', updated)
        self.assertEqual(updated.count('group-title="Review"'), 3)
        self.assertLess(updated.index("Existing Review"), updated.index("Credential"))

    def test_backup_route_is_quarantined_too(self):
        source = (
            "#EXTM3U\n"
            "#EXTINF:-1 tvg-id=\"b.bd\" tvg-name=\"Backup credential\" group-title=\"Backup\",Backup credential\n"
            "http://provider.example/live/account123/password456/123.ts\n"
        )
        updated, counts, changed = quarantine.transform(source)
        self.assertEqual(changed, 1)
        self.assertEqual(counts["xtream-credential-path"], 1)
        self.assertIn('group-title="Review"', updated)
        self.assertNotIn('group-title="Backup"', updated)

    def test_quarantine_is_idempotent(self):
        source = (
            "#EXTM3U\n"
            "#EXTINF:-1 tvg-id=\"b.bd\" tvg-name=\"Credential\" tvg-chno=\"2\" group-title=\"Bangladesh\",Credential\n"
            "http://provider.example/live/account123/password456/123.ts\n"
        )
        once, _, count = quarantine.transform(source)
        twice, _, second_count = quarantine.transform(once)
        self.assertEqual(count, 1)
        self.assertEqual(second_count, 0)
        self.assertEqual(once, twice)


if __name__ == "__main__":
    unittest.main()
