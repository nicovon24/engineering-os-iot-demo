# Proposal

## Why

The demo lists devices but cannot answer a direct lookup by ID. KAN-2 adds that small operator flow while exercising the approved design and apply gate on a ticket independent of KAN-1.

## What Changes

- Add a CLI command to show the ID and name of one device from the synthetic inventory.
- Return a clear nonzero error when the requested ID does not exist.
- Preserve the current device-list output.

## Capabilities

### New Capabilities

- `device-lookup`: Exact-ID lookup of a synthetic device through the CLI, including unknown-ID behavior.

### Modified Capabilities

None.

## Impact

The CLI and focused tests change. The existing JSON fixture remains the source of device data. No new dependency or external service is needed.
