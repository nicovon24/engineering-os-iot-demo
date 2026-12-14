# Spec Delta

## Purpose

The device inventory lets an operator see the fictional devices in the demo while leaving alarm-focused behavior for a future ticket.

## ADDED Requirements

### Requirement: List demo devices
The application SHALL list every device in its synthetic inventory with a stable ID and readable name. It SHALL work without network access or credentials.

#### Scenario: Operator lists devices
- **WHEN** the operator runs the device-list command
- **THEN** every synthetic device ID and name is displayed
