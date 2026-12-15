import copy
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from iot_demo.alarms import AlarmDataError, active_alarms
from iot_demo.__main__ import main


ROOT = Path(__file__).resolve().parents[1]
DEVICES = [
    {"id": "device-001", "name": "Boiler room sensor"},
    {"id": "device-002", "name": "Cold storage sensor"},
]
ALARMS = [
    {"id": "alarm-001", "device_id": "device-001", "type": "high-temperature", "severity": "critical", "started_at": "2026-12-01T10:00:00Z", "resolved_at": None},
    {"id": "alarm-002", "device_id": "device-002", "type": "low-temperature", "severity": "warning", "started_at": "2026-12-01T10:05:00Z", "resolved_at": "2026-12-01T10:15:00Z"},
]


class ActiveAlarmQueryTests(unittest.TestCase):
    def test_active_alarm_has_device_context_and_resolved_alarm_is_absent(self):
        rows = active_alarms(DEVICES, ALARMS)
        self.assertEqual(rows, [{
            "alarm_id": "alarm-001",
            "device_name": "Boiler room sensor",
            "type": "high-temperature",
            "severity": "critical",
            "started_at": "2026-12-01T10:00:00Z",
        }])

    def test_resolution_removes_only_that_alarm(self):
        alarms = copy.deepcopy(ALARMS)
        alarms.append({"id": "alarm-003", "device_id": "device-001", "type": "low-pressure", "severity": "warning", "started_at": "2026-12-01T10:02:00Z", "resolved_at": None})
        self.assertEqual([row["alarm_id"] for row in active_alarms(DEVICES, alarms)], ["alarm-001", "alarm-003"])
        alarms[0]["resolved_at"] = "2026-12-01T10:10:00Z"
        self.assertEqual([row["alarm_id"] for row in active_alarms(DEVICES, alarms)], ["alarm-003"])
        alarms[2]["resolved_at"] = "2026-12-01T10:12:00Z"
        self.assertEqual(active_alarms(DEVICES, alarms), [])

    def test_rows_sort_by_start_time_then_alarm_id(self):
        alarms = copy.deepcopy(ALARMS[:1])
        alarms.append({"id": "alarm-000", "device_id": "device-002", "type": "low-temperature", "severity": "warning", "started_at": "2026-12-01T11:00:00+01:00", "resolved_at": None})
        self.assertEqual([row["alarm_id"] for row in active_alarms(DEVICES, alarms)], ["alarm-000", "alarm-001"])

    def test_unknown_device_and_missing_active_field_fail_clearly(self):
        unknown = copy.deepcopy(ALARMS[:1])
        unknown[0]["device_id"] = "missing-device"
        with self.assertRaisesRegex(AlarmDataError, "unknown device"):
            active_alarms(DEVICES, unknown)
        malformed = copy.deepcopy(ALARMS[:1])
        del malformed[0]["severity"]
        with self.assertRaisesRegex(AlarmDataError, "severity"):
            active_alarms(DEVICES, malformed)

    def test_invalid_start_time_fails_clearly(self):
        malformed = copy.deepcopy(ALARMS[:1])
        malformed[0]["started_at"] = "yesterday"
        with self.assertRaisesRegex(AlarmDataError, "started_at"):
            active_alarms(DEVICES, malformed)


class ActiveAlarmCommandTests(unittest.TestCase):
    def test_cli_lists_active_alarm_and_preserves_inventory(self):
        result = subprocess.run([sys.executable, "-m", "iot_demo", "active-alarms"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Boiler room sensor", result.stdout)
        self.assertIn("high-temperature", result.stdout)
        self.assertIn("critical", result.stdout)
        self.assertIn("2026-12-01T10:00:00Z", result.stdout)
        self.assertNotIn("Cold storage sensor", result.stdout)
        baseline = subprocess.run([sys.executable, "-m", "iot_demo", "list-devices"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(baseline.returncode, 0, baseline.stderr)
        fixture = json.loads((ROOT / "data/devices.json").read_text(encoding="utf-8"))
        for device in fixture:
            self.assertIn(f"{device['id']}  {device['name']}", baseline.stdout)

    def test_cli_exits_nonzero_for_unknown_device(self):
        with tempfile.TemporaryDirectory() as directory:
            alarm_path = Path(directory) / "alarms.json"
            invalid = copy.deepcopy(ALARMS[:1])
            invalid[0]["device_id"] = "missing-device"
            alarm_path.write_text(json.dumps(invalid), encoding="utf-8")
            stderr = io.StringIO()
            with patch("iot_demo.__main__.ALARMS", alarm_path), patch.object(sys, "argv", ["iot_demo", "active-alarms"]), contextlib.redirect_stderr(stderr):
                exit_code = main()
        self.assertEqual(exit_code, 2)
        self.assertIn("unknown device", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
