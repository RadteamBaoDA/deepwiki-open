# Lifecycle: Connector-Managed Credential

## Purpose and Scope

This page lists the states of Connector-Managed Credential and the changes between them. [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136)

## States

- delete_pending [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)
- dispatching [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)
- queued (initial) [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985) [connectors/models.py:105-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L105-L136)

## Changes of State

Connector-Managed Credential can move from any of its current states into a delete-pending state. The records do not describe what happens to the credential after it reaches this state. [provisioning/_credential_ops.py:913-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L913-L913) A separate transition is recorded in which an item moves from dispatching to queued. The records do not say which entity this transition applies to, so it should not be read as a change to Connector-Managed Credential. [provisioning/_credential_ops.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_credential_ops.py#L985-L985)

## Rules That Depend on the State

- BR-GEN-1325: Rejected with "conflict" when the envelope does not match the original operation, state, operation ID, generation, revision, credential type, or target [provisioning/_retained.py:317-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L317-L333)
- BR-GEN-2443: Rejected with "conflict" when the original operation's state is neither dispatched nor unknown (states: dispatched) [provisioning/_retained.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L281-L282)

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
