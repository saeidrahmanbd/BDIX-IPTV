"""Regression tests for maintenance order and workflow ownership boundaries."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "iptv-maintenance.yml"
sys.path.insert(0, str(ROOT / "scripts"))
from playlist_order_policy import should_check_alphabetical_order
from discover_bd_in_new_queues import purge_forbidden_existing_queue_rows
from restore_protected_review import (
    count_unapproved_removed_url_occurrences,
    parse as parse_protected_playlist,
    url_of,
)


class MaintenanceReportOrderTests(unittest.TestCase):
    def test_iptv_maintenance_tracks_only_its_explicit_contract_tests(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("- .github/workflows/iptv-maintenance.yml", workflow)
        self.assertNotIn("      - tests/**", workflow)
        self.assertNotIn("- .github/workflows/**", workflow)
        for name in (
            "test_stream_url_identity.py", "test_main_playlist_protection.py", "test_report_freshness.py",
            "test_maintenance_extinf_canonicalization.py", "test_pre_publish_gate_logo_paths.py",
            "test_maintenance_report_order.py", "test_metadata_backfill.py", "test_cross_playlist_metadata_backfill.py", "test_logo_authenticity_manifest.py",
            "test_logo_asset_naming.py", "test_logo_provenance_review.py",
            "test_logo_repair_source_hints.py", "test_iptv_fragile_streams.py",
            "test_language_policy.py", "test_country_verification.py",
            "test_migrate_logo_unset.py", "test_international_protected_guard.py",
            "test_iptv_group_order.py", "test_main_playlist_group_order.py", "test_international_group_order.py",
            "test_playlist_metadata_repairs.py", "test_channel_numbering.py",
            "test_backup_metadata_reconcile.py",
        ):
            self.assertIn(f"      - tests/{name}", workflow)

    def test_all_main_branch_writers_share_one_concurrency_group(self):
        expected = "iptv-playlist-main-writer-v5"
        writer_workflows = (
            ".github/workflows/iptv-maintenance.yml",
            ".github/workflows/new-channel-discovery.yml",
            ".github/workflows/international-channel-discovery.yml",
            ".github/workflows/playlist-logo-localization.yml",
            ".github/workflows/international-stream-health.yml",
            ".github/workflows/logo-localization.yml",
            ".github/workflows/changelog.yml",
        )
        for relative in writer_workflows:
            with self.subTest(workflow=relative):
                source = (ROOT / relative).read_text(encoding="utf-8")
                # The queue must live on the writing job (6-space indent), not the
                # workflow, so runs whose jobs are skipped do not hold the queue.
                self.assertIsNone(
                    re.search(r"(?m)^  concurrency:", source),
                    f"{relative}: writer queue must be job-level, not workflow-level",
                )
                self.assertRegex(
                    source,
                    rf"(?m)^ {{4}}concurrency:\n {{6}}group:\s*{re.escape(expected)}(?:\s|$)",
                    f"{relative}: missing shared job-level writer queue",
                )

    def test_epg_report_writer_does_not_hold_playlist_lock(self):
        source = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        top_level, jobs = source.split("\njobs:", 1)
        refresh_job = jobs.split("\n  # assets/dashboard.svg and reports", 1)[0]
        self.assertNotIn("concurrency:", top_level)
        daily_guard = jobs.split("\n  refresh:", 1)[0]
        self.assertIn("group: epg-refresh-daily-guard-v1", daily_guard)
        self.assertIn("cancel-in-progress: false", daily_guard)
        self.assertIn("queue: max", daily_guard)
        self.assertIn("group: epg-refresh-publisher-v3", refresh_job)
        self.assertIn("cancel-in-progress: false", refresh_job)
        self.assertIn("queue: max", refresh_job)
        self.assertNotIn("group: iptv-playlist-main-writer-v5", refresh_job)
        self.assertIn("validate_report_freshness.py --mode epg", refresh_job)

    def test_guarded_workflows_serialize_the_full_run_before_daily_deduplication(self):
        source = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        top_level, jobs = source.split("\njobs:", 1)
        self.assertNotIn("concurrency:", top_level)
        daily_guard = jobs.split("\n  refresh:", 1)[0]
        self.assertIn("group: epg-refresh-daily-guard-v1", daily_guard)
        self.assertIn("queue: max", daily_guard)
        refresh = jobs.split("\n  refresh:", 1)[1].split("\n  publish_dashboard:", 1)[0]
        self.assertIn("group: epg-refresh-publisher-v3", refresh)
        self.assertIn("queue: max", refresh)

        # New Channel Discovery must not coalesce its whole run: a workflow-level
        # group keeps only the newest pending run, so a later event could replace
        # a queued manual retry. The guard and writer each queue instead.
        iptv = (ROOT / ".github" / "workflows" / "new-channel-discovery.yml").read_text(encoding="utf-8")
        top_level, jobs = iptv.split("\njobs:", 1)
        self.assertNotIn("concurrency:", top_level)
        guard_body = jobs.split("\n  discover:", 1)[0]
        self.assertIn("group: iptv-new-channel-discovery-guard-v1", guard_body)
        self.assertIn("queue: max", guard_body)
        self.assertIn("cancel-in-progress: false", guard_body)
        self.assertIn("group: iptv-playlist-main-writer-v5", jobs)

    def test_watchdog_uses_independent_schedule_checkpoints_and_manual_recovery(self):
        watchdog = (ROOT / ".github" / "workflows" / "discovery-schedule-watchdog.yml").read_text(encoding="utf-8")
        self.assertNotIn("  workflow_run:", watchdog)
        self.assertIn("  workflow_dispatch:", watchdog)
        self.assertEqual(watchdog.count("- cron:"), 12)
        self.assertIn("Dispatch only workflows with no successful required job", watchdog)

    def test_workflow_run_references_match_real_workflow_names(self):
        workflow_sources = {}
        actual_names = set()
        for path in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
            source = path.read_text(encoding="utf-8")
            match = re.search(r"(?m)^name:\s*['\"]?(.+?)['\"]?\s*$", source)
            if match:
                actual_names.add(match.group(1))
            workflow_sources[path.name] = source

        missing = []
        for filename, source in workflow_sources.items():
            block_match = re.search(
                r"(?ms)^  workflow_run:\s*\n(.*?)(?=^  [A-Za-z_][A-Za-z0-9_-]*:\s*(?:#.*)?$|\Z)",
                source,
            )
            if not block_match:
                continue
            block = block_match.group(1)
            workflows_match = re.search(r"(?m)^    workflows:\s*(.*)$", block)
            if not workflows_match:
                continue
            inline = workflows_match.group(1).strip()
            if inline:
                referenced = re.findall(r"['\"]([^'\"]+)['\"]", inline)
            else:
                workflow_list = block.split("    types:", 1)[0]
                referenced = re.findall(
                    r"(?m)^      - ['\"]?([^'\"]+?)['\"]?\s*$",
                    workflow_list,
                )
            missing.extend(
                f"{filename} references missing workflow name {name!r}"
                for name in referenced if name not in actual_names
            )
        self.assertEqual(missing, [])

    def test_iptv_playlist_registry_includes_review_queues(self):
        normalizer = (ROOT / "scripts" / "normalize_metadata.py").read_text(encoding="utf-8")
        audit = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn('l.startswith("#PLAYLIST-STUDIO-CATEGORIES:")', normalizer)
        self.assertIn("Preserve its exact", normalizer)
        self.assertNotIn("CATEGORY_REGISTRY=", normalizer)
        self.assertIn(
            "REGISTRY_ORDER = CATEGORY_ORDER",
            audit,
        )
        renumber = (ROOT / "scripts" / "renumber_active_channels.py").read_text(encoding="utf-8")
        self.assertIn("rows.sort(key=lambda record:", renumber)
        self.assertIn("ordered.extend(rows)", renumber)
        self.assertNotIn("primary.sort(", renumber)
        # Structural sorter is intentionally retired: the owner-curated
        # IPTV playlist must never be automatically reordered or regrouped.
        self.assertFalse((ROOT / "scripts" / "sort_playlists.py").exists())

    def test_main_playlist_category_order_matches_owner_queue_policy(self):
        expected_groups = ["Bangladesh","Indian Bangla","Indian Movies","Indian Music","Indian Entertainment","Pakistani","Sports","International","Documentaries","Kids","Religious","Backup","New Channels","New Backups","Review"]
        for relative in (
            "scripts/audit_playlist.py",
            "scripts/protect_main_playlist.py",
            "scripts/renumber_active_channels.py",
        ):
            with self.subTest(script=relative):
                source = (ROOT / relative).read_text(encoding="utf-8")
                start = source.index("CATEGORY_ORDER =")
                order_text = source[start:source.index("]", start)]
                positions = [order_text.index(f'"{group}"') for group in expected_groups]
                self.assertEqual(positions, sorted(positions))
        worker = (ROOT / "xtream-main" / "worker.js").read_text(encoding="utf-8")
        worker_start = worker.index("const CATEGORY_ORDER =")
        worker_order = worker[worker_start:worker.index("]", worker_start)]
        worker_positions = [worker_order.index(f'"{group}"') for group in expected_groups]
        self.assertEqual(worker_positions, sorted(worker_positions))
        playlist = (ROOT / "IPTV-Playlist.m3u").read_text(encoding="utf-8-sig")
        registry = next(line for line in playlist.splitlines() if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:"))
        self.assertEqual(json.loads(registry.split(":", 1)[1]), expected_groups)

    def test_all_primary_categories_use_owner_alphabetical_order(self):
        audit = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn("Every active primary category, including Bangladesh", audit)
        self.assertIn("tvg-chno values are independent metadata", audit)
        self.assertNotIn('if group == "Bangladesh":', audit)

    def test_review_queue_order_is_not_an_automatic_blocker(self):
        self.assertFalse(should_check_alphabetical_order("Backup"))
        self.assertFalse(should_check_alphabetical_order("Review"))
        self.assertFalse(should_check_alphabetical_order("New Channels"))
        self.assertFalse(should_check_alphabetical_order("New Backups"))
        self.assertFalse(should_check_alphabetical_order("Not Playing"))
        self.assertFalse(should_check_alphabetical_order(" backup "))
        self.assertTrue(should_check_alphabetical_order("Bangladesh"))
        self.assertTrue(should_check_alphabetical_order("Indian Music"))

    def test_public_epg_generation_is_owned_by_epg_refresh_workflow(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        # Playlist maintenance must not own or duplicate EPG generation.
        self.assertNotIn("EPG_ALLOW_UNVERIFIED_SOURCES", workflow)
        self.assertNotIn("M3U4U_XMLTV_URL", workflow)
        self.assertNotIn("python scripts/run_generate_epg.py", workflow)
        self.assertNotIn("python scripts/epg_coverage.py", workflow)
        self.assertNotIn("python scripts/fetch_iptv_org_epg.py", workflow)
        self.assertNotIn("git add -f epg/epg.xml", workflow)

        refresh = (ROOT / ".github" / "workflows" / "epg-refresh.yml").read_text(encoding="utf-8")
        # The dedicated EPG workflow owns the public guide and its source policy.
        self.assertNotIn("vars.EPG_REDISTRIBUTION_APPROVED == 'true'", refresh)
        self.assertNotIn("EPG_ALLOW_UNVERIFIED_SOURCES", refresh)
        self.assertIn("python scripts/validate_report_freshness.py --mode epg", refresh)
        self.assertIn("python scripts/run_generate_epg.py", refresh)
        self.assertIn("python scripts/epg_coverage.py", refresh)
        self.assertIn("python scripts/fetch_iptv_org_epg.py", refresh)
        self.assertIn("git add -f epg/epg.xml", refresh)
        self.assertIn("workflow_dispatch:", refresh)

    
    def test_audit_change_guard_uses_the_same_narrow_queue_preflight_policy(self):
        audit = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn(
            "from discover_bd_in_new_queues import purge_forbidden_existing_queue_rows",
            audit,
        )
        self.assertIn(
            "old_text, _ = purge_forbidden_existing_queue_rows(old_text)",
            audit,
        )

        # The exact invalid New Channels row removed by preflight is excluded
        # from the audit baseline; a valid New Channels row is still protected.
        source = "\n".join([
            "#EXTM3U",
            '#EXTINF:-1 tvg-id="VyasChannel.in" tvg-name="Vyas Channel" '
            'tvg-country="IN" tvg-content="Education" group-title="New Channels",Vyas Channel',
            "https://example.org/vyas.m3u8",
            '#EXTINF:-1 tvg-id="Channel24.bd" tvg-name="Channel 24" '
            'tvg-country="BD" group-title="New Channels",Channel 24',
            "https://example.org/channel24.m3u8",
        ]) + "\n"
        cleaned, removed = purge_forbidden_existing_queue_rows(source)
        self.assertEqual(removed, ["Vyas Channel"])
        _, cleaned_records = parse_protected_playlist(cleaned)
        baseline_entries = [(row[0], url_of(row)) for row in cleaned_records]

        # The preflighted baseline and its unchanged current playlist pass.
        self.assertEqual(
            count_unapproved_removed_url_occurrences(baseline_entries, baseline_entries),
            0,
        )
        # Removing a still-valid queue row remains a hard failure.
        channel24 = next(row for row in baseline_entries if row[1].endswith("/channel24.m3u8"))
        remaining = [row for row in baseline_entries if row is not channel24]
        self.assertEqual(
            count_unapproved_removed_url_occurrences(baseline_entries, remaining),
            1,
        )

    def test_maintenance_normalizes_group_blocks_before_owner_protection_snapshot(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        attempt = workflow.split("for attempt in 1 2 3 4 5", 1)[1]
        normalizer = "python scripts/iptv_group_order.py --normalize"
        cleanup = "python scripts/cleanup_discovery_queues.py IPTV-Playlist.m3u"
        protection_snapshot = "python scripts/protect_main_playlist.py snapshot IPTV-Playlist.m3u"
        self.assertIn(normalizer, attempt)
        self.assertIn(cleanup, attempt)
        self.assertLess(attempt.index(normalizer), attempt.index(cleanup))
        self.assertLess(attempt.index(cleanup), attempt.index(protection_snapshot))
        self.assertLess(attempt.index(cleanup), attempt.index("python scripts/maintenance_helpers.py snapshot-playlist"))


    def test_maintenance_writer_lock_is_job_scoped_not_workflow_scoped(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        header = workflow.split("\non:", 1)[0]
        self.assertNotIn("\nconcurrency:\n", header)
        maintain = workflow.split("\n  maintain:\n", 1)[1].split("\n  # Report/dashboard recovery", 1)[0]
        self.assertIn("group: iptv-playlist-main-writer-v5", maintain)
        self.assertIn("concurrency:", maintain)


    def test_owner_curated_main_playlist_has_no_automatic_migration_path(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        mutations = workflow[workflow.index("run_mutations() {"):workflow.index("\n          }", workflow.index("run_mutations() {"))]
        for retired in (
            "OWNER_MIGRATION_REQUESTED",
            "owner-requested-iptv-migration.json",
            "probe_owner_requested_main_queues.py",
            "migrate_owner_requested_main_queues.py",
        ):
            self.assertNotIn(retired, workflow)
        self.assertNotIn("python scripts/renumber_active_channels.py IPTV-Playlist.m3u", mutations)
        self.assertNotIn("python scripts/strip_queue_channel_numbers.py IPTV-Playlist.m3u", mutations)
        self.assertNotIn("python scripts/remove_exact_duplicate_backup_streams.py IPTV-Playlist.m3u", mutations)
        self.assertFalse((ROOT / "scripts" / "remove_exact_duplicate_backup_streams.py").exists())
        self.assertIn("python scripts/repair_logo_asset_technical_quality.py --fix", mutations)
        self.assertIn("python scripts/maintenance_helpers.py canonicalize-extinf", mutations)
        policy = (ROOT / "docs" / "PLAYLIST-AUTOMATION-POLICY.md").read_text(encoding="utf-8")
        self.assertIn("former one-time owner-requested migration authorization was revoked", policy)
        self.assertIn("row order, group assignments, channel numbers and stream URLs", policy)
        guard = (ROOT / "scripts" / "protect_main_playlist.py").read_text(encoding="utf-8")
        self.assertIn("new_order != old_order", guard)
        self.assertIn("Unapproved existing group change", guard)
        self.assertIn("Existing channel number changed", guard)
        self.assertNotIn("migration_mode", guard)
        self.assertIn("python scripts/protect_main_playlist.py snapshot IPTV-Playlist.m3u", workflow)
        self.assertGreaterEqual(workflow.count("python scripts/protect_main_playlist.py verify IPTV-Playlist.m3u"), 2)
        self.assertIn("python -m unittest discover -s tests -p 'test_main_playlist_protection.py'", workflow)


    def test_daily_writer_jobs_have_serialized_real_work_guards(self):
        expected = {
            "iptv-maintenance.yml": ("maintain", "Run maintenance", "iptv-maintenance-daily-guard-v1"),
            "playlist-logo-localization.yml": ("localize", "Localize and commit logos", "playlist-logo-localization-daily-guard-v1"),
            "international-stream-health.yml": ("check", "Probe all International streams and apply three-day policy", "international-stream-health-daily-guard-v1"),
        }
        for filename, (job, step, group) in expected.items():
            source = (ROOT / ".github" / "workflows" / filename).read_text(encoding="utf-8")
            with self.subTest(workflow=filename):
                self.assertIn("  daily_guard:", source)
                self.assertIn(f"group: {group}", source)
                self.assertTrue(f"  {job}:\n    needs: daily_guard" in source or f"  {job}:\n    needs: [daily_guard, verify_upstream]" in source)
                self.assertIn("needs.daily_guard.outputs.should_run == 'true'", source)
                self.assertIn(step, source)

    def test_iptv_maintenance_only_quarantines_legacy_international_queues(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        command = "python scripts/reorganize_international_playlist.py --country-groups-only"
        self.assertIn(command, workflow)
        self.assertNotIn("python scripts/reorganize_international_playlist.py\n", workflow)
        mutations = workflow[workflow.index("run_mutations() {"):workflow.index("\n          }", workflow.index("run_mutations() {"))]
        self.assertLess(mutations.index(command), mutations.index("python scripts/validate_international_playlist.py --metadata-only"))


    def test_daily_pipeline_order_and_maintenance_ownership_are_consistent(self):
        root = ROOT / ".github" / "workflows"
        expected = {
            "new-channel-discovery.yml": "8 23 * * *",
            "international-channel-discovery.yml": "18 23 * * *",
            "playlist-logo-localization.yml": "28 23 * * *",
            "international-stream-health.yml": "39 23 * * *",
            "iptv-maintenance.yml": "48 23 * * *",
            "epg-refresh.yml": "8 0 * * *",
            "check-xtream.yml": "31 0 * * *",
        }
        for filename, cron in expected.items():
            source = (root / filename).read_text(encoding="utf-8")
            cron_line = next((line for line in source.splitlines() if "cron:" in line), "")
            observed = cron_line.split("'")[1] if "'" in cron_line else cron_line.split('"')[1]
            self.assertEqual(observed, cron, filename)
            fields = observed.split()
            utc_minute = int(fields[0]) + 60 * int(fields[1])
            dhaka_minute = (utc_minute + 360) % 1440
            self.assertGreaterEqual(dhaka_minute, 5 * 60)
            self.assertLess(dhaka_minute, 7 * 60)
        maintenance = (root / "iptv-maintenance.yml").read_text(encoding="utf-8")
        self.assertNotIn("workflow_run:", maintenance.split("permissions:", 1)[0])
        self.assertEqual(maintenance.count("python scripts/backfill_cross_playlist_metadata.py"), 1)
        self.assertLess(
            maintenance.index("python scripts/iptv_metadata_backfill.py"),
            maintenance.index("python scripts/backfill_cross_playlist_metadata.py"),
        )
        self.assertLess(
            maintenance.index("python scripts/iptv_metadata_backfill.py"),
            maintenance.index("python scripts/repair_logo_asset_technical_quality.py"),
        )
        self.assertLess(maintenance.index("python scripts/backfill_cross_playlist_metadata.py"), maintenance.index("python scripts/validate_international_playlist.py"))
        self.assertLess(maintenance.index("python scripts/maintenance_helpers.py canonicalize-extinf"), maintenance.index("python scripts/validate_international_playlist.py"))
        epg = (root / "epg-refresh.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_run:", epg)
        self.assertIn('"IPTV Playlist Update"', epg)
        for redundant_source in (
            '"IPTV New Channel Discovery"',
            '"International Channel Discovery"',
            '"International Stream Health"',
            '"Playlist Logo Repair and Localization"',
        ):
            self.assertNotIn(redundant_source, epg)
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", epg)
        self.assertIn("github.event_name == 'workflow_run' && needs.verify_upstream.outputs.verified == 'true'", epg)
        self.assertIn("!startsWith(github.event.head_commit.message, '[master-audit]')", epg)
        self.assertIn("!startsWith(github.event.head_commit.message, 'Run IPTV playlist maintenance')", epg)

    def test_international_health_reconciles_country_threshold_after_stream_actions(self):
        workflow = (ROOT / ".github" / "workflows" / "international-stream-health.yml").read_text(encoding="utf-8")
        health = workflow.index("python scripts/international_stream_health.py")
        reorganize = workflow.index("python scripts/reorganize_international_playlist.py")
        validate = workflow.index("python scripts/validate_international_playlist.py")
        self.assertLess(health, reorganize)
        self.assertLess(reorganize, validate)
        self.assertIn("reports/international-playlist-audit.md", workflow)

    def test_audit_report_lists_each_active_logo_exception_with_group_and_reason(self):
        audit = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        self.assertIn('## Logo Exceptions Requiring Repair', audit)
        self.assertIn('for name, cid, group, issue, logo in logo_exceptions', audit)
        self.assertIn("{group or 'Uncategorized'} — {issue}", audit)
        self.assertIn("logo or '(missing logo reference)'", audit)

    def test_main_playlist_review_metadata_and_discovery_issues_are_warnings(self):
        gate = (ROOT / "scripts" / "pre_publish_gate.py").read_text(encoding="utf-8")
        self.assertIn("warnings=[]", gate)
        self.assertIn("if queue_errors: warnings.append", gate)
        self.assertNotIn("if queue_errors: issues.append", gate)
        for finding in (
            "orphan Backup entries awaiting owner review",
            "entries missing tvg-chno",
            "Backup/Review/discovery entries still numbered",
            "raw resolution/geoblock tags in channel names",
            "missing logos",
        ):
            self.assertIn(finding, gate)

        audit = (ROOT / "scripts" / "audit_playlist.py").read_text(encoding="utf-8")
        for legacy_blocker in (
            'if category_order_issues or alphabetical_order_issues: raise',
            'if backup_channel_numbers: raise',
            'if missing_primary_chno: raise',
            'if review_queue_country_issues: raise',
            'if logo_exceptions: raise',
        ):
            self.assertNotIn(legacy_blocker, audit)
        self.assertIn("preserving owner order", audit)
        self.assertIn("manual review", audit)

    def test_maintenance_does_not_rewrite_existing_queue_channel_numbers(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        mutations = workflow[workflow.index("run_mutations() {"):workflow.index("\n          }", workflow.index("run_mutations() {"))]
        self.assertNotIn("python scripts/strip_queue_channel_numbers.py IPTV-Playlist.m3u", mutations)
        self.assertNotIn("python scripts/renumber_active_channels.py IPTV-Playlist.m3u", mutations)

    def test_blocked_maintenance_dashboard_recovery_is_artifact_only(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        recovery = workflow[workflow.index("Publish fresh dashboard diagnostics after blocked maintenance"): ]
        self.assertIn("python scripts/refresh_dashboard_diagnostics.py", recovery)
        self.assertIn("actions/upload-artifact", recovery)
        self.assertNotIn("git push origin HEAD:main", recovery)
        self.assertNotIn("git add reports/ assets/dashboard.svg", recovery)
        self.assertNotIn("git add IPTV-Playlist.m3u International-Playlist.m3u", recovery)
        recovery_script = (ROOT / "scripts" / "refresh_dashboard_diagnostics.py").read_text(encoding="utf-8")
        self.assertNotIn('run_script("scripts/iptv_metadata_backfill.py")', recovery_script)
        self.assertNotIn('run_script("scripts/backfill_cross_playlist_metadata.py")', recovery_script)

    def test_xtream_health_check_uses_commit_pinned_playlist_snapshot(self):
        source = (ROOT / ".github" / "workflows" / "check-xtream.yml").read_text(encoding="utf-8")
        self.assertIn("SOURCE_COMMIT: ${{ github.sha }}", source)
        self.assertIn(
            'url = f"https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/{SOURCE_COMMIT}/IPTV-Playlist.m3u"',
            source,
        )
        self.assertIn('"Cache-Control": "no-cache, no-store"', source)
        self.assertIn('if not re.fullmatch(r"[0-9a-fA-F]{40}", SOURCE_COMMIT):', source)
        self.assertNotIn(
            "raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u",
            source,
        )


    def test_maintenance_pushes_obey_daily_guard_instead_of_commit_message_marker(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        maintain = workflow.split("\n  maintain:\n", 1)[1].split("\n  # Report/dashboard recovery", 1)[0]
        condition = next(line.strip() for line in maintain.splitlines() if line.strip().startswith("if:"))
        self.assertIn("needs.daily_guard.outputs.should_run == 'true'", condition)
        self.assertNotIn("github.event_name == 'push' && startsWith", condition)
        self.assertIn("github.actor == 'github-actions[bot]'", condition)
        self.assertIn("startsWith(github.event.head_commit.message, 'Run IPTV playlist maintenance')", condition)

    def test_maintenance_retries_concurrent_main_pushes_safely(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        run = workflow[workflow.index("- name: Run maintenance"):workflow.index("- name: Publish fresh dashboard diagnostics")]
        self.assertIn("for attempt in 1 2 3 4 5; do", run)
        self.assertIn("git fetch origin main", run)
        self.assertIn("git reset --hard origin/main", run)
        self.assertIn("sleep 5", run)


    def test_maintenance_does_not_move_existing_credential_rows(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        mutation_block = workflow.split("run_mutations() {", 1)[1].split("\n          }", 1)[0]
        self.assertNotIn("quarantine_credential_streams.py", mutation_block)
        self.assertIn("scripts/stream_risk_review.py", workflow)
        self.assertIn("scripts/audit_playlist.py", workflow)


if __name__ == "__main__":
    unittest.main()
