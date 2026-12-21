import unittest
from unittest.mock import patch

from scripts.promote_verified_backups import promote


class VerifiedBackupPromotionTests(unittest.TestCase):
    def test_verified_alternate_replaces_primary_and_preserves_old_stream_as_backup(self):
        primary = (
            '#EXTINF:-1 tvg-id="GoldminesAction.in" tvg-name="Goldmines Action" '
            'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/goldmines-action.png" '
            'tvg-chno="125" channel-id="GoldminesAction.in" tvg-country="IN" '
            'tvg-language="hin" group-title="Indian Movies",Goldmines Action\n'
            'https://old.example/primary.m3u8'
        )
        backup = (
            '#EXTINF:-1 tvg-id="GoldminesAction.in" tvg-name="Goldmines Action" '
            'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/goldmines-action.png" '
            'channel-id="GoldminesAction.in" tvg-country="IN" tvg-language="hin" '
            'x-discovery-source-country="IN" group-title="Backup",Goldmines Action\n'
            'https://samitaorigin.tangotv.in/GOLDMINESACTION/SAMITAORIGIN/index.m3u8'
        )
        source = "#EXTM3U\n" + primary + "\n" + backup + "\n"
        with patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote(source, probe_fn=lambda _: True)
        self.assertEqual(len(promoted), 1)
        self.assertIn("group-title=\"Backup\",Goldmines Action\nhttps://old.example/primary.m3u8", updated)
        self.assertIn('group-title="Indian Movies",Goldmines Action', updated)
        self.assertIn('tvg-chno="125"', updated)
        self.assertEqual(updated.count("https://old.example/primary.m3u8"), 1)
        self.assertEqual(updated.count("https://samitaorigin.tangotv.in/GOLDMINESACTION/SAMITAORIGIN/index.m3u8"), 1)

    def test_failed_probe_leaves_playlist_byte_identical(self):
        source = (
            '#EXTM3U\n#EXTINF:-1 tvg-id="GoldminesAction.in" tvg-name="Goldmines Action" '
            'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/goldmines-action.png" '
            'channel-id="GoldminesAction.in" tvg-country="IN" tvg-language="hin" '
            'group-title="Backup",Goldmines Action\n'
            'https://samitaorigin.tangotv.in/GOLDMINESACTION/SAMITAORIGIN/index.m3u8\n'
        )
        with patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote(source, probe_fn=lambda _: False)
        self.assertEqual(updated, source)
        self.assertEqual(promoted, [])

    def test_unallowlisted_backup_is_never_promoted(self):
        source = (
            '#EXTM3U\n#EXTINF:-1 tvg-id="Unknown.in" tvg-name="Unknown" '
            'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/unknown.png" '
            'channel-id="Unknown.in" tvg-country="IN" tvg-language="hin" '
            'group-title="Backup",Unknown\nhttps://example.test/master.m3u8\n'
        )
        updated, promoted = promote(source, probe_fn=lambda _: True)
        self.assertEqual(updated, source)
        self.assertEqual(promoted, [])


if __name__ == "__main__":
    unittest.main()
