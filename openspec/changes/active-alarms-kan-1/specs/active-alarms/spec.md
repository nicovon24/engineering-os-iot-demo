# Spec Delta

## Purpose

Allows an operator to inspect the active alarms in the fictional IoT snapshot and see which devices currently require attention.

## ADDED Requirements

### Requirement: Display active alarms with device context
The system SHALL provide an `active-alarms` command that displays one row for each active alarm with the device name, alarm type, severity, and start time. Rows SHALL be sorted by start time and then alarm ID.

#### Scenario: Active alarm is visible
- **WHEN** the snapshot contains an unresolved alarm for a known device
- **THEN** the command displays that alarm with its device name, type, severity, and start time

#### Scenario: Multiple active alarms on one device
- **WHEN** one device has two unresolved alarms
- **THEN** the command displays a distinct row for each alarm

### Requirement: Resolved alarms do not appear
The system SHALL exclude an alarm whose `resolved_at` value is set while retaining any other active alarms for the same device.

#### Scenario: Alarm resolves
- **WHEN** an alarm gains a resolution time and no other active alarm remains on its device
- **THEN** that device has no row in the active-alarm output

#### Scenario: Another alarm remains active
- **WHEN** one of two alarms on a device resolves
- **THEN** the other active alarm still appears

### Requirement: Reject inconsistent alarm data
The system SHALL fail clearly instead of silently dropping an active alarm that references an unknown device or lacks required fields.

#### Scenario: Unknown device reference
- **WHEN** an active alarm references a device absent from the device snapshot
- **THEN** the command exits unsuccessfully and identifies the data error

#### Scenario: Missing required alarm field
- **WHEN** an active alarm lacks a field needed for display
- **THEN** the command exits unsuccessfully and identifies the data error

### Requirement: Preserve device inventory
The existing `list-devices` command SHALL continue to display the same device IDs and names.

#### Scenario: Existing command
- **WHEN** an operator runs `list-devices`
- **THEN** all baseline devices and names are displayed as before
