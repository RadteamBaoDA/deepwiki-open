# Lifecycle: Connector Setup (state)

## Purpose and Scope

This page lists the states of Connector Setup and the changes between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

- active
- disabled
- provisioning
- reconciliation_required
- saved_not_active [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) [provisioning/_activation.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L201-L201) [connectors/activation.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L259-L259) [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173)

## Changes of State

Connector Setup can move from any earlier state to active when a connector source is resumed or activated. [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) Connector Setup can move from any earlier state to disabled. [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) Connector Setup can move from any earlier state to provisioning. [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) This happens when a connector source is resumed or activated, when a connected external data source is deactivated, when data source configuration is saved, when the native credential for a REST connection is updated, when a provider credential is removed from a connector source, or when a source backend transition is resolved or carried out. [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) Connector Setup can move from any earlier state to saved but not active. [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173) The records do not name the specific actions that trigger the move to disabled, provisioning, or saved but not active. [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435)

## Rules That Depend on the State

- BR-GEN-1240: Rejected when there is no current source, or its status is not 'active', or its workspace, status or generation differs from the source's, or the source generation differs from the expected generation [provisioning/_fences.py:422-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L422-L430)
- BR-GEN-1324: Rejected with "conflict" (condition: envelope does not match original operation, or step state not in {dispatched, unknown}, or step target mismatch) [provisioning/_retained.py:402-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L402-L418)
- BR-GEN-1325: Rejected with "conflict" (condition: envelope does not match original operation, state, operation id, generation, revision, credential type, or target) [provisioning/_retained.py:317-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L317-L333)
- BR-GEN-2160: Rejected (condition: not isinstance(operation, dict) or not isinstance(step, dict) or operation.get("retained_effect_result") or source is None or row is None or step.get("state") != "unknown") [provisioning/_workflow_steps.py:484-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L484-L502)
- BR-GEN-2443: Rejected with "conflict" when the original operation state is not "dispatched" or "unknown" [provisioning/_retained.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L281-L282)
- BR-GEN-2446: Rejected with "conflict" when the original step is not a dictionary, or its state is not "dispatched" or "unknown" [provisioning/_retained.py:373-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L373-L377)
- BR-GEN-2742: Rejected (condition: row is None or not isinstance(operation, dict) or not isinstance(step, dict) or operation.get("retained_effect_result") or source is None or step.get("state") != "unknown") [provisioning/_workflow_steps.py:393-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L393-L414)
- BR-REP-240: The condition of this rule could not be worded in business terms. (code source_inactive) [connectors/activation.py:595-606](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L595-L606)
- BR-REP-241: Rejected when the source exists, its status is active, and it is local-only (code local_only_source) [connectors/activation.py:592-594](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L592-L594)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> active : Resume connector source, Activate a connector source
    ANY --> disabled : BR-REP-314
    ANY --> provisioning : BR-REP-315
    ANY --> reconciliation_required : Resume connector source, Activate a connector source, Deactivate a connected external data source, Save data source configuration, PUT /{source_id}/credentials/native-rest ConnectorRestCredential, Remove provider credential from connector source, Resolve source backend transition, Transition a source backend
    ANY --> saved_not_active : BR-REP-317
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-313 | `any -> active` [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) |
| BR-REP-314 | `any -> disabled` [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) |
| BR-REP-315 | `any -> provisioning` [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) |
| BR-REP-316 | `any -> reconciliation_required` [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) [provisioning/_activation.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L201-L201) [connectors/activation.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L259-L259) |
| BR-REP-317 | `any -> saved_not_active` [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173) |
