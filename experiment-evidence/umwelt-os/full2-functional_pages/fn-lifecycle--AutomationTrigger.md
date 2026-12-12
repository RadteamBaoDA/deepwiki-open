# Lifecycle: Automation Trigger

## Purpose and Scope

This page lists the states of Automation Trigger and the changes between them. [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)

## States

- pending (initial) [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)
- processed [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156)

## Changes of State

An Automation Trigger can move from any state to processed. [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) A more specific case applies when the trigger is pending: it moves from pending to processed. [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) Taken together, pending triggers reach processed through the direct pending-to-processed change, and every other state also has a path to processed. [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> processed : BR-REP-307
    pending --> processed : BR-REP-308
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-307 | `any -> processed` [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) |
| BR-REP-308 | `pending -> processed` [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) |
