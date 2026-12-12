# Lifecycle: ConnectorProvisioning (transition_phase)

## Purpose and Scope

This page lists the stages a connector setup can go through and the transitions between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

- activating_new
- deactivating_old
- draining
- idle (initial) [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)
- reconciliation_required [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)

## Rules That Depend on the State

- BR-GEN-3379: Rejected when a row is found for the source_id and its execution_backend is not "n8n" or its transition_phase is not "idle" (code backend_inactive) [provisioning/_fences.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L400-L401)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> activating_new : BR-REP-346
    ANY --> deactivating_old : BR-REP-347
    ANY --> draining : BR-REP-348
    ANY --> idle : BR-REP-349
    ANY --> reconciliation_required : BR-REP-350
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-346 | `any -> activating_new` [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) |
| BR-REP-347 | `any -> deactivating_old` [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) |
| BR-REP-348 | `any -> draining` [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) |
| BR-REP-349 | `any -> idle` [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) |
| BR-REP-350 | `any -> reconciliation_required` [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251) |
