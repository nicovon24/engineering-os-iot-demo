# Design: KAN-2 — Look up a device by ID

**Status:** Ready for human review. Approval must name this file's exact commit.
**Ticket:** [KAN-2](https://nicovon24.atlassian.net/browse/KAN-2), in the NicoTest project. Its outcome and three acceptance criteria were read from Jira on 2026-12-15.

## Expected outcome

An operator can look up a device in the fictional IoT inventory by ID and see its ID and name from the command line.

## Acceptance criteria

1. `python -m iot_demo show-device device-001` displays `device-001` and `Boiler room sensor`.
2. Looking up an unknown ID exits with a nonzero status and a clear error that names the requested ID.
3. `python -m iot_demo list-devices` retains its current output.

## Scope and implementation

- Add `show-device <id>` to the existing CLI in `iot_demo/__main__.py` and read the existing `data/devices.json` inventory.
- Print the matching device with the same `ID  name` row format as `list-devices`. Match IDs exactly; do not infer a device from a partial ID or name.
- If there is no matching ID, write an error including that ID to stderr and exit with a nonzero code.
- Keep `list-devices` behavior and output unchanged. This ticket is independent of the open KAN-1 alarm PR and starts from `main`.
- Record the behavior in a small OpenSpec delta on the implementation branch before changing code.

## Constraints

- Use only local synthetic data, with no external services, private data, or new dependencies.
- Do not merge KAN-1 or change its alarm behavior as part of this ticket.

## Risks and trade-offs

- An exact ID match avoids surprising results when names or ID prefixes overlap. The caller must provide the full ID.
- The static inventory is sufficient for the demo; the lookup reads the same file as `list-devices` so the two commands cannot drift to separate fixture copies.
- The CLI should make an unknown ID visibly different from a successful lookup. Tests will assert both the exit status and stderr message.

## Verification plan

- Add a CLI test for a known ID that checks its ID and name, and one for an unknown ID that checks nonzero exit status and the named error.
- Run the existing `list-devices` test and compare its output with the prechange baseline.
- Run `python -m unittest discover -s tests -v`, `python -m iot_demo show-device device-001`, `python -m iot_demo show-device device-missing`, `python -m iot_demo list-devices`, `openspec validate <active-change> --strict`, and `git diff --check`.
- Review the implementation diff against all three Jira criteria and this design before opening a PR.

## Approval gate

This design commit does **not** authorize implementation by itself. The workflow must find an exact approval comment from Nicolás's Jira account for the current remote `design/KAN-2` commit and record its comment ID. Any later design change needs a new approval. A human reviews and merges the implementation PR.
