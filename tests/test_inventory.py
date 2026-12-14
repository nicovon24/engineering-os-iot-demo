import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class InventoryTests(unittest.TestCase):
    def test_fixture_data_is_synthetic_and_linked(self):
        devices = json.loads((ROOT / "data/devices.json").read_text(encoding="utf-8"))
        alarms = json.loads((ROOT / "data/alarms.json").read_text(encoding="utf-8"))
        device_ids = {device["id"] for device in devices}
        self.assertEqual(len(device_ids), 3)
        self.assertTrue(all(alarm["device_id"] in device_ids for alarm in alarms))

    def test_list_devices_displays_all_devices(self):
        result = subprocess.run(
            [sys.executable, "-m", "iot_demo", "list-devices"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for device_id, name in (
            ("device-001", "Boiler room sensor"),
            ("device-002", "Cold storage sensor"),
            ("device-003", "Roof gateway"),
        ):
            self.assertIn(device_id, result.stdout)
            self.assertIn(name, result.stdout)


if __name__ == "__main__":
    unittest.main()
