# Lifecycle: Data Source

## Purpose and Scope

This page lists the states of Data Source and the changes between them. [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)

## States

- active (initial) [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)
- paused
- archived [sources/schemas.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L12-L12)

## Changes of State

A Data Source can move from any state to archived. [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372) A Data Source can also move from any state to paused. [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) An active Data Source can be paused. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) A paused Data Source can be made active again. [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161)

## Rules That Depend on the State

- BR-AUT-176: Rejected with "Active configured web source is unavailable" when the source is missing, the source view is missing, its status is not 'active', its type is not 'web', or the configuration is missing [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)
- BR-CONN-24: Rejected with "Alpha Vantage source generation changed" when the connector is missing, is not provider 'alpha_vantage', the source status is not 'active', or the source generation differs from the expected generation [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335)
- BR-GEN-1375: Rejected when the current source record differs from the source, or the source status is not "active", or the source generation differs from the given source generation [service/config.py:638-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/config.py#L638-L643)
- BR-GEN-1379: Rejected when the current source is missing, or its status is not "active", or its workspace differs from the source's workspace, or its status differs from the source's status, or its generation differs from the given source generation, or the source generation differs from the given source generation [provisioning/_fences.py:422-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L422-L430)
- BR-GEN-1380: Rejected when the current source is missing, or its workspace, status or generation differs from the source's [provisioning/_fences.py:355-361](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L355-L361)
- BR-GEN-2086: Rejected with "Connector status listing is limited to 200 sources" when more than 200 source identifiers are requested for the status listing [sources/_connectors.py:47-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_connectors.py#L47-L48)
- BR-GEN-2388: Rejected when not cleanup and (source is None or source.status != "active" or source.generation != mapping.source_generation) (code graph_source_generation_terminal) [_worker/owner.py:696-701](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/owner.py#L696-L701)
- BR-GEN-3620: Rejected when the source is missing, is not a GitHub source, is not active, or its generation differs from the ready generation [service/collection_requests.py:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L100-L106)
- BR-GEN-3623: Rejected when the source is missing, its status is not active, its generation differs from the source generation, the row is missing, the row's source generation differs from the source generation, its desired revision differs from the revision, the row is desired enabled, the row's state is provisioning, the row has a workflow operation, or the row has an activation intent [provisioning/_activation.py:616-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L616-L628)
- BR-GEN-3624: Rejected when the source is missing, not active, or its generation differs from the expected generation [sources/_fences.py:569-570](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_fences.py#L569-L570)
- BR-GEN-3625: Rejected with "Retained membership source policy or generation changed" when the source is missing, not active, or its generation differs from the current fenced generation [entities/_reads.py:653-658](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_reads.py#L653-L658)
- BR-GEN-3626: Rejected with "Graph partition source generation is unavailable" when the source is missing, not active, or its generation differs from the partition generation [temporal/public.py:681-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L681-L682)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> archived : BR-MCP-37
    ANY --> paused : BR-MCP-38
    active --> paused : BR-MCP-39
    paused --> active : BR-MCP-40
```

## Traceability

| Transition | Code |
|---|---|
| BR-MCP-37 | `any -> archived` [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372) |
| BR-MCP-38 | `any -> paused` [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) |
| BR-MCP-39 | `active -> paused` [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) |
| BR-MCP-40 | `paused -> active` [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) |
