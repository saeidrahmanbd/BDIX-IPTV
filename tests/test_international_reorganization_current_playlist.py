import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import reorganize_international_playlist as reorg
import validate_international_playlist as validator

class CurrentInternationalReorganizationTests(unittest.TestCase):
    def test_metadata_only_skips_structural_country_group_threshold(self):
        # IPTV maintenance must not reorganize or enforce International country groups.
        with patch.object(validator.discovery, "country_group_threshold_issues", return_value=["synthetic threshold issue"]):
            validator.main(["--metadata-only"])

    def test_full_validation_still_enforces_country_group_threshold(self):
        with patch.object(validator.discovery, "country_group_threshold_issues", return_value=["synthetic threshold issue"]):
            with self.assertRaisesRegex(SystemExit, "Country-group threshold policy failed"):
                validator.main([])

    def test_indian_travelxp_backup_is_not_promoted_to_primary_entertainment(self):
        attrs = {"tvg-id": "custom.bdix.travelxp", "tvg-country": "IN", "group-title": "Backup"}
        target, kind, reason = reorg.classify(attrs, "Travelxp", "Backup", "IN", promote_backup=True)
        self.assertEqual(target, "Review")
        self.assertIsNone(reason)

    def test_current_published_playlist_reorganizes_without_policy_or_queue_errors(self):
        source = ROOT / "International-Playlist.m3u"
        self.assertTrue(source.is_file())
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            target = temp / "International-Playlist.m3u"
            target.write_bytes(source.read_bytes())
            previous_cwd = Path.cwd()
            try:
                os.chdir(temp)
                with patch.object(reorg, "PLAYLIST", target):
                    reorg.main()
                with patch.object(validator, "PLAYLIST", target):
                    # Run the full country/content validator after reorganization; metadata-only
                    # mode would miss Bangladesh/India being incorrectly demoted to International.
                    validator.main([])
            finally:
                os.chdir(previous_cwd)
            text = target.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("#EXTM3U"))
            self.assertEqual(text.count("#EXTINF:"), len(set(line for line in text.splitlines() if line.startswith("http"))))
            report = temp / "reports" / "international-playlist-audit.md"
            self.assertTrue(report.is_file())

if __name__ == "__main__":
    unittest.main()
