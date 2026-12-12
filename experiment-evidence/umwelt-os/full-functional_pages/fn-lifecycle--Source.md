# Lifecycle: Data Source

## Purpose and Scope

This page lists the states of Data Source and the changes between them. [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)

## States

### active

The Data Source has two states in this summary: active and paused. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) A Data Source in the active state can be changed to paused. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) A Data Source in the paused state can be changed back to active. [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) These records describe only these two state changes. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161)

### archived

The Data Source state model has one documented rule: a Data Source can move from any of its states to archived. Because the transition applies to every state, archiving is available regardless of where a Data Source currently sits in its lifecycle. The supplied records describe no other state transitions for Data Source, so this summary covers only the move to archived. [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372)

### paused

The Data Source can move into the paused state from any other state. [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) When an active Data Source is paused, its state changes from active to paused. [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) A paused Data Source can be resumed, which changes its state from paused back to active. [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> archived : BR-GEN-3454
    ANY --> paused : BR-GEN-3455
    active --> paused : BR-GEN-3456
    paused --> active : BR-GEN-3457
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3454 | `any -> archived` [sources/_lifecycle.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L305-L305) [sources/_lifecycle.py:372-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L372-L372) |
| BR-GEN-3455 | `any -> paused` [sources/use-source-actions.ts:170-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L170-L170) [sources/_lifecycle.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L136-L136) |
| BR-GEN-3456 | `active -> paused` [sources/_lifecycle.py:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_lifecycle.py#L244-L244) |
| BR-GEN-3457 | `paused -> active` [sources/use-source-actions.ts:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/use-source-actions.ts#L161-L161) |
