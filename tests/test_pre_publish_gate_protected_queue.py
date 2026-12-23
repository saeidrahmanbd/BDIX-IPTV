import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pre_publish_gate as gate


def protected_row(group, name, url, channel_id):
    info = (
        f'#EXTINF:-1 tvg-id="{channel_id}" channel-id="{channel_id}" '
        f'tvg-name="{name}" group-title="{group}",{name}'
    )
    return (info, gate.attrs(info), url)


class ProtectedQueueStateComparisonTests(unittest.TestCase):
    def test_authorized_backup_identity_repair_is_not_misreported_as_promotion(self):
        url = "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8"
        before = [protected_row("Backup", "BHI Channel", url, "custom.bhichannelbackup")]
        after = [protected_row("Backup", "BHI Channel", url, "BHI.Channel.in")]
        reclassified, promoted, removed = gate.protected_queue_changes(before, after)
        self.assertEqual(reclassified, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_exact_verified_backup_replacement_is_not_a_protected_queue_promotion(self):
        url = "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8"
        before = [protected_row("Backup", "B4U Kadak", url, "B4UKadak.in@SD")]
        after = [protected_row("Indian Entertainment", "B4U Kadak", url, "B4UKadak.in@SD")]
        reclassified, promoted, removed = gate.protected_queue_changes(before, after)
        self.assertEqual(reclassified, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_policy_invalid_new_channel_queue_removal_is_authorized(self):
        url = "https://example.test/abp-news.m3u8"
        before = [protected_row("New Channels", "ABP News", url, "ABPNews.in")]
        # The policy purge uses the same exact discovery preflight rules.
        _, promoted, removed = gate.protected_queue_changes(before, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_real_backup_to_primary_promotion_remains_blocked(self):
        url = "https://example.test/alternate.m3u8"
        before = [protected_row("Backup", "Channel A", url, "channel.a")]
        after = [protected_row("Sports", "Channel A", url, "channel.a")]
        _, promoted, removed = gate.protected_queue_changes(before, after)
        self.assertEqual(len(promoted), 1)
        self.assertEqual(removed, [])

    def test_backup_to_review_quarantine_move_is_allowed(self):
        url = "https://example.test/review.m3u8"
        before = [protected_row("Backup", "Channel A", url, "channel.a")]
        after = [protected_row("Review", "Channel A", url, "channel.a")]
        reclassified, promoted, removed = gate.protected_queue_changes(before, after)
        self.assertEqual(reclassified, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_exact_authorized_duplicate_backup_exception_remains_narrow(self):
        url = "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8"
        before = [protected_row("Backup", "DD Himachal Pradesh", url, "DDHimachalPradesh.in@SD")]
        after = [protected_row("Bangladesh", "DD Himachal Pradesh", url, "DDHimachalPradesh.in@SD")]
        _, promoted, removed = gate.protected_queue_changes(before, after)
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

    def test_authorized_backup_deletion_is_allowed_but_unauthorized_deletion_blocks(self):
        url = "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8"
        allowed = [protected_row("Backup", "BHI Channel", url, "BHI.Channel.in")]
        _, promoted, removed = gate.protected_queue_changes(allowed, [])
        self.assertEqual(promoted, [])
        self.assertEqual(removed, [])

        unauthorized = [protected_row("Backup", "Unapproved feed", "https://example.test/feed.m3u8", "custom.unapproved")]
        _, promoted, removed = gate.protected_queue_changes(unauthorized, [])
        self.assertEqual(promoted, [])
        self.assertEqual(len(removed), 1)


if __name__ == "__main__":
    unittest.main()
