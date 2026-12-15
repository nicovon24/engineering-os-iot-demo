"""Queries over the fictional IoT alarm snapshot."""

from datetime import datetime


class AlarmDataError(ValueError):
    """The alarm snapshot cannot be displayed reliably."""


def active_alarms(devices: list[dict], alarms: list[dict]) -> list[dict]:
    """Return one display row per unresolved alarm, in chronological order."""
    device_names = {}
    for device in devices:
        if not isinstance(device, dict) or not isinstance(device.get("id"), str) or not isinstance(device.get("name"), str):
            raise AlarmDataError("device is missing id or name")
        device_names[device["id"]] = device["name"]

    ordered = []
    for alarm in alarms:
        if not isinstance(alarm, dict) or "resolved_at" not in alarm:
            raise AlarmDataError("alarm is missing resolved_at")
        if alarm["resolved_at"] is not None:
            continue
        for field in ("id", "device_id", "type", "severity", "started_at"):
            if not isinstance(alarm.get(field), str) or not alarm[field].strip():
                raise AlarmDataError(f"active alarm is missing {field}")
        if alarm["device_id"] not in device_names:
            raise AlarmDataError(f"active alarm {alarm['id']} references unknown device {alarm['device_id']}")
        try:
            started = datetime.fromisoformat(alarm["started_at"].replace("Z", "+00:00"))
            if started.tzinfo is None:
                raise ValueError("timezone required")
        except ValueError:
            raise AlarmDataError(f"active alarm {alarm['id']} has invalid started_at") from None
        ordered.append((started, alarm["id"], {
            "alarm_id": alarm["id"],
            "device_name": device_names[alarm["device_id"]],
            "type": alarm["type"],
            "severity": alarm["severity"],
            "started_at": alarm["started_at"],
        }))
    ordered.sort(key=lambda item: (item[0], item[1]))
    return [row for _, _, row in ordered]
