# Lifecycle: AgentToolCall

## Purpose and Scope

This page lists the statuses of an agent tool call and the transitions between them. [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)

## States

- approval_pending
- failed [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> approval_pending : BR-GEN-4091
    ANY --> failed : BR-GEN-4092
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4091 | `any -> approval_pending` [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) |
| BR-GEN-4092 | `any -> failed` [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610) |
