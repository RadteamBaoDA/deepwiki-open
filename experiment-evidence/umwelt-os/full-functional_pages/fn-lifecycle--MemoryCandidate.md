# Lifecycle: Memory Candidate

## Purpose and Scope

This page lists the states of Memory Candidate and the changes between them. [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)

## States

### accepted

A Memory Candidate can move from any of its states to accepted. The available records describe no other states or transitions for a Memory Candidate. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951)

### expired

Memory Candidate can move from any of its current states to expired. Because the rule applies to every state, no prior state prevents the move to expired. The available records describe only this rule, so other states and transitions are not covered here. [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536)

### pending

A Memory Candidate can move to the pending state from any of its current states. This transition applies regardless of where the candidate stands when the change occurs. The available records describe only this transition, so no other state changes are covered here. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951)

### superseded

A Memory Candidate can move from any of its current states to superseded. Superseded is the only state change recorded for Memory Candidate, and it applies regardless of the state the candidate is in before the change. The available record does not list the other states a Memory Candidate can hold, so this summary covers only the transition to superseded. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> accepted : BR-CONV-61
    ANY --> expired : BR-CONV-62
    ANY --> pending : BR-CONV-63
    ANY --> superseded : BR-CONV-64
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONV-61 | `any -> accepted` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-CONV-62 | `any -> expired` [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) |
| BR-CONV-63 | `any -> pending` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-CONV-64 | `any -> superseded` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
