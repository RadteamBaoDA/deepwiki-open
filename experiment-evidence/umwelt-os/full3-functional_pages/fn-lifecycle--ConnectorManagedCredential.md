# Lifecycle: Connector-Managed Credential

## Purpose and Scope

This page lists the states of Connector-Managed Credential and the changes between them. [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136)

## States

- delete_pending
- dispatching
- queued (initial) [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136) [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Changes of State

The connector-managed credential can move from any existing state into a deletion-pending state. [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) A separate change moves an item from dispatching to queued. The records do not say which entity this change applies to, so it cannot be confirmed as a change to the connector-managed credential. [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985) For now, the only confirmed credential state change is the move to deletion-pending. [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Rules That Depend on the State

- BR-GEN-1325: Rejected with "conflict" (condition: envelope does not match original operation, state, operation id, generation, revision, credential type, or target) [provisioning/_retained.py:317-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L317-L333)
- BR-GEN-2443: Rejected with "conflict" when the original operation state is not "dispatched" or "unknown" [provisioning/_retained.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L281-L282)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> delete_pending : BR-GEN-3371
    dispatching --> queued : BR-GEN-3372
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3371 | `any -> delete_pending` [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) |
| BR-GEN-3372 | `dispatching -> queued` [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985) |
