import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_metadata_normalization_report as report
import maintenance_helpers as maintenance


class MetadataNormalizationLogoReferenceTests(unittest.TestCase):
    def test_group_title_is_last_extinf_attribute_after_custom_metadata(self):
        source = '#EXTINF:-1 tvg-id="Example.in" group-title="Indian Movies" x-discovery-source-country="IN",Example'
        normalized = maintenance._canonical_extinf(source)
        self.assertTrue(normalized.endswith('group-title="Indian Movies",Example'))
        self.assertIn('x-discovery-source-country="IN"', normalized)
        self.assertEqual(normalized.count('group-title='), 1)

    def test_group_title_is_last_when_channel_number_follows_it(self):
        source = '#EXTINF:-1 group-title="Documentaries" tvg-chno="818",Discover Pakistan'
        normalized = maintenance._canonical_extinf(source)
        self.assertTrue(normalized.endswith('group-title="Documentaries",Discover Pakistan'))
        self.assertIn('tvg-chno="818"', normalized)
    def test_raw_github_logo_url_resolves_to_repository_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "logos"
            (root / "regional").mkdir(parents=True)
            asset = root / "regional" / "station.png"
            asset.write_bytes(b"logo")
            logo = report.RAW_BASE + "regional/station.png"
            kind, path = report.resolve_repository_logo(logo, root)
            self.assertEqual(kind, "repository")
            self.assertEqual(path, asset.resolve())

    def test_raw_and_relative_urls_ignore_query_and_fragment(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "logos"
            root.mkdir()
            asset = root / "station.png"
            asset.write_bytes(b"logo")
            for logo in (
                report.RAW_BASE + "station.png?raw=1#preview",
                "logos/station.png?version=2#icon",
            ):
                kind, path = report.resolve_repository_logo(logo, root)
                self.assertEqual(kind, "repository")
                self.assertEqual(path, asset.resolve())

    def test_missing_repository_asset_is_counted_as_broken(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "logos"
            root.mkdir()
            rows = [{"meta": {"tvg-logo": report.RAW_BASE + "missing.png"}}]
            counts = report.logo_reference_counts(rows, root)
            self.assertEqual(counts["repository"], 1)
            self.assertEqual(counts["broken"], 1)

    def test_external_logo_is_not_reported_as_broken_local_asset(self):
        rows = [{"meta": {"tvg-logo": "https://cdn.example.test/logo.png"}}]
        counts = report.logo_reference_counts(rows, Path("not-used"))
        self.assertEqual(counts["repository"], 0)
        self.assertEqual(counts["broken"], 0)
        self.assertEqual(counts["external"], 1)

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "logos"
            root.mkdir()
            for logo in ("logos/../outside.png", report.RAW_BASE + "../outside.png"):
                kind, path = report.resolve_repository_logo(logo, root)
                self.assertEqual(kind, "invalid")
                self.assertIsNone(path)


if __name__ == "__main__":
    unittest.main()
