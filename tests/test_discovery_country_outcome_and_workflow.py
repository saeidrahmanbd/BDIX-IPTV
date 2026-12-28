"""Regression tests for discovery country resolution, genre policy, run outcome and workflow safety.

These tests never touch the network, never dispatch workflows and never write the
production playlist: every playlist write uses a temporary directory.
"""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import discover_bd_in_new_queues as discovery  # noqa: E402
import discovery_run_outcome as outcome  # noqa: E402
import validate_discovery_run as validation  # noqa: E402

WORKFLOW = (ROOT / ".github" / "workflows" / "new-channel-discovery.yml").read_text(encoding="utf-8")
URL = "https://example.org/live/index.m3u8"


class SourceFeedCountryCannotBeProofTests(unittest.TestCase):
    def test_feed_label_alone_never_resolves_a_country(self):
        for label in ("BD", "IN", "PK"):
            with self.subTest(label=label):
                attrs = {"x-discovery-source-country": label}
                self.assertIsNone(discovery.channel_country(attrs, label))

    def test_india_feed_cannot_make_a_us_identified_channel_eligible(self):
        attrs = {"tvg-id": "VyasChannel.us", "tvg-country": "US", "group-title": "Entertainment"}
        candidate, reason = discovery.evaluate("India", attrs, "Vyas Channel", URL)
        self.assertIsNone(candidate)
        self.assertIn("outside", reason)

    def test_spoofed_source_label_cannot_override_channel_identity(self):
        # A Bangladesh feed label on an Indian-identified channel resolves to IN, not BD.
        attrs = {"x-discovery-source-country": "BD", "tvg-id": "SonyMovies.in@HD", "group-title": "Movies"}
        self.assertEqual(discovery.channel_country(attrs, "BD"), "IN")


class UnresolvedAndAmbiguousCountryTests(unittest.TestCase):
    def test_no_identity_evidence_is_unresolved_and_rejected(self):
        attrs = {"group-title": "Entertainment"}
        self.assertIsNone(discovery.channel_country(attrs, "India"))
        candidate, reason = discovery.evaluate("India", attrs, "Unknown Channel", URL)
        self.assertIsNone(candidate)
        self.assertIn("unknown", reason)

    def test_two_different_id_suffixes_are_ambiguous_and_rejected(self):
        attrs = {"tvg-id": "Shared.bd", "channel-id": "Shared.in", "group-title": "Entertainment"}
        self.assertIsNone(discovery.channel_country(attrs, None))
        candidate, reason = discovery.evaluate("Bangladesh", attrs, "Shared", URL)
        self.assertIsNone(candidate)

    def test_channel_id_suffix_takes_precedence_over_stale_tvg_country(self):
        # docs/PLAYLIST-AUTOMATION-POLICY.md: a supported tvg-id suffix wins over stale tvg-country.
        attrs = {"tvg-id": "DisneyChannel.in@HD", "tvg-country": "US", "group-title": "Movies"}
        self.assertEqual(discovery.channel_country(attrs, None), "IN")


class GenrePolicyTests(unittest.TestCase):
    def test_bangladesh_allows_legitimate_live_tv_genres_including_sports_and_news(self):
        for genre in ("Sports", "News", "Kids", "Entertainment", "Documentary"):
            with self.subTest(genre=genre):
                attrs = {"tvg-id": f"Channel{genre}.bd@SD", "group-title": genre}
                candidate, reason = discovery.evaluate("Bangladesh", attrs, f"BD {genre}", URL)
                self.assertIsNotNone(candidate, reason)

    def test_india_and_pakistan_accept_only_movies_music_entertainment(self):
        for country, code in (("India", "IN"), ("Pakistan", "PK")):
            for genre in ("Sports", "Kids", "News", "Documentary", "Education", "Business", "Lifestyle"):
                with self.subTest(country=country, genre=genre):
                    attrs = {"tvg-country": code, "tvg-genre": genre}
                    candidate, _ = discovery.evaluate(country, attrs, f"{country} {genre}", URL)
                    self.assertIsNone(candidate)

    def test_other_countries_are_excluded_from_automatic_discovery(self):
        for code in ("US", "UK", "NL", "CA", "AE"):
            with self.subTest(code=code):
                attrs = {"tvg-id": f"Channel.{code.lower()}", "tvg-country": code, "group-title": "Entertainment"}
                candidate, _ = discovery.evaluate("Bangladesh", attrs, "Foreign", URL)
                self.assertIsNone(candidate)


class RunOutcomeVerdictTests(unittest.TestCase):
    def ok(self, **overrides):
        args = dict(guard_result="success", should_run="true", writer_result="success",
                    probe_completed="true", final_completed="true", publication_completed="true")
        args.update(overrides)
        return outcome.outcome(**args)

    def test_all_steps_executed_passes(self):
        self.assertTrue(self.ok()[0])

    def test_skipped_writer_is_a_failure_not_a_green_no_op(self):
        passed, message = self.ok(writer_result="skipped", should_run="true")
        self.assertFalse(passed)
        self.assertIn("did not succeed", message)

    def test_guard_skip_for_duplicate_trigger_is_a_failure(self):
        passed, message = self.ok(should_run="false", writer_result="skipped")
        self.assertFalse(passed)
        self.assertIn("duplicate", message.lower())

    def test_missing_probe_or_publication_marker_fails(self):
        for key in ("probe_completed", "final_completed", "publication_completed"):
            with self.subTest(missing=key):
                passed, message = self.ok(**{key: ""})
                self.assertFalse(passed)
                self.assertIn("did not execute", message)

    def test_failed_guard_fails(self):
        self.assertFalse(self.ok(guard_result="failure")[0])


class WorkflowConcurrencyAndTriggerTests(unittest.TestCase):
    def test_no_push_trigger_so_guard_only_runs_cannot_report_success(self):
        top = WORKFLOW.split("\njobs:", 1)[0]
        self.assertNotIn("  push:", top)
        self.assertIn("  schedule:", top)
        self.assertIn("  workflow_dispatch:", top)

    def test_no_coalescing_workflow_level_concurrency_group(self):
        top = WORKFLOW.split("\njobs:", 1)[0]
        self.assertNotIn("concurrency:", top)

    def test_guard_and_writer_queue_distinctly_and_never_supersede(self):
        jobs = WORKFLOW.split("\njobs:", 1)[1]
        guard, rest = jobs.split("\n  discover:", 1)
        writer = rest.split("\n  verify_outcome:", 1)[0]
        self.assertIn("group: iptv-new-channel-discovery-guard-v1", guard)
        self.assertIn("queue: max", guard)
        self.assertIn("cancel-in-progress: false", guard)
        self.assertIn("group: iptv-playlist-main-writer-v5", writer)
        self.assertIn("queue: max", writer)
        self.assertIn("cancel-in-progress: false", writer)

    def test_writer_is_gated_only_by_the_guard_decision(self):
        self.assertIn("if: needs.daily_guard.outputs.should_run == 'true'", WORKFLOW)
        self.assertNotIn("github.event_name != 'push'", WORKFLOW)

    def test_final_verdict_job_requires_writer_probe_and_publication(self):
        self.assertIn("verify_outcome:", WORKFLOW)
        self.assertIn("needs: [daily_guard, discover]", WORKFLOW)
        self.assertIn("if: always()", WORKFLOW.split("verify_outcome:", 1)[1])
        for output in ("probe_completed", "final_completed", "publication_completed"):
            with self.subTest(output=output):
                self.assertIn(f"{output}: ${{{{ steps.mark_", WORKFLOW)
        self.assertIn("python scripts/discovery_run_outcome.py", WORKFLOW)


class NeverReviewAndSurvivalTests(unittest.TestCase):
    def _probe(self, playlist_text, baseline_text, probe_result):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            playlist = root / "IPTV-Playlist.m3u"
            baseline = root / "before.m3u"
            report = root / "report.md"
            playlist.write_text(playlist_text, encoding="utf-8")
            baseline.write_text(baseline_text, encoding="utf-8")
            report.write_text("# Report\n", encoding="utf-8")
            with patch.object(validation, "probe_url", return_value=probe_result):
                validation.probe_mode(str(playlist), str(report), str(baseline), "iptv")
            return playlist.read_text(encoding="utf-8"), report.read_text(encoding="utf-8")

    HEADER = '#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:["Bangladesh","New Channels","New Backups","Review","Backup"]\n'

    def test_inconclusive_new_channel_is_excluded_from_discovery_queue(self):
        row = ('#EXTINF:-1 tvg-id="Fresh.bd" tvg-name="Fresh TV" tvg-country="BD" '
               'group-title="New Channels",Fresh TV\nhttps://example.org/fresh.m3u8\n')
        output, _ = self._probe(self.HEADER + row, self.HEADER, ("unknown", "HTTP 403"))
        self.assertNotIn("Fresh TV", output)
        self.assertNotIn('group-title="Review"', output)

    def test_definitively_dead_candidate_is_removed_and_never_reaches_review(self):
        row = ('#EXTINF:-1 tvg-id="Dead.bd" tvg-name="Dead TV" tvg-country="BD" '
               'group-title="New Channels",Dead TV\nhttps://example.org/dead.m3u8\n')
        output, _ = self._probe(self.HEADER + row, self.HEADER, ("dead", "HTTP 404"))
        self.assertNotIn("Dead TV", output)
        self.assertNotIn('group-title="Review"', output)

    def test_unverified_adult_candidate_is_excluded_not_reviewed(self):
        row = ('#EXTINF:-1 tvg-id="Adult.bd" tvg-name="Adult TV" tvg-country="BD" '
               'group-title="Adult",Adult TV\nhttps://example.org/adult.m3u8\n')
        output, _ = self._probe(self.HEADER + row, self.HEADER, ("unknown", "HTTP 403"))
        self.assertNotIn("Adult TV", output)
        self.assertNotIn('group-title="Review"', output)


if __name__ == "__main__":
    unittest.main()
