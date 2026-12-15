# Engineering OS IoT demo

A fictional, offline IoT application used as the target of [`workflow-nicovon24`](https://github.com/nicovon24/workflow-nicovon24). All devices and alarms are synthetic.

## Baseline

Requires Python 3.11+. From the repository root:

```sh
python -m iot_demo list-devices
python -m unittest discover -s tests -v
openspec validate seed-iot-demo --strict
```

The baseline lists devices. Ticket `KAN-1` adds an active-alarm view using the synthetic snapshot in `data/alarms.json`.

## Active alarms

```sh
python -m iot_demo active-alarms
```

The command prints one row per unresolved alarm with alarm ID, device name, alarm type, severity, and start time. Resolved alarms are omitted. Inconsistent active alarm data produces a nonzero exit and a clear error.

Design revisions for a ticket live on a `design/<ticket-key>` branch under `designs/`. A Jira comment from the authorized account must approve the exact commit before the workflow can apply code changes. No real Jira integration or approval is claimed by this repository alone.
