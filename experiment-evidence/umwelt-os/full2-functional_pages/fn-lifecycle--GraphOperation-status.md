# Lifecycle: Graph Rebuild Operation (status)

## Purpose and Scope

This page lists the states of Graph Rebuild Operation and the changes between them. [temporal/models.py:171-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L171-L220)

## States

- blocked [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)
- failed [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)
- pending (initial) [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509) [temporal/models.py:171-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L171-L220)
- running [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)
- succeeded [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

## Changes of State

A Graph Rebuild Operation can move from any state to failed. [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) It can move from any state to running. [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) It can move from any state to succeeded. [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) A blocked operation can move to pending. [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-GEN-3407
    ANY --> running : BR-GEN-3408
    ANY --> succeeded : BR-GEN-3409
    blocked --> pending : BR-GEN-3410
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3407 | `any -> failed` [_worker/admission.py:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L439-L439) |
| BR-GEN-3408 | `any -> running` [_worker/admission.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L464-L464) |
| BR-GEN-3409 | `any -> succeeded` [_worker/admission.py:433-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L433-L433) |
| BR-GEN-3410 | `blocked -> pending` [_worker/recover.py:509-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L509-L509) |
