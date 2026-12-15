# Design: KAN-1 — Active alarms by device

**Status:** Ready for human review. Approval must name this file's exact commit.
**Ticket:** [KAN-1](https://nicovon24.atlassian.net/browse/KAN-1), in the NicoTest project. Its outcome and acceptance criteria were verified via Jira on 2026-12-14.

## Expected outcome

An operator can see which devices currently need attention and can tell when an alarm has resolved.

## Acceptance criteria

1. The active-alarm list shows each affected device with device name, alarm type, severity, and start time.
2. When an alarm resolves, its device no longer appears in the active-alarm list unless another active alarm remains.

## Scope and implementation

- Add an `active-alarms` CLI command to `iot_demo/__main__.py` so the behavior is visible without a web stack.
- Add a small query in `iot_demo/alarms.py` that joins `data/alarms.json` to `data/devices.json` by device ID and includes records whose `resolved_at` is null.
- Return one row per active alarm. A device with two active alarms appears twice; this preserves alarm type and severity without hiding either condition.
- Sort by start time, then alarm ID, for deterministic output. Handle an unknown device ID as an explicit data error rather than silently dropping the alarm.

## Constraints

- Keep all data synthetic and offline; do not add Jira credentials or customer identifiers.
- Preserve the existing `list-devices` command and its output.
- Keep dependencies in the Python standard library for this demo slice.

## Risks and trade-offs

- The fixture models a snapshot, not live telemetry. The test should update an alarm's `resolved_at` and rerun the query to prove the resolved state disappears.
- A single device can have multiple active alarms. Showing one row per alarm avoids losing information; the CLI should make repeated device names understandable.
- A malformed alarm record or unknown device should fail clearly, since silently omitting an alarm would give operators a false sense of safety.

## Verification plan

- Add tests for one active alarm, a resolved alarm, and a device with two alarms where one resolves.
- Run `python -m unittest discover -s tests -v` and `python -m iot_demo active-alarms`.
- Review the implementation diff against both acceptance criteria and confirm `list-devices` still passes.

## Approval gate

This design commit does **not** authorize `apply` by itself. The workflow must read Jira comments for `KAN-1` and find an approval written by Nicolás's exact Jira `accountId`, with the full commit URL for this revision. It must compare that SHA to the current head of `design/KAN-1`, refuse missing or stale approvals, and record the matching Jira comment ID. A later design edit creates a new commit and requires a new approval.

Before approving, review this design against the linked Jira ticket. The ticket specifies the same outcome and two acceptance criteria; this design adds the implementation choices and verification plan.
