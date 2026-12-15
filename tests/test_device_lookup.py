"""CLI behavior for the approved KAN-2 device lookup."""

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "iot_demo", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


class DeviceLookupTests(unittest.TestCase):
    def test_show_known_device(self):
        result = run_cli("show-device", "device-001")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "device-001  Boiler room sensor\n")
        self.assertEqual(result.stderr, "")

    def test_show_unknown_or_partial_id(self):
        for device_id in ("device-missing", "device-00"):
            with self.subTest(device_id=device_id):
                result = run_cli("show-device", device_id)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertIn(device_id, result.stderr)

    def test_list_devices_output_is_unchanged(self):
        result = run_cli("list-devices")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "device-001  Boiler room sensor\n"
            "device-002  Cold storage sensor\n"
            "device-003  Roof gateway\n",
        )


if __name__ == "__main__":
    unittest.main()
