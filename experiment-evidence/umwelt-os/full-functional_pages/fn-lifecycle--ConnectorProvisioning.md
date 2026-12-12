# Lifecycle: Connector Setup Job

## Purpose and Scope

This page lists the states of Connector Setup Job and the changes between them. [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)

## States

### native

- The available records describe one state change for Connector Setup Job: a move from any state to a state called native. - This change occurs when a paused built-in data source is resumed. - The records do not name the other states, their order, or the conditions for moving between them. - The records also do not say what happens to the job after it reaches the native state. [connectors/activation.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L616)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> n8n
    state "[any]" as ANY
    ANY --> native : Resume a paused built-in data source, POST /{source_id}/activate ConnectorSchedule
```

## Traceability

| Transition | Code |
|---|---|
| BR-CON2-57 | `any -> native` [connectors/activation.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L616) |
