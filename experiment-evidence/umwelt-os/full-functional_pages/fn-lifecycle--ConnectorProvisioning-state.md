# Lifecycle: Connector Setup Job

## Purpose and Scope

This page lists the states of Connector Setup Job and the changes between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

### active

This transition is triggered by an activation request sent for that source's connector schedule. The available record does not describe the other states of the job or the conditions that lead into them. [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238)

### disabled

The Connector Setup Job can move into the disabled state from any of its other states. No starting state is excluded from this change, so the job can be disabled at any point in its progress. The available records describe only this transition into the disabled state and do not list the other states of the job. [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253)

### provisioning

The Connector Setup Job can move into the provisioning state from any other state. The available record describes only this one transition, so it does not define what happens during provisioning or which states the job moves to next. For business readers, provisioning is therefore a state that a setup job can enter at any point in its lifecycle. [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432)

### reconciliation_required

The same move happens when a connector schedule is activated for a data source. Replacing a native REST credential for a connector also moves the job into this state. Removing a connector's provider credential triggers the same change. Deactivating a data source for an external client places the job in this state. Transitioning the external source backend also moves the job to reconciliation_required. [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90)

### saved_not_active

For Connector Setup Job, the saved, not active state can be reached from any other state of the job. Moving a job into this state is a transition from wherever it currently sits, so no single prior state is required. The available records do not describe further conditions, effects, or follow-up steps for this state. [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> active : Resume a paused built-in data source, POST /{source_id}/activate ConnectorSchedule
    ANY --> disabled : BR-GEN-3393
    ANY --> provisioning : BR-GEN-3394
    ANY --> reconciliation_required : Resume a paused built-in data source, POST /{source_id}/activate ConnectorSchedule, PUT /{source_id}/credentials/native-rest ConnectorRestCredential, Remove a connector's provider credential, Deactivate a data source for an external client, Transition external source backend
    ANY --> saved_not_active : BR-GEN-3396
```

## Traceability

| Transition | Code |
|---|---|
| BR-CON2-58 | `any -> active` [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) |
| BR-GEN-3393 | `any -> disabled` [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) |
| BR-GEN-3394 | `any -> provisioning` [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) |
| BR-GEN-3395 | `any -> reconciliation_required` [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) [provisioning/_activation.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L201-L201) [connectors/activation.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L259-L259) |
| BR-GEN-3396 | `any -> saved_not_active` [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173) |
