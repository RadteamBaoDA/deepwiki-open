# Lifecycle: Graph Rebuild Task (status)

## Purpose and Scope

This page lists the states of Graph Rebuild Task and the changes between them. [temporal/models.py:171-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L171-L220)

## States

- blocked
- failed
- pending (initial) [temporal/models.py:171-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L171-L220)
- running
- succeeded [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

## Changes of State

Graph Rebuild Task can move from any state to failed, which marks the rebuild as unsuccessful. [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) It can also move from any state to running, which shows that the rebuild has started. [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) A blocked Graph Rebuild Task can move to pending. [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-GEN-4131
    ANY --> running : BR-GEN-4132
    ANY --> succeeded : BR-GEN-4133
    blocked --> pending : BR-GEN-4134
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4131 | `any -> failed` [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) |
| BR-GEN-4132 | `any -> running` [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) |
| BR-GEN-4133 | `any -> succeeded` [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) |
| BR-GEN-4134 | `blocked -> pending` [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509) |
