# Spec Delta

## Purpose

Device lookup lets an operator retrieve one fictional IoT device from the local inventory by its stable ID and distinguish missing IDs from successful results.

## ADDED Requirements

### Requirement: Look up a device by exact ID
The application SHALL provide a command that accepts a device ID and displays the matching device's ID and readable name using the local synthetic inventory.

#### Scenario: Known device ID
- **WHEN** the operator runs `show-device device-001`
- **THEN** the command displays `device-001` and `Boiler room sensor`

#### Scenario: Unknown device ID
- **WHEN** the operator runs `show-device` with an ID absent from the inventory
- **THEN** the command exits with a nonzero status and an error that names the requested ID

### Requirement: Preserve inventory listing
The application SHALL preserve the existing `list-devices` output when device lookup is added.

#### Scenario: Operator lists devices after lookup is added
- **WHEN** the operator runs `list-devices`
- **THEN** every synthetic device ID and name is displayed in the existing output format
