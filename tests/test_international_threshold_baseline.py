"""Regression tests for baseline-aware International country thresholds."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import discover_international_channels as discovery
import validate_international_playlist as validator


def block(name, group="International", code="IT"):
    return [
        f'#EXTINF:-1 tvg-id="{name}.{code.lower()}" tvg-name="{name}" tvg-country="{code}" tvg-content="Movies" group-title="{group}",{name}',
        f"https://example.org/{name.lower().replace(' ', '-')}.m3u8",
    ]


class InternationalThresholdBaselineTests(unittest.TestCase):
    def setUp(self):
        # The temporary validator fixtures below intentionally contain only
        # International rows; isolate them from the repository's live Master.
        self._master_fixture_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._master_fixture_dir.cleanup)
        self._master_fixture = Path(self._master_fixture_dir.name) / "IPTV-Playlist.m3u"
        self._master_fixture.write_text("#EXTM3U\\n", encoding="utf-8")
        self._master_playlist_patch = patch.object(
            validator, "MASTER_PLAYLIST", self._master_fixture
        )
        self._master_playlist_patch.start()
        self.addCleanup(self._master_playlist_patch.stop)

    def test_unchanged_legacy_threshold_violation_does_not_block_discovery(self):
        baseline = [block(f"Italy Movie {i}", "International") for i in range(1, 6)]
        baseline += [block(f"Italy Movie {i}", "Italy") for i in range(6, 26)]
        self.assertTrue(discovery.country_group_threshold_issues(baseline))
        self.assertEqual(discovery.country_group_threshold_issues(baseline, baseline), [])

    def test_new_generic_international_identity_worsens_threshold_violation(self):
        baseline = [block("Legacy Italy Generic", "International")]
        baseline += [block(f"Italy Movie {i}", "Italy") for i in range(1, 5)]
        current = baseline + [block("New Italy Movie", "International")]
        issues = discovery.country_group_threshold_issues(current, baseline)
        self.assertEqual(len(issues), 1)
        self.assertIn("International still contains 2 channel name(s) from 'Italy'", issues[0])

    def test_new_country_threshold_violation_is_still_blocked(self):
        baseline = [block(f"Italy Movie {i}", "Italy") for i in range(1, 4)]
        current = baseline + [
            block("Italy Movie 4", "Italy"),
            block("Italy Movie 5", "Italy"),
            block("Italy Generic", "International"),
        ]
        issues = discovery.country_group_threshold_issues(current, baseline)
        self.assertEqual(len(issues), 1)
        self.assertIn("International still contains 1 channel name(s) from 'Italy'", issues[0])

    def _validator_fixture(self, generic_count):
        registry = validator.group_order_policy.load_order()
        rows = []
        # Five Paraguay primary identities are represented overall; four are
        # in the generic International group in the known legacy baseline.
        for index in range(1, 1 + generic_count):
            name = f"Paraguay Movie {index}"
            rows.extend([
                f'#EXTINF:-1 tvg-id="paraguay{index}.py" tvg-name="{name}" tvg-country="PY" tvg-content="Movies" group-title="International",{name}',
                f"https://example.org/paraguay-{index}.m3u8",
            ])
        name = f"Paraguay Movie {generic_count + 1}"
        rows.extend([
            f'#EXTINF:-1 tvg-id="paraguay{generic_count + 1}.py" tvg-name="{name}" tvg-country="PY" tvg-content="Movies" group-title="Paraguay",{name}',
            f"https://example.org/paraguay-{generic_count + 1}.m3u8",
        ])
        content = "\n".join([
            "#EXTM3U",
            *validator.expected_attribution(),
            "#PLAYLIST-STUDIO-CATEGORIES:" + json.dumps(registry, ensure_ascii=False),
            *rows,
            "",
        ])
        return content

    def test_validator_allows_unchanged_legacy_threshold_issue_with_threshold_baseline(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "International-Playlist.pre-health.m3u"
            logos = root / "logos"
            logos.mkdir()
            content = self._validator_fixture(4)
            playlist.write_text(content, encoding="utf-8")
            baseline.write_text(content, encoding="utf-8")
            with patch.object(validator, "PLAYLIST", playlist), patch.object(validator, "LOGOS", logos):
                validator.main(["--threshold-baseline", str(baseline)])

    def test_validator_still_blocks_a_worsened_threshold_issue(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            playlist = root / "International-Playlist.m3u"
            baseline = root / "International-Playlist.pre-health.m3u"
            logos = root / "logos"
            logos.mkdir()
            baseline.write_text(self._validator_fixture(4), encoding="utf-8")
            playlist.write_text(self._validator_fixture(5), encoding="utf-8")
            with patch.object(validator, "PLAYLIST", playlist), patch.object(validator, "LOGOS", logos):
                with self.assertRaisesRegex(SystemExit, "Country-group threshold policy failed"):
                    validator.main(["--threshold-baseline", str(baseline)])
