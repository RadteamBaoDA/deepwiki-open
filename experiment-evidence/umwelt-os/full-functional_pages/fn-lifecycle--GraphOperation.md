# Lifecycle: GraphOperation

## Purpose and Scope

This page describes the stages of a graph operation and the transitions between them. [temporal/models.py:171-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L171-L220)

## States

### blocked

A graph operation in the blocked state cannot move forward at present. The only recorded change from this state is to pending, so a blocked operation is expected to return to pending and no other next state is recorded. The available records do not explain what causes an operation to become blocked or how long it stays in that state. [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

### failed

A graph operation can move from any of its states to the failed state. The available record does not describe the other states, the conditions that trigger the move to failed, or what happens after an operation fails. [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439)

### pending

A graph operation's state changes from blocked to pending. The provided records do not describe any other states for this operation. [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

### running

A graph operation's state changes from any earlier state to running. [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464)

### succeeded

A graph operation can move from any of its earlier states to succeeded. This is the only state change the records describe for it. [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-GEN-3445
    ANY --> running : BR-GEN-3446
    ANY --> succeeded : BR-GEN-3447
    blocked --> pending : BR-GEN-3448
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3445 | `any -> failed` [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) |
| BR-GEN-3446 | `any -> running` [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) |
| BR-GEN-3447 | `any -> succeeded` [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) |
| BR-GEN-3448 | `blocked -> pending` [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509) |
