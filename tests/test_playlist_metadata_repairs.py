from pathlib import Path
import re
import sys
import unittest
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import reorganize_international_playlist as international_reorg
import permanent_removals
import pre_publish_gate


def playlist_rows(path):
    rows = []
    current = None
    for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if line.startswith("#EXTINF:"):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
            comma = line.find(",")
            display = line[comma + 1:].strip() if comma >= 0 else ""
            current = {"line": line_number, "attrs": attrs, "display": display, "raw": line}
        elif current and line.strip().startswith(("http://", "https://")):
            rows.append(current)
            current = None
    return rows


class PlaylistMetadataRepairTests(unittest.TestCase):
    def test_only_master_playlist_advertises_the_public_xmltv_guide(self):
        expected = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/epg/epg.xml"
        iptv_header = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8-sig").splitlines()[0]
        self.assertIn(f'url-tvg="{expected}"', iptv_header)
        self.assertIn(f'x-tvg-url="{expected}"', iptv_header)
        international_header = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8-sig").splitlines()[0]
        self.assertNotIn("url-tvg=", international_header)
        self.assertNotIn("x-tvg-url=", international_header)

    def test_metadata_normalizer_only_writes_existing_local_unblocked_logos(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "logos").mkdir()
            (root / "reports").mkdir()
            (root / "logos" / "desh-tv.png").write_bytes(b"test asset")
            (root / "logos" / "a-sports-5485adff.png").write_bytes(b"blocked asset")
            (root / "IPTV-Playlist.m3u").write_text(
                '#EXTM3U\n'
                '#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","Sports","Backup","Review"]\n'
                '#EXTINF:-1 tvg-name="Desh TV" group-title="Bangladesh",Desh TV\n'
                'https://example.test/desh.m3u8\n'
                '#EXTINF:-1 tvg-name="A.SPORTS." group-title="Sports",A.SPORTS.\n'
                'https://example.test/asports.m3u8\n',
                encoding="utf-8",
            )
            env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "normalize_metadata.py")],
                cwd=root, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn('tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/desh-tv.png"', output)
        self.assertNotIn('tvg-logo="logos/desh-tv.png"', output)
        self.assertNotIn('tvg-logo="logos/a-sports-5485adff.png"', output)

    def test_pitaara_duplicate_endpoint_is_removed_without_renumbering_neighboring_channels(self):
        rows = playlist_rows(ROOT / "IPTV-Playlist.m3u")
        pitaara = [row for row in rows if row["attrs"].get("tvg-id") == "Pitaara.in@SD" and row["attrs"].get("group-title") == "Indian Movies"]
        duplicate_name = [row for row in rows if row["attrs"].get("tvg-id") == "PitaaraMovies.in@SD"]
        self.assertEqual(len(pitaara), 1)
        self.assertEqual(pitaara[0]["attrs"].get("tvg-chno"), "152")
        self.assertEqual(duplicate_name, [])
        pocket_films = [
            row for row in rows
            if row["attrs"].get("tvg-id") == "PocketFilms.in"
        ]
        self.assertTrue(pocket_films)
        self.assertTrue(all(row["attrs"].get("group-title") == "Review" for row in pocket_films))
        self.assertTrue(all(not row["attrs"].get("tvg-chno") for row in pocket_films))
        from collections import Counter
        stream_keys = [pre_publish_gate.stream_url_key(url) for _, _, url in pre_publish_gate.parse(
            (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8-sig")
        )]
        self.assertFalse([url for url, count in Counter(stream_keys).items() if count > 1])

    def test_espn_backup_metadata_matches_the_canonical_primary_identity(self):
        rows = playlist_rows(ROOT / "IPTV-Playlist.m3u")
        expected = {
            "ESPN 3": ("custom.espn3", "espn-3-latin-america-5d7066620a.png"),
            "ESPN 4": ("custom.espn4latinamerica", "espn-4-latin-america-36fdd20088255ff1effc.png"),
            "ESPN 5": ("custom.espn5latinamerica", "espn-5-latin-america-9728fabc58979185abf9.png"),
            "ESPN 6": ("custom.espn6latinamerica", "espn-6-latin-america-d2cb135b2b4f86ef5cd3.png"),
        }
        for name, (channel_id, logo_filename) in expected.items():
            with self.subTest(channel=name):
                backups = [
                    row for row in rows
                    if row["attrs"].get("group-title") == "Backup"
                    and row["attrs"].get("tvg-name") == name
                ]
                self.assertTrue(backups)
                for row in backups:
                    attrs = row["attrs"]
                    self.assertEqual(attrs.get("tvg-id"), channel_id)
                    self.assertEqual(attrs.get("channel-id"), channel_id)
                    self.assertEqual(attrs.get("tvg-country"), "INT")
                    self.assertEqual(attrs.get("tvg-language"), "spa")
                    self.assertTrue(attrs.get("tvg-logo", "").endswith("/" + logo_filename))

    def test_heritage_plus_has_verified_english_language_without_unverified_logo(self):
        rows = playlist_rows(ROOT / "IPTV-Playlist.m3u")
        matches = [
            row for row in rows
            if row["attrs"].get("tvg-id") == "custom.heritage"
            and row["attrs"].get("tvg-name") == "Heritage+"
            and row["attrs"].get("group-title") == "Documentaries"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["attrs"].get("tvg-language"), "eng")
        self.assertFalse(matches[0]["attrs"].get("tvg-logo"))
        self.assertEqual(matches[0]["attrs"].get("tvg-chno"), "833")

    def test_main_playlist_has_no_empty_logo_attributes(self):
        rows = playlist_rows(ROOT / "IPTV-Playlist.m3u")
        self.assertGreater(len(rows), 900)
        self.assertFalse([row for row in rows if row["attrs"].get("tvg-logo") == ""])

    def test_reorganization_classify_never_promotes_manual_review_queues(self):
        attrs = {"tvg-id": "WorldMovie.us", "tvg-country": "US", "tvg-content": "Movies"}
        for group in ("New Channels", "New Backups"):
            target, kind, reason = international_reorg.classify(attrs, "World Movie", group, "US")
            self.assertEqual(target, group)
            self.assertEqual(kind, "movie")
            self.assertIsNone(reason)
    def test_foreign_radio_and_vod_names_cannot_be_queued_as_movie_music(self):
        target, kind, reason = international_reorg.classify(
            {"tvg-id": "DismarRadioTV.py@SD", "tvg-content": "Music"},
            "Dismar Radio TV",
            "New Channels",
            "PY",
        )
        self.assertIsNone(target)
        self.assertEqual(reason, "test/VOD/non-TV name")

    def test_international_discovery_queues_follow_their_separate_contract(self):
        playlist = ROOT / "International-Playlist.m3u"
        rows = playlist_rows(playlist)
        queue_rows = [
            row for row in rows
            if row["attrs"].get("group-title", "").casefold() in {"new channels", "new backups"}
        ]
        self.assertTrue(all(row["attrs"].get("group-title") in {"New Channels", "New Backups"} for row in queue_rows))
        self.assertTrue(all(row["attrs"].get("tvg-content") in {"Movies", "Music"} for row in queue_rows))
        self.assertNotIn("New Backup", {row["attrs"].get("group-title") for row in rows})
        from international_group_order import validate_playlist
        self.assertTrue(validate_playlist(playlist))

        groups = []
        for row in rows:
            group = row["attrs"].get("group-title", "")
            if not groups or groups[-1] != group:
                groups.append(group)
        queue_groups = [group for group in ("New Channels", "New Backups") if group in groups]
        if queue_groups:
            self.assertEqual(groups[-len(queue_groups):], queue_groups)

        organizer = (ROOT / "scripts/reorganize_international_playlist.py").read_text(encoding="utf-8")
        self.assertIn('TAIL = ["News", "Fashion TV", "Documentary & Wildlife", "Kids", "Religious", "Sports", "Adult", "Review", "Backup"]', organizer)
        self.assertIn('if group_key in QUEUE_GROUPS:', organizer)
        self.assertIn('emit(row, "Backup"', organizer)

    def test_international_playlist_names_are_present_and_empty_logos_removed(self):
        rows = playlist_rows(ROOT / "International-Playlist.m3u")
        self.assertGreater(len(rows), 2000)
        missing_names = [row for row in rows if not row["attrs"].get("tvg-name", "").strip()]
        empty_logos = [row for row in rows if row["attrs"].get("tvg-logo") == ""]
        self.assertEqual(missing_names, [])
        self.assertEqual(empty_logos, [])

    def test_main_worker_serves_xmltv_and_keeps_safe_stream_redirects(self):
        expected = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/epg/epg.xml"
        for name in ("xtream-main",):
            with self.subTest(worker=name):
                source = (ROOT / name / "worker.js").read_text(encoding="utf-8")
                self.assertIn(f'const EPG_URL = "{expected}"', source)
                self.assertRegex(source, r'if\s*\(p\s*===\s*"/xmltv\.php"\)')
                self.assertIn("fetch(EPG_URL", source)
                self.assertIn('"content-type":"application/xml; charset=utf-8"', source)
                self.assertNotIn("Programme guide disabled pending verified redistribution rights", source)
                self.assertIn("url-tvg=", source)
                self.assertIn("status:302", source)
                self.assertIn('"Location":s.url', source)
                self.assertNotRegex(source, r'fetch\(s\.url')
                self.assertIn("function constantTimeEqual", source)
                self.assertIn("function stableId", source)

    def test_opaque_provider_play_routes_are_review_only_and_redacted(self):
        audit = (ROOT / "scripts/audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn("advisory_urls.append", audit)
        self.assertIn("Unverified Provider Playback Routes (Review Only)", audit)
        self.assertIn("Unverified provider playback routes (review only)", audit)
        self.assertNotIn('suspicious_urls.append((display_name(info), "", url))', audit)
        self.assertIn(r"dvltv\.cc", audit)
        self.assertIn("[REDACTED]", audit)

    def test_iptv_maintenance_does_not_run_unverified_external_logo_migrator(self):
        workflow = (ROOT / ".github" / "workflows" / "iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertNotIn("python scripts/migrate_external_logos_fixed.py", workflow)

    def test_adult_entries_are_explicitly_protected_from_maintenance(self):
        normalizer = (ROOT / "scripts/normalize_metadata.py").read_text(encoding="utf-8")
        logo_migration = (ROOT / "scripts/migrate_external_logos_fixed.py").read_text(encoding="utf-8")
        cross_playlist = (ROOT / "scripts/backfill_cross_playlist_metadata.py").read_text(encoding="utf-8")
        self.assertIn('"Adult"', normalizer.split("EXCLUDE=", 1)[1].split("\\n", 1)[0])
        self.assertIn('if g == "Adult":', normalizer)
        self.assertIn('if group == "Adult":', normalizer)
        self.assertIn('casefold() == "adult"', logo_migration)
        self.assertIn('"adult"', cross_playlist.split("REVIEW_GROUPS =", 1)[1].split("\\n", 1)[0])


    def test_owner_curated_hd_suffixes_survive_metadata_normalization(self):
        names = [
            "&pictures HD", "&xplor HD", "Sony Max HD", "Star Gold HD",
            "Star Gold Select HD", "Star Movies (India) HD", "Zee Power HD",
            "Zee Talkies HD", "Zee Thirai HD", "ETV Plus HD", "ETV Telugu HD",
            "Sony SAB HD", "Sony Pix HD", "Star Movies Select HD",
            "Sony Sports Ten 1 HD", "Sony Sports Ten 2 HD", "Star Sports 1 HD",
            "Unite8 Sports 2 HD",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "logos").mkdir()
            (root / "reports").mkdir()
            entries = ["#EXTM3U"]
            for index, name in enumerate(names, 1):
                channel_id = f"testchannel{index}.in@HD"
                entries.extend([
                    f'#EXTINF:-1 tvg-id="{channel_id}" tvg-name="{name}" '
                    f'channel-id="{channel_id}" tvg-country="IN" '
                    f'tvg-language="eng" tvg-chno="{index}" '
                    f'group-title="Indian Movies",{name}',
                    f"https://example.test/channel{index}.m3u8",
                ])
            (root / "IPTV-Playlist.m3u").write_text(
                "\n".join(entries) + "\n", encoding="utf-8"
            )
            env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "normalize_metadata.py")],
                cwd=root, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        for name in names:
            with self.subTest(name=name):
                self.assertIn(f'tvg-name="{name}"', output)
                self.assertIn(f',{name}\n', output)

    def test_restored_bollywood_masala_is_not_permanently_removed(self):
        removed = {name.casefold() for name in permanent_removals.PERMANENTLY_REMOVED_NAMES}
        self.assertNotIn("bollywood masala", removed)
        self.assertIn("deadly women", removed)
        rows = playlist_rows(ROOT / "IPTV-Playlist.m3u")
        self.assertTrue(any(
            row["display"].casefold() == "bollywood masala"
            for row in rows
        ))



    def test_ambiguous_same_name_primary_and_backup_rows_do_not_share_a_synthetic_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "logos").mkdir()
            (root / "reports").mkdir()
            playlist = (
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-name="ESPN 2" group-title="Sports",ESPN 2\n'
                "https://example.test/espn-a.m3u8\n"
                '#EXTINF:-1 tvg-name="ESPN 2" group-title="Sports",ESPN 2\n'
                "https://example.test/espn-b.m3u8\n"
                '#EXTINF:-1 tvg-name="ESPN 2" group-title="Backup",ESPN 2\n'
                "https://example.test/espn-backup.m3u8\n"
            )
            (root / "IPTV-Playlist.m3u").write_text(playlist, encoding="utf-8")
            env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "normalize_metadata.py")],
                cwd=root, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
            rows = playlist_rows(root / "IPTV-Playlist.m3u")
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(not row["attrs"].get("tvg-id") for row in rows))
        self.assertTrue(all(not row["attrs"].get("channel-id") for row in rows))
        self.assertEqual(
            [line for line in playlist.splitlines() if line.startswith("https://")],
            [line for line in output.splitlines() if line.startswith("https://")],
        )

    def test_backup_metadata_uses_the_unique_matching_broadcast_country(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "logos").mkdir()
            (root / "reports").mkdir()
            playlist = (
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-id="thikana.bd" tvg-name="Thikana TV" tvg-country="BD" group-title="Bangladesh",Thikana TV\n'
                "https://example.test/thikana-bd.m3u8\n"
                '#EXTINF:-1 tvg-id="thikana.us" tvg-name="Thikana TV" tvg-country="US" group-title="International",Thikana TV\n'
                "https://example.test/thikana-us.m3u8\n"
                '#EXTINF:-1 tvg-name="Thikana TV" tvg-country="US" group-title="Backup",Thikana TV\n'
                "https://example.test/thikana-backup.m3u8\n"
            )
            (root / "IPTV-Playlist.m3u").write_text(playlist, encoding="utf-8")
            env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "normalize_metadata.py")],
                cwd=root, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            rows = playlist_rows(root / "IPTV-Playlist.m3u")
        backup = next(row for row in rows if row["attrs"].get("group-title") == "Backup")
        self.assertEqual(backup["attrs"].get("tvg-id"), "thikana.us")
        self.assertEqual(backup["attrs"].get("channel-id"), "thikana.us")


    def test_normalizer_keeps_repository_logos_as_absolute_raw_urls(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "logos").mkdir()
            (root / "reports").mkdir()
            (root / "logos" / "sample-channel.png").write_bytes(b"test image")
            playlist = (
                "#EXTM3U\n"
                '#EXTINF:-1 tvg-id="sample.in" tvg-name="Sample" '
                'tvg-logo="logos/sample-channel.png" tvg-country="IN" '
                'tvg-language="hin" group-title="Indian Entertainment",Sample\n'
                "https://example.test/sample.m3u8\n"
            )
            (root / "IPTV-Playlist.m3u").write_text(playlist, encoding="utf-8")
            env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "normalize_metadata.py")],
                cwd=root, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn(
            'tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/sample-channel.png"',
            output,
        )
        self.assertNotIn('tvg-logo="logos/', output)


if __name__ == "__main__":
    unittest.main()
