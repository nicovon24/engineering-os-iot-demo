# Design

## Context

The approved [KAN-2 design](../../../designs/KAN-2.md) defines the CLI behavior and verification gate. The baseline CLI reads `data/devices.json` directly and supports only `list-devices`; KAN-1 remains an independent open PR.

## Goals / Non-Goals

**Goals:** Add a deterministic lookup that uses the same inventory data and row format as the existing list command.

**Non-Goals:** Alarm behavior, network access, new storage, or changes to the existing list output.

## Decisions

- Extend the existing CLI in `iot_demo/__main__.py` rather than adding a separate entry point. This keeps the demo's command surface and data source in one place.
- Match the supplied ID exactly and print the matching row in the existing `ID  name` format. Partial matching would make the result ambiguous as the inventory grows.
- Report an unknown ID on stderr with a nonzero exit status. A blank successful result could be mistaken for an empty response.
- Use the Python standard library and the existing JSON fixture. The dataset is small and synthetic, so an index or service would add complexity without improving the demo.

## Risks / Trade-offs

- The fixture is static rather than live telemetry → test the CLI contract using the checked-in synthetic data and keep dynamic data out of scope.
- New CLI parsing could change `list-devices` → preserve its output and assert the baseline rows in a regression test.
