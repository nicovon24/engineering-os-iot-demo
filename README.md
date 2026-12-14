# Engineering OS IoT demo

A fictional, offline IoT application used as the target of [`workflow-nicovon24`](https://github.com/nicovon24/workflow-nicovon24). All devices and alarms are synthetic.

## Baseline

Requires Python 3.11+. From the repository root:

```sh
python -m iot_demo list-devices
python -m unittest discover -s tests -v
openspec validate seed-iot-demo --strict
```

The baseline lists devices. `data/alarms.json` contains an active and a resolved alarm, but the app does not yet show active alarms. Ticket `IOT-101` will add that behavior, making its implementation diff and tests inspectable.

Design revisions for a ticket live on a `design/<ticket-key>` branch under `designs/`. A Jira comment from the authorized account must approve the exact commit before the workflow can apply code changes. No real Jira integration or approval is claimed by this repository alone.
