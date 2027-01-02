import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import re
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import protect_main_playlist as guard


class MainPlaylistProtectionTests(unittest.TestCase):
    def write(self, path, rows, categories=None):
        categories = categories or guard.CATEGORY_ORDER
        text = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(categories) + "\n"
        for row in rows:
            group, name, url, number, channel_id = row[:5]
            extra_attrs = row[5] if len(row) > 5 else {}
            number_attr = f' tvg-chno="{number}"' if number else ""
            id_attr = f' tvg-id="{channel_id}" channel-id="{channel_id}"' if channel_id else ""
            extra_attr_text = "".join(f' {key}="{value}"' for key, value in extra_attrs.items())
            text += f'#EXTINF:-1{number_attr}{id_attr}{extra_attr_text} tvg-name="{name}" group-title="{group}",{name}\n{url}\n'
        path.write_text(text, encoding="utf-8")

    def run_guard(self, before, after):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before)
            guard.snapshot(playlist, state)
            self.write(playlist, after)
            guard.verify(playlist, state)

    def assert_guard_blocks(self, before, after, before_categories=None, after_categories=None):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before, before_categories)
            guard.snapshot(playlist, state)
            self.write(playlist, after, after_categories if after_categories is not None else before_categories)
            with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit):
                    guard.verify(playlist, state)

    def test_metadata_repairs_and_new_discovery_rows_are_allowed(self):
        self.run_guard(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "B", "https://b", "2", "b.in")],
            [("Bangladesh", "A Updated", "https://a", "1", "a.bd"),
             ("Indian Movies", "B Updated", "https://b", "2", "b.in"),
             ("New Channels", "New discovery", "https://new", "", "new.in"),
             ("New Backups", "Alternate discovery", "https://alternate", "", "alternate.in")],
        )

    def test_reserved_manual_queue_registry_additions_are_allowed(self):
        before_categories = [group for group in guard.CATEGORY_ORDER
                             if group not in {"New Channels", "New Backups"}]
        after_categories = list(guard.CATEGORY_ORDER)
        before_rows = [("Bangladesh", "A", "https://a", "1", "a.bd")]
        after_rows = before_rows + [
            ("New Channels", "New discovery", "https://new", "", "new.in"),
            ("New Backups", "Alternate discovery", "https://alternate", "", "alternate.in"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, before_rows, before_categories)
            guard.snapshot(playlist, state)
            self.write(playlist, after_rows, after_categories)
            guard.verify(playlist, state)

    def test_exact_owner_approved_backup_promotions_can_move_into_primary_group_block(self):
        before = [
            ("Backup", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD"),
            ("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
            ("Sports", "B", "https://b.example/live.m3u8", "2", "b.in"),
        ]
        after = [
            ("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
            ("Indian Entertainment", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD"),
            ("Sports", "B", "https://b.example/live.m3u8", "2", "b.in"),
        ]
        self.run_guard(before, after)

    def test_verified_backup_replacement_allows_old_primary_to_move_to_backup(self):
        url = "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8"
        before = [
            ("Indian Entertainment", "B4U Kadak", "https://primary.example/b4u.m3u8", "107", "B4UKadak.in@SD"),
            ("Backup", "B4U Kadak", url, "", "B4UKadak.in@SD"),
            ("Sports", "Sports One", "https://sports.example/live.m3u8", "301", "sports.one"),
        ]
        after = [
            ("Indian Entertainment", "B4U Kadak", url, "107", "B4UKadak.in@SD"),
            ("Sports", "Sports One", "https://sports.example/live.m3u8", "301", "sports.one"),
            ("Backup", "B4U Kadak", "https://primary.example/b4u.m3u8", "", "B4UKadak.in@SD"),
        ]
        self.run_guard(before, after)

    def test_exact_authorized_primary_group_migration_is_exempt_from_relative_order_lock(self):
        url = "http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/98842.ts"
        before = [
            ("Indian Movies", "Star Movies", url, "110", "StarMovies.in"),
            ("Bangladesh", "Channel A", "https://example.org/channel-a.m3u8", "1", "channel.a"),
            ("Sports", "Sports One", "https://example.org/sports.m3u8", "301", "sports.one"),
        ]
        after = [
            ("Bangladesh", "Channel A", "https://example.org/channel-a.m3u8", "1", "channel.a"),
            ("International", "Star Movies", url, "110", "StarMovies.in"),
            ("Sports", "Sports One", "https://example.org/sports.m3u8", "301", "sports.one"),
        ]
        self.run_guard(before, after)

    def test_owner_approved_backup_migrations_require_exact_url_and_target_group(self):
        cases = [
            ("B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "Indian Entertainment"),

            ("Ananda TV", "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8", "Bangladesh"),
            ("Asian TV", "https://drk6xq0vhn.gpcdn.net/hls/asian_tv.m3u8", "Bangladesh"),
            ("ATN Bangla", "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/atnbd-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
            ("Bangla TV", "https://drk6xq0vhn.gpcdn.net/hls/bangla_tv_hd.m3u8", "Bangladesh"),
            ("Bijoy TV", "https://drk6xq0vhn.gpcdn.net/hls/bijoy_tv.m3u8", "Bangladesh"),
            ("Boishakhi TV", "https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8", "Bangladesh"),
            ("Channel I", "https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/channeli-8-org.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
            ("Desh Bangla TV", "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/deshbanglatv.stream/tracks-v1a1/mono.m3u8", "Bangladesh"),
            ("Ekattor TV", "https://nkafmbewiff.gpcdn.net/tile_1/master.m3u8", "Bangladesh"),
            ("Ekhon TV", "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/globaltv.stream/index.m3u8", "Bangladesh"),
            ("Ekushey TV", "http://210.4.72.204/hls-live/livepkgr/_definst_/liveevent/livestream3.m3u8", "Bangladesh"),
            ("Global TV", "http://190.93.224.42/GLOBAL/index.m3u8", "Bangladesh"),
            ("Jamuna TV", "https://drk6xq0vhn.gpcdn.net/hls/jamuna_tv.m3u8", "Bangladesh"),
            ("Mohona TV", "https://drk6xq0vhn.gpcdn.net/hls/mohona_tv.m3u8", "Bangladesh"),
            ("My TV", "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/mytv-up-off.stream/index.m3u8", "Bangladesh"),
            ("News 24", "https://amg13643-amg13643c1-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c1-amgplt0016/playlist.m3u8", "Bangladesh"),
            ("Nexus TV", "https://drk6xq0vhn.gpcdn.net/hls/nexus_tv.m3u8", "Bangladesh"),
            ("NTV", "https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8", "Bangladesh"),
            ("Somoy TV", "https://tvsen5.aynaott.com/somoytv/tracks-v1a1/mono.m3u8", "Bangladesh"),
            ("Discovery", "https://drk6xq0vhn.gpcdn.net/hls/discovery_hd.m3u8", "Documentaries"),
            ("Somoy TV", "https://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/422.ts", "Bangladesh"),
            ("PTV Sports", "http://103.16.24.4:8083/4.m3u8", "Sports"),
            ("PTV Sports", "https://live.msnetworks.net/ptv-sports/master.m3u8", "Review"),
            ("T Sports", "http://27.124.71.27/T-Sports/index.m3u8", "Bangladesh"),
            ("Islamic TV", "https://drk6xq0vhn.gpcdn.net/hls/islamic_tv.m3u8", "Bangladesh"),
            ("Manoranjan TV", "https://fta.ektv.in/live/23/master.m3u8", "Indian Entertainment"),
            ("Only Music", "https://livestream.unlimitedcdn.com/onlymusic/index.m3u8", "Indian Music"),
            ("Rajdhani TV", "https://drk6xq0vhn.gpcdn.net/hls/rajdhani_tv.m3u8", "Bangladesh"),
            ("SA TV", "https://nkafmbewiff.gpcdn.net/tile_3/master.m3u8", "Bangladesh"),
            ("Star Sports Select 1", "http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/7.m3u8", "Sports"),
            # Preserve the previously approved exact Star Sports Select 1 endpoint too.
            ("Star Sports Select 1", "http://103.135.253.32:8080/STAR-SPORTS-SELECT-1/index.m3u8", "Sports"),
            ("Comedy Central", "https://tvsen3.aynaott.com/5fUWDMxZ/index.m3u8", "International"),
            ("Cricbuzz", "http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/2494.ts", "Sports"),
            ("Peace TV Bangla", "https://dzkyvlfyge.erbvr.com/PeaceTvBangla/index.m3u8", "Religious"),
            ("RDS Social TV", "https://tvsen6.aynaott.com/RDSSocialTV/index.m3u8", "International"),
            ("Sony Sports Ten 1", "https://drk6xq0vhn.gpcdn.net/hls/sony_ten_1_j5wk9mr2xp7tq3v.m3u8", "Sports"),
            ("Sony Sports Ten 2", "https://drk6xq0vhn.gpcdn.net/hls/sony_ten_2_r6bv1yn8pk4wm9q.m3u8", "Sports"),
            ("Sony Sports Ten 5", "https://drk6xq0vhn.gpcdn.net/hls/sony_ten_5_n3tm7xp2lv9fd8z.m3u8", "Sports"),
            ("Ten Cricket", "https://drk6xq0vhn.gpcdn.net/hls/ten_cricket_hd.m3u8", "Sports"),
            ("Channel S", "https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/channels.stream/live-orgin/channels.stream/playlist.m3u8", "Bangladesh"),
            ("Desh Bangla TV", "https://play-gencdn.easypecker.com/gencdn/glaxytv/index.m3u8", "Bangladesh"),
            ("Peace TV English", "https://dzkyvlfyge.erbvr.com/PeaceTvEnglish/tracks-v4a1/mono.m3u8", "Religious"),
            ("Peace TV Urdu", "https://dzkyvlfyge.erbvr.com/PeaceTvUrdu/tracks-v4a1/mono.m3u8", "Religious"),
            ("Sport 1", "http://212.102.38.45/live/test_sport1_25p/playlist.m3u8", "Sports"),
            ("Sport 2", "http://212.102.38.45/live/test_sport_2/playlist.m3u8", "Sports"),
            ("DD Yadagiri", "https://fta.ektv.in/live/678/master.m3u8", "Review"),
            ("G TV", "https://app.ncare.live/live-orgin/gazibdz.stream/live-orgin/gazibdz.stream/chunks.m3u8", "Review"),
            ("beIN SPORTS", "http://ua.online24.pm/play/1101/350B326FB34F4B8/video.m3u8", "Review"),
            ("beIN SPORTS", "https://tvsen6.aynaott.com/beinsports/index.m3u8", "Review"),
            ("Channel 24", "https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8", "Review"),
            ("Choppertown", "https://linear-11.frequency.stream/dist/glewedtv/11/hls/master/playlist.m3u8", "Review"),
            ("Radio Norba TV", "https://stream12.xdevel.com/video0s975885-2349/stream/playlist_dvr.m3u8", "Review"),
            ("Sananda TV", "http://115.187.41.216:8080/sanandatv.ts", "Review"),
            ("TVM3", "http://livevideo.infomaniak.com/streaming/livecast/tvm3/playlist.m3u8", "Review"),
        ]
        for name, url, target in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="Backup",{name}'
            with self.subTest(name=name, url=url):
                self.assertEqual(guard.authorized_backup_migration_target(info, url), target)
                self.assertIsNone(guard.authorized_backup_migration_target(info, url + "?changed=1"))

    def test_owner_approved_bbc_world_review_promotion_requires_exact_endpoint(self):
        info = '#EXTINF:-1 tvg-name="BBC World" group-title="International",BBC World'
        url = "https://tvsen1.aynaott.com/shn6jGTk/index.m3u8"
        self.assertEqual(guard.authorized_review_to_primary_target(info, url, "Review"), "International")
        self.assertIsNone(guard.authorized_review_to_primary_target(info, url + "?changed=1", "Review"))
        self.assertIsNone(guard.authorized_review_to_primary_target(info, url, "Backup"))

    def test_owner_approved_discovery_review_restorations_require_exact_identity_and_endpoint(self):
        cases = [
            ("B4U Bhojpuri", "Indian Movies", "https://mumt05.tangotv.in/87NeALx2B4UBHOJPURI/index.m3u8"),
            ("Kerala Today TV", "Indian Entertainment", "https://live.skystream.in/live/krlatoday/index.m3u8"),
            ("Zee Bangla HD (1080p)", "Indian Bangla", "https://livetv.shamon-cable.net:8443/ZEE-Bangla/index.m3u8"),
        ]
        for name, target, url in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="{target}",{name}'
            with self.subTest(name=name):
                self.assertEqual(guard.authorized_review_to_primary_target(info, url, "Review"), target)
                self.assertIsNone(guard.authorized_review_to_primary_target(info, url + "?changed=1", "Review"))
        self.run_guard(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Review", "B4U Bhojpuri", cases[0][2], "", "B4UBhojpuri.in@SD"),
             ("Review", "Kerala Today TV", cases[1][2], "", "KeralaTodayTV.in@SD"),
             ("Review", "Zee Bangla HD (1080p)", cases[2][2], "", "ZeeBangla.in@HD")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Indian Bangla", "Zee Bangla HD (1080p)", cases[2][2], "1022", "ZeeBangla.in@HD"),
             ("Indian Movies", "B4U Bhojpuri", cases[0][2], "1020", "B4UBhojpuri.in@SD"),
             ("Indian Entertainment", "Kerala Today TV", cases[1][2], "1021", "KeralaTodayTV.in@SD")],
        )

    def test_owner_approved_review_duplicates_can_move_to_backup_only_for_primary_identities(self):
        cases = [
            ("DD Kashir", "DDKashir.in@SD", "https://cdn.pishow.tv/ott/live/16/master.m3u8"),
            ("The Q India", "TheQIndia.us@SD", "https://tvsen6.aynaott.com/3PjZZahm/index.m3u8"),
        ]
        before = [
            ("Indian Entertainment", "DD Kashir", "https://primary.example/ddkashir.m3u8", "294", "DDKashir.in@SD"),
            ("Indian Entertainment", "The Q India", "https://primary.example/theq.m3u8", "405", "TheQIndia.us@SD"),
            ("Review", "DD Kashir", cases[0][2], "", cases[0][1]),
            ("Review", "The Q India", cases[1][2], "", cases[1][1]),
        ]
        after = before[:2] + [
            ("Backup", "DD Kashir", cases[0][2], "", cases[0][1]),
            ("Backup", "The Q India", cases[1][2], "", cases[1][1]),
        ]
        for name, channel_id, url in cases:
            info = f'#EXTINF:-1 tvg-id="{channel_id}" channel-id="{channel_id}" tvg-name="{name}" group-title="Backup",{name}'
            self.assertTrue(guard.authorized_review_to_backup_target(info, url, "Review"))
            self.assertFalse(guard.authorized_review_to_backup_target(info, url + "?changed=1", "Review"))
        self.run_guard(before, after)

    def test_review_to_backup_requires_matching_primary_identity(self):
        self.assert_guard_blocks(
            [("Review", "The Q India", "https://tvsen6.aynaott.com/3PjZZahm/index.m3u8", "", "TheQIndia.us@SD")],
            [("Backup", "The Q India", "https://tvsen6.aynaott.com/3PjZZahm/index.m3u8", "", "TheQIndia.us@SD")],
        )

    def test_owner_approved_backup_migration_cannot_use_the_wrong_target_group(self):
        self.assert_guard_blocks(
            [("Backup", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD")],
            [("Indian Music", "B4U Kadak", "https://amg01408-amg01408c6-amgplt0747.playout.now3.amagi.tv/b4ua001/playlist.m3u8", "107", "B4UKadak.in@SD")],
        )

    def test_current_backup_rows_match_a_primary_identity_or_are_quarantined(self):
        from restore_protected_review import authorized_backup_migration_target, is_authorized_primary_to_review_migration

        playlist = Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u"
        rows = guard.records(playlist)
        primary_keys = set()
        pending_migration_keys = set()
        normalize = lambda value: re.sub(r"[^a-z0-9]+", "", str(value).casefold())
        canonical_id = lambda value: re.sub(
            r"@(?:SD|HD|FHD|UHD|4K|8K|360P|480P|576P|720P|1080P|1440P|2160P)$",
            "", str(value).strip(), flags=re.I
        ).casefold()
        for row in rows:
            if row["group"] in guard.PRIMARY_GROUPS:
                primary_keys.update(canonical_id(value) for value in row["ids"])
                name_key = normalize(row["name"])
                if name_key:
                    primary_keys.add("name:" + name_key)
            elif row["group"] == "Review" and is_authorized_primary_to_review_migration(row["info"], row["url"], "Backup"):
                # Exact owner-approved orphan Backup streams are quarantined in Review.
                pending_migration_keys.update(canonical_id(value) for value in row["ids"])
                name_key = normalize(row["name"])
                if name_key:
                    pending_migration_keys.add("name:" + name_key)
            elif row["group"] == "Backup" and authorized_backup_migration_target(row["info"], row["url"]):
                # An exact owner-approved candidate may wait in Backup until
                # its local-logo and live-stream checks pass in maintenance.
                pending_migration_keys.update(canonical_id(value) for value in row["ids"])
                name_key = normalize(row["name"])
                if name_key:
                    pending_migration_keys.add("name:" + name_key)
        accepted_keys = primary_keys | pending_migration_keys
        unmatched = []
        for row in rows:
            if row["group"] != "Backup":
                continue
            keys = {canonical_id(value) for value in row["ids"]}
            name_key = normalize(row["name"])
            if name_key:
                keys.add("name:" + name_key)
            if not keys.intersection(accepted_keys):
                unmatched.append((
                    row["name"],
                    sorted(canonical_id(value) for value in row["ids"]),
                ))
        # Exact legacy orphan-backup debt is owner-controlled. Keep the known
        # rows visible and unchanged; fail if an additional unmatched identity
        # appears or any of these known rows disappear unexpectedly.
        self.assertEqual(
            sorted(unmatched),
            sorted([
                ("BTV Chattogram", ["btvchattogram.bd"]),
                ("Punjabi Music", ["punjabimusichd.in"]),
                ("Punjabi TV", ["punjabitv.in"]),
                ("Punjabi TV", ["punjabitv.in"]),
            ]),
        )


    def test_unapproved_existing_group_change_is_blocked(self):
        self.assert_guard_blocks(
            [("International", "A", "https://a", "1", "a.us")],
            [("Indian Movies", "A", "https://a", "1", "a.us")],
        )



    def test_canonical_group_sorting_is_blocked_during_routine_maintenance(self):
        self.assert_guard_blocks(
            [("Indian Movies", "B", "https://b", "2", "b.in"),
             ("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "B", "https://b", "2", "b.in")],
        )

    def test_primary_renumbering_is_blocked_during_routine_maintenance(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "12", "a.bd"),
             ("Bangladesh", "B", "https://b", "23", "b.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
        )

    def test_numbered_backup_is_normalized_to_unnumbered_queue(self):
        self.run_guard(
            [("Backup", "A alternate", "https://a", "501", "a.bd"),
             ("Bangladesh", "B", "https://b", "", "b.bd")],
            [("Backup", "A alternate metadata fixed", "https://a", "", "a.bd"),
             ("Bangladesh", "B metadata fixed", "https://b", "", "b.bd")],
        )



    def test_credential_bearing_primary_and_backup_routes_can_move_to_review(self):
        self.run_guard(
            [
                ("Bangladesh", "A", "https://provider.example/live/account/password/1.ts", "12", "a.bd"),
                ("Backup", "B", "https://cdn.example/live.m3u8?hdnts=signature", "", "b.in"),
                ("Sports", "C", "https://direct.example/sports.m3u8", "17", "c.in"),
            ],
            [
                ("Sports", "C", "https://direct.example/sports.m3u8", "17", "c.in"),
                ("Review", "A", "https://provider.example/live/account/password/1.ts", "", "a.bd"),
                ("Review", "B", "https://cdn.example/live.m3u8?hdnts=signature", "", "b.in"),
            ],
        )

    def test_verified_salam_bangla_remains_in_religious_with_primary_number(self):
        rows = guard.records(Path(__file__).resolve().parents[1] / "IPTV-Playlist.m3u")
        salam = [row for row in rows if row["name"] == "Salam Bangla"]
        self.assertEqual(len(salam), 1)
        self.assertEqual(salam[0]["group"], "Religious")
        self.assertTrue(salam[0].get("number"))

    def test_verified_salam_bangla_cannot_be_quarantined_to_review(self):
        self.assert_guard_blocks(
            [("Religious", "Salam Bangla", "http://115.187.41.216:8080/hls/salambangla/index.m3u8", "994", "SalamBangla.in")],
            [("Review", "Salam Bangla", "http://115.187.41.216:8080/hls/salambangla/index.m3u8", "", "SalamBangla.in")],
        )

    def test_verified_islamic_indian_religious_channels_are_not_quarantined(self):
        examples = [
            ("Channel WIN", "https://cdn.pishow.tv/ott/live/229/master.m3u8", "291", "ChannelWIN.in@SD"),
            ("FGN Channel", "http://103.175.73.12:8080/live/856/856_0.m3u8", "356", "FGNChannel.in"),
            ("iPlus TV", "https://5dd3981940faa.streamlock.net/iplustv/iplustv/chunklist_w1445132565.m3u8", "362", "iPlusTV.in"),
            ("Amozhgary TV", "https://app-live.org/live/3268334b/index.m3u8", "943", "AmozhgaryTV.iq"),
        ]
        for name, url, number, channel_id in examples:
            with self.subTest(name=name):
                self.assert_guard_blocks(
                    [("Religious", name, url, number, channel_id)],
                    [("Review", name, url, "", channel_id)],
                )

    def test_unrelated_primary_move_to_review_remains_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://direct.example/a.m3u8", "12", "a.bd")],
            [("Review", "A", "https://direct.example/a.m3u8", "", "a.bd")],
        )

    def test_blank_primary_numbers_can_be_filled_sequentially_after_existing_max(self):
        before = [
            ("Bangladesh", "A", "https://a", "1", "a.bd"),
            ("Bangladesh", "B", "https://b", "8", "b.bd"),
            ("Indian Movies", "C", "https://c", "", "c.in"),
            ("Indian Music", "D", "https://d", "", "d.in"),
            ("Backup", "B alternate", "https://b-alt", "", "b.bd"),
        ]
        after = [
            ("Bangladesh", "A", "https://a", "1", "a.bd"),
            ("Bangladesh", "B", "https://b", "8", "b.bd"),
            ("Indian Movies", "C", "https://c", "9", "c.in"),
            ("Indian Music", "D", "https://d", "10", "d.in"),
            ("Backup", "B alternate", "https://b-alt", "", "b.bd"),
        ]
        self.run_guard(before, after)

    def test_blank_primary_number_fill_must_be_sequential_and_after_existing_max(self):
        before = [
            ("Bangladesh", "A", "https://a", "8", "a.bd"),
            ("Indian Movies", "B", "https://b", "", "b.in"),
            ("Indian Music", "C", "https://c", "", "c.in"),
        ]
        self.assert_guard_blocks(
            before,
            [
                ("Bangladesh", "A", "https://a", "8", "a.bd"),
                ("Indian Movies", "B", "https://b", "10", "b.in"),
                ("Indian Music", "C", "https://c", "9", "c.in"),
            ],
        )
        self.assert_guard_blocks(
            before,
            [
                ("Bangladesh", "A", "https://a", "8", "a.bd"),
                ("Indian Movies", "B", "https://b", "7", "b.in"),
                ("Indian Music", "C", "https://c", "9", "c.in"),
            ],
        )

    def test_owner_curated_existing_group_and_number_are_immutable(self):
        before = [
            ("Backup", "A alternate", "https://a", "501", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ]
        self.assert_guard_blocks(before, [
            ("Bangladesh", "A alternate", "https://a", "1", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ])
        self.assert_guard_blocks(before, [
            ("Backup", "A alternate", "https://a", "502", "a.bd"),
            ("Bangladesh", "B", "https://b", "12", "b.bd"),
        ])

    def test_non_primary_rows_must_be_unnumbered(self):
        self.assert_guard_blocks(
            [("Backup", "A alternate", "https://a", "", "a.bd")],
            [("Backup", "A alternate", "https://a", "1", "a.bd")],
        )


    def test_primary_number_gap_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "7", "b.bd")],
        )

    def test_category_registry_must_be_canonical(self):
        rows = [("Bangladesh", "A", "https://a", "1", "a.bd")]
        self.assert_guard_blocks(rows, rows, guard.CATEGORY_ORDER, list(reversed(guard.CATEGORY_ORDER)))

    def test_explicit_unverified_discovery_holds_may_be_added_to_review(self):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, [("Bangladesh", "A", "https://a", "1", "a.bd")])
            guard.snapshot(playlist, state)
            text = playlist.read_text(encoding="utf-8")
            text += (
                '#EXTINF:-1 tvg-id="B4UMusic.in" tvg-name="B4U Music" '
                'group-title="Review" x-discovery-hold-reason="unverified-backup-stream",B4U Music\n'
                'https://example.org/b4u-music.m3u8\n'
            )
            playlist.write_text(text, encoding="utf-8")
            guard.verify(playlist, state)

    def test_new_review_rows_without_an_explicit_discovery_hold_are_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Review", "Unexplained new row", "https://new", "", "new.in")],
        )

    def test_new_rows_outside_discovery_queues_are_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Indian Movies", "Unreviewed discovery", "https://new", "2", "new.in")],
        )

    def test_exact_duplicate_backup_row_removal_is_allowed_when_primary_retains_same_url_and_id(self):
        self.run_guard(
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan"),
             ("Backup", "DD Rajasthan", "https://same", "", "dd.rajasthan")],
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan")],
        )

    def test_distinct_backup_alternative_removal_is_still_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "DD Rajasthan", "https://primary", "1", "dd.rajasthan"),
             ("Backup", "DD Rajasthan alternate", "https://alternate", "", "dd.rajasthan")],
            [("Bangladesh", "DD Rajasthan", "https://primary", "1", "dd.rajasthan")],
        )

    def test_same_url_backup_with_different_identity_is_not_authorized_for_removal(self):
        self.assert_guard_blocks(
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan"),
             ("Backup", "Different identity", "https://same", "", "different.id")],
            [("Bangladesh", "DD Rajasthan", "https://same", "1", "dd.rajasthan")],
        )

    def test_exact_authorized_discovery_queue_removals_require_matching_identity_and_url(self):
        friends = "https://server.playontv.in/friendstv/index.m3u8"
        colors = "https://livetv.shamon-cable.net:8443/Colors-bangla-cinema/index.m3u8"
        jalsha = "https://livetv.shamon-cable.net:8443/Jalsha-Movies/index.m3u8"
        before = [
            ("New Channels", "Friends TV", friends, "", "FriendsTV.in"),
            ("New Backups", "Colors Bangla Cinema", colors, "", "ColorsBanglaCinema.in@SD"),
            ("New Backups", "Jalsha Movies", jalsha, "", "JalshaMovies.in@SD"),
        ]
        self.run_guard(before, [])
        self.assert_guard_blocks(
            [("New Backups", "Jalsha Movies", jalsha + "?changed=1", "", "JalshaMovies.in@SD")],
            [],
        )

    def test_policy_invalid_discovery_queue_removal_is_allowed_but_valid_queue_removal_is_blocked(self):
        before = [
            ("New Channels", "Vyas Channel", "https://example.org/vyas.m3u8", "", "VyasChannel.in"),
            ("New Channels", "Channel 24", "https://example.org/channel24.m3u8", "", "Channel24.bd"),
        ]
        after = [
            ("New Channels", "Channel 24", "https://example.org/channel24.m3u8", "", "Channel24.bd"),
        ]
        self.run_guard(before, after)
        self.assert_guard_blocks(
            [("New Channels", "Channel 24", "https://example.org/channel24.m3u8", "", "Channel24.bd")],
            [],
        )

    def test_existing_deletion_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("Bangladesh", "B", "https://b", "2", "b.bd")],
            [("Bangladesh", "B", "https://b", "1", "b.bd")],
        )

    def test_existing_url_replacement_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://replacement", "1", "a.bd")],
        )

    def test_preservation_diagnostics_identify_missing_row_and_redact_stream_url(self):
        before = [
            {"name": "Channel A", "group": "Bangladesh", "number": "1",
             "ids": {"channel.a"}, "url": "https://private.example/live/token-a.m3u8"},
        ]
        after = [
            {"name": "Channel A", "group": "Bangladesh", "number": "1",
             "ids": {"channel.a"}, "url": "https://replacement.example/live/token-b.m3u8"},
        ]
        expected = __import__("collections").Counter(row["url"] for row in before)
        actual = __import__("collections").Counter(row["url"] for row in after)
        failures = ["1 pre-existing URL occurrence(s) disappeared or were replaced."]
        diagnostics = guard.build_preservation_diagnostics(
            before, before, after, expected, actual, failures, [], 
            [before[0]["url"]], [],
        )
        self.assertEqual(diagnostics["counts"]["missing_url_occurrences"], 1)
        self.assertEqual(diagnostics["missing_preexisting_rows"][0]["name"], "Channel A")
        self.assertEqual(
            diagnostics["same_identity_or_name_candidates_after"][0]
                ["same_identity_or_name_rows_after"][0]["url_sha256"],
            __import__("hashlib").sha256(after[0]["url"].encode("utf-8")).hexdigest(),
        )
        self.assertEqual(diagnostics["order_check"]["status"], "skipped_due_to_missing_preexisting_url")
        rendered = json.dumps(diagnostics)
        self.assertNotIn("private.example", rendered)
        self.assertNotIn("token-a", rendered)
        self.assertNotIn("replacement.example", rendered)

    def test_duplicate_new_discovery_url_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a", "1", "a.bd")],
            [("Bangladesh", "A", "https://a", "1", "a.bd"),
             ("New Channels", "Discovery A", "https://new", "", "new.in"),
             ("New Backups", "Discovery B", "https://new", "", "new.in")],
        )

    def test_duplicate_url_occurrence_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://same", "1", "a.bd")],
            [("Bangladesh", "A", "https://same", "1", "a.bd"),
             ("New Backups", "Duplicate URL", "https://same", "", "a.bd")],
        )




    def test_existing_blank_primary_number_is_filled_only_after_existing_maximum(self):
        self.run_guard(
            [("Bangladesh", "Missing number", "https://missing", "", "missing.bd"),
             ("Bangladesh", "Already numbered", "https://numbered", "17", "numbered.bd")],
            [("Bangladesh", "Missing number", "https://missing", "18", "missing.bd"),
             ("Bangladesh", "Already numbered", "https://numbered", "17", "numbered.bd")],
        )


    def test_quality_suffixes_are_distinct_feed_identities(self):
        before = [
            ("Indian Movies", "Sony Max HD", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@SD"),
        ]
        # Metadata-only repairs must pass without conflating HD and SD IDs.
        self.run_guard(before, [
            ("Indian Movies", "Sony Max HD", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@SD"),
        ])

    def test_same_exact_feed_id_with_conflicting_names_is_blocked(self):
        before = [
            ("Indian Movies", "Sony Max", "https://sony.example/hd", "154", "SonyMax.in@HD"),
        ]
        self.assert_guard_blocks(before, [
            ("Indian Movies", "Sony Max", "https://sony.example/hd", "154", "SonyMax.in@HD"),
            ("Indian Movies", "Sony Max SD", "https://sony.example/sd", "153", "SonyMax.in@HD"),
        ])


    def test_exact_owner_approved_new_channel_promotions(self):
        cases = [
            ("Channel WIN", "https://cdn.smartstream.video/smartstream-us/channelwinlive/channelwinlive/playlist.m3u8", "Religious"),
            ("Citi Channel Online", "http://cloud.logichost.in:1935/live/citi/playlist.m3u8", "Indian Entertainment"),
            ("CTV", "https://stream.ottlive.co.in/ctv/index.m3u8", "Indian Music"),
            ("Epic Kids", "https://cc-t8lqe1o99pszu.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-t8lqe1o99pszu/playlist.m3u8", "Kids"),
            ("Kasargod Vision", "https://live.skystream.in/live/kasaragodvsn/index.m3u8", "Indian Entertainment"),
            ("Malabar Channel Live", "http://cloud.logichost.in:1935/live/malabarnews/index.m3u8", "Indian Entertainment"),
            ("Malappuram Cable Vision", "http://cloud.logichost.in:1935/live/mcvlive/playlist.m3u8", "Indian Entertainment"),
            ("N Vision", "https://ipcloud.live/nvision/nvisionhd/index.m3u8", "Indian Entertainment"),
            ("NAN TV", "https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/nantv.stream/live-orgin/nantv.stream/playlist.m3u8", "Bangladesh"),
            ("The Jungle Book", "https://cc-4bhi5osabejc9.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-4bhi5osabejc9/junglebook.m3u8", "Kids"),
        ]
        for name, url, target in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="{target}",{name}'
            with self.subTest(name=name):
                self.assertEqual(guard.authorized_new_channel_promotion_target(info, url, "New Channels"), target)
                self.assertIsNone(guard.authorized_new_channel_promotion_target(info, url + "?changed=1", "New Channels"))

    def test_exact_new_backup_alternates_can_move_to_backup_only_with_a_primary_identity(self):
        cases = [
            ("Bhojpuri Cinema", "https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8", "BhojpuriCinema.in@SD"),
            ("FGN Channel", "https://samitaorigin.tangotv.in/FGNCHANNEL/SAMITAORIGIN/index.m3u8", "FGNChannel.in"),
            ("Minimax", "https://vodzong.mjunoon.tv:8087/streamtest/disckids-157-1/playlist.m3u8", "custom.minimax"),
            ("Oli TV", "https://hlslive.olidigital.in/olitv/olitv/index.m3u8", "OliTV.in@SD"),
            ("Safari TV", "https://fta.ektv.in/live/410/master.m3u8", "SafariTV.in@SD"),
            ("The Movie Club", "https://mumbai-edge.smartplaytv.in/TheMovieClub/index.m3u8", "TheMovieClub.in@HD"),
        ]
        before = [
            ("Indian Movies", "Bhojpuri Cinema", "https://primary.example/bhojpuri.m3u8", "112", "BhojpuriCinema.in@SD"),
            ("Indian Movies", "The Movie Club", "https://primary.example/movieclub.m3u8", "168", "TheMovieClub.in@HD"),
            ("Indian Music", "Oli TV", "https://primary.example/oli.m3u8", "206", "OliTV.in@SD"),
            ("Documentaries", "Safari TV", "https://primary.example/safari.m3u8", "853", "SafariTV.in@SD"),
            ("Kids", "Minimax", "https://primary.example/minimax.m3u8", "902", "custom.minimax"),
            ("Religious", "FGN Channel", "https://primary.example/fgn.m3u8", "992", "FGNChannel.in"),
        ]
        before_with_queue = list(before) + [("New Backups", name, url, "", channel_id) for name, url, channel_id in cases]
        after = list(before) + [("Backup", name, url, "", channel_id) for name, url, channel_id in cases]
        self.run_guard(before_with_queue, after)
        for name, url, _ in cases:
            info = f'#EXTINF:-1 tvg-name="{name}" group-title="Backup",{name}'
            self.assertTrue(guard.is_authorized_new_backup_to_backup_migration(info, url, "New Backups"))
            self.assertFalse(guard.is_authorized_new_backup_to_backup_migration(info, url + "?changed=1", "New Backups"))

    def test_new_backup_orphan_can_be_promoted_to_primary_only_by_exact_rule(self):
        url = "https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8"
        info = '#EXTINF:-1 tvg-name="Balle Balle" group-title="Indian Music",Balle Balle'
        self.assertEqual(guard.authorized_new_backup_primary_promotion_target(info, url, "New Backups"), "Indian Music")
        self.assertIsNone(guard.authorized_new_backup_primary_promotion_target(info, url + "?changed=1", "New Backups"))
        self.run_guard(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("New Backups", "Balle Balle", url, "", "BalleBalle.in@HD")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Indian Music", "Balle Balle", url, "1024", "BalleBalle.in@HD")],
        )

    def test_unrepresented_new_channel_alternate_review_hold_is_allowed(self):
        with tempfile.TemporaryDirectory() as directory:
            playlist = Path(directory) / "IPTV-Playlist.m3u"
            state = Path(directory) / "state.json"
            self.write(playlist, [("Bangladesh", "A", "https://a", "1", "a.bd")])
            guard.snapshot(playlist, state)
            text = playlist.read_text(encoding="utf-8")
            text += (
                '#EXTINF:-1 tvg-id="Alt.in" tvg-name="Alternate" group-title="Review" '
                'x-discovery-hold-reason="unrepresented-new-channel-alternate",Alternate\n'
                'https://example.org/alternate.m3u8\n'
            )
            playlist.write_text(text, encoding="utf-8")
            guard.verify(playlist, state)

    def test_unapproved_new_primary_row_is_blocked(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Indian Movies", "Unapproved primary", "https://new.example/live.m3u8", "99", "unapproved.in")],
        )

    def test_allowlisted_new_backup_endpoint_cannot_be_injected_without_baseline_queue_row(self):
        url = "https://samitaorigin.tangotv.in/FGNCHANNEL/SAMITAORIGIN/index.m3u8"
        self.assert_guard_blocks(
            [("Religious", "FGN Channel", "https://primary.example/fgn.m3u8", "992", "FGNChannel.in")],
            [("Religious", "FGN Channel", "https://primary.example/fgn.m3u8", "992", "FGNChannel.in"),
             ("Backup", "FGN Channel", url, "", "FGNChannel.in")],
        )

    def test_allowlisted_orphan_promotion_cannot_be_injected_without_baseline_queue_row(self):
        url = "https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8"
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Indian Music", "Balle Balle", url, "1024", "BalleBalle.in@HD")],
        )
    def test_new_backup_cannot_move_to_backup_without_a_primary_identity(self):
        self.assert_guard_blocks(
            [("New Backups", "Bhojpuri Cinema", "https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8", "", "BhojpuriCinema.in@SD")],
            [("Backup", "Bhojpuri Cinema", "https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8", "", "BhojpuriCinema.in@SD")],
        )


    def test_exact_probe_confirmed_dead_discovery_queue_row_can_be_removed(self):
        url = "https://cdn2.in/SteelbirdMusicTVhls/live.m3u8"
        before = [
            ("New Channels", "Steelbird Music ᴴᴰ", url, "", "SteelbirdMusic.in"),
            ("Bangladesh", "Owner Channel", "https://owner.example/live.m3u8", "1", "owner.bd"),
        ]
        after = [before[1]]
        self.run_guard(before, after)

    def test_dead_discovery_queue_removal_allowlist_is_exact(self):
        info = '#EXTINF:-1 tvg-id="SteelbirdMusic.in" tvg-name="Steelbird Music" group-title="New Channels",Steelbird Music'
        url = "https://cdn2.in/SteelbirdMusicTVhls/live.m3u8"
        self.assertTrue(guard.is_authorized_removal(info, url))
        self.assertFalse(guard.is_authorized_removal(info, url + "?token=changed"))
        self.assertFalse(guard.is_authorized_removal(info.replace('New Channels','New Backups'), url))
        self.assertFalse(guard.is_authorized_removal(info.replace('SteelbirdMusic.in','other.in'), url))




    def test_exact_owner_authorized_direct_primary_additions_are_allowed(self):
        before = [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd")]
        after = before + [
            ("Bangladesh", "BTV Chattogram", "https://drk6xq0vhn.gpcdn.net/hls/btv_ctg_720/index.m3u8", "1082", "BTVChattogram.bd"),
            ("Bangladesh", "Channel 24", "https://tvsen6.aynaott.com/ebbynsyhdbxc/index.m3u8", "1083", "Channel24.bd"),
            ("Bangladesh", "Star News", "https://owrcovcrpy.gpcdn.net/bpk-tv/1710/output/index.m3u8", "1084", "StarNews.bd@SD"),
        ]
        self.run_guard(before, after)

    def test_direct_primary_addition_allowlist_requires_exact_url(self):
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Bangladesh", "BTV Chattogram", "https://wrong.example/btv.m3u8", "1082", "BTVChattogram.bd")],
        )

    def test_me_tv_review_row_can_be_promoted_with_exact_owner_approval(self):
        url = "http://103.175.242.10:8080/metv/index.m3u8"
        self.run_guard(
            [("Review", "Me TV", url, "", "MeTV.bd")],
            [("Bangladesh", "Me TV", url, "1085", "MeTV.bd")],
        )

    def test_exact_owner_authorized_direct_backup_additions_are_allowed(self):
        before = [
            ("Indian Bangla", "Zee Bangla", "https://primary.example/zee.m3u8", "1063", "ZeeBangla.in@HD"),
            ("Pakistani", "Ary Digital", "https://primary.example/ary.m3u8", "424", "ary.digital.pk"),
            ("Sports", "Ten Sports", "https://primary.example/ten.m3u8", "588", "TenSports.pk"),
            ("Religious", "Peace TV Bangla", "https://primary.example/peace.m3u8", "985", "PeaceTVBangla.ae"),
        ]
        after = before + [
            ("Backup", "Ary Digital", "https://live.incableinternet.com/ary-digital/master.m3u8", "", "ary.digital.pk"),
            ("Backup", "Peace TV Bangla", "https://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v3a1/mono.m3u8", "", "PeaceTVBangla.ae"),
            ("Backup", "Ten Sports", "https://cdn4.mjunoon.tv:8087/streamtest/157-3M/chunks.m3u8", "", "TenSports.pk"),
            ("Backup", "Zee Bangla", "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8", "", "ZeeBangla.in@HD"),
        ]
        self.run_guard(before, after)

    def test_direct_backup_addition_requires_exact_url_and_primary_identity(self):
        self.assert_guard_blocks(
            [("Indian Bangla", "Zee Bangla", "https://primary.example/zee.m3u8", "1063", "ZeeBangla.in@HD")],
            [("Indian Bangla", "Zee Bangla", "https://primary.example/zee.m3u8", "1063", "ZeeBangla.in@HD"),
             ("Backup", "Zee Bangla", "https://wrong.example/changed.m3u8", "", "ZeeBangla.in@HD")],
        )
        self.assert_guard_blocks(
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd")],
            [("Bangladesh", "A", "https://a.example/live.m3u8", "1", "a.bd"),
             ("Backup", "Zee Bangla", "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8", "", "ZeeBangla.in@HD")],
        )

    def test_orphan_backup_rows_cannot_be_moved_to_review_without_allowlist(self):
        before = [
            ("Backup", "ATN News", "https://tvsen6.aynaott.com/da6WMXAks547t/index.m3u8", "", "ATNNews.bd"),
            ("Backup", "Bangla Vision", "https://tvsen5.aynaott.com/tgUzrtunAF/index.m3u8", "", "BanglaVision.bd"),
        ]
        after = [
            ("Review", "ATN News", "https://tvsen6.aynaott.com/da6WMXAks547t/index.m3u8", "", "ATNNews.bd"),
            ("Review", "Bangla Vision", "https://tvsen5.aynaott.com/tgUzrtunAF/index.m3u8", "", "BanglaVision.bd"),
        ]
        self.assert_guard_blocks(before, after)

    def test_duronto_tv_exact_review_to_kids_promotion(self):
        url = "https://tvsen5.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.fmp4.m3u8"
        before = [("Review", "Duronto TV", url, "", "DurontoTV.bd")]
        after = [("Kids", "Duronto TV", url, "1087", "DurontoTV.bd")]
        self.run_guard(before, after)
        info = '#EXTINF:-1 tvg-id="DurontoTV.bd" channel-id="DurontoTV.bd" tvg-name="Duronto TV" group-title="Kids",Duronto TV'
        self.assertEqual(guard.authorized_review_to_primary_target(info, url, "Review"), "Kids")
        self.assertIsNone(guard.authorized_review_to_primary_target(info, url + "?changed=1", "Review"))


if __name__ == "__main__":
    unittest.main()
