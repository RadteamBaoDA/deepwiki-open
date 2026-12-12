# Lifecycle: Connector-Managed Credential

## Purpose and Scope

This page lists the states of Connector-Managed Credential and the changes between them. [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136)

## States

### delete_pending

The Connector-Managed Credential can move into the delete pending state from any other state. The change applies regardless of the credential's current state when deletion is requested. The available records do not describe any other states, conditions, or follow-up steps for this credential. [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913)

### dispatching

The Connector-Managed Credential state changes from dispatching to queued. The available records do not describe what triggers this change, how long the credential stays in either state, or any other states it may pass through. Readers should treat the move from dispatching to queued as the only transition documented here. [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

### queued

The Connector-Managed Credential changes state from dispatching to queued. The available records describe only this single transition, so no other states for this credential can be listed from them. [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> delete_pending : BR-GEN-3389
    dispatching --> queued : BR-GEN-3390
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3389 | `any -> delete_pending` [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) |
| BR-GEN-3390 | `dispatching -> queued` [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985) |
