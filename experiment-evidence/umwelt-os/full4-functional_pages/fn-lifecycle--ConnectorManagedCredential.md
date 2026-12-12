# Lifecycle: Connector-Managed Credential

## Purpose and Scope

This page lists the states of Connector-Managed Credential and the changes between them. [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136)

## States

- delete_pending
- dispatching
- queued (initial) [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136) [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Changes of State

Connector-Managed Credential records can move from any state into delete pending, so a credential can be marked for deletion regardless of its current state. The records do not describe any other state changes for this credential, so no other transitions can be stated from them. [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) Separately, the records describe a transition from dispatching to queued, but they do not name the entity it applies to, so it cannot be confirmed as a Connector-Managed Credential change. [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Rules That Depend on the State

- BR-GEN-1481: Rejected with "conflict" (condition: envelope does not match original operation, state, operation id, generation, revision, credential type, or target) [provisioning/_retained.py:317-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L317-L333)
- BR-GEN-2982: Rejected with "conflict" when the original operation's state is neither 'dispatched' nor 'unknown' [provisioning/_retained.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L281-L282)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> delete_pending : BR-GEN-4095
    dispatching --> queued : BR-GEN-4096
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4095 | `any -> delete_pending` [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) |
| BR-GEN-4096 | `dispatching -> queued` [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985) |
