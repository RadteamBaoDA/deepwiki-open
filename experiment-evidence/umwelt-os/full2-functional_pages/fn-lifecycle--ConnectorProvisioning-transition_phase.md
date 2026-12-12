# Lifecycle: Connector Setup State (transition_phase)

## Purpose and Scope

This page lists the states of Connector Setup State and the changes between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

- activating_new [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)
- deactivating_old [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)
- draining [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)
- idle (initial) [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251) [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)
- reconciliation_required [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)

## Changes of State

The Connector Setup State can move from any current state to activating new. [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) It can also move from any current state to deactivating old. [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) It can move from any current state to draining. [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) It can move from any current state to idle. [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) It can move from any current state to reconciliation required. [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251)

## Rules That Depend on the State

- BR-GEN-2774: Rejected when the row is not None and either its execution backend is not n8n or its transition phase is not idle; states None, idle (code backend_inactive) [provisioning/_fences.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L400-L401)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> activating_new : BR-REP-318
    ANY --> deactivating_old : BR-REP-319
    ANY --> draining : BR-REP-320
    ANY --> idle : BR-REP-321
    ANY --> reconciliation_required : BR-REP-322
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-318 | `any -> activating_new` [provisioning/_backend.py:221-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L221-L221) |
| BR-REP-319 | `any -> deactivating_old` [provisioning/_backend.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L218-L218) |
| BR-REP-320 | `any -> draining` [provisioning/_backend.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L169-L169) |
| BR-REP-321 | `any -> idle` [provisioning/_common.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_common.py#L330-L330) |
| BR-REP-322 | `any -> reconciliation_required` [provisioning/_backend.py:248-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_backend.py#L248-L251) |
