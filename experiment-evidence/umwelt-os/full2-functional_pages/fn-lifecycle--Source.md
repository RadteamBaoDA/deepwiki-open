# Lifecycle: Data Source

## Purpose and Scope

This page lists the states of Data Source and the changes between them. [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)

## States

- active (initial) [sources/schemas.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L12-L12) [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)
- paused [sources/schemas.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L12-L12)
- archived [sources/schemas.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L12-L12)

## Changes of State

- A Data Source can move from any state to archived. [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372) - A Data Source can move from any state to paused. [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) - An active Data Source can move to paused. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) - A paused Data Source can move back to active. [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) - Because pausing applies from any state, a source can be paused whether it is currently active or in another state. [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) - The records list only one change into active, which goes from paused to active, so a source returns to active only after it has been paused. [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) - Archiving also applies from any state, so a source can be archived whether it is active or paused. - The records do not say which users, roles, or events trigger these changes, so those details are not covered here. [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372)

## Rules That Depend on the State

- BR-AUT-159: Rejected with "Active configured web source is unavailable" when the source is missing, or the source view is missing, or the source status is not active, or the source view type is not web, or the configuration is missing [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)
- BR-CONN-23: Rejected with "Alpha Vantage source generation changed" [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335)
- BR-GEN-1237: The condition of this rule could not be worded in business terms. [service/config.py:638-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/config.py#L638-L643)
- BR-GEN-1240: Rejected when the current source is absent, or its status is not 'active', or its workspace, status, or generation differs from the source, or the source generation differs from the given source generation [provisioning/_fences.py:422-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L422-L430)
- BR-GEN-1241: Rejected when the current source is absent, or its workspace, status, or generation differs from the source [provisioning/_fences.py:355-361](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_fences.py#L355-L361)
- BR-GEN-1819: Rejected with "Connector status listing is limited to 200 sources" when more than 200 source identifiers are supplied and the state is status [sources/_connectors.py:47-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_connectors.py#L47-L48)
- BR-GEN-2040: Rejected when cleanup is not requested and either the source is None, or its status is not active, or its generation differs from the mapping's source generation; states None, active, status (code graph_source_generation_terminal) [_worker/owner.py:696-701](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/owner.py#L696-L701)
- BR-GEN-2965: The condition of this rule could not be worded in business terms. [service/collection_requests.py:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L100-L106)
- BR-GEN-2968: The condition of this rule could not be worded in business terms. [provisioning/_activation.py:616-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_activation.py#L616-L628)
- BR-GEN-2969: The condition of this rule could not be worded in business terms. [sources/_fences.py:569-570](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_fences.py#L569-L570)
- BR-GEN-2970: Rejected with "Retained membership source policy or generation changed" [entities/_reads.py:653-658](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_reads.py#L653-L658)
- BR-GEN-2971: Rejected with "Graph partition source generation is unavailable" [temporal/public.py:681-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L681-L682)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> archived : BR-MCP-33
    ANY --> paused : BR-MCP-34
    active --> paused : BR-MCP-35
    paused --> active : BR-MCP-36
```

## Traceability

| Transition | Code |
|---|---|
| BR-MCP-33 | `any -> archived` [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372) |
| BR-MCP-34 | `any -> paused` [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) |
| BR-MCP-35 | `active -> paused` [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) |
| BR-MCP-36 | `paused -> active` [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) |
