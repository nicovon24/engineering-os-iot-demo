# Design

## Context

This is a new demonstration repository. The planned IOT-101 ticket will add an active-alarm view, so the baseline must expose device data without already satisfying that ticket.

## Goals / Non-Goals

**Goals:** Reproducible local inventory behavior and synthetic alarm fixtures.

**Non-Goals:** A web UI, real telemetry, Jira integration, or active-alarm filtering.

## Decisions

- Use Python 3.11+ standard library and JSON files to keep the example portable and transparent.
- Keep alarm records in a separate file so a later ticket can add the active-alarm behavior and a meaningful diff.

## Risks / Trade-offs

- Static data does not model streaming telemetry → the future ticket can test alarm state transitions with updated fixture input before adding any real-time transport.
