import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import hashlib
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from epg_refresh_needed import PLAYLIST_NAMES, assess_freshness


class EPGRefreshNeededTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.now = datetime(2026, 10, 27, 10, 0, tzinfo=timezone.utc)
        timestamp = (self.now - timedelta(minutes=30)).isoformat(timespec="seconds")
        self.hashes = {}
        for index, name in enumerate(PLAYLIST_NAMES):
            path = self.root / name
            path.write_text(f"#EXTM3U\n# playlist {index}\n", encoding="utf-8")
            self.hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        reports = self.root / "reports"
        reports.mkdir()
        report = "Generated: **" + timestamp + "**\n" + "".join(
            f"- {name} SHA-256: **{self.hashes[name]}**\n" for name in PLAYLIST_NAMES
        )
        for name in ("epg-coverage.md", "epg-playlist-audit.md", "epg-unmapped-audit.md"):
            (reports / name).write_text(report, encoding="utf-8")
        (reports / "epg-publish-freshness.md").write_text(
            f"Checked: **{timestamp}**\nStatus: **PASS**\n", encoding="utf-8"
        )
        guide = self.root / "epg"
        guide.mkdir()
        (guide / "epg.xml").write_text(
            '<?xml version="1.0"?><tv><channel id="sample"/><programme start="20261027090000 +0000" stop="20261027100000 +0000" channel="sample"><title>News</title></programme></tv>',
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_epg_workflow_runs_once_daily_after_discovery_or_manual_dispatch(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_run:", workflow)
        self.assertIn('"IPTV Playlist Update"', workflow)
        for redundant_source in (
            '"IPTV New Channel Discovery"',
            '"International Channel Discovery"',
            '"International Stream Health"',
            '"Playlist Logo Repair and Localization"',
        ):
            self.assertNotIn(redundant_source, workflow)
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", workflow)
        # workflow_run callbacks must verify the actual maintenance writer job and step;
        # a successful wrapper conclusion alone is not evidence that publication ran.
        self.assertIn("needs.verify_upstream.outputs.verified == 'true'", workflow)
        self.assertIn('python scripts/verify_workflow_run.py --job maintain --step "Run maintenance"', workflow)
        self.assertNotIn("github.event_name == 'workflow_run' && github.event.workflow_run.conclusion == 'success'", workflow)
        self.assertIn("!startsWith(github.event.head_commit.message, '[master-audit]')", workflow)
        self.assertIn("!startsWith(github.event.head_commit.message, 'Run IPTV playlist maintenance')", workflow)
        self.assertIn("push:", workflow)
        self.assertIn("- IPTV-Playlist.m3u", workflow)
        self.assertNotIn("- International-Playlist.m3u", workflow)
        self.assertIn("github.event_name == 'push'", workflow)
        self.assertIn("cron: '8 0 * * *'", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("--max-age-hours 8", workflow)

    def test_queued_refresh_rebases_to_latest_main_before_building(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        self.assertIn('git reset --hard "$CURRENT_MAIN_SHA"', workflow)
        self.assertIn('EPG_BUILD_BASE_SHA=', workflow)
        self.assertIn('BUILD_BASE_SHA="${EPG_BUILD_BASE_SHA:-$GITHUB_SHA}"', workflow)
        self.assertIn('git diff --quiet "${GITHUB_SHA}" "$CURRENT_MAIN_SHA" -- .github/workflows/epg-refresh.yml', workflow)
        initial_guard = workflow.split("Skip superseded queued EPG refresh", 1)[1].split("uses: actions/setup-python", 1)[0]
        self.assertNotIn("reports/epg-channel-mapping\\.csv", initial_guard)

    def test_fresh_current_guide_skips_duplicate_refresh(self):
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertTrue(skip, reasons)

    def test_playlist_change_requires_refresh(self):
        with (self.root / PLAYLIST_NAMES[0]).open("a", encoding="utf-8") as stream:
            stream.write("# changed playlist\n")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertFalse(skip)
        self.assertTrue(any("fingerprint does not match current IPTV-Playlist.m3u" in x for x in reasons))

    def test_international_playlist_changes_do_not_invalidate_epg_freshness(self):
        international = self.root / "International-Playlist.m3u"
        international.write_text("#EXTM3U\n# unrelated change\n", encoding="utf-8")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertTrue(skip, reasons)

    def test_stale_freshness_report_requires_refresh(self):
        freshness = self.root / "reports" / "epg-publish-freshness.md"
        old = (self.now - timedelta(hours=9)).isoformat(timespec="seconds")
        freshness.write_text(f"Checked: **{old}**\nStatus: **PASS**\n", encoding="utf-8")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertFalse(skip)
        self.assertTrue(any("epg-publish-freshness.md: stale report" in x for x in reasons))

    def test_failed_freshness_status_requires_refresh(self):
        freshness = self.root / "reports" / "epg-publish-freshness.md"
        freshness.write_text(freshness.read_text(encoding="utf-8").replace("PASS", "FAIL"), encoding="utf-8")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertFalse(skip)
        self.assertTrue(any("status is not PASS" in x for x in reasons))

    def test_missing_programme_entries_requires_refresh(self):
        (self.root / "epg" / "epg.xml").write_text("<tv><channel id=\"sample\"/></tv>", encoding="utf-8")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertFalse(skip)
        self.assertTrue(any("contains no programme entries" in x for x in reasons))

    def test_stale_playlist_report_requires_refresh(self):
        stale = (self.now - timedelta(hours=9)).isoformat(timespec="seconds")
        report = "Generated: **" + stale + "**\n" + "".join(
            f"- {name} SHA-256: **{self.hashes[name]}**\n" for name in PLAYLIST_NAMES
        )
        (self.root / "reports" / "epg-coverage.md").write_text(report, encoding="utf-8")
        skip, reasons = assess_freshness(self.root, now=self.now, max_age_hours=8)
        self.assertFalse(skip)
        self.assertTrue(any("epg-coverage.md: stale report" in x for x in reasons))


if __name__ == "__main__":
    unittest.main()
