# Lifecycle: GithubWebhookOutbox

## Purpose and Scope

This page lists the states of the GitHub webhook outbox and the changes between them. [connectors/models.py:551-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L551-L585)

## States

- complete
- dispatched
- needs_attention
- pending (initial) [connectors/models.py:551-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L551-L585) [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

## Changes of State

The GitHub webhook outbox can move to complete from any state. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) An outbox item that is pending moves directly to complete. An outbox item that has been dispatched also moves to complete. An outbox item that needs attention can move to complete as well. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) In each of these changes, the end state is complete, so completion is the common result across the recorded starting states. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

## Rules That Depend on the State

- BR-GEN-3980: Rejected when the outbox record is missing, its state is not open, its binding cursor differs from the cursor, or its fanout page differs from the stored page [_worker/outbox.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L92-L97)
- BR-GEN-3981: Rejected when the outbox record is missing, its state is not open, or its binding cursor differs from the cursor [_worker/outbox.py:194-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L194-L198)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> complete : BR-GEN-4127
    dispatched --> complete : BR-GEN-4128
    needs_attention --> complete : BR-GEN-4128
    pending --> complete : BR-GEN-4128
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4127 | `any -> complete` [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) |
| BR-GEN-4128 | `pending -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-4128 | `dispatched -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-4128 | `needs_attention -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
