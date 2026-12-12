# Lifecycle: GithubWebhookOutbox

## Purpose and Scope

This page lists the states of the GitHub webhook outbox and the changes between them. [connectors/models.py:551-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L551-L585)

## States

- complete [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)
- dispatched [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)
- needs_attention [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)
- pending (initial) [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) [connectors/models.py:551-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L551-L585)

## Changes of State

The GitHub webhook outbox can move from any state to complete. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) Records that are pending can move directly to complete. Records that have been dispatched can move to complete. Records that need attention can move to complete. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) Across these transitions, complete is the only target state shown. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

## Rules That Depend on the State

- BR-GEN-1070: Rejected with "GitHub webhook capacity is exhausted" when the digest count in capacity is 100_000 or more, or the state is pending and the pending count in capacity is 100_000 or more [service/github_hints.py:313-315](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L313-L315)
- BR-GEN-3256: Rejected when the current outbox entry is None, or its state is not an open outbox state, or its binding cursor differs from the cursor, or its fanout page differs from the stored page, with the state None [_worker/outbox.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L92-L97)
- BR-GEN-3257: Rejected when the current outbox entry is None, or its state is not an open outbox state, or its binding cursor differs from the cursor, with the state None [_worker/outbox.py:194-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L194-L198)
- BR-GEN-3475: The calculation applies when the state is pending. [service/github_binding.py:768-768](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L768-L768) [_worker/outbox.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L111-L111)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> complete : BR-GEN-3403
    dispatched --> complete : BR-GEN-3404
    needs_attention --> complete : BR-GEN-3404
    pending --> complete : BR-GEN-3404
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3403 | `any -> complete` [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) |
| BR-GEN-3404 | `pending -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-3404 | `dispatched -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-3404 | `needs_attention -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
