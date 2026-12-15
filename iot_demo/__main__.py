"""Minimal device inventory CLI."""

import argparse
import json
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data" / "devices.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic IoT device inventory")
    parser.add_argument("command", choices=["list-devices", "show-device"])
    parser.add_argument("device_id", nargs="?")
    args = parser.parse_args()
    if args.command == "list-devices" and args.device_id is not None:
        parser.error("list-devices does not accept a device ID")
    if args.command == "show-device" and args.device_id is None:
        parser.error("show-device requires a device ID")

    devices = json.loads(DATA.read_text(encoding="utf-8"))
    if args.command == "list-devices":
        for device in devices:
            print(f"{device['id']}  {device['name']}")
        return

    for device in devices:
        if device["id"] == args.device_id:
            print(f"{device['id']}  {device['name']}")
            return
    parser.exit(1, f"Device not found: {args.device_id}\n")


if __name__ == "__main__":
    main()
