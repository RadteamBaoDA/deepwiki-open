# Lifecycle: Agent Tool Call

## Purpose and Scope

This page lists the states of Agent Tool Call and the changes between them. [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)

## States

- approval_pending [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610)
- failed [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610)

## Changes of State

An Agent Tool Call can also move from any earlier state into a failed state. [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610) Both changes apply regardless of the state the call was in before the change. [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> approval_pending : BR-GEN-3367
    ANY --> failed : BR-GEN-3368
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3367 | `any -> approval_pending` [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) |
| BR-GEN-3368 | `any -> failed` [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) [agents/worker.py:610-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L610-L610) |
