"""Regression tests for baseline-aware International country thresholds."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import discover_international_channels as discovery


def block(name, group="International", code="IT"):
    return [
        f'#EXTINF:-1 tvg-id="{name}.{code.lower()}" tvg-name="{name}" tvg-country="{code}" tvg-content="Movies" group-title="{group}",{name}',
        f"https://example.org/{name.lower().replace(' ', '-')}.m3u8",
    ]


class InternationalThresholdBaselineTests(unittest.TestCase):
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
