import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import discover_international_channels as discovery  # noqa: E402
import reorganize_international_playlist as organizer  # noqa: E402
import validate_logo_references as logo_validator  # noqa: E402
from playlist_guard import IsolatedPlaylistTestCase  # noqa: E402

HEADER = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(organizer.group_order_policy.load_order()) + "\n"
CUMBIA_MASTER_URL = "http://master.example/cumbia.m3u8"


def entry(name, group, url, extra="", tvg_id=None):
    tid = tvg_id or f"{name}.xx"
    return f'#EXTINF:-1 tvg-id="{tid}" tvg-name="{name}" {extra}group-title="{group}",{name}\n{url}\n'


def master_row(group="International"):
    return "#EXTM3U\n" + entry("Cumbia Mix", group, CUMBIA_MASTER_URL, 'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")


def five(prefix, code, group, tag):
    return "".join(
        entry(f"{prefix} {i}", group, f"http://{tag}.example/{i}.m3u8", f'tvg-country="{code}" tvg-content="Music" ')
        for i in range(1, 6)
    )


class MasterIdentityProtectionTests(IsolatedPlaylistTestCase):
    def reconcile(self, text, baseline=None):
        organizer.PLAYLIST.write_text(text, encoding="utf-8")
        organizer.MASTER_PLAYLIST.write_text(master_row(), encoding="utf-8")
        organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=text if baseline is None else baseline)
        return organizer.PLAYLIST.read_text(encoding="utf-8")

    def cumbia_lines(self, output):
        return [line for line in output.splitlines() if 'tvg-name="Cumbia Mix"' in line]

    def test_master_identity_is_not_promoted_by_country_metadata(self):
        # Country metadata says Argentina; Master says International. Master wins.
        text = HEADER + entry("Cumbia Mix", "Argentina", CUMBIA_MASTER_URL,
                              'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        output = self.reconcile(text)
        primary = [l for l in self.cumbia_lines(output) if 'group-title="Backup"' not in l]
        self.assertEqual(len(primary), 1)
        self.assertIn('group-title="International"', primary[0])
        self.assertNotIn('group-title="Argentina"', output)

    def test_existing_master_primary_retains_its_master_category(self):
        text = HEADER + entry("Cumbia Mix", "International", CUMBIA_MASTER_URL,
                              'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        output = self.reconcile(text)
        self.assertEqual(len(self.cumbia_lines(output)), 1)
        self.assertIn('group-title="International"', self.cumbia_lines(output)[0])

    def test_alternate_stream_sharing_master_identity_is_backup_and_primary_is_kept(self):
        primary = entry("Cumbia Mix", "International", CUMBIA_MASTER_URL,
                        'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        alternate = entry("Cumbia Mix", "International", "http://alt.example/cumbia.m3u8",
                          'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        # The alternate is new (not in the pre-run snapshot), so it may be demoted.
        output = self.reconcile(HEADER + primary + alternate, baseline=HEADER + primary)
        lines = self.cumbia_lines(output)
        self.assertEqual(len(lines), 2)
        kept = next(l for l in lines if 'group-title="International"' in l)
        self.assertNotIn('group-title="Backup"', kept)
        alt = next(l for l in lines if 'group-title="Backup"' in l)
        self.assertIn("http://alt.example/cumbia.m3u8", output.splitlines()[output.splitlines().index(alt) + 1])

    def test_reconciliation_creates_no_second_identity_for_master_channel(self):
        # Master-owned identity appears in a country group and as a new alternate.
        text = HEADER + entry("Cumbia Mix", "Argentina", CUMBIA_MASTER_URL,
                              'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        output = self.reconcile(text)
        non_backup = [l for l in self.cumbia_lines(output) if 'group-title="Backup"' not in l]
        self.assertEqual(len(non_backup), 1)
        self.assertEqual(output.count('tvg-name="Cumbia Mix"'), len(self.cumbia_lines(output)))

    def test_reconciliation_never_adds_master_channels_absent_from_international(self):
        text = HEADER + five("Argentina Music", "AR", "Argentina", "ar")
        output = self.reconcile(text)
        self.assertNotIn('tvg-name="Cumbia Mix"', output)
        self.assertEqual(output.count("#EXTINF:"), 5)

    def test_ambiguous_master_groups_for_one_identity_fail_closed(self):
        organizer.MASTER_PLAYLIST.write_text(
            "#EXTM3U\n" + entry("Cumbia Mix", "International", CUMBIA_MASTER_URL, tvg_id="cumbiamix.ar")
            + entry("Cumbia Mix", "Music", "http://master.example/cumbia2.m3u8", tvg_id="cumbiamix.ar"),
            encoding="utf-8",
        )
        text = HEADER + entry("Cumbia Mix", "International", CUMBIA_MASTER_URL, tvg_id="cumbiamix.ar")
        organizer.PLAYLIST.write_text(text, encoding="utf-8")
        with self.assertRaises(SystemExit) as ctx:
            organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=text)
        self.assertIn("Ambiguous Master", str(ctx.exception))

    def test_repeated_master_reconciliation_is_stable(self):
        text = HEADER + entry("Cumbia Mix", "Argentina", CUMBIA_MASTER_URL,
                              'tvg-country="AR" tvg-content="Music" ', tvg_id="cumbiamix.ar")
        first = self.reconcile(text)
        organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=first)
        self.assertEqual(organizer.PLAYLIST.read_text(encoding="utf-8"), first)


class AdultPreservationTests(IsolatedPlaylistTestCase):
    def reconcile(self, text):
        organizer.PLAYLIST.write_text(text, encoding="utf-8")
        organizer.reconcile_country_groups_only(organizer.PLAYLIST, baseline_text=text)
        return organizer.PLAYLIST.read_text(encoding="utf-8")

    def adult_block(self):
        return entry("Albania Adult Movie", "Adult", "http://adult.example/1.m3u8",
                     'tvg-country="AL" tvg-content="Adult" ', tvg_id="albaniaadult.al")

    def test_existing_adult_entry_is_not_deleted_or_altered_by_reconciliation(self):
        adult = self.adult_block()
        text = HEADER + adult + five("Belarus Music", "BY", "International", "by")
        output = self.reconcile(text)
        self.assertIn(adult, output)
        self.assertEqual(output.count('group-title="Adult"'), 1)

    def test_adult_entry_is_not_reclassified_into_a_country_group(self):
        # Five AL primaries would qualify Albania; the Adult row must still stay Adult.
        adult = self.adult_block()
        text = HEADER + adult + five("Albania Movie", "AL", "International", "al")
        output = self.reconcile(text)
        adult_line = next(l for l in output.splitlines() if 'tvg-name="Albania Adult Movie"' in l)
        self.assertIn('group-title="Adult"', adult_line)
        self.assertNotIn('group-title="Albania"', adult_line)
        self.assertEqual(output.count('group-title="Albania"'), 5)

    def test_adult_entry_metadata_and_stream_identity_are_byte_identical(self):
        adult = self.adult_block()
        text = HEADER + adult + five("Albania Movie", "AL", "International", "al")
        output = self.reconcile(text)
        self.assertIn(adult, output)
        self.assertIn("http://adult.example/1.m3u8", output)

    def test_adult_entry_is_not_demoted_when_a_primary_shares_its_name(self):
        adult = entry("Albania Movie 1", "Adult", "http://adult.example/same.m3u8",
                      'tvg-country="AL" tvg-content="Adult" ', tvg_id="albaniamovie1.al")
        primary = entry("Albania Movie 1", "International", "http://al.example/1.m3u8",
                        'tvg-country="AL" tvg-content="Movies" ', tvg_id="albaniamovie1.al")
        text = HEADER + adult + primary
        output = self.reconcile(text)
        self.assertIn(adult, output)
        self.assertNotIn('group-title="Backup"', output)

    def test_new_adult_discovery_is_prohibited(self):
        attrs = {"tvg-country": "US", "tvg-content": "Adult", "group-title": "Movies"}
        self.assertTrue(discovery.is_adult_channel(attrs, "Hot Adult Movies"))
        eligible, reason, _ = discovery.discovery_eligibility(attrs, "Hot Adult Movies")
        self.assertIsNone(eligible)
        self.assertIsNotNone(reason)

    def test_adult_logo_rows_are_policy_ignored_not_reported_invalid(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="albaniaadult.al" tvg-name="Albania Adult Movie" tvg-logo="logos/missing-adult.png" group-title="Adult",Albania Adult Movie\n'
            "http://adult.example/1.m3u8\n"
        )
        result = logo_validator.validate_playlist("International-Playlist.m3u", text, {}, root=ROOT, blocked=set())
        self.assertEqual(result["invalid"], [])
        self.assertEqual(result["summary"]["adult_entries_ignored"], 1)

    def test_non_adult_broken_logo_is_still_reported(self):
        text = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="albaniamovie1.al" tvg-name="Albania Movie 1" tvg-logo="' + logo_validator.RAW_BASE + 'missing-movie.png" group-title="International",Albania Movie 1\n'
            "http://al.example/1.m3u8\n"
        )
        result = logo_validator.validate_playlist("International-Playlist.m3u", text, {}, root=ROOT, blocked=set())
        self.assertTrue(result["invalid"], "a broken non-Adult logo must still be reported")


if __name__ == "__main__":
    unittest.main()
