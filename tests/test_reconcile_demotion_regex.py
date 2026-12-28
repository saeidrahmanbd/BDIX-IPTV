import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import reorganize_international_playlist as organizer  # noqa: E402


def entry(name, group, url, extra=""):
    return f'#EXTINF:-1 tvg-id="{name}.xx" tvg-name="{name}" {extra}group-title="{group}",{name}\n{url}\n'


HEADER = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(organizer.group_order_policy.load_order()) + "\n"


class DemotionRegexTests(unittest.TestCase):
    def test_duplicate_source_row_is_demoted_to_backup_not_left_in_primary(self):
        committed = entry("Albania Movie 1", "International", "http://al.example/1.m3u8",
                          'tvg-country="AL" tvg-content="Movies" ')
        duplicate = entry("Albania Movie 1", "International", "http://al.example/dup.m3u8",
                          'tvg-country="AL" tvg-content="Movies" ')
        baseline = HEADER + committed
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp, "International-Playlist.m3u")
            Path(tmp, "IPTV-Playlist.m3u").write_text("#EXTM3U\n", encoding="utf-8")
            playlist.write_text(baseline + duplicate, encoding="utf-8")
            old_master = organizer.MASTER_PLAYLIST
            try:
                organizer.MASTER_PLAYLIST = Path(tmp, "IPTV-Playlist.m3u")
                organizer.reconcile_country_groups_only(playlist, baseline_text=baseline)
            finally:
                organizer.MASTER_PLAYLIST = old_master
            output = playlist.read_text(encoding="utf-8")
        dup_line = next((line for line in output.splitlines() if 'tvg-name="Albania Movie 1"' in line and 'group-title="Backup"' in line), "")
        self.assertTrue(dup_line, "duplicate row was not demoted to Backup")
        self.assertIn('group-title="Backup"', dup_line)
        self.assertNotIn('group-title="International"', dup_line)


if __name__ == "__main__":
    unittest.main()
