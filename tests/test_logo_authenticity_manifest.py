import json
import sys
import unittest
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_logo_authenticity_manifest import asset_stem, provenance_for, write_manifest
from repair_playlist_logos import GENERIC_ASSETS


class LogoAuthenticityManifestTests(unittest.TestCase):

    def test_approved_generated_fallbacks_are_not_in_generic_blocklist(self):
        # Their acceptance is separately gated by exact provenance and
        # explicit unofficial-fallback disclosure in the workflow validator.
        for filename in (
            "generated-fallback-btv-news.png",
            "generated-fallback-channel-1.png",
            "generated-fallback-channel-16.png",
            "generated-fallback-channel-52.png",
        ):
            with self.subTest(filename=filename):
                self.assertNotIn(filename, GENERIC_ASSETS)
        self.assertIn("placeholder-btv-news.png", GENERIC_ASSETS)

    def test_converted_digest_suffix_retains_exact_asset_provenance(self):
        registry = {
            "IPTV-Playlist.m3u|custom.sample|Sample|logos/sample.svg": {
                "status": "third_party_verified",
                "source_url": "https://example.com/sample-logo.svg",
                "notes": "Exact sample asset source.",
            }
        }
        converted_logo = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/sample-converted-0123456789.png"
        source, match = provenance_for(
            registry, "IPTV-Playlist.m3u", {"tvg-id": "custom.sample"},
            "Sample", converted_logo
        )
        self.assertEqual(asset_stem(converted_logo), "sample")
        self.assertEqual(match, "same-asset-stem-format-conversion")
        self.assertEqual(source.get("status"), "third_party_verified")

    def test_classic_movies_fallback_is_explicitly_unofficial(self):
        registry = json.loads(
            (ROOT / "reports" / "logo-source-registry.json").read_text(encoding="utf-8")
        )
        logo = (
            "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/"
            "logos/classic-movies-27994c39.png"
        )
        metadata = {"tvg-id": "custom.classic.movies"}
        source, match = provenance_for(
            registry, "IPTV-Playlist.m3u", metadata, "Classic Movies", logo
        )

        self.assertEqual(match, "exact-key")
        self.assertEqual(source.get("status"), "generated_fallback")
        self.assertFalse(source.get("source_url"))
        self.assertIn("unofficial fallback", source.get("notes", "").casefold())

    def test_unchanged_manifest_preserves_timestamp_and_file_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "manifest.json"
            manifest = {"entries": [{"tvg_id": "sample"}], "entry_count": 1}
            self.assertTrue(write_manifest(manifest, output, now="2026-12-01T00:00:00+00:00"))
            original = output.read_bytes()
            self.assertFalse(write_manifest(manifest, output, now="2026-12-02T00:00:00+00:00"))
            self.assertEqual(output.read_bytes(), original)
            self.assertEqual(json.loads(original)["generated_at_utc"], "2026-12-01T00:00:00+00:00")

    def test_changed_manifest_updates_timestamp_and_content(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "manifest.json"
            self.assertTrue(write_manifest({"entry_count": 1}, output, now="2026-12-01T00:00:00+00:00"))
            self.assertTrue(write_manifest({"entry_count": 2}, output, now="2026-12-02T00:00:00+00:00"))
            saved = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved["entry_count"], 2)
            self.assertEqual(saved["generated_at_utc"], "2026-12-02T00:00:00+00:00")


if __name__ == "__main__":
    unittest.main()
