# Lifecycle: Conversation

## Purpose and Scope

This page lists the states of Conversation and the changes between them. [chat/models.py:29-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L29-L95)

## States

### None

A conversation can move from any of its states to the None state. The available record covers only this transition, so the other states of a conversation are not described here. [chat/templates.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L407-L408) [chat/templates.py:329-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L329-L329)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> None : DELETE /api/v1/conversations/{conversation_id}/pending-template Conversation
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONV-60 | `any -> None` [chat/templates.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L407-L408) [chat/templates.py:329-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L329-L329) [chat/templates.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L416-L417) |
