import unittest
from unittest.mock import patch

from scripts.promote_verified_backups import metadata, parse_records, promote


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


    def test_rupashi_orphan_promotes_only_after_exact_allowlist_logo_and_probe(self):
        url = "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ruposhibangla.stream/playlist.m3u8"
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="Existing.bd" tvg-name="Existing" tvg-logo="logos/existing.png" '
            'tvg-chno="900" channel-id="Existing.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Bangladesh",Existing\nhttps://example.test/existing.m3u8\n'
            '#EXTINF:-1 tvg-id="RupashiBanglaTV.bd@SD" tvg-name="Rupashi Bangla TV" '
            'tvg-logo="logos/rupashi-bangla-tv.png" channel-id="RupashiBanglaTV.bd@SD" '
            'tvg-country="BD" tvg-language="ben" group-title="Backup",Rupashi Bangla TV\n'
            + url + "\n"
        )
        with patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote(source, probe_fn=lambda _: True)
        self.assertEqual(len(promoted), 1)
        self.assertEqual(promoted[0]["target"], "Bangladesh")
        _, parsed = parse_records(updated)
        rupashi = [metadata(row) for row in parsed
                   if metadata(row).get("tvg-name") == "Rupashi Bangla TV"]
        self.assertEqual(len(rupashi), 1)
        self.assertEqual(rupashi[0].get("group-title"), "Bangladesh")
        self.assertEqual(rupashi[0].get("tvg-chno"), "901")

    def test_multiple_authorized_orphans_receive_unique_numbers(self):
        source = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="Existing.bd" tvg-name="Existing" tvg-logo="logos/existing.png" '
            'tvg-chno="900" channel-id="Existing.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Bangladesh",Existing\nhttps://example.test/existing.m3u8\n'
            '#EXTINF:-1 tvg-id="CandidateOne.bd" tvg-name="Candidate One" tvg-logo="logos/one.png" '
            'channel-id="CandidateOne.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Backup",Candidate One\nhttps://approved.example/one.m3u8\n'
            '#EXTINF:-1 tvg-id="CandidateTwo.in" tvg-name="Candidate Two" tvg-logo="logos/two.png" '
            'channel-id="CandidateTwo.in" tvg-country="IN" tvg-language="hin" '
            'group-title="Backup",Candidate Two\nhttps://approved.example/two.m3u8\n'
        )
        def approved(info, url):
            if "Candidate One" in info and url.endswith("/one.m3u8"):
                return "Bangladesh"
            if "Candidate Two" in info and url.endswith("/two.m3u8"):
                return "Indian Entertainment"
            return None
        with patch("scripts.promote_verified_backups.authorized_backup_migration_target", side_effect=approved), \
             patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote(source, probe_fn=lambda _: True)
        self.assertEqual(len(promoted), 2)
        _, parsed = parse_records(updated)
        assigned = [int(metadata(row)["tvg-chno"]) for row in parsed
                    if metadata(row).get("tvg-name") in {"Candidate One", "Candidate Two"}]
        self.assertEqual(sorted(assigned), [901, 902])

    def test_quality_suffix_identity_matches_existing_primary(self):
        primary = (
            '#EXTINF:-1 tvg-id="ChannelS.bd" tvg-name="Channel S" tvg-logo="logos/channel-s.png" '
            'tvg-chno="77" channel-id="ChannelS.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Bangladesh",Channel S\nhttps://old.example/channel-s.m3u8'
        )
        backup = (
            '#EXTINF:-1 tvg-id="ChannelS.bd@SD" tvg-name="Channel S" tvg-logo="logos/channel-s.png" '
            'channel-id="ChannelS.bd@SD" tvg-country="BD" tvg-language="ben" '
            'group-title="Backup",Channel S\nhttps://approved.example/channel-s.m3u8'
        )
        with patch("scripts.promote_verified_backups.authorized_backup_migration_target",
                   return_value="Bangladesh"), \
             patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote("#EXTM3U\n" + primary + "\n" + backup + "\n",
                                        probe_fn=lambda _: True)
        self.assertEqual(len(promoted), 1)
        _, parsed = parse_records(updated)
        channel_rows = [metadata(row) for row in parsed if metadata(row).get("tvg-name") == "Channel S"]
        self.assertEqual(sum(a.get("group-title") == "Bangladesh" for a in channel_rows), 1)
        self.assertEqual(sum(a.get("group-title") == "Backup" for a in channel_rows), 1)
        self.assertEqual([a["tvg-chno"] for a in channel_rows if a.get("group-title") == "Bangladesh"], ["77"])


if __name__ == "__main__":
    unittest.main()
