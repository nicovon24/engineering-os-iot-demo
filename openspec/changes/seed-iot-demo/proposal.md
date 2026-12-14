# Proposal

## Why

Engineering OS needs a separate, inspectable application to change during its ticket-to-PR demonstration. A tiny device inventory with synthetic alarms gives the future alarm ticket a real baseline.

## What Changes

- Add a command that lists synthetic IoT devices.
- Add synthetic alarm data for the later active-alarm ticket, without implementing that ticket yet.
- Document setup, checks, and the boundary between baseline behavior and the planned change.

## Capabilities

### New Capabilities

- `device-inventory`: Show the devices available to a fictional IoT operator.

### Modified Capabilities

None.

## Impact

Adds a small Python standard-library CLI, JSON fixtures, tests, and documentation. No real customer data, external service, or secret is used.
