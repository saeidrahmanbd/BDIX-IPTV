import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
from pathlib import Path
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import epg_publish_gate_v2


class EPGPublicationSafetyTests(unittest.TestCase):
    def test_public_xmltv_payload_is_well_formed_when_published_and_old_mapping_is_removed(self):
        guide = ROOT / "epg/epg.xml"
        if guide.exists():
            root = ET.parse(guide).getroot()
            self.assertEqual(root.tag, "tv")
            self.assertTrue(root.findall("channel"))
            self.assertTrue(root.findall("programme"))
        self.assertFalse((ROOT / "reports/epg-india-channel-mapping.csv").exists())
        mapping = ROOT / "reports/epg-channel-mapping.csv"
        self.assertTrue(mapping.is_file())
        self.assertNotIn("\nAdult,", mapping.read_text(encoding="utf-8"))

    def test_unapproved_sundirect_source_is_not_configured(self):
        for relative in ("scripts/epg_coverage.py", "scripts/generate_epg.py"):
            with self.subTest(script=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                self.assertNotIn("sundirectgo.xml", text)

    def test_automated_publication_is_enabled_without_rights_register_gate(self):
        refresh = (ROOT / ".github/workflows/epg-refresh.yml").read_text(encoding="utf-8")
        maintenance = (ROOT / ".github/workflows/iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertNotIn("vars.EPG_REDISTRIBUTION_APPROVED == 'true'", refresh)
        self.assertNotIn("EPG_ALLOW_UNVERIFIED_SOURCES", refresh)
        self.assertIn("python scripts/epg_coverage.py", refresh)
        self.assertIn("python scripts/fetch_iptv_org_epg.py", refresh)
        self.assertIn("python scripts/run_generate_epg.py", refresh)
        self.assertIn("git add -f epg/epg.xml", refresh)
        self.assertNotIn("EPG_ALLOW_UNVERIFIED_SOURCES", maintenance)
        for relative in (
            "scripts/epg_coverage.py",
            "scripts/generate_epg.py",
            "scripts/run_generate_epg.py",
            "scripts/fetch_iptv_org_epg.py",
            "scripts/augment_epg_mapping_from_additional_sources.py",
        ):
            with self.subTest(script=relative):
                pipeline = (ROOT / relative).read_text(encoding="utf-8")
                self.assertNotIn("check_epg_source_rights", pipeline)
        for relative in ("scripts/generate_dashboard.py", "scripts/update_epg_published_coverage.py"):
            with self.subTest(report_generator=relative):
                report_script = (ROOT / relative).read_text(encoding="utf-8")
                self.assertNotIn("source-rights-register.csv", report_script)
        self.assertIn("M3U4U_XMLTV_URL", refresh)
        self.assertNotIn("M3U4U_XMLTV_URL", maintenance)
        self.assertNotIn("python scripts/epg_coverage.py", maintenance)
        self.assertNotIn("python scripts/fetch_iptv_org_epg.py", maintenance)
        self.assertNotIn("python scripts/run_generate_epg.py", maintenance)
        self.assertNotIn("git add -f epg/epg.xml", maintenance)

    def test_publication_gate_compares_usable_current_window_coverage(self):
        gate = (ROOT / "scripts" / "epg_publish_gate_v2.py").read_text(encoding="utf-8")
        self.assertIn('"window_channels"', gate)
        self.assertIn('"window_programmes"', gate)
        self.assertIn('old["window_channels"]', gate)
        self.assertIn('old["window_programmes"]', gate)

    def test_publication_gate_streams_large_xmltv_files(self):
        gate = (ROOT / "scripts" / "epg_publish_gate_v2.py").read_text(encoding="utf-8")
        self.assertIn('ET.iterparse(path, events=("start", "end"))', gate)
        self.assertIn("root.clear()", gate)
        self.assertNotIn("ET.parse(path)", gate)

    def test_streaming_publish_gate_preserves_programme_titles(self):
        with tempfile.TemporaryDirectory() as tmp:
            guide = Path(tmp) / "guide.xml"
            now = datetime.now(timezone.utc).replace(microsecond=0)
            start = now + timedelta(minutes=5)
            stop = start + timedelta(minutes=30)
            stamp = lambda value: value.strftime("%Y%m%d%H%M%S +0000")
            root = ET.Element("tv")
            ET.SubElement(root, "channel", {"id": "test.channel"})
            programme = ET.SubElement(
                root,
                "programme",
                {"channel": "test.channel", "start": stamp(start), "stop": stamp(stop)},
            )
            ET.SubElement(programme, "title").text = "Current News Bulletin"
            ET.ElementTree(root).write(guide, encoding="utf-8", xml_declaration=True)

            metrics = epg_publish_gate_v2.quality(guide)
            self.assertEqual(metrics["programmes"], 1)
            self.assertEqual(metrics["title_violations"], 0)
            self.assertEqual(metrics["window_channels"], 1)


    def test_refresh_does_not_restore_a_legacy_guide_snapshot(self):
        refresh = (ROOT / ".github/workflows/epg-refresh.yml").read_text(encoding="utf-8")
        self.assertNotIn("LAST_GOOD_EPG_COMMIT", refresh)
        self.assertIn("HAVE_PUBLISHED_FALLBACK=false", refresh)
        top_level, jobs = refresh.split("\njobs:", 1)
        refresh_job = jobs.split("\n  # assets/dashboard.svg and reports", 1)[0]
        # Wrapper events must not replace a queued daily schedule with a no-op.
        self.assertNotIn("\nconcurrency:", top_level)
        # Serialize only actual EPG publishers and retain queued scheduled work.
        self.assertIn("group: epg-refresh-publisher-v3", refresh_job)
        self.assertIn("cancel-in-progress: false", refresh_job)
        self.assertIn("queue: max", refresh_job)
        self.assertNotIn("group: iptv-playlist-main-writer-v5", refresh_job)
        self.assertNotIn("Cancel superseded queued EPG callbacks", refresh)
        self.assertNotIn("gh api --paginate", refresh)
        self.assertNotIn("gh api --method POST", refresh)
        self.assertIn("validate_report_freshness.py --mode epg", refresh_job)
        self.assertGreater(
            refresh.rfind("python scripts/validate_report_freshness.py --mode epg"),
            refresh.rfind("git rebase origin/main"),
        )

    def test_publication_gate_compares_coverage_against_the_actual_workflow_baseline(self):
        gate = (ROOT / "scripts" / "epg_publish_gate_v2.py").read_text(encoding="utf-8")
        refresh = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        self.assertIn('OLD = Path("/tmp/iptv-epg-previous.xml")', gate)
        self.assertIn('cp epg/epg.xml /tmp/iptv-epg-previous.xml', refresh)
        self.assertIn("MIN_CHANNEL_RETENTION = 0.95", gate)
        self.assertIn("old[\"window_channels\"]", gate)

    def test_epg_dashboard_is_published_by_a_locked_job_after_the_refresh(self):
        refresh = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        jobs = refresh.split("\njobs:", 1)[1]
        refresh_job, dashboard_job = jobs.split("\n  # assets/dashboard.svg and reports", 1)
        # The guide job must not write the shared dashboard any more.
        self.assertNotIn("python scripts/generate_dashboard.py", refresh_job)
        self.assertNotIn("assets/dashboard.svg", refresh_job)
        # The dashboard job needs refresh, holds the shared lock and queues.
        self.assertIn("needs: [daily_guard, refresh]", dashboard_job)
        self.assertIn("group: iptv-playlist-main-writer-v5", dashboard_job)
        self.assertIn("queue: max", dashboard_job)
        # It checks out main only after acquiring the lock, then regenerates.
        self.assertIn("ref: main", dashboard_job)
        self.assertLess(
            dashboard_job.index("git reset --hard origin/main"),
            dashboard_job.index("python scripts/generate_dashboard.py"),
        )

    def test_fresh_epg_path_does_not_publish_a_dashboard_from_the_guide_job(self):
        refresh = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        fast_path = refresh.split("A fresh EPG already exists", 1)[1].split("HAVE_PUBLISHED_FALLBACK=false", 1)[0]
        self.assertNotIn("git push", fast_path)
        self.assertNotIn("generate_dashboard.py", fast_path)
        self.assertIn("exit 0", fast_path)

    def test_refresh_rejects_candidates_when_epg_inputs_change_during_build(self):
        refresh = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        self.assertIn('CURRENT_MAIN_SHA="$(git rev-parse origin/main)"', refresh)
        self.assertIn('BUILD_BASE_SHA="${EPG_BUILD_BASE_SHA:-$GITHUB_SHA}"', refresh)
        self.assertIn('git diff --name-only "$BUILD_BASE_SHA..${CURRENT_MAIN_SHA}"', refresh)
        self.assertIn('git reset --hard "$CURRENT_MAIN_SHA"', refresh)
        self.assertIn("EPG input code/config changed while this candidate was being built", refresh)

    def test_epg_scope_is_limited_to_primary_playlist_everywhere(self):
        for relative in (
            "scripts/epg_coverage.py", "scripts/generate_epg.py",
            "scripts/epg_refresh_needed.py", "scripts/epg_publish_gate_v2.py",
            "scripts/augment_epg_mapping_from_additional_sources.py",
            "scripts/augment_epg_mapping_from_iptv_org.py",
            "scripts/fetch_iptv_org_epg.py", "scripts/validate_report_freshness.py",
        ):
            source = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("IPTV-Playlist.m3u", source)
            self.assertNotIn('Path("International-Playlist.m3u")', source, relative)
            self.assertNotIn("International-Playlist.m3u", source, relative)
        refresh = (ROOT / ".github/workflows/epg-refresh.yml").read_text(encoding="utf-8")
        self.assertNotIn("- International-Playlist.m3u", refresh)
        self.assertNotIn("International\\.m3u", refresh)
        self.assertIn(r"IPTV-Playlist\.m3u", refresh)
    def test_epg_reports_have_a_valid_current_publication_state(self):
        reports = (
            "reports/epg-coverage.md",
            "reports/epg-playlist-audit.md",
            "reports/epg-unmapped-audit.md",
            "reports/epg-publish-freshness.md",
            "reports/epg-timing-audit.md",
        )
        for relative in reports:
            with self.subTest(report=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), f"Missing EPG report: {relative}")
                text = path.read_text(encoding="utf-8").casefold()
                if relative == "reports/epg-timing-audit.md":
                    self.assertIn("detected corrections", text)
                else:
                    self.assertTrue(
                        any(marker in text for marker in ("current", "published", "validated")),
                        f"Report {relative} does not identify a current publication state",
                    )
                self.assertNotIn("978/2658", text)


if __name__ == "__main__":
    unittest.main()
