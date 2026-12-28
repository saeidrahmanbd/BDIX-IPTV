"""Amar Bangla is an Indian channel in every playlist and must never regress to Bangladesh."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

MASTER = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
INTERNATIONAL = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8")
EPG = (ROOT / "epg" / "epg.xml").read_text(encoding="utf-8")

CANONICAL_ID = "AamarBangla.in"
DIGITAL_ID = "AmarBanglaDigital.in"


def entries(text):
    """Yield (attribute-string, display name) for each #EXTINF line."""
    for line in text.splitlines():
        if line.startswith("#EXTINF"):
            attrs, _, name = line.partition(",")
            yield attrs, name.strip()


def attr(attrs, key):
    match = re.search(rf'{re.escape(key)}="([^"]*)"', attrs)
    return match.group(1) if match else None


def rows_with_id(text, tvg_id):
    return [(a, n) for a, n in entries(text) if attr(a, "tvg-id") == tvg_id]


class AmarBanglaIdentityTests(unittest.TestCase):
    def assert_indian_identity(self, text, label, tvg_id, expected_name):
        """Every stream row of this identity must be Indian. Several stream rows
        for one channel (primary plus a second source) are preserved by policy,
        so the row count is not fixed; the identity fields of each row are."""
        rows = rows_with_id(text, tvg_id)
        self.assertGreaterEqual(len(rows), 1, f"{label}: no {tvg_id} row")
        for attrs, name in rows:
            self.assertEqual(attr(attrs, "tvg-country"), "IN", f"{label}: {tvg_id} must be tvg-country=IN")
            self.assertEqual(attr(attrs, "channel-id"), tvg_id, f"{label}: channel-id must equal tvg-id")
            self.assertEqual(attr(attrs, "tvg-name"), expected_name, f"{label}: tvg-name drifted")
            self.assertEqual(name, expected_name, f"{label}: display name drifted")
            self.assertEqual(attr(attrs, "tvg-language"), "ben", f"{label}: language must be Bangla")
        return rows[0][0]

    def test_master_playlist_has_indian_identity(self):
        attrs = self.assert_indian_identity(MASTER, "Master", CANONICAL_ID, "Amar Bangla")
        self.assertEqual(attr(attrs, "group-title"), "Indian Bangla")

    def test_international_playlist_has_indian_identity(self):
        attrs = self.assert_indian_identity(INTERNATIONAL, "International", CANONICAL_ID, "Amar Bangla")
        self.assertEqual(attr(attrs, "group-title"), "Indian Bangla")

    def test_master_and_international_agree_on_identity_fields(self):
        master = rows_with_id(MASTER, CANONICAL_ID)[0][0]
        international = rows_with_id(INTERNATIONAL, CANONICAL_ID)[0][0]
        for key in ("tvg-id", "channel-id", "tvg-country", "tvg-name", "tvg-language", "group-title"):
            self.assertEqual(attr(master, key), attr(international, key), f"{key} differs between playlists")

    def test_digital_sibling_remains_indian_and_not_bangladesh(self):
        for label, text in (("Master", MASTER), ("International", INTERNATIONAL)):
            self.assert_indian_identity(text, label, DIGITAL_ID, "Amar Bangla Digital")

    def test_no_playlist_row_carries_the_old_bangladesh_identity(self):
        for label, text in (("Master", MASTER), ("International", INTERNATIONAL)):
            for attrs, name in entries(text):
                if "amar bangla" in name.casefold() or "amarbangla" in (attr(attrs, "tvg-id") or "").casefold():
                    self.assertNotEqual(attr(attrs, "tvg-country"), "BD", f"{label}: {name} classified as BD")
                    self.assertNotIn(
                        (attr(attrs, "tvg-id") or "").casefold(), {"amarbangla.bd"},
                        f"{label}: legacy amarbangla.bd identity present on {name}",
                    )

    def test_no_bangladesh_group_holds_amar_bangla(self):
        for label, text in (("Master", MASTER), ("International", INTERNATIONAL)):
            for attrs, name in entries(text):
                if "amar bangla" in name.casefold():
                    self.assertNotEqual(attr(attrs, "group-title"), "Bangladesh", f"{label}: {name}")

    def test_epg_channel_identity_matches_the_playlist_tvg_id(self):
        self.assertIn(f'<channel id="{CANONICAL_ID}">', EPG)
        self.assertRegex(EPG, rf'<channel id="{CANONICAL_ID}">\s*<display-name>Amar Bangla</display-name>')

    def test_logo_assets_exist_and_are_referenced_canonically(self):
        for logo in ("amar-bangla.png", "amar-bangla-digital.png"):
            self.assertTrue((ROOT / "logos" / logo).is_file(), logo)
        self.assertIn("https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/amar-bangla.png",
                      MASTER)

    def test_country_verifier_rejects_the_old_bangladesh_metadata(self):
        import country_verification as cv

        bd_row = {"tvg-id": "amarbangla.bd", "channel-id": "amarbangla.bd", "tvg-country": "BD"}
        self.assertFalse(cv.verify_country(bd_row, "Amar Bangla", feed_country="IN").ok)

        indian_row = {"tvg-id": CANONICAL_ID, "channel-id": CANONICAL_ID, "tvg-country": "IN"}
        self.assertTrue(cv.verify_country(indian_row, "Amar Bangla", feed_country="IN").ok)


if __name__ == "__main__":
    unittest.main()
