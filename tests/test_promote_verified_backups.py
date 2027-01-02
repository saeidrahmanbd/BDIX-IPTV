import unittest
from unittest.mock import patch

from scripts.promote_verified_backups import identity, metadata, parse_records, promote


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


    def test_owner_requested_orphan_candidates_promote_to_correct_groups_with_unique_numbers(self):
        candidates = [
            ("ATN Bangla UK", "ATNBanglaUK.uk", "GB", "ben", "Bangladesh",
             "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbanglauk-off.stream/playlist.m3u8"),
            ("Channel S", "ChannelS.bd@SD", "BD", "ben", "Bangladesh",
             "https://drk6xq0vhn.gpcdn.net/hls/channel_s_hd_720/index.m3u8"),
            ("G TV", "GaziTV.bd", "BD", "ben", "Bangladesh",
             "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/gazibdz.stream/playlist.m3u8"),
            ("Iqra Bangla", "IqraBangla.uk", "GB", "ben", "Religious",
             "https://cd198.anystream.uk:9092/iqapp/iq53la/chunks.m3u8"),
            ("Kerala Vision", "KeralaVision.in@SD", "IN", "mal", "Indian Entertainment",
             "https://samitaorigin.tangotv.in/KERALAVISION/SAMITAORIGIN/index.m3u8"),
            ("NRB TV", "NRBTV.ca", "CA", "ben", "Bangladesh",
             "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/nrb-eu.stream/playlist.m3u8"),
            ("Rupashi Bangla TV", "RupashiBanglaTV.bd@SD", "BD", "ben", "Bangladesh",
             "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ruposhibangla.stream/playlist.m3u8"),
        ]
        rows = [
            '#EXTINF:-1 tvg-id="Existing.bd" tvg-name="Existing" tvg-logo="logos/existing.png" '
            'tvg-chno="900" channel-id="Existing.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Bangladesh",Existing\nhttps://example.test/existing.m3u8'
        ]
        for name, channel_id, country, language, target, url in candidates:
            rows.append(
                f'#EXTINF:-1 tvg-id="{channel_id}" tvg-name="{name}" tvg-logo="logos/test.png" '
                f'channel-id="{channel_id}" tvg-country="{country}" tvg-language="{language}" '
                f'group-title="Backup",{name}\n{url}'
            )
        source = "#EXTM3U\n" + "\n".join(rows) + "\n"
        with patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
            updated, promoted = promote(source, probe_fn=lambda _: True)
        self.assertEqual(len(promoted), len(candidates))
        self.assertEqual({item["name"]: item["target"] for item in promoted},
                         {item[0]: item[4] for item in candidates})
        _, parsed = parse_records(updated)
        active = [metadata(row) for row in parsed if metadata(row).get("group-title") in {
            "Bangladesh", "Religious", "Indian Entertainment"
        }]
        assigned = [
            int(a["tvg-chno"]) for a in active
            if a.get("tvg-name") in {item[0] for item in candidates}
        ]
        self.assertEqual(len(assigned), len(candidates))
        self.assertEqual(len(set(assigned)), len(candidates))
        self.assertEqual(sorted(assigned), list(range(901, 901 + len(candidates))))

    def test_quality_suffix_identity_matches_existing_primary(self):
        primary = (
            '#EXTINF:-1 tvg-id="ChannelS.bd" tvg-name="Channel S" tvg-logo="logos/channel-s.png" '
            'tvg-chno="77" channel-id="ChannelS.bd" tvg-country="BD" tvg-language="ben" '
            'group-title="Bangladesh",Channel S\nhttps://old.example/channel-s.m3u8'
        )
        backup = (
            '#EXTINF:-1 tvg-id="ChannelS.bd@SD" tvg-name="Channel S" tvg-logo="logos/channel-s.png" '
            'channel-id="ChannelS.bd@SD" tvg-country="BD" tvg-language="ben" '
            'group-title="Backup",Channel S\nhttps://drk6xq0vhn.gpcdn.net/hls/channel_s_hd_720/index.m3u8'
        )
        with patch("scripts.promote_verified_backups.local_logo_verified", return_value=True):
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
