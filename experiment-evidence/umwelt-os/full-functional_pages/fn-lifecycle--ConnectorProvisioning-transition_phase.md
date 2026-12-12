# Lifecycle: Connector Setup Job

## Purpose and Scope

This page lists the states of Connector Setup Job and the changes between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

### activating_new

The Connector Setup Job can move into the Activating New state from any of its other states. Because the move is allowed from any state, a setup job does not need to reach a particular stage before it enters Activating New. The available records do not describe what happens during Activating New, what follows it, or how long it lasts, so this summary does not cover those details. [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221)

### deactivating_old

The Connector Setup Job can move into the Deactivating Old state from any other state. Because this move is allowed from every state, a setup job does not need to reach a particular stage before it can enter Deactivating Old. The available records do not describe what happens during Deactivating Old or how a job leaves it. [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218)

### draining

The Connector Setup Job can move into the draining state from any of its current states. They do not explain what draining involves, how long it lasts, or which state, if any, follows it. [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169)

### idle

Connector Setup Job can move to the idle state from any other state. This means idle is reachable at any point in the job's lifecycle, and no earlier state is required before it. For business purposes, idle should be read as a general reset point rather than the final step of a fixed sequence until more detail is documented. [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330)

### reconciliation_required

The Connector Setup Job can move from any of its current states into reconciliation required. Because the change applies from any state, no particular prior state is needed before a job enters reconciliation required. The available records describe only this transition and do not list the Connector Setup Job's other states. [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> activating_new : BR-GEN-3397
    ANY --> deactivating_old : BR-GEN-3398
    ANY --> draining : BR-GEN-3399
    ANY --> idle : BR-GEN-3400
    ANY --> reconciliation_required : BR-GEN-3401
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3397 | `any -> activating_new` [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) |
| BR-GEN-3398 | `any -> deactivating_old` [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) |
| BR-GEN-3399 | `any -> draining` [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) |
| BR-GEN-3400 | `any -> idle` [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) |
| BR-GEN-3401 | `any -> reconciliation_required` [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251) |
