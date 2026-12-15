# Design

## Context

The approved [KAN-1 design](../../../designs/KAN-1.md) defines the implementation approach. The CLI currently reads `data/devices.json`; `data/alarms.json` is present but unused. Both files are synthetic snapshots.

## Goals / Non-Goals

**Goals:** A deterministic active-alarm query and CLI view that meet both Jira acceptance criteria without changing `list-devices`.

**Non-Goals:** Live telemetry, a web UI, Jira access from the demo application, or changes to the fixture schema.

## Decisions

- Put the query in `iot_demo/alarms.py` and keep CLI argument parsing and printing in `iot_demo/__main__.py`. This makes resolution behavior testable with in-memory snapshots rather than only subprocess output.
- Join by `device_id`, display one row per active alarm, and sort by `(started_at, id)` as required by the approved design. Preserve the full timestamp string from the fixture.
- Treat `resolved_at is None` as active. A non-null value means resolved. Reject malformed or unknown device references with a clear error, surfaced as a nonzero CLI exit.
- Use standard-library JSON and Python only. The existing inventory command remains a separate path.

## Risks / Trade-offs

- Snapshot data may be malformed -> validate the fields needed by active alarms and report a data error rather than silently omitting a row.
- Timestamps are stored as ISO 8601 UTC strings -> parse timezone-aware timestamps before sorting and reject malformed values, so the output remains chronological if offsets appear later.
- No live data source exists -> tests mutate synthetic in-memory alarm records to prove resolution behavior.
