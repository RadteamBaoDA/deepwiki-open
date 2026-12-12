# Lifecycle: Automation trigger

## Purpose and Scope

This page lists the states of Automation trigger and the changes between them. [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)

## States

### pending

An automation trigger is in the pending state while it waits to be handled. When it is handled, its state changes from pending to processed. The records provided do not describe any other states or the conditions that cause this change. [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156)

### processed

The Automation trigger can move to the processed state from any other state. [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) When a trigger is pending, it moves to the processed state. [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> processed : BR-AUT-117
    pending --> processed : BR-AUT-118
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-117 | `any -> processed` [_execution/evidence.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/evidence.py#L415-L415) |
| BR-AUT-118 | `pending -> processed` [_execution/runs.py:130-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L130-L130) [_execution/runs.py:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L156-L156) |
