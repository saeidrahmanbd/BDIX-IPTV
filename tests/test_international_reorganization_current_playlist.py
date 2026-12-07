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

    def test_current_published_playlist_with_discovery_queues_is_left_untouched(self):
        source = ROOT / "International-Playlist.m3u"
        self.assertTrue(source.is_file())
        original = source.read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "International-Playlist.m3u"
            target.write_bytes(original)
            previous_cwd = Path.cwd()
            try:
                os.chdir(target.parent)
                with patch.object(reorg, "PLAYLIST", target):
                    reorg.main()
            finally:
                os.chdir(previous_cwd)
            # Manual-review discovery queues deliberately suspend full reorganization.
            # The owner must review them before any broad normalization or logo migration.
            self.assertEqual(target.read_bytes(), original)
            from international_group_order import validate_playlist
            self.assertTrue(validate_playlist(target))

if __name__ == "__main__":
    unittest.main()
