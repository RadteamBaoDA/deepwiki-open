# Lifecycle: Automation Trigger

## Purpose and Scope

This page lists the states of Automation Trigger and the changes between them. [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)

## States

- pending (initial) [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)
- processed [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156)

## Changes of State

The Automation Trigger can move from any state to processed. [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) It can also move from pending to processed. [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) The records do not describe any other state changes for this trigger. [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> processed : BR-REP-335
    pending --> processed : BR-REP-336
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-335 | `any -> processed` [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) |
| BR-REP-336 | `pending -> processed` [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) |
