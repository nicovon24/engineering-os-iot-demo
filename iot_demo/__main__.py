"""Minimal device inventory CLI."""

import argparse
import json
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data" / "devices.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic IoT device inventory")
    parser.add_argument("command", choices=["list-devices"])
    args = parser.parse_args()
    if args.command == "list-devices":
        devices = json.loads(DATA.read_text(encoding="utf-8"))
        for device in devices:
            print(f"{device['id']}  {device['name']}")


if __name__ == "__main__":
    main()
