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
        for entry in self.entries:
            for key in required:
                self.assertTrue(entry["attrs"].get(key, "").strip(),
                                f'{entry["name"]}: missing {key}')
            languages = entry["attrs"]["tvg-language"].split(";")
            self.assertTrue(all(re.fullmatch(r"[a-z]{3}", value) for value in languages),
                            f'{entry["name"]}: invalid tvg-language {languages}')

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
                    "zee bangla hd", "zee telugu hd"}
        for entry in self.entries:
            name = entry["attrs"]["tvg-name"].casefold()
            if name in official:
                continue
            self.assertIsNone(re.search(r"\s+(?:\d{3,4}[pi]|fhd|uhd|hd|sd)$", name, re.I),
                              entry["name"])


    def test_owner_approved_friends_tv_and_duronto_tv_are_in_primary_groups(self):
        friends = self.primary_rows("Friends TV")
        duronto = [e for e in self.primary_rows("Duronto TV")
                   if e["attrs"].get("tvg-id") == "DurontoTV.bd"]
        self.assertEqual(len(friends), 1)
        self.assertEqual(friends[0]["attrs"].get("group-title"), "Indian Bangla")
        self.assertEqual(friends[0]["attrs"].get("tvg-country"), "IN")
        self.assertEqual(friends[0]["attrs"].get("tvg-language"), "ben")
        self.assertEqual(len(duronto), 1)
        self.assertEqual(duronto[0]["attrs"].get("group-title"), "Kids")
        self.assertEqual(duronto[0]["attrs"].get("tvg-country"), "BD")

    def test_permanently_removed_dd_bharati_is_not_published(self):
        self.assertEqual(self.rows("DD Bharati"), [])

    def test_all_permanent_ban_identities_are_absent_from_published_playlist(self):
        banned_ids = {
            "nepal1.in", "jaihindtv.in", "4sidestv.in", "ddindia.in",
            "globalpunjab.in", "jantv.in", "kaumudytv.in", "nandighoshatv.in",
            "odishatv.in", "raftaarmedia.in", "taazatv.in", "tamilantv.in",
            "tehzeebtv.in", "nkrtvkannada.in", "ayushtv.in", "vcv.in",
            "kcltv.in", "jeevantv.in", "sirikannadaalltime.in", "pankh.in",
            "starnet.in", "uniquetv.in", "subintv.in", "tvbricsenglish.in",
            "meialaitv.in", "makkaltv.in", "madhimugamtv.in", "banglajagotv.in",
            "ddbharati.in", "foodfood.in", "xxtremejobshindi.in", "powerturktv.tr",
            "cvrhealth.in", "voktatv.bd", "nmmediachannelhd.in", "zodiaktv.in",
        }
        found = []
        for entry in self.entries:
            for key in ("tvg-id", "channel-id"):
                identity = entry["attrs"].get(key, "").casefold().split("@", 1)[0]
                if identity in banned_ids:
                    found.append((entry["name"], key, identity))
        self.assertEqual(found, [])

    def test_all_published_logos_are_local_png_assets(self):
        for entry in self.entries:
            logo = entry["attrs"].get("tvg-logo", "")
            self.assertIn("raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/", logo,
                          entry["name"])
            self.assertTrue(logo.lower().split("?", 1)[0].endswith(".png"), entry["name"])

    def test_repaired_music_logo_references_are_repository_local(self):
        for name in ("Totalmusic 2000s", "Steelbird Music"):
            rows = self.rows(name)
            self.assertTrue(rows, name)
            logo = rows[0]["attrs"].get("tvg-logo", "")
            self.assertIn("/logos/", logo, name)
            self.assertIn("saeidrahmanbd/BDIX-IPTV/main/logos/", logo, name)


    def test_enter10_backup_uses_the_primary_epg_identity(self):
        rows = [e for e in self.rows("Enterr10 Bangla")
                if e["attrs"].get("group-title") == "Backup"]
        self.assertTrue(rows)
        self.assertTrue(all(e["attrs"].get("tvg-id") == "Enter10Bangla.in" for e in rows))


if __name__ == "__main__":
    unittest.main()
