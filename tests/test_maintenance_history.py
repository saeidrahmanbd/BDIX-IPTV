import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from record_maintenance_history import same_snapshot


class MaintenanceHistoryTests(unittest.TestCase):
    def test_identical_metrics_ignore_observation_timestamp(self):
        first = {"timestamp_utc": "2026-12-01T00:00:00+00:00", "entries": 100, "health_failures": 2}
        later = {"timestamp_utc": "2026-12-01T01:00:00+00:00", "entries": 100, "health_failures": 2}
        self.assertTrue(same_snapshot(first, later))

    def test_changed_metric_creates_distinct_snapshot(self):
        first = {"timestamp_utc": "2026-12-01T00:00:00+00:00", "entries": 100, "health_failures": 2}
        changed = {"timestamp_utc": "2026-12-01T01:00:00+00:00", "entries": 100, "health_failures": 3}
        self.assertFalse(same_snapshot(first, changed))


if __name__ == "__main__":
    unittest.main()
