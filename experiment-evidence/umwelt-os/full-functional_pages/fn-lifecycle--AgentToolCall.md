# Lifecycle: Agent Tool Invocation

## Purpose and Scope

This page lists the states of Agent Tool Invocation and the changes between them. [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)

## States

### approval_pending

Agent Tool Invocation can move from any of its states into approval pending. Because the transition applies from any starting state, an invocation can reach approval pending regardless of where it currently stands. The available records do not describe the other states, what triggers the move into approval pending, or what happens after approval is requested. [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358)

### failed

An Agent Tool Invocation can move to the failed state from any other state. The records describe this as a general rule that applies wherever the invocation currently stands. The records do not list the specific conditions or causes that trigger the change. Business readers should therefore treat failed as a possible outcome at any point in an invocation's life. [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> approval_pending : BR-GEN-3385
    ANY --> failed : BR-GEN-3386
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3385 | `any -> approval_pending` [_harness/tools.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L358-L358) |
| BR-GEN-3386 | `any -> failed` [agents/worker.py:304-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L304-L304) |
