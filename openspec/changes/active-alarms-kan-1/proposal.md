# Proposal

## Why

The approved [KAN-1 design](../../../designs/KAN-1.md) calls for an operator-visible list of active alarms in the fictional IoT demo. The baseline only lists devices, so the ticket's outcome cannot yet be observed.

## What Changes

- Add an `active-alarms` CLI command that displays active alarms with device name, type, severity, and start time.
- Exclude resolved alarms while retaining other active alarms on the same device.
- Report malformed alarm data and unknown device references clearly.
- Preserve `list-devices` behavior and use synthetic offline data only.

## Capabilities

### New Capabilities

- `active-alarms`: Query and display active device alarms from the demo's synthetic snapshot.

### Modified Capabilities

None.

## Impact

`iot_demo/__main__.py`, a new alarm query module, focused tests, and README usage. No external services or dependencies are added. Apply is authorized by Jira comment `10001` for design commit `539da9aa6ff1a9addfaeabd0314fef7c3194c795`.
