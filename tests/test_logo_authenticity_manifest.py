import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import sys
import unittest
from pathlib import Path
from tempfile import NamedTemporaryFile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import logo_source_catalog as source
from generate_logo_authenticity_manifest import asset_stem, provenance_for
from repair_playlist_logos import BAD_ASSETS, GENERIC_ASSETS, file_is_valid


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

    def test_known_placeholder_bytes_are_blocked_even_after_renaming(self):
        class Digest:
            def hexdigest(self):
                return next(iter(source.BLOCKED_IMAGE_SHA256))

        raw = b"\\x89PNG\\r\\n\\x1a\\n" + (b"x" * 220)
        for filename in (
            "armenia-premium-9b5936f4006146e4e1e9.png",
            "cctv-9-9b5936f4006146e4e1e9.png",
            "tvs-music-network-9b5936f4006146e4e1e9.png",
        ):
            self.assertIn(filename, BAD_ASSETS)
        with NamedTemporaryFile(suffix=".png") as handle:
            handle.write(raw)
            handle.flush()
            with patch.object(source.hashlib, "sha256", return_value=Digest()):
                self.assertFalse(source.valid_image(raw, "image/png", "PNG"))
                self.assertTrue(source.is_generic_file(Path(handle.name)))
                self.assertFalse(file_is_valid(Path(handle.name)))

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

    def test_classic_movies_fallback_provenance_is_preserved_as_history(self):
        registry = json.loads(
            (ROOT / "reports" / "logo-source-registry.json").read_text(encoding="utf-8")
        )
        archive = json.loads(
            (ROOT / "reports" / "archive" / "logo-source-registry-reconciliation-2026-12-14.json").read_text(encoding="utf-8")
        )
        logo = (
            "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/"
            "logos/classic-movies-27994c39.png"
        )
        metadata = {"tvg-id": "custom.classic.movies"}
        source, match = provenance_for(
            registry, "IPTV-Playlist.m3u", metadata, "Classic Movies", logo
        )
        key = "IPTV-Playlist.m3u|custom.classic.movies|Classic Movies|https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/classic-movies-27994c39.png"
        historical = archive["entries"][key]

        self.assertEqual(match, "none")
        self.assertEqual(source, {})
        self.assertEqual(historical.get("status"), "generated_fallback")
        self.assertEqual(historical.get("_archive_reason"), "stale_asset_path")
        self.assertFalse(historical.get("source_url"))
        self.assertIn("unofficial fallback", historical.get("notes", "").casefold())

    def test_four_confirmed_placeholder_assets_are_removed_and_archived(self):
        archive = json.loads(
            (ROOT / "reports" / "archive" / "logo-source-registry-reconciliation-2026-12-14.json").read_text(encoding="utf-8")
        )
        paths = (
            "logos/armenia-premium-9b5936f4006146e4e1e9.png",
            "logos/cctv-9-9b5936f4006146e4e1e9.png",
            "logos/tvs-music-network-9b5936f4006146e4e1e9.png",
            "logos/tvs-sports-bureau.png",
        )
        archived = {item["path"] for item in archive["removed_placeholder_assets"]}
        for path in paths:
            with self.subTest(path=path):
                self.assertFalse((ROOT / path).exists())
                self.assertIn(path, archived)
                for playlist in ("IPTV-Playlist.m3u", "International-Playlist.m3u"):
                    text = (ROOT / playlist).read_text(encoding="utf-8")
                    self.assertNotIn(path, text)

    def test_stale_registry_paths_are_archived_without_losing_original_records(self):
        registry = json.loads(
            (ROOT / "reports" / "logo-source-registry.json").read_text(encoding="utf-8")
        )
        archive = json.loads(
            (ROOT / "reports" / "archive" / "logo-source-registry-reconciliation-2026-12-14.json").read_text(encoding="utf-8")
        )
        self.assertEqual(archive["reconciliation"]["stale_registry_path_entries"], 787)
        self.assertEqual(archive["reconciliation"]["known_placeholder_content_entries"], 3)
        self.assertEqual(archive["reconciliation"]["archived_entry_count"], len(archive["entries"]))
        # The archive count is a historical 14 December snapshot; the live registry may subsequently change.
        self.assertGreater(archive["reconciliation"]["active_registry_entry_count"], 0)
        self.assertGreater(len(registry), 0)
        self.assertGreaterEqual(
            len(registry),
            archive["reconciliation"]["active_registry_entry_count"],
        )
        self.assertEqual(len(archive["entries"]), 791)
        self.assertTrue(set(registry).isdisjoint(archive["entries"]))


if __name__ == "__main__":
    unittest.main()
