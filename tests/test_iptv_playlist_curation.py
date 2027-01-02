import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = ROOT / "IPTV-Playlist.m3u"
GROUP_ORDER = ROOT / "config" / "iptv-group-order.json"
QUEUE_GROUPS = {"Backup", "Review", "Not Playing", "New Channels", "New Backups"}


def read_entries():
    entries = []
    current = None
    for line in PLAYLIST.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("#EXTINF:"):
            if current:
                entries.append(current)
            head, display = line.split(",", 1)
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', head))
            current = {"name": display.strip(), "attrs": attrs, "url": ""}
        elif current and line.strip() and not line.startswith("#"):
            current["url"] = line.strip()
            entries.append(current)
            current = None
    if current:
        entries.append(current)
    return entries


class IPTVPlaylistCurationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = read_entries()
        cls.order = json.loads(GROUP_ORDER.read_text(encoding="utf-8"))["groups"]
        cls.primary = [e for e in cls.entries if e["attrs"].get("group-title") not in QUEUE_GROUPS]

    def rows(self, name):
        return [e for e in self.entries if e["attrs"].get("tvg-name") == name]

    def primary_rows(self, name):
        return [e for e in self.primary if e["attrs"].get("tvg-name") == name]

    def test_indian_genre_and_country_group_assignments(self):
        expected = {
            "& Pictures": "Indian Movies",
            "Marutam TV": "Indian Entertainment",
            "Namma Bangalore": "Indian Entertainment",
            "Network Payyanur": "Indian Entertainment",
            "Mango": "Indian Entertainment",
            "Mahua Play": "Indian Movies",
            "Mahaa Max": "Indian Entertainment",
            "Swantham": "Indian Entertainment",
            "Express Entertainment": "Pakistani",
            "ATN Bangla UK": "Bangladesh",
            "NTV Europe": "Bangladesh",
            "Iqra Bangla": "Religious",
            "Kerala Vision": "Indian Entertainment",
        }
        for name, group in expected.items():
            rows = self.primary_rows(name)
            self.assertEqual(len(rows), 1, f"{name}: expected one primary row")
            self.assertEqual(rows[0]["attrs"].get("group-title"), group, name)

    def test_inactive_vision_identity_stays_in_review(self):
        rows = [e for e in self.rows("Vision")
                if e["attrs"].get("tvg-id") == "Vision.in@SD"]
        self.assertTrue(rows)
        self.assertTrue(all(e["attrs"].get("group-title") == "Review" for e in rows))
        self.assertEqual(len(self.primary_rows("Vision")), 0)

    def test_queue_groups_do_not_carry_primary_channel_numbers(self):
        for entry in self.entries:
            if entry["attrs"].get("group-title") in QUEUE_GROUPS:
                self.assertFalse(entry["attrs"].get("tvg-chno"), entry["name"])

    def test_suriyan_tv_has_one_movie_primary_and_a_backup_alternate(self):
        primary = self.primary_rows("Suriyan TV")
        backup = [e for e in self.rows("Suriyan TV") if e["attrs"].get("group-title") == "Backup"]
        self.assertEqual(len(primary), 1)
        self.assertEqual(primary[0]["attrs"].get("group-title"), "Indian Movies")
        self.assertGreaterEqual(len(backup), 1)

    def test_restricted_indian_news_and_kids_channels_are_quarantined(self):
        for name in ("Sananda News", "ZB Cartoon"):
            rows = self.rows(name)
            self.assertTrue(rows, name)
            self.assertTrue(all(e["attrs"].get("group-title") == "Review" for e in rows), name)
            self.assertEqual(len(self.primary_rows(name)), 0, name)

    def test_required_metadata_and_iso_language_codes_are_complete(self):
        required = ("tvg-id", "tvg-name", "tvg-logo", "tvg-country",
                    "tvg-language", "channel-id", "group-title")
        discovery_queues = {"New Channels", "New Backups"}
        queue_required = ("tvg-id", "tvg-name", "tvg-country", "group-title")
        for entry in self.entries:
            group = entry["attrs"].get("group-title", "")
            keys = queue_required if group in discovery_queues else required
            for key in keys:
                self.assertTrue(entry["attrs"].get(key, "").strip(),
                                f'{entry["name"]}: missing {key}')
            language = entry["attrs"].get("tvg-language", "").strip()
            if language:
                languages = language.split(";")
                self.assertTrue(all(re.fullmatch(r"[a-z]{3}", value) for value in languages),
                                f'{entry["name"]}: invalid tvg-language {languages}')
            logo = entry["attrs"].get("tvg-logo", "").strip()
            if logo:
                raw_prefix = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
                if logo.startswith("logos/"):
                    relative_logo = logo[len("logos/"):]
                else:
                    self.assertTrue(logo.startswith(raw_prefix),
                                    f'{entry["name"]}: non-local logo reference {logo}')
                    relative_logo = logo[len(raw_prefix):]
                self.assertTrue(relative_logo and not relative_logo.startswith("/")
                                and ".." not in Path(relative_logo).parts,
                                f'{entry["name"]}: unsafe local logo path {logo}')
                logo_path = (ROOT / "logos" / relative_logo).resolve()
                self.assertTrue((ROOT / "logos").resolve() in logo_path.parents
                                and logo_path.is_file(),
                                f'{entry["name"]}: missing local logo asset {logo}')

    def test_discovery_queue_candidates_have_verified_local_logos_when_available(self):
        expected = {
            "AbzyDhakad.in@SD": "logos/abzy-dhakad-7dca30448c8821ab3ced.png",
            "CineJomjomat.in@SD": "logos/cine-jomjomat.png",
            "FilamchiBhojpuri.in@SD": "logos/filamchi-bhojpuri.png",
            "ZeeBiskope.in@SD": "logos/zee-biskope.png",
            "ZeeTamil.in@HD": "logos/zee-tamil.png",
            "SRKTV.in": "logos/srk-tv-f30ff7145477e90b31d8.png",
            "SteelbirdMusic.in": "logos/steelbird-music.png",
            "TLC.in": "logos/tlc-india.png",
        }
        for channel_id, logo in expected.items():
            rows = [entry for entry in self.entries
                    if entry["attrs"].get("tvg-id") == channel_id
                    and entry["attrs"].get("group-title") in {"New Channels", "New Backups"}]
            self.assertEqual(len(rows), 1, channel_id)
            self.assertEqual(rows[0]["attrs"].get("tvg-logo"), logo, channel_id)
            self.assertTrue((ROOT / logo).is_file(), logo)

    def test_ineligible_apn_news_and_nijam_religious_candidates_are_not_in_discovery_queue(self):
        for channel_id in ("APN.in@SD", "NijamTV.in"):
            rows = [entry for entry in self.entries
                    if entry["attrs"].get("tvg-id") == channel_id]
            self.assertFalse(
                any(entry["attrs"].get("group-title") == "New Channels" for entry in rows),
                channel_id,
            )

    def test_primary_channel_numbers_are_present_and_unique(self):
        numbers = []
        for entry in self.primary:
            value = entry["attrs"].get("tvg-chno", "")
            self.assertTrue(value.isdigit(), f'{entry["name"]}: missing/invalid tvg-chno')
            numbers.append(value)
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_primary_ids_are_unique_and_groups_are_contiguous_in_policy_order(self):
        ids = [entry["attrs"]["tvg-id"].casefold() for entry in self.primary]
        self.assertEqual(len(ids), len(set(ids)))
        actual_blocks = []
        for entry in self.entries:
            group = entry["attrs"]["group-title"]
            if not actual_blocks or actual_blocks[-1] != group:
                actual_blocks.append(group)
        expected_blocks = [group for group in self.order
                           if any(e["attrs"]["group-title"] == group for e in self.entries)]
        self.assertEqual(actual_blocks, expected_blocks)

    def test_primary_groups_are_alphabetical_and_stream_urls_are_valid_unique(self):
        for group in self.order:
            if group in QUEUE_GROUPS:
                continue
            names = [e["attrs"]["tvg-name"].casefold() for e in self.entries
                     if e["attrs"]["group-title"] == group]
            self.assertEqual(names, sorted(names), group)
        urls = [e["url"] for e in self.entries]
        self.assertTrue(all(url.startswith(("http://", "https://")) for url in urls))
        self.assertEqual(len(urls), len(set(urls)))

    def test_display_names_have_no_raw_resolution_parentheticals(self):
        for entry in self.entries:
            self.assertIsNone(re.search(r"\(\s*\d{3,4}[pi]\s*\)$", entry["name"]),
                              entry["name"])

    def test_only_official_hd_brand_suffixes_are_retained(self):
        official = {"nagorik hd", "star gold hd", "star movies hd",
                    "zee bangla hd", "zee telugu hd", "zee tamil hd"}
        for entry in self.entries:
            name = entry["attrs"]["tvg-name"].casefold()
            if name in official:
                continue
            self.assertIsNone(re.search(r"\s+(?:\d{3,4}[pi]|fhd|uhd|hd|sd)$", name, re.I),
                              entry["name"])


    def test_duronto_tv_is_promoted_and_permanently_removed_dd_bharati_is_absent(self):
        duronto = [e for e in self.primary_rows("Duronto TV")
                   if e["attrs"].get("tvg-id") == "DurontoTV.bd"]
        self.assertEqual(len(duronto), 1)
        self.assertEqual(duronto[0]["attrs"].get("group-title"), "Kids")
        self.assertEqual(duronto[0]["attrs"].get("tvg-country"), "BD")
        self.assertEqual(self.rows("DD Bharati"), [])

    def test_repaired_music_logos_are_local_repository_assets(self):
        for name in ("Totalmusic 2000s", "Steelbird Music"):
            rows = self.rows(name)
            self.assertTrue(rows, name)
            logo = rows[0]["attrs"].get("tvg-logo", "")
            self.assertIn("saeidrahmanbd/BDIX-IPTV/main/logos/", logo, name)



    def test_banned_dd_india_and_dd_bharati_are_absent_from_master_playlist(self):
        self.assertEqual(self.rows("DD India"), [])
        self.assertEqual(self.rows("DD Bharati"), [])

    def test_expired_feeds_are_quarantined(self):
        for name in ("Dhinchaak", "Madani TV Bangla"):
            rows = self.rows(name)
            self.assertTrue(rows, name)
            self.assertTrue(all(row["attrs"].get("group-title") == "Review" for row in rows), name)


    def test_newly_reintroduced_permanently_removed_identities_are_absent(self):
        for name in (
            "Jeevan TV", "Kaumudy TV", "KCL TV", "Madhimugam TV",
            "Nandighosha TV", "NKR TV Kannada", "Odisha TV", "Pulari TV",
            "Raftaar Media", "Subin TV", "Tamilan TV", "Tehzeeb TV",
            "DD India", "DD Bharati", "Jan TV",
        ):
            self.assertEqual(self.rows(name), [], name)


    def test_enter10_backup_uses_the_primary_epg_identity(self):
        rows = [e for e in self.rows("Enterr10 Bangla")
                if e["attrs"].get("group-title") == "Backup"]
        self.assertTrue(rows)
        self.assertTrue(all(e["attrs"].get("tvg-id") == "Enter10Bangla.in" for e in rows))


if __name__ == "__main__":
    unittest.main()
