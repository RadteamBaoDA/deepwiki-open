# Lifecycle: Notification

## Purpose and Scope

This page lists the states of Notification and the changes between them. [notifications/models.py:25-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/models.py#L25-L74)

## States

### datetime.now(UTC) if read else None

The Notification record has a read state that is recorded as a timestamp. When a notification is read, its read timestamp is set to the current time in UTC. When a notification is not read, its read timestamp is left blank. The state can change from any prior state to either outcome, depending on whether the notification is read. This state change applies in two places: viewing notifications with an unread count and displaying notification items. [notifications/public.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/public.py#L415-L415)

## Diagram

```mermaid
stateDiagram-v2
    state "datetime.now(UTC) if read else None" as s1
    state "[any]" as ANY
    ANY --> s1 : View notifications with unread count, Display notification items
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-119 | `any -> datetime.now(UTC) if read else None` [notifications/public.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/public.py#L415-L415) |
