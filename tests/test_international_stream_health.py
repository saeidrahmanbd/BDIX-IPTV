import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import international_stream_health as health


def row(name="Test Movie", group="International Movies", url="https://example.test/live/test.m3u8", extra=""):
    return (
        f'#EXTINF:-1 tvg-id="testmovie.us" tvg-name="{name}" tvg-country="US" '
        f'tvg-language="eng" tvg-logo="logos/test-movie.png" {extra}group-title="{group}",{name}\n'
        f"{url}\n"
    )


def apply(text, state, history, day, status=404, reason="HTTP 404", protected_master_urls=None, protected_master_identity_keys=None):
    _, blocks = health.parse(text)
    values = [{"state": state, "status": status, "reason": reason} for _ in blocks]
    return health.apply_results(
        text, values, history, day,
        protected_master_urls=protected_master_urls,
        protected_master_identity_keys=protected_master_identity_keys,
    )


class InternationalStreamHealthTests(unittest.TestCase):
    def test_health_workflow_runs_after_successful_playlist_writer_callbacks(self):
        workflow = (ROOT / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_run:", workflow)
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", workflow)
        self.assertNotIn("github.event_name != 'workflow_run'", workflow)
        self.assertIn("contains(github.event.head_commit.message, '[manual-international-health]')", workflow)
        self.assertIn("published report already matches the current International playlist fingerprint", workflow)

    def test_pull_request_validation_does_not_reserve_production_daily_guard(self):
        workflow = (ROOT / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")
        self.assertIn("daily_guard:\n    if: github.event_name != 'pull_request'", workflow)

    def playlist(self, entry):
        return (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","Bangladesh","Indian Movies","Indian Music","Indian Bangla","Indian Entertainment","Pakistani","News","Fashion TV","Documentary & Wildlife","Kids","Religious","Sports","Adult","Review","New Channels","New Backups","Backup"]\n'
            + entry
        )

    def test_health_report_records_final_playlist_fingerprint(self):
        digest = "a" * 64
        report = health.build_report(
            [], {"entries": {}}, "2026-11-08", "2026-11-08T00:00:00+00:00", 0, digest
        )
        self.assertIn(f"International-Playlist.m3u SHA-256: **{digest}**", report)

    def test_health_report_records_stream_url_inventory_fingerprint(self):
        playlist_text = self.playlist(row())
        digest = health.stream_url_inventory_sha256(playlist_text)
        report = health.build_report(
            [], {"entries": {}}, "2026-11-08", "2026-11-08T00:00:00+00:00", 1,
            "b" * 64, digest,
        )
        self.assertIn(f"Stream URL inventory SHA-256: **{digest}**", report)

    def test_discovery_queue_provenance_survives_health_render_for_full_organizer(self):
        import json
        baseline = health.international_policy.group_order_policy.load_order()
        preamble = ["#EXTM3U", "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(baseline)]
        _, blocks = health.parse(row(name="Candidate Movie", group="New Channels"))
        output = health.render_playlist(preamble, blocks)
        info = next(line for line in output.splitlines() if line.startswith("#EXTINF:"))
        self.assertIn('group-title="Review"', info)
        self.assertIn('x-original-group="New Channels"', info)
        self.assertNotIn("New Channels", next(
            line for line in output.splitlines()
            if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
        ))

    def test_successful_review_row_stays_in_review_when_url_is_already_active(self):
        shared = "https://example.test/live/history.m3u8"
        primary = row(name="History TV18 Hindi", group="Documentary & Wildlife", url=shared).replace(
            'tvg-id="testmovie.us"', 'tvg-id="history.primary"'
        )
        review = row(name="history", group="Review", url=shared).replace(
            'tvg-id="testmovie.us"', 'tvg-id="history.review"'
        )
        review_info = health.parse(review)[1][0][0]
        key = health.stream_key(review_info, shared)
        history = {"entries": {key: {
            "name": "history", "tvg_id": "history.review", "country": "US",
            "original_group": "Documentary & Wildlife", "auto_review": True,
            "consecutive_failures": 1, "consecutive_inconclusive": 0,
            "last_checked_date": "2026-12-23", "last_status": "fail", "removed": False,
        }}, "removed": []}
        updated, _, events = apply(
            self.playlist(primary + review), "ok", history, "2026-12-24",
            status=200, reason="Media bytes received",
        )
        self.assertEqual(updated.count('group-title="Documentary & Wildlife"'), 1)
        self.assertEqual(updated.count('group-title="Review"'), 1)
        self.assertEqual(events[1]["action"], "shared-url-retained-in-review")
        self.assertTrue(health.validate_rendered_playlist(updated))

    def test_health_quarantine_marks_original_group_for_shared_review_url(self):
        shared = "https://example.test/live/history.m3u8"
        primary = row(name="History TV18 Hindi", group="Documentary & Wildlife", url=shared).replace(
            'tvg-id="testmovie.us"', 'tvg-id="history.primary"'
        )
        review = row(name="history", group="Review", url=shared).replace(
            'tvg-id="testmovie.us"', 'tvg-id="history.review"'
        )
        updated, _, _ = apply(self.playlist(primary + review), "fail", {}, "2026-12-24")
        self.assertIn('x-original-group="Documentary & Wildlife"', updated)
        self.assertTrue(health.validate_rendered_playlist(updated))

    def test_new_country_group_is_appended_after_permanent_registry(self):
        import json
        baseline = health.international_policy.group_order_policy.load_order()
        preamble = [
            "#EXTM3U",
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(baseline),
        ]
        _, blocks = health.parse(row(name="Albania Movie", group="Albania"))
        output = health.render_playlist(preamble, blocks)
        registry_line = next(line for line in output.splitlines() if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:"))
        registry = json.loads(registry_line.split(":", 1)[1])
        self.assertEqual(registry[:len(baseline)], baseline)
        self.assertEqual(registry[len(baseline):], ["Albania"])
        self.assertTrue(health.validate_rendered_playlist(output))

    def test_recovery_accounting_matches_successful_probe_playlist_and_report(self):
        source = self.playlist(row(name="Recovered Movie", group="Review"))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Recovered Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        updated, history, events = apply(source, "ok", history, "2026-11-08", status=200, reason="HLS media segment reachable")
        report = health.build_report(events, history, "2026-11-08", "2026-11-08T00:00:00+00:00", 1)
        accounting = health.validate_recovery_accounting(source, updated, events, report)
        self.assertEqual(accounting["recovered"], 1)
        self.assertIn("Restored from Review to primary/Backup: **1**", report)
        self.assertIn("**Recovered Movie** — restored to **International Movies**", report)

    def test_recovery_accounting_rejects_non_successful_probe(self):
        source = self.playlist(row(name="Not Verified", group="Review"))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        _, history, events = apply(source, "fail", {}, "2026-11-08", status=404, reason="HTTP 404")
        event = dict(events[0], stream_key=key, action="restored-to-primary",
                     group_before="Review", group_after="International Movies")
        report = health.build_report([event], history, "2026-11-08", "2026-11-08T00:00:00+00:00", 1)
        with self.assertRaisesRegex(ValueError, "successful media probe"):
            health.validate_recovery_accounting(source, source, [event], report)

    def test_recovery_accounting_rejects_report_count_or_destination_drift(self):
        source = self.playlist(row(name="Counted Movie", group="Review"))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Counted Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        updated, history, events = apply(source, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        report = health.build_report(events, history, "2026-11-08", "2026-11-08T00:00:00+00:00", 1)
        with self.assertRaisesRegex(ValueError, "Published recovery total"):
            health.validate_recovery_accounting(source, updated, events, report.replace("Restored from Review to primary/Backup: **1**", "Restored from Review to primary/Backup: **0**"))
        wrong_destination = updated.replace('group-title="International Movies"', 'group-title="Review"')
        with self.assertRaisesRegex(ValueError, "destination"):
            health.validate_recovery_accounting(source, wrong_destination, events, report)

    def test_published_recovery_report_matches_final_playlist_and_probe_history(self):
        source = self.playlist(row(name="Final Movie", group="Review"))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Final Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        updated, history, events = apply(source, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        report = health.build_report(events, history, "2026-11-08", "2026-11-08T00:00:00+00:00", 1)
        self.assertEqual(health.validate_published_recovery_report(updated, report, history), 1)
        wrong_group = updated.replace('group-title="International Movies"', 'group-title="Review"')
        with self.assertRaisesRegex(ValueError, "absent from the final playlist"):
            health.validate_published_recovery_report(wrong_group, report, history)
        bad_history = {"entries": {key: dict(history["entries"][key], last_status="inconclusive")}}
        with self.assertRaisesRegex(ValueError, "absent from the final playlist"):
            health.validate_published_recovery_report(updated, report, bad_history)

    def test_recovery_report_reconciles_policy_retained_review_rows(self):
        source = self.playlist(row(name="ABN Bible Movies Channel", group="Review", extra='tvg-content="Religious" '))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "ABN Bible Movies Channel", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "New Channels", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-24",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        restored, history, events = apply(
            source, "ok", history, "2026-11-25", status=200, reason="Media bytes received"
        )
        report = health.build_report(
            events, history, "2026-11-25", "2026-11-25T00:00:00+00:00", 1
        )
        # A channel from a discovery queue still has to pass current discovery policy.
        self.assertIn('group-title="Review"', restored)
        reconciled = health.reconcile_published_recovery_report(restored, report, history)
        self.assertIn("Restored from Review to primary/Backup: **0**", reconciled)
        self.assertIn("## Successfully probed; retained in Review by policy", reconciled)
        self.assertIn("**ABN Bible Movies Channel** — probe succeeded; retained in **Review** under playlist policy", reconciled)
        self.assertEqual(
            health.validate_published_recovery_report(restored, reconciled, history), 0
        )

    def test_report_summarizes_inconclusive_reasons_and_http_statuses(self):
        events = [
            {"state": "inconclusive", "status": 403, "reason": "HTTP 403", "action": "none", "name": "Example 403"},
            {"state": "inconclusive", "status": 403, "reason": "HTTP 403", "action": "none", "name": "Example 403"},
            {"state": "inconclusive", "status": 0, "reason": "Timeout", "action": "none", "name": "Example timeout"},
            {"state": "ok", "status": 200, "reason": "Media bytes received", "action": "none", "name": "Example OK"},
        ]
        report = health.build_report(events, {"entries": {}}, "2026-11-14", "2026-11-14T00:00:00+00:00", 4)
        self.assertIn("## Inconclusive reason summary", report)
        self.assertIn("**HTTP 403** — 2", report)
        self.assertIn("**Timeout** — 1", report)
        self.assertIn("### HTTP status breakdown", report)

    def test_master_primary_stream_is_never_retired_after_three_failures(self):
        url = "https://example.test/live/master-owned.m3u8"
        source = self.playlist(row(name="Master-owned channel", group="Review", url=url))
        info = health.parse(source)[1][0][0]
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Master-owned channel", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 2, "consecutive_inconclusive": 0,
            "last_checked_date": "2026-11-07", "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, history, events = apply(
            source, "fail", history, "2026-11-08", protected_master_urls={url}
        )
        self.assertIn(url, output)
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "master-stream-retained-in-review")
        self.assertFalse(history["entries"][key]["removed"])
        self.assertEqual(history["removed"], [])
    def test_master_identity_is_never_retired_when_stream_url_differs(self):
        url = "https://example.test/live/master-owned-alternate.m3u8"
        source = self.playlist(row(name="Master-owned channel", group="Review", url=url))
        info = health.parse(source)[1][0][0]
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Master-owned channel", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 2, "consecutive_inconclusive": 0,
            "last_checked_date": "2026-11-07", "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, history, events = apply(
            source, "fail", history, "2026-11-08",
            protected_master_identity_keys={"id:testmovie.us", "name:masterownedchannel"},
        )
        self.assertIn(url, output)
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "master-stream-retained-in-review")
        self.assertFalse(history["entries"][key]["removed"])
        self.assertEqual(history["removed"], [])

    def test_first_failure_moves_to_review_and_preserves_metadata(self):
        output, history, events = apply(self.playlist(row()), "fail", {}, "2026-11-07")
        self.assertIn('group-title="Review"', output)
        for field in ('tvg-id="testmovie.us"', 'tvg-language="eng"', 'tvg-logo="logos/test-movie.png"'):
            self.assertIn(field, output)
        self.assertIn("https://example.test/live/test.m3u8", output)
        self.assertEqual(events[0]["streak"], 1)
        self.assertEqual(next(iter(history["entries"].values()))["original_group"], "International Movies")

    def test_recovered_legacy_country_group_ignores_new_discovery_genre_filter(self):
        url = "https://example.test/racing-victoria.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="RacingVictoria.au" tvg-name="Racing Victoria" tvg-country="AU" '
            'group-title="Review",Racing Victoria'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Racing Victoria", "tvg_id": "RacingVictoria.au", "country": "AU",
            "original_group": "Australia", "auto_review": False,
            "consecutive_failures": 0, "last_checked_date": "2026-11-24",
            "last_status": "ok", "removed": False,
        }}, "removed": []}
        output, _, events = apply(
            source, "ok", history, "2026-11-25", status=200, reason="Media bytes received"
        )
        self.assertIn('group-title="Australia"', output)
        self.assertNotIn('group-title="Not Playing"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")

    def test_recovered_legacy_owner_group_remains_in_review(self):
        url = "https://example.test/owner-hold.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="OwnerHold.xx" tvg-name="Owner Hold" '
            'group-title="Review",Owner Hold'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Owner Hold", "tvg_id": "OwnerHold.xx", "country": "US",
            "original_group": "Not Playing", "auto_review": False,
            "consecutive_failures": 0, "last_checked_date": "2026-11-24",
            "last_status": "ok", "removed": False,
        }}, "removed": []}
        output, _, events = apply(
            source, "ok", history, "2026-11-25", status=200, reason="Media bytes received"
        )
        self.assertIn('group-title="Review"', output)
        self.assertNotIn('group-title="Not Playing"', output)
        self.assertEqual(events[0]["action"], "owner-review-preserved")

    def test_recovered_legacy_country_group_ignores_new_discovery_genre_filter(self):
        url = "https://example.test/racing-victoria.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="RacingVictoria.au" tvg-name="Racing Victoria" tvg-country="AU" '
            'group-title="Review",Racing Victoria'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Racing Victoria", "tvg_id": "RacingVictoria.au", "country": "AU",
            "original_group": "Australia", "auto_review": False,
            "consecutive_failures": 0, "last_checked_date": "2026-11-24",
            "last_status": "ok", "removed": False,
        }}, "removed": []}
        output, _, events = apply(
            source, "ok", history, "2026-11-25", status=200, reason="Media bytes received"
        )
        self.assertIn('group-title="Australia"', output)
        self.assertNotIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")

    def test_recovered_owner_legacy_group_remains_in_review(self):
        url = "https://example.test/owner-hold.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="OwnerHold.xx" tvg-name="Owner Hold" '
            'group-title="Review",Owner Hold'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Owner Hold", "tvg_id": "OwnerHold.xx", "country": "US",
            "original_group": "Not Playing", "auto_review": False,
            "consecutive_failures": 0, "last_checked_date": "2026-11-24",
            "last_status": "ok", "removed": False,
        }}, "removed": []}
        output, _, events = apply(
            source, "ok", history, "2026-11-25", status=200, reason="Media bytes received"
        )
        self.assertIn('group-title="Review"', output)
        self.assertNotIn('group-title="Not Playing"', output)
        self.assertEqual(events[0]["action"], "owner-review-preserved")

    def test_not_playing_owner_rows_are_never_auto_reviewed_or_retired(self):
        source = self.playlist(
            row(name="Owner Held Stream", group="Not Playing", url="https://example.test/owner-held.m3u8")
        )
        output, history = source, {}
        for day in range(7, 11):
            output, history, events = apply(
                output, "fail", history, f"2026-11-{day:02d}", status=404, reason="HTTP 404"
            )
            self.assertIn('group-title="Review"', output)
            self.assertNotIn('group-title="Not Playing"', output)
            self.assertFalse(next(iter(history["entries"].values()))["removed"])
            self.assertEqual(events[0]["action"], "owner-review-preserved")

    def test_ineligible_legacy_new_channel_recovery_stays_in_review(self):
        url = "https://example.test/world-movie.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="worldmovie.us" tvg-name="World Movie" tvg-country="US" '
            'tvg-content="Movies" group-title="Review",World Movie'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "World Movie", "tvg_id": "worldmovie.us", "country": "US",
            "original_group": "New Channels", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, _, events = apply(source, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertNotEqual(events[0]["action"], "restored-to-primary")

    def test_unmatched_legacy_new_backup_recovery_stays_in_review(self):
        url = "https://example.test/world-movie-backup.m3u8"
        info = (
            '#EXTINF:-1 tvg-id="worldmovie.us" tvg-name="World Movie" tvg-country="US" '
            'tvg-content="Movies" group-title="Review",World Movie'
        )
        source = self.playlist(info + "\n" + url + "\n")
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "World Movie", "tvg_id": "worldmovie.us", "country": "US",
            "original_group": "New Backups", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, _, events = apply(source, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertNotEqual(events[0]["action"], "restored-to-backup")

    def test_new_channel_queue_row_is_never_auto_moved_or_promoted_by_health(self):
        url = "https://example.test/requeued-world-movie.m3u8"
        source = self.playlist(row(
            name="World Movie",
            group="New Channels",
            url=url,
            extra='tvg-content="Movies" ',
        ))
        info = health.parse(source)[1][0][0]
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "World Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "Indian Movies", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-06",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, history, events = apply(source, "fail", history, "2026-11-07")
        self.assertIn('group-title="Review"', output)
        self.assertNotIn('group-title="New Channels"', output)
        self.assertEqual(history["entries"][key]["original_group"], "New Channels")
        output, history, events = apply(output, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "manual-queue-review-preserved")

    def test_retirement_writes_hashed_endpoint_tombstone_without_exposing_url(self):
        import json
        import tempfile
        from pathlib import Path
        url = "https://example.test/live/retired.m3u8?token=do-not-persist"
        source = self.playlist(row(name="Retired Movie", url=url))
        output, history = source, {}
        for day in range(7, 10):
            output, history, events = apply(output, "fail", history, f"2026-11-{day:02d}")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "retired.json"
            path.write_text(json.dumps({"version": 1, "endpoint_keys": ["legacy.example/path"]}), encoding="utf-8")
            count = health.sync_retired_endpoint_families(history, path)
            data = json.loads(path.read_text(encoding="utf-8"))
            digest = data["endpoint_family_sha256"][0]
            self.assertEqual(count, 1)
            self.assertEqual(len(digest), 64)
            self.assertNotIn("do-not-persist", path.read_text(encoding="utf-8"))
            self.assertEqual(data["endpoint_keys"], ["legacy.example/path"])

    def test_third_consecutive_daily_failure_removes_row(self):
        output, history = self.playlist(row()), {}
        for day in range(7, 10):
            output, history, events = apply(output, "fail", history, f"2026-11-{day:02d}")
        self.assertNotIn("https://example.test/live/test.m3u8", output)
        self.assertEqual(events[0]["action"], "removed-after-three-failed-days")
        self.assertEqual(history["removed"][-1]["removed_date"], "2026-11-09")

    def test_retirement_accounting_accepts_third_failure_from_primary_group(self):
        source = self.playlist(row(name="Restored Before Retirement", group="International Movies"))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Restored Before Retirement", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 2, "consecutive_inconclusive": 0,
            "last_checked_date": "2026-11-08", "last_status": "fail",
            "removed": False,
        }}, "removed": []}
        updated, history, events = apply(source, "fail", history, "2026-11-09")
        report = health.build_report(
            events, history, "2026-11-09", "2026-11-09T00:00:00+00:00", 1
        )
        self.assertEqual(events[0]["group_before"], "International Movies")
        self.assertEqual(events[0]["action"], "removed-after-three-failed-days")
        accounting = health.validate_recovery_accounting(source, updated, events, report)
        self.assertEqual(accounting["retired"], 1)

    def test_same_day_rerun_does_not_increment_streak(self):
        output, history, _ = apply(self.playlist(row()), "fail", {}, "2026-11-07")
        output, history, events = apply(output, "fail", history, "2026-11-07")
        self.assertEqual(events[0]["streak"], 1)
        self.assertEqual(events[0]["action"], "already-checked-today")

    def test_missing_day_restarts_streak(self):
        output, history, _ = apply(self.playlist(row()), "fail", {}, "2026-11-07")
        output, history, events = apply(output, "fail", history, "2026-11-09")
        self.assertEqual(events[0]["streak"], 1)

    def test_three_consecutive_inconclusive_days_move_primary_to_review_without_deleting(self):
        source = self.playlist(row(name="Unverified Movie"))
        output, history, _ = apply(
            source, "inconclusive", {}, "2026-11-07",
            status=403, reason="HTTP 403",
        )
        output, history, _ = apply(
            output, "inconclusive", history, "2026-11-08",
            status=403, reason="HTTP 403",
        )
        self.assertIn('group-title="International Movies"', output)
        output, history, events = apply(
            output, "inconclusive", history, "2026-11-09",
            status=403, reason="HTTP 403",
        )
        self.assertIn('group-title="Review"', output)
        self.assertIn("https://example.test/live/test.m3u8", output)
        self.assertEqual(events[0]["action"], "moved-to-review-after-inconclusive-streak")
        record = next(iter(history["entries"].values()))
        self.assertEqual(record["consecutive_failures"], 0)
        self.assertEqual(record["consecutive_inconclusive"], 3)
        self.assertFalse(record["removed"])

    def test_working_stream_recovers_after_inconclusive_quarantine(self):
        source = self.playlist(row(name="Recoverable Movie"))
        output, history, _ = apply(
            source, "inconclusive", {}, "2026-11-07",
            status=403, reason="HTTP 403",
        )
        output, history, _ = apply(
            output, "inconclusive", history, "2026-11-08",
            status=403, reason="HTTP 403",
        )
        output, history, _ = apply(
            output, "inconclusive", history, "2026-11-09",
            status=403, reason="HTTP 403",
        )
        output, _, events = apply(
            output, "ok", history, "2026-11-10",
            status=200, reason="Media bytes received",
        )
        self.assertIn('group-title="International Movies"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")

    def test_missing_day_restarts_inconclusive_quarantine_streak(self):
        source = self.playlist(row(name="Intermittent Movie"))
        output, history, _ = apply(
            source, "inconclusive", {}, "2026-11-07",
            status=403, reason="HTTP 403",
        )
        output, history, events = apply(
            output, "inconclusive", history, "2026-11-09",
            status=403, reason="HTTP 403",
        )
        self.assertIn('group-title="International Movies"', output)
        self.assertEqual(events[0]["action"], "inconclusive-streak")
        record = next(iter(history["entries"].values()))
        self.assertEqual(record["consecutive_inconclusive"], 1)

    def test_inconclusive_day_breaks_streak_but_keeps_review(self):
        output, history, _ = apply(self.playlist(row()), "fail", {}, "2026-11-07")
        output, history, _ = apply(output, "inconclusive", history, "2026-11-08", status=403, reason="HTTP 403")
        output, history, events = apply(output, "fail", history, "2026-11-09")
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["streak"], 1)

    def test_success_reclassifies_auto_review_to_correct_primary_group(self):
        output, history, _ = apply(self.playlist(row(name="Example Movie")), "fail", {}, "2026-11-07")
        output, history, events = apply(output, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="International Movies"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")
        self.assertEqual(events[0]["streak"], 0)


    def test_same_day_success_rechecks_review_after_recovery_policy_fix(self):
        source = self.playlist(row(name="Example Movie", group="Review"))
        blocks = health.parse(source)[1]
        info = blocks[0][0]
        url = health.urls(blocks[0])[0]
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "Example Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "International Movies", "auto_review": True,
            "consecutive_failures": 0, "consecutive_inconclusive": 0,
            "last_checked_date": "2026-11-08", "last_status": "ok",
            "removed": False,
        }}, "removed": []}
        output, _, events = apply(
            source, "ok", history, "2026-11-08",
            status=200, reason="Media bytes received",
        )
        self.assertIn('group-title="International Movies"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")

    def test_working_manual_review_channel_moves_to_primary(self):
        source = self.playlist(row(name="Manual Movie", group="Review"))
        output, _, events = apply(source, "ok", {}, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="International"', output)
        self.assertEqual(events[0]["action"], "restored-to-primary")

    def test_working_review_legacy_primary_groups_restore_owner_curated_category(self):
        cases = (
            ("CNN International", "News", "US", "CNNInternational.us", True),
            ("Cartoon Network", "Kids", "US", "CartoonNetwork.us", True),
            ("ESPN", "Sports", "US", "ESPN.us", True),
            ("National Geographic", "Documentary & Wildlife", "US", "NatGeo.us", True),
            ("Peace TV", "Religious", "US", "PeaceTV.us", True),
            ("Fashion TV", "Fashion TV", "US", "FashionTV.us", True),
            ("Channel 24", "News", "BD", "Channel24.bd", True),
            ("Madani TV", "Religious", "PK", "MadaniTV.pk", True),
            ("Pogo", "Kids", "IN", "Pogo.in", True),
            ("DD Sports", "Sports", "IN", "DDSports.in", True),
            ("Madani TV", "Religious", "IN", "MadaniTV.in", True),
        )
        for name, original_group, country, ident, should_restore in cases:
            with self.subTest(name=name, country=country):
                source = self.playlist(
                    row(name=name, group="Review")
                    .replace("testmovie.us", ident)
                    .replace('tvg-country="US"', f'tvg-country="{country}"')
                )
                blocks = health.parse(source)[1]
                info = blocks[0][0]
                url = health.urls(blocks[0])[0]
                key = health.stream_key(info, url)
                history = {"entries": {key: {
                    "name": name, "tvg_id": ident, "country": country,
                    "original_group": original_group, "auto_review": True,
                    "consecutive_failures": 1, "last_checked_date": "2026-11-07",
                    "last_status": "fail", "removed": False,
                }}, "removed": []}
                output, _, events = apply(
                    source, "ok", history, "2026-11-08",
                    status=200, reason="Media bytes received",
                )
                expected_group = original_group if should_restore else "Review"
                self.assertIn(f'group-title="{expected_group}"', output)
                self.assertEqual(events[0]["action"], "restored-to-primary" if should_restore else "unchanged")

    def test_working_review_alternate_moves_to_backup_when_primary_exists(self):
        primary = row(name="Shared Movie", group="International Movies", url="https://example.test/primary.m3u8")
        review = row(name="Shared Movie", group="Review", url="https://example.test/alternate.m3u8")
        source = self.playlist(primary + review)
        output, _, events = apply(source, "ok", {}, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Backup"', output)
        self.assertEqual(events[1]["action"], "restored-to-backup")
        self.assertIn("https://example.test/alternate.m3u8", output)

    def test_working_review_channel_forms_country_group_on_fifth_primary_identity(self):
        header = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International","Review","New Channels","New Backups","Backup"]\n'
        )
        rows = []
        for number in range(1, 5):
            rows.append(row(
                name=f"Albania Movie {number}", group="International",
                url=f"https://al.example/{number}.m3u8",
            ).replace("testmovie.us", f"albania{number}.al").replace('tvg-country="US"', 'tvg-country="AL"').replace('tvg-language="eng"', 'tvg-language="sqi"').replace('tvg-logo="logos/test-movie.png"', 'tvg-logo="logos/albania.png"'))
        candidate = row(
            name="Albania Movie 5", group="Review",
            url="https://al.example/5.m3u8",
        ).replace("testmovie.us", "albania5.al").replace('tvg-country="US"', 'tvg-country="AL"').replace('tvg-language="eng"', 'tvg-language="sqi"').replace('tvg-logo="logos/test-movie.png"', 'tvg-logo="logos/albania.png"')
        source = header + "".join(rows) + candidate
        output, _, _ = health.apply_results(
            source,
            [{"state": "ok", "status": 200, "reason": "Media bytes received"}] * 5,
            {},
            "2026-11-08",
        )
        self.assertIn('group-title="Albania"', output)
        self.assertIn('"Albania"', next(x for x in output.splitlines() if x.startswith("#PLAYLIST-STUDIO-CATEGORIES:")))

    def test_working_but_policy_ineligible_indian_review_stays_in_review(self):
        source = self.playlist(
            row(name="Indian Quran Channel", group="Review")
            .replace("testmovie.us", "indianquranchannel.in")
            .replace('tvg-country="US"', 'tvg-country="IN"')
        )
        output, _, events = apply(source, "ok", {}, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "unchanged")


    def test_working_but_unclassified_foreign_review_stays_in_review(self):
        source = self.playlist(
            row(name="General Entertainment Channel", group="Review")
        )
        output, _, events = apply(source, "ok", {}, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "unchanged")

    def test_token_rotation_does_not_reset_history(self):
        one = row(url="https://example.test/live/user/pass/12.m3u8?token=old")
        two = row(url="https://example.test/live/user/pass/12.m3u8?token=new")
        _, a = health.parse(one)
        _, b = health.parse(two)
        self.assertEqual(
            health.stream_key(a[0][0], health.urls(a[0])[0]),
            health.stream_key(b[0][0], health.urls(b[0])[0]),
        )

    def test_network_probe_failures_are_inconclusive_not_dead_streams(self):
        from unittest.mock import patch
        with patch.object(health, "fetch", return_value={"kind": "network", "status": 0, "error": "Timeout"}):
            self.assertEqual(health.probe_resource("https://example.test/live.m3u8", {})["state"], "inconclusive")

    def test_batch_safety_stop_prevents_mass_false_review_when_runner_reaches_nothing(self):
        results = [{"state": "fail", "reason": "Timeout"} for _ in range(3098)]
        with self.assertRaisesRegex(SystemExit, "zero media streams"):
            health.validate_probe_batch(results)

    def test_batch_safety_stop_catches_global_reachability_anomaly(self):
        results = ([{"state": "fail"}] * 3000) + ([{"state": "ok"}] * 10) + ([{"state": "inconclusive"}] * 88)
        with self.assertRaisesRegex(SystemExit, "repository-wide reachability anomaly"):
            health.validate_probe_batch(results)

    def test_batch_guard_allows_normal_mix_of_stream_results(self):
        results = ([{"state": "ok"}] * 2200) + ([{"state": "fail"}] * 700) + ([{"state": "inconclusive"}] * 198)
        health.validate_probe_batch(results)

    def test_auth_rate_limit_timeout_and_server_http_codes_are_inconclusive(self):
        for status in (401, 403, 407, 408, 425, 429, 451, 500, 502, 503, 504, 599):
            self.assertEqual(health.http_state(status), "inconclusive")
        self.assertEqual(health.http_state(404), "fail")

    def test_health_rewrite_preserves_every_metadata_field_and_logo(self):
        source = self.playlist(row(extra='tvg-network="Example" '))
        output, _, _ = apply(source, "fail", {}, "2026-11-07")
        self.assertTrue(health.validate_rendered_playlist(output))
        _, old_blocks = health.parse(source)
        _, new_blocks = health.parse(output)
        old = health.attrs(old_blocks[0][0])
        new = health.attrs(new_blocks[0][0])
        old.pop("group-title")
        new.pop("group-title")
        self.assertEqual(old, new)

    def test_metadata_loss_is_rejected(self):
        source = self.playlist(row())
        output, _, _ = apply(source, "ok", {}, "2026-11-07", status=200, reason="Media bytes received")
        damaged = output.replace('tvg-logo="logos/test-movie.png"', 'tvg-logo=""')
        with self.assertRaisesRegex(ValueError, "metadata/logo"):
            health.validate_metadata_preservation(source, damaged, set())

    def test_blank_lines_do_not_count_as_stream_directive_changes(self):
        info = row()
        source = self.playlist(info) + "\n"
        normalized = self.playlist(info)
        health.validate_metadata_preservation(source, normalized, set())

    def test_metadata_preservation_supports_shared_url_for_primary_and_review_rows(self):
        shared = "https://example.test/shared-bbc-earth.m3u8"
        primary = row(name="BBC Earth", group="International Movies", url=shared)
        review = row(name="BBC Earth US", group="Review", url=shared, extra='tvg-country="GB" ')
        source = self.playlist(primary + review)
        health.validate_metadata_preservation(source, source, set())

    def test_structural_validator_allows_one_review_duplicate_but_not_two_active_rows(self):
        shared = "https://example.test/shared-bbc-earth.m3u8"
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","Review","New Channels","New Backups","Backup"]\n'
            + row(name="BBC Earth", group="International Movies", url=shared)
            + row(name="BBC Earth US", group="Review", url=shared, extra='tvg-country="GB" ')
        )
        self.assertTrue(health.validate_rendered_playlist(source))

    def test_structural_validator_allows_review_pair_after_primary_quarantine(self):
        shared = "https://example.test/shared-bbc-earth.m3u8"
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","Review","New Channels","New Backups","Backup"]\n'
            + row(name="BBC Earth US", group="Review", url=shared, extra='x-original-group="International Movies" ')
            + row(name="BBC Earth", group="Review", url=shared)
        )
        self.assertTrue(health.validate_rendered_playlist(source))

    def test_structural_validator_rejects_duplicate_stream_urls(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","Review","New Channels","New Backups","Backup"]\n'
            + row(name="A", url="https://example.test/same.m3u8")
            + row(name="B", url="https://example.test/same.m3u8")
        )
        with self.assertRaisesRegex(ValueError, "Duplicate stream URL"):
            health.validate_rendered_playlist(source)

    def test_new_discovery_queues_are_preserved_after_repeated_health_failures(self):
        primary = row(name="World Movie", group="New Channels", url="https://example.test/new-primary.m3u8", extra='tvg-content="Movies" ')
        alternate = row(name="World Movie", group="New Backups", url="https://example.test/new-alternate.m3u8", extra='tvg-content="Movies" ')
        output, history = self.playlist(primary + alternate), {}
        for day in range(7, 11):
            output, history, events = apply(output, "fail", history, f"2026-11-{day:02d}")
            self.assertEqual(output.count('group-title="Review"'), 2)
            self.assertNotIn('group-title="New Channels"', output)
            self.assertNotIn('group-title="New Backups"', output)
            self.assertIn("https://example.test/new-primary.m3u8", output)
            self.assertIn("https://example.test/new-alternate.m3u8", output)
            self.assertEqual([event["action"] for event in events], ["manual-queue-review-preserved", "manual-queue-review-preserved"])
        output, history, events = apply(output, "ok", history, "2026-11-11", status=200, reason="Media bytes received")
        self.assertEqual(output.count('group-title="Review"'), 2)
        self.assertNotIn('group-title="New Channels"', output)
        self.assertNotIn('group-title="New Backups"', output)
        self.assertEqual([event["action"] for event in events], ["manual-queue-review-preserved", "manual-queue-review-preserved"])

    def test_verified_review_row_from_new_channel_queue_is_not_auto_promoted(self):
        source = self.playlist(row(name="World Movie", group="Review", extra='tvg-content="Movies" '))
        info, url = health.parse(source)[1][0][0], "https://example.test/live/test.m3u8"
        key = health.stream_key(info, url)
        history = {"entries": {key: {
            "name": "World Movie", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "New Channels", "auto_review": True,
            "consecutive_failures": 1, "last_checked_date": "2026-11-07",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, _, events = apply(source, "ok", history, "2026-11-08", status=200, reason="Media bytes received")
        self.assertIn('group-title="Review"', output)
        self.assertEqual(events[0]["action"], "manual-queue-review-preserved")
    def test_structural_validator_rejects_invalid_singular_new_backup_group(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International","Review","New Backup","Backup"]\n'
            + row(name="World Movie", group="International")
        )
        with self.assertRaisesRegex(ValueError, "invalid singular New Backup group"):
            health.validate_rendered_playlist(source)
    def test_review_category_added_and_existing_row_order_preserved(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","New Channels","New Backups","Backup"]\n'
            + row(name="Zed Movie", url="https://example.test/z.m3u8")
            + row(name="Alpha Movie", url="https://example.test/a.m3u8")
        )
        output, _, _ = apply(source, "ok", {}, "2026-11-07", status=200, reason="Media bytes received")
        reg = next(x for x in output.splitlines() if x.startswith("#PLAYLIST-STUDIO-CATEGORIES:"))
        self.assertIn('"Review"', reg)
        self.assertLess(output.index("Zed Movie"), output.index("Alpha Movie"))


    def test_recovery_accounting_accepts_repeated_stream_fingerprints_without_losing_row_counts(self):
        source = self.playlist(
            row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
            + row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
        )
        info, url = health.parse(source)[1][0][0], "https://example.test/repeated.m3u8"
        key = health.stream_key(info, url)
        updated = self.playlist(
            row(name="Repeated Movie", group="International Movies", url=url)
            + row(name="Repeated Movie", group="International Movies", url=url)
        )
        events = [
            {"stream_key": key, "state": "ok", "action": "restored-to-primary",
             "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"},
            {"stream_key": key, "state": "ok", "action": "restored-to-primary",
             "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"},
        ]
        report = health.build_report(events, {"entries": {}}, "2026-11-25", "2026-11-25T00:00:00+00:00", 2)
        accounting = health.validate_recovery_accounting(source, updated, events, report)
        self.assertEqual(accounting["recovered"], 2)

    def test_recovery_accounting_rejects_unaccounted_duplicate_row_departure(self):
        source = self.playlist(
            row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
            + row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
        )
        info, url = health.parse(source)[1][0][0], "https://example.test/repeated.m3u8"
        key = health.stream_key(info, url)
        updated = self.playlist(row(name="Repeated Movie", group="International Movies", url=url))
        events = [{"stream_key": key, "state": "ok", "action": "restored-to-primary",
                   "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"}]
        report = health.build_report(events, {"entries": {}}, "2026-11-25", "2026-11-25T00:00:00+00:00", 2)
        with self.assertRaisesRegex(ValueError, "not fully accounted"):
            health.validate_recovery_accounting(source, updated, events, report)


if __name__ == "__main__":
    unittest.main()

    def test_adult_entries_are_never_moved_to_review_or_removed(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["Adult","Review","New Channels","New Backups","Backup"]\n'
            + row(name="Protected Adult", group="Adult", url="https://example.test/adult/live.m3u8")
        )
        output, history = source, {}
        for day in range(7, 11):
            output, history, events = apply(output, "fail", history, f"2026-11-{day:02d}")
            self.assertIn('group-title="Adult"', output)
            self.assertNotIn('group-title="Review"', output)
            self.assertIn("https://example.test/adult/live.m3u8", output)
            self.assertFalse(next(iter(history["entries"].values()))["removed"])
            self.assertEqual(events[0]["action"], "protected-adult-diagnostic")
            self.assertEqual(events[0]["streak"], 0)

    def test_adult_origin_already_in_review_is_restored_and_protected(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["Adult","Review","New Channels","New Backups","Backup"]\n'
            + row(name="Legacy Adult", group="Review", url="https://example.test/adult/legacy.m3u8")
        )
        key = health.stream_key(
            health.parse(source)[1][0][0],
            "https://example.test/adult/legacy.m3u8",
        )
        history = {"entries": {key: {
            "name": "Legacy Adult", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "Adult", "auto_review": True,
            "consecutive_failures": 2, "last_checked_date": "2026-11-06",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, history, events = apply(source, "fail", history, "2026-11-07")
        self.assertIn('group-title="Adult"', output)
        self.assertIn("https://example.test/adult/legacy.m3u8", output)
        self.assertEqual(events[0]["action"], "restored-protected-adult")
        self.assertFalse(history["entries"][key]["removed"])

        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["International Movies","New Channels","New Backups","Backup"]\n'
            + row(name="Zed Movie", url="https://example.test/z.m3u8")
            + row(name="Alpha Movie", url="https://example.test/a.m3u8")
        )
        output, _, _ = apply(source, "ok", {}, "2026-11-07", status=200, reason="Media bytes received")
        reg = next(x for x in output.splitlines() if x.startswith("#PLAYLIST-STUDIO-CATEGORIES:"))
        self.assertIn('"Review"', reg)
        self.assertLess(output.index("Zed Movie"), output.index("Alpha Movie"))


    def test_recovery_accounting_accepts_repeated_stream_fingerprints_without_losing_row_counts(self):
        source = self.playlist(
            row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
            + row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
        )
        info, url = health.parse(source)[1][0][0], "https://example.test/repeated.m3u8"
        key = health.stream_key(info, url)
        updated = self.playlist(
            row(name="Repeated Movie", group="International Movies", url=url)
            + row(name="Repeated Movie", group="International Movies", url=url)
        )
        events = [
            {"stream_key": key, "state": "ok", "action": "restored-to-primary",
             "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"},
            {"stream_key": key, "state": "ok", "action": "restored-to-primary",
             "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"},
        ]
        report = health.build_report(events, {"entries": {}}, "2026-11-25", "2026-11-25T00:00:00+00:00", 2)
        accounting = health.validate_recovery_accounting(source, updated, events, report)
        self.assertEqual(accounting["recovered"], 2)

    def test_recovery_accounting_rejects_unaccounted_duplicate_row_departure(self):
        source = self.playlist(
            row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
            + row(name="Repeated Movie", group="Review", url="https://example.test/repeated.m3u8")
        )
        info, url = health.parse(source)[1][0][0], "https://example.test/repeated.m3u8"
        key = health.stream_key(info, url)
        updated = self.playlist(row(name="Repeated Movie", group="International Movies", url=url))
        events = [{"stream_key": key, "state": "ok", "action": "restored-to-primary",
                   "group_before": "Review", "group_after": "International Movies", "name": "Repeated Movie"}]
        report = health.build_report(events, {"entries": {}}, "2026-11-25", "2026-11-25T00:00:00+00:00", 2)
        with self.assertRaisesRegex(ValueError, "not fully accounted"):
            health.validate_recovery_accounting(source, updated, events, report)


if __name__ == "__main__":
    unittest.main()

    def test_adult_entries_are_never_moved_to_review_or_removed(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["Adult","Review","New Channels","New Backups","Backup"]\n'
            + row(name="Protected Adult", group="Adult", url="https://example.test/adult/live.m3u8")
        )
        output, history = source, {}
        for day in range(7, 11):
            output, history, events = apply(output, "fail", history, f"2026-11-{day:02d}")
            self.assertIn('group-title="Adult"', output)
            self.assertNotIn('group-title="Review"', output)
            self.assertIn("https://example.test/adult/live.m3u8", output)
            self.assertFalse(next(iter(history["entries"].values()))["removed"])
            self.assertEqual(events[0]["action"], "protected-adult-diagnostic")
            self.assertEqual(events[0]["streak"], 0)

    def test_adult_origin_already_in_review_is_restored_and_protected(self):
        source = (
            "#EXTM3U\n"
            '#PLAYLIST-STUDIO-CATEGORIES:["Adult","Review","New Channels","New Backups","Backup"]\n'
            + row(name="Legacy Adult", group="Review", url="https://example.test/adult/legacy.m3u8")
        )
        key = health.stream_key(
            health.parse(source)[1][0][0],
            "https://example.test/adult/legacy.m3u8",
        )
        history = {"entries": {key: {
            "name": "Legacy Adult", "tvg_id": "testmovie.us", "country": "US",
            "original_group": "Adult", "auto_review": True,
            "consecutive_failures": 2, "last_checked_date": "2026-11-06",
            "last_status": "fail", "removed": False,
        }}, "removed": []}
        output, history, events = apply(source, "fail", history, "2026-11-07")
        self.assertIn('group-title="Adult"', output)
        self.assertIn("https://example.test/adult/legacy.m3u8", output)
        self.assertEqual(events[0]["action"], "restored-protected-adult")
        self.assertFalse(history["entries"][key]["removed"])
