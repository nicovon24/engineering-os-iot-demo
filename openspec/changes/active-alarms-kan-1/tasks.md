# Tasks

## 1. Active-alarm query

- [x] 1.1 Add behavior tests for active, resolved, and two alarms on one device; verify they fail before the query and pass afterward.
- [x] 1.2 Implement the query with deterministic ordering and explicit data errors; verify focused tests cover unknown devices and malformed active alarms.

## 2. CLI and usage

- [x] 2.1 Add the `active-alarms` CLI path and a subprocess test; verify `list-devices` still prints the baseline inventory.
- [x] 2.2 Document the new command in README and verify the documented command runs with the synthetic fixture.

## 3. Integrated verification

- [x] 3.1 Run all tests, the active OpenSpec strict validation, and both CLI commands; review the diff against KAN-1 and the approved design.
