# Lifecycle: ConnectorProvisioning (state)

## Purpose and Scope

This page lists the stages of connector provisioning and the transitions between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

- active
- disabled
- provisioning
- reconciliation_required
- saved_not_active [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) [provisioning/_activation.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L201-L201) [connectors/activation.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L259-L259) [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173)

## Changes of State

Connector provisioning can move to an active state from any prior state, either when provider terms are resumed or when a data source is activated. [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) Any prior state can also move to disabled. [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) Any prior state can move to provisioning. [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) Any prior state can move to saved but not active. [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173)

## Rules That Depend on the State

- BR-GEN-1379: Rejected when the current source is missing, or its status is not "active", or its workspace differs from the source's workspace, or its status differs from the source's status, or its generation differs from the given source generation, or the source generation differs from the given source generation [provisioning/_fences.py:422-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L422-L430)
- BR-GEN-1480: Rejected with "conflict" (condition: envelope does not match original operation, or step state not in {dispatched, unknown}, or step target mismatch) [provisioning/_retained.py:402-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L402-L418)
- BR-GEN-1481: Rejected with "conflict" (condition: envelope does not match original operation, state, operation id, generation, revision, credential type, or target) [provisioning/_retained.py:317-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L317-L333)
- BR-GEN-2576: Rejected (condition: not isinstance(operation, dict) or not isinstance(step, dict) or operation.get("retained_effect_result") or source is None or row is None or step.get("state") != "unknown") [provisioning/_workflow_steps.py:484-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L484-L502)
- BR-GEN-2982: Rejected with "conflict" when the original operation's state is neither 'dispatched' nor 'unknown' [provisioning/_retained.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L281-L282)
- BR-GEN-2985: Rejected with "conflict" when the original step is not a structured record, or its state is neither 'dispatched' nor 'unknown' [provisioning/_retained.py:373-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_retained.py#L373-L377)
- BR-GEN-3343: Rejected (condition: row is None or not isinstance(operation, dict) or not isinstance(step, dict) or operation.get("retained_effect_result") or source is None or step.get("state") != "unknown") [provisioning/_workflow_steps.py:393-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L393-L414)
- BR-REP-266: Rejected when the source is missing, its status is not 'active', the source fence is local-only, the row's source generation differs from the source's generation, a workflow operation is set, an activation intent is set, or the connectors module is not enabled for this scope (code source_inactive) [connectors/activation.py:595-606](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L595-L606)
- BR-REP-267: Rejected when the source is present, its status is "active", and it is local-only (code local_only_source) [connectors/activation.py:592-594](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L592-L594)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> active : Resume ConnectorProviderTerms, Activate data source
    ANY --> disabled : BR-REP-342
    ANY --> provisioning : BR-REP-343
    ANY --> reconciliation_required : Resume ConnectorProviderTerms, Activate data source, POST /{source_id}/deactivate ReplayHead, Update the workflow configuration of a data source, PUT /{source_id}/credentials/native-rest ConnectorRestCredential, DELETE /{source_id}/credentials/provider ConnectorRestCredential, POST /{source_id}/backend-transition/resolve ReplayHead, POST /{source_id}/backend-transition ReplayHead
    ANY --> saved_not_active : BR-REP-345
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-341 | `any -> active` [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) [provisioning/_workflow_steps.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L238-L238) |
| BR-REP-342 | `any -> disabled` [provisioning/_fences.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L253-L253) |
| BR-REP-343 | `any -> provisioning` [provisioning/_workflow_steps.py:435-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L435-L435) [provisioning/_activation.py:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L432-L432) |
| BR-REP-344 | `any -> reconciliation_required` [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) [provisioning/_workflow_steps.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_steps.py#L90-L90) [provisioning/_activation.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L201-L201) [connectors/activation.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L259-L259) |
| BR-REP-345 | `any -> saved_not_active` [provisioning/_backend.py:173-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L173-L173) |
