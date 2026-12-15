"""Minimal device inventory CLI."""

import argparse
import json
import sys
from pathlib import Path

from iot_demo.alarms import AlarmDataError, active_alarms


DATA = Path(__file__).resolve().parents[1] / "data" / "devices.json"
ALARMS = DATA.with_name("alarms.json")


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthetic IoT device inventory")
    parser.add_argument("command", choices=["list-devices", "active-alarms"])
    args = parser.parse_args()
    if args.command == "list-devices":
        devices = json.loads(DATA.read_text(encoding="utf-8"))
        for device in devices:
            print(f"{device['id']}  {device['name']}")
        return 0
    try:
        devices = json.loads(DATA.read_text(encoding="utf-8"))
        alarms = json.loads(ALARMS.read_text(encoding="utf-8"))
        rows = active_alarms(devices, alarms)
    except (OSError, json.JSONDecodeError, AlarmDataError) as error:
        print(f"Data error: {error}", file=sys.stderr)
        return 2
    for row in rows:
        print(f"{row['alarm_id']}  {row['device_name']}  {row['type']}  {row['severity']}  {row['started_at']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
