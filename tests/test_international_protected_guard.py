import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import verify_international_protected as guard  # noqa: E402
import reorganize_international_playlist as organizer  # noqa: E402


def entry(name, group, url, extra=""):
    return f'#EXTINF:-1 tvg-id="{name}.xx" tvg-name="{name}" {extra}group-title="{group}",{name}\n{url}\n'


def run_reorganizer(command, *, cwd, env=None, **kwargs):
    """Run the organizer against a separate immutable snapshot of the fixture."""
    work = Path(cwd)
    playlist = work / "International-Playlist.m3u"
    baseline = work / "baseline.pre-run.m3u"
    if not baseline.exists():
        baseline.write_bytes(playlist.read_bytes())
    child_env = dict(os.environ)
    if env:
        child_env.update(env)
    child_env["INTERNATIONAL_RECONCILE_BASELINE"] = str(baseline)
    return subprocess.run(command, cwd=cwd, env=child_env, **kwargs)


class ProtectedGuardTests(unittest.TestCase):
    def run_guard(self, before, after, command_after=None):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path.cwd()
            os.chdir(tmp)
            try:
                guard.PLAYLIST = Path("International-Playlist.m3u")
                guard.BASELINE = Path("baseline.json")
                Path("International-Playlist.m3u").write_text("#EXTM3U\n" + before, encoding="utf-8")
                self.assertEqual(guard.main(["g", "snapshot"]), 0)
                Path("International-Playlist.m3u").write_text("#EXTM3U\n" + after, encoding="utf-8")
                return guard.main(["g", "verify"])
            finally:
                os.chdir(old)

    def test_removal_of_backup_stream_fails(self):
        before = entry("A", "Backup", "http://a/1.m3u8") + entry("B", "Backup", "http://b/1.m3u8")
        self.assertEqual(self.run_guard(before, entry("A", "Backup", "http://a/1.m3u8")), 1)

    def test_not_playing_removal_fails(self):
        before = entry("A", "Not Playing", "http://a/1.m3u8")
        self.assertEqual(self.run_guard(before, ""), 1)

    def test_review_removal_fails_during_maintenance(self):
        before = entry("A", "Review", "http://a/1.m3u8")
        self.assertEqual(self.run_guard(before, ""), 1)

    def test_unprotected_removal_and_attribute_changes_pass(self):
        before = entry("A", "Backup", "http://a/1.m3u8") + entry("N", "New Channels", "http://n/1.m3u8")
        after = entry("A", "Backup", "http://a/1.m3u8", extra='tvg-country="IN" ')
        self.assertEqual(self.run_guard(before, after), 0)


    def test_protected_record_without_url_is_reported_as_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path.cwd()
            os.chdir(tmp)
            try:
                guard.PLAYLIST = Path("International-Playlist.m3u")
                guard.BASELINE = Path("baseline.json")
                Path("International-Playlist.m3u").write_text(
                    '#EXTM3U\n#EXTINF:-1 tvg-name="Empty" group-title="Review",Empty\n',
                    encoding="utf-8",
                )
                self.assertEqual(guard.main(["g", "snapshot"]), 0)
                Path("International-Playlist.m3u").write_text("#EXTM3U\n", encoding="utf-8")
                self.assertEqual(guard.main(["g", "verify"]), 1)
            finally:
                os.chdir(old)



class ReorganizePreservesProtectedTests(unittest.TestCase):
    def test_playlist_url_counts_supply_baseline_for_health_reorganization(self):
        shared = "https://example.test/shared.m3u8"
        source = (
            "#EXTM3U\n"
            + entry("History TV18 Hindi", "Documentary & Wildlife", shared)
            + entry("history", "Review", shared)
        )
        counts = organizer.playlist_url_counts(source)
        self.assertEqual(counts[organizer.stream_url_key(shared)], 2)
        self.assertTrue(
            organizer.validate_no_new_duplicate_urls([organizer.stream_url_key(shared)] * 2, counts)
        )
        with self.assertRaisesRegex(SystemExit, "New duplicate stream URLs introduced"):
            organizer.validate_no_new_duplicate_urls([organizer.stream_url_key(shared)] * 3, counts)

    def test_reorganization_preserves_existing_duplicate_urls_but_rejects_new_ones(self):
        baseline = {"https://example.test/shared.m3u8": 2, "https://example.test/unique.m3u8": 1}
        final = [
            "https://example.test/shared.m3u8",
            "https://example.test/shared.m3u8",
            "https://example.test/unique.m3u8",
            "https://example.test/new.m3u8",
        ]
        self.assertTrue(organizer.validate_no_new_duplicate_urls(final, baseline))
        with self.assertRaisesRegex(SystemExit, "New duplicate stream URLs introduced"):
            organizer.validate_no_new_duplicate_urls(
                final + ["https://example.test/new.m3u8"], baseline
            )
        with self.assertRaisesRegex(SystemExit, "New duplicate stream URLs introduced"):
            organizer.validate_no_new_duplicate_urls(
                final + ["https://example.test/unique.m3u8"], baseline
            )

    def test_owner_approved_sky_cinema_fallback_logos_remain_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_logos = organizer.LOGOS
            try:
                organizer.LOGOS = Path(tmp)
                approved = Path(tmp) / "generated-fallback-sky-cinema-comedy.png"
                approved.write_bytes(b"owner-approved channel artwork")
                blocked = Path(tmp) / "generated-fallback-unrelated-channel.png"
                blocked.write_bytes(b"generic placeholder")
                self.assertEqual(
                    organizer.local_logo_path("logos/generated-fallback-sky-cinema-comedy.png"),
                    approved,
                )
                self.assertIsNone(
                    organizer.local_logo_path("logos/generated-fallback-unrelated-channel.png")
                )
            finally:
                organizer.LOGOS = old_logos


    def test_discovery_merge_restores_baseline_and_only_appends_scoped_candidates(self):
        header = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["International","Backup"]\n'
        baseline = header + entry("Legacy Movie", "International", "https://example.org/legacy.m3u8")
        discovery_input = baseline + entry("New Movie", "New Channels", "https://example.org/new.m3u8")
        # The organizer drops/re-writes a legacy row while retaining the new candidate.
        organized = header + entry("Legacy Movie", "Review", "https://example.org/rewritten.m3u8") + entry(
            "New Movie", "International", "https://example.org/new.m3u8"
        )
        merged = organizer.merge_new_rows_preserving_baseline(baseline, organized, discovery_input)
        self.assertIn("https://example.org/legacy.m3u8", merged)
        self.assertNotIn("https://example.org/rewritten.m3u8", merged)
        self.assertIn("https://example.org/new.m3u8", merged)
        self.assertEqual(merged.count("https://example.org/legacy.m3u8"), 1)
        self.assertEqual(merged.count("https://example.org/new.m3u8"), 1)

    def test_ndtv_good_times_is_classified_as_indian_entertainment_not_news(self):
        playlist = (
            "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
            '#EXTINF:-1 tvg-id="NDTVGoodTimes.in@SD" tvg-name="NDTV Good Times" '
            'tvg-country="IN" group-title="News",NDTV Good Times\n'
            "https://example.org/ndtv-good-times.m3u8\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(playlist, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn('group-title="Indian Entertainment"', output)
        self.assertNotIn('group-title="News"', output)
        self.assertIn("https://example.org/ndtv-good-times.m3u8", output)

    def test_policy_does_not_delete_backup_entries(self):
        playlist = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + entry("CNN", "Backup", "http://news.example/cnn.m3u8", 'tvg-country="US" ') \
            + entry("Hum TV Extra", "Backup", "http://orphan.example/hum.m3u8", 'tvg-country="PK" ') \
            + entry("RTSH Shqip", "New Channels", "http://rtsh.example/1.m3u8", 'tvg-country="AL" tvg-content="Movies" ')
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(playlist, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            env = dict(os.environ, PYTHONPATH=str(SCRIPTS))
            r = run_reorganizer([sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                               cwd=ROOT if False else tmp, env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            out = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn("http://news.example/cnn.m3u8", out)
        self.assertIn("http://orphan.example/hum.m3u8", out)
        self.assertIn("http://rtsh.example/1.m3u8", out)
        self.assertNotIn('group-title="New Channels"', out)
        self.assertIn('group-title="Review"', out)

    def test_health_review_entries_remain_in_review_after_reorganization(self):
        playlist = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + entry("World Cinema", "Review", "http://review.example/cinema.m3u8", 'tvg-country="US" tvg-content="Movies" tvg-logo="logos/world-cinema.png" ')
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(playlist, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            Path(tmp, "logos").mkdir()
            Path(tmp, "logos", "world-cinema.png").write_bytes(b"logo")
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            out = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn('group-title="Review"', out)
        self.assertIn('tvg-content="Movies"', out)
        self.assertIn('tvg-logo="logos/world-cinema.png"', out)

    def test_existing_curated_groups_are_preserved_by_discovery_policy(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(organizer.group_order_policy.load_order()) + "\n"
        rows = (
            entry("Racing Victoria", "Australia", "http://au.example/racing.m3u8", 'tvg-country="AU" ')
            + entry("FS1 Salzburg", "Austria", "http://at.example/fs1.m3u8", 'tvg-country="AT" ')
            + entry("Montones TV", "Dominican Republic", "http://do.example/montones.m3u8", 'tvg-country="DO" ')
            + entry("Al Iraqia Sport", "Iraq", "http://iq.example/sport.m3u8", 'tvg-country="IQ" ')
            + entry("beIN SPORTS", "Qatar", "http://qa.example/sport.m3u8", 'tvg-country="QA" ')
            + entry("Channel 5 (Singapore)", "Singapore", "http://sg.example/ch5.m3u8", 'tvg-country="SG" ')
            + entry("Islam TV", "Religious", "http://faith.example/islam.m3u8")
            + entry("BBC Earth", "Documentary & Wildlife", "http://doc.example/bbc-earth.m3u8")
            + entry("Zee Cinema APAC", "Review", "http://hold.example/zee-cinema.m3u8")
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + rows, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        # Existing country groups are not grandfathered below the five-primary
        # identity minimum; the six one-channel country groups consolidate into
        # International. Non-country curated groups and Review remain intact.
        for group in ("Australia", "Austria", "Dominican Republic", "Iraq", "Qatar", "Singapore"):
            self.assertNotIn(f'group-title="{group}"', output)
        self.assertEqual(output.count('group-title="International"'), 6)
        for group in ("Religious", "Documentary & Wildlife", "Review"):
            self.assertIn(f'group-title="{group}"', output)

    def test_discovery_policy_scope_is_review_queues_only(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        legacy = "".join(entry(f"USA Network {i}", "United States", f"http://us.example/{i}.m3u8", 'tvg-country="US" tvg-content="Movies" ') for i in range(6))
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + legacy, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            r = run_reorganizer([sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")], cwd=tmp,
                               env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            out = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        for i in range(6):
            self.assertIn(f"http://us.example/{i}.m3u8", out)

    def test_country_group_requires_five_unique_primary_names_and_ignores_backup(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        four = "".join(
            entry(f"Albania Movie {i}", "International", f"http://al.example/{i}.m3u8", 'tvg-country="AL" tvg-content="Movies" ')
            for i in range(1, 5)
        )
        duplicate_backup = entry("Albania Movie 1", "Backup", "http://al.example/backup.m3u8", 'tvg-country="AL" tvg-content="Movies" ')
        five = "".join(
            entry(f"Belarus Music {i}", "International", f"http://by.example/{i}.m3u8", 'tvg-country="BY" tvg-content="Music" ')
            for i in range(1, 6)
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + four + duplicate_backup + five, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertEqual(output.count('group-title="International"'), 4)
        self.assertEqual(output.count('group-title="Belarus"'), 5)
        self.assertEqual(output.count('group-title="Backup"'), 1)
        self.assertNotIn('group-title="Albania"', output)
        self.assertIn('"Belarus"', output)
        self.assertIn('"International"', output)


    def test_country_reconciliation_preserves_master_owned_international_group(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(organizer.group_order_policy.load_order()) + "\n"
        master = entry("Cumbia Mix", "International", "http://master.example/cumbia.m3u8",
                       'tvg-id="cumbiamix.ar" tvg-country="AR" tvg-content="Music" ')
        country_rows = "".join(
            entry(f"Argentina Music {i}", "Argentina", f"http://ar.example/{i}.m3u8",
                  'tvg-country="AR" tvg-content="Music" ')
            for i in range(1, 6)
        )
        cumbia = entry("Cumbia Mix", "Argentina", "http://intl.example/cumbia.m3u8",
                       'tvg-id="cumbiamix.ar" tvg-country="AR" tvg-content="Music" ')
        with tempfile.TemporaryDirectory() as tmp:
            master_path = Path(tmp, "IPTV-Playlist.m3u")
            playlist_path = Path(tmp, "International-Playlist.m3u")
            master_path.write_text("#EXTM3U\n" + master, encoding="utf-8")
            playlist_path.write_text(header + country_rows + cumbia, encoding="utf-8")
            old_master = organizer.MASTER_PLAYLIST
            try:
                organizer.MASTER_PLAYLIST = master_path
                baseline_text = playlist_path.read_text(encoding="utf-8-sig")
                organizer.reconcile_country_groups_only(playlist_path, baseline_text=baseline_text)
            finally:
                organizer.MASTER_PLAYLIST = old_master
            output = playlist_path.read_text(encoding="utf-8")
        self.assertIn('tvg-name="Cumbia Mix"', output)
        cumbia_line = next(line for line in output.splitlines() if 'tvg-name="Cumbia Mix"' in line)
        self.assertIn('group-title="International"', cumbia_line)
        self.assertEqual(output.count('group-title="Argentina"'), 5)

    def test_country_reconciliation_restores_review_master_identity_to_owner_group(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(organizer.group_order_policy.load_order()) + "\n"
        master = (
            '#EXTINF:-1 tvg-id="AakaashAath.in@SD" tvg-name="Aakaash Aath" '
            'tvg-country="IN" tvg-language="ben" group-title="Indian Bangla",Aakaash Aath\\n'
            'https://master.example/aakaash.m3u8\\n'
        )
        inherited_review = (
            '#EXTINF:-1 tvg-id="AakaashAath.in@SD" tvg-name="Aakaash Aath" '
            'tvg-country="IN" tvg-language="ben" group-title="Review",Aakaash Aath\\n'
            'https://master.example/aakaash.m3u8\\n'
        )
        unrelated_review = entry(
            "Unrelated Review", "Review", "https://review.example/unrelated.m3u8",
            'tvg-country="US" ',
        )
        with tempfile.TemporaryDirectory() as tmp:
            master_path = Path(tmp, "IPTV-Playlist.m3u")
            playlist_path = Path(tmp, "International-Playlist.m3u")
            master_path.write_text("#EXTM3U\n" + master, encoding="utf-8")
            playlist_path.write_text(header + inherited_review + unrelated_review, encoding="utf-8")
            old_master = organizer.MASTER_PLAYLIST
            try:
                organizer.MASTER_PLAYLIST = master_path
                master_rows = organizer.international_validator.master_primary_blocks(master_path)
                master_index = organizer.international_validator.master_identity_index(master_rows)
                review_attrs = organizer.attrs(
                    next(block[0] for block in organizer.parse_playlist(inherited_review)[1])
                )
                self.assertTrue(
                    organizer.international_validator.master_matches_for_row(
                        master_index, review_attrs, "Aakaash Aath"
                    )
                )
                baseline_text = playlist_path.read_text(encoding="utf-8-sig")
                organizer.reconcile_country_groups_only(playlist_path, baseline_text=baseline_text)
            finally:
                organizer.MASTER_PLAYLIST = old_master
            output = playlist_path.read_text(encoding="utf-8")
        aakaash_line = next(line for line in output.splitlines() if 'tvg-name="Aakaash Aath"' in line)
        unrelated_line = next(line for line in output.splitlines() if 'tvg-name="Unrelated Review"' in line)
        self.assertIn('group-title="Indian Bangla"', aakaash_line)
        self.assertIn('group-title="Review"', unrelated_line)

    def test_existing_country_group_below_five_primary_identities_moves_to_international(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        four = "".join(
            entry(f"Venezuela Movie {i}", "Venezuela", f"http://ve.example/{i}.m3u8",
                  'tvg-country="VE" tvg-content="Movies" ')
            for i in range(1, 5)
        )
        five = "".join(
            entry(f"Chile Movie {i}", "Chile", f"http://cl.example/{i}.m3u8",
                  'tvg-country="CL" tvg-content="Movies" ')
            for i in range(1, 6)
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + four + five, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertEqual(output.count('group-title="International"'), 4)
        self.assertEqual(output.count('group-title="Chile"'), 5)
        self.assertNotIn('group-title="Venezuela"', output)
        self.assertNotIn('group-title="Backup"', output)

    def test_pakistan_uses_the_same_five_unique_primary_channel_threshold(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        four = "".join(
            entry(f"Pakistan Channel {i}", "Pakistani", f"http://pk.example/{i}.m3u8", 'tvg-country="PK" ')
            for i in range(1, 5)
        )
        five = "".join(
            entry(f"Pakistan Channel {i}", "Pakistani", f"http://pk5.example/{i}.m3u8", 'tvg-country="PK" ')
            for i in range(1, 6)
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + four, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            four_output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")

            Path(tmp, "International-Playlist.m3u").write_text(header + five, encoding="utf-8")
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            five_output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")

        self.assertEqual(four_output.count('group-title="International"'), 4)
        self.assertNotIn('group-title="Pakistani"', four_output)
        self.assertEqual(five_output.count('group-title="Pakistani"'), 5)
        self.assertNotIn('group-title="International"', five_output)

    def test_eligible_orphan_backup_is_promoted_and_counts_toward_threshold(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        four_primary = "".join(
            entry(f"Albania Movie {i}", "International", f"http://al.example/{i}.m3u8",
                  'tvg-country="AL" tvg-content="Movies" ')
            for i in range(1, 5)
        )
        orphan = entry(
            "Albania Movie 5", "Backup", "http://al.example/orphan.m3u8",
            'tvg-country="AL" tvg-content="Movies" '
        )
        same_channel_alternate = entry(
            "Albania Movie 1", "Backup", "http://al.example/alternate.m3u8",
            'tvg-country="AL" tvg-content="Movies" '
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(
                header + four_primary + orphan + same_channel_alternate, encoding="utf-8"
            )
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
            audit = Path(tmp, "reports", "international-playlist-audit.md").read_text(encoding="utf-8")

        self.assertEqual(output.count('group-title="Albania"'), 5)
        self.assertEqual(output.count('group-title="Backup"'), 1)
        self.assertIn("http://al.example/orphan.m3u8", output)
        self.assertIn("http://al.example/alternate.m3u8", output)
        self.assertIn("Eligible orphan Backup rows promoted to primary: 1", audit)
        self.assertIn("Matching alternate streams retained in Backup: 1", audit)
        self.assertIn("True orphan Backup rows evaluated: 1", audit)

    def test_adult_orphan_backup_is_restored_to_adult_group(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        adult_orphan = entry(
            "Pink Erotic 2", "Backup", "http://adult.example/pink-erotic-2.m3u8",
            'tvg-country="US" tvg-content="Adult" '
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + adult_orphan, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")

        self.assertIn('group-title="Adult"', output)
        self.assertIn('tvg-content="Adult"', output)
        self.assertNotIn('group-title="Backup"', output)


    def test_matching_curated_sports_primary_keeps_its_backup_alternate(self):
        primary = entry(
            "ESPN Sports", "Sports", "http://sports.example/espn-primary.m3u8",
            'tvg-id="ESPN.us" tvg-country="US" tvg-logo="logos/espn.png" '
        )
        alternate = entry(
            "ESPN Sports", "Backup", "http://sports.example/espn-backup.m3u8",
            'tvg-id="ESPN.us" tvg-country="US" '
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + primary + alternate,
                encoding="utf-8",
            )
            Path(tmp, "reports").mkdir()
            Path(tmp, "logos").mkdir()
            Path(tmp, "logos", "espn.png").write_bytes(b"logo")
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn("http://sports.example/espn-primary.m3u8", output)
        self.assertIn("http://sports.example/espn-backup.m3u8", output)
        self.assertIn('group-title="Sports"', output)
        self.assertIn('group-title="Backup"', output)
        self.assertNotIn('group-title="Review"', output)

    def test_legacy_international_queues_migrate_or_enter_review(self):
        header = "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n"
        rows = (
            entry("Foreign Movie", "New Channels", "http://us.example/movie.m3u8", 'tvg-logo="logos/foreign-movie.png" tvg-country="US" tvg-content="Movies" ')
            + entry("Foreign Movie", "New Backups", "http://us.example/movie-alt.m3u8", 'tvg-logo="logos/foreign-movie.png" tvg-country="US" tvg-content="Movies" ')
            + entry("Bangladesh News", "New Channels", "http://bd.example/news.m3u8", 'tvg-logo="logos/bangladesh-news.png" tvg-country="BD" ')
            + entry("Indian Sports", "New Channels", "http://in.example/sports.m3u8", 'tvg-logo="logos/indian-sports.png" tvg-country="IN" ')
            + entry("Indian Education TV", "New Channels", "http://in.example/education.m3u8", 'tvg-logo="logos/indian-education-tv.png" tvg-country="IN" ')
            + entry("Indian Cartoon Kids", "New Channels", "http://in.example/kids.m3u8", 'tvg-logo="logos/indian-cartoon-kids.png" tvg-country="IN" ')
            + entry("Bangladesh Religious Alternate", "New Backups", "http://bd.example/religious-alt.m3u8", 'tvg-logo="logos/bangladesh-religious-alternate.png" tvg-country="BD" ')
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(header + rows, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            Path(tmp, "logos").mkdir()
            for logo_name in ("foreign-movie.png", "bangladesh-news.png", "indian-sports.png", "indian-education-tv.png", "indian-cartoon-kids.png", "bangladesh-religious-alternate.png"):
                Path(tmp, "logos", logo_name).write_bytes(b"logo")
            result = run_reorganizer([sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            out = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertNotIn('group-title="New Channels"', out)
        self.assertNotIn('group-title="New Backups"', out)
        self.assertIn('group-title="Review"', out)
        self.assertIn("http://us.example/movie-alt.m3u8", out)
        self.assertIn("http://us.example/movie.m3u8", out)
        self.assertNotIn('group-title="International"', out)
        for excluded in ("Bangladesh News", "Indian Sports", "Indian Education TV", "Indian Cartoon Kids", "Bangladesh Religious Alternate"):
            self.assertIn(excluded, out)
        self.assertIn('group-title="Review"', out)

    def test_policy_eligible_queue_without_local_logo_is_quarantined_in_review(self):
        row = entry("Foreign Movie", "New Channels", "http://movie.example/foreign.m3u8", 'tvg-country="US" tvg-content="Movies" ')
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text("#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + row, encoding="utf-8")
            Path(tmp, "reports").mkdir()
            result = run_reorganizer([sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)), capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn("http://movie.example/foreign.m3u8", output)
        self.assertNotIn('group-title="New Channels"', output)
        self.assertIn('group-title="Review"', output)
    def test_adult_backup_orphan_is_restored_even_with_same_name_non_adult_primary(self):
        primary = entry(
            "Cine One", "International Movies", "http://movies.example/cine-one.m3u8",
            'tvg-country="US" tvg-content="Movie" '
        )
        adult_backup = entry(
            "Cine One", "Backup", "http://adult.example/cine-one.m3u8",
            'tvg-country="US" tvg-content="Adult" '
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + primary + adult_backup,
                encoding="utf-8",
            )
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            out = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn('group-title="Adult"', out)
        self.assertIn("http://adult.example/cine-one.m3u8", out)
        self.assertIn("http://movies.example/cine-one.m3u8", out)


    def test_orphan_russian_music_backup_is_promoted_using_channel_id_genre(self):
        row = (
            '#EXTINF:-1 tvg-id="custom.1-international-ru-music" '
            'channel-id="custom.1-international-ru-music" tvg-name="Музыка 1 International" '
            'tvg-country="RU" tvg-language="rus" tvg-logo="logos/1-international.png" '
            'group-title="Backup",Музыка 1 International\n'
            'https://kino-1.catcast.tv/content/37742/index.m3u8\n'
        )
        primaries = "".join(
            entry(f"Russia Movie {i}", "Russia", f"http://ru.example/{i}.m3u8",
                  'tvg-country="RU" tvg-content="Movies" tvg-logo="logos/russia-movie.png" ')
            for i in range(1, 5)
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + primaries + row, encoding="utf-8"
            )
            Path(tmp, "reports").mkdir()
            Path(tmp, "logos").mkdir()
            Path(tmp, "logos", "1-international.png").write_bytes(b"logo")
            Path(tmp, "logos", "russia-movie.png").write_bytes(b"logo")
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
            audit = Path(tmp, "reports", "international-playlist-audit.md").read_text(encoding="utf-8")
        self.assertIn('group-title="Russia"', output)
        self.assertIn('tvg-content="Music"', output)
        self.assertIn("https://kino-1.catcast.tv/content/37742/index.m3u8", output)
        self.assertIn("Eligible orphan Backup rows promoted to primary: 1", audit)
        self.assertNotIn('group-title="Backup"', output)


    # BD and IN are exempt from the five-primary-identity foreign-country threshold.
    def test_fixed_bangladesh_group_is_not_consolidated_by_foreign_threshold(self):
        row = entry(
            "Amar Bangla", "Bangladesh", "http://bd.example/amar-bangla.m3u8",
            'tvg-country="BD" '
        )
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "International-Playlist.m3u").write_text(
                "#EXTM3U\n#PLAYLIST-STUDIO-NAME: Test\n" + row, encoding="utf-8"
            )
            Path(tmp, "reports").mkdir()
            result = run_reorganizer(
                [sys.executable, str(SCRIPTS / "reorganize_international_playlist.py")],
                cwd=tmp, env=dict(os.environ, PYTHONPATH=str(SCRIPTS)),
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(tmp, "International-Playlist.m3u").read_text(encoding="utf-8")
        self.assertIn('group-title="Bangladesh"', output)
        self.assertNotIn('group-title="International"', output)


class InternationalDiscoveryWorkflowWiringTests(unittest.TestCase):
    def test_international_discovery_migrates_queues_before_validation(self):
        workflow = (ROOT / ".github" / "workflows" / "international-channel-discovery.yml").read_text(encoding="utf-8")
        discovery = workflow.index("python scripts/discover_international_channels.py")
        reorganize = workflow.index("python scripts/reorganize_international_playlist.py")
        validation = workflow.index("python scripts/validate_international_playlist.py --baseline")
        protected_check = workflow.index("python scripts/verify_international_protected.py verify")
        self.assertLess(discovery, reorganize)
        self.assertLess(reorganize, validation)
        self.assertLess(validation, protected_check)

if __name__ == "__main__":
    unittest.main()
