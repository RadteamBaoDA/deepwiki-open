# Lifecycle: Content translation

## Purpose and Scope

This page lists the states of Content translation and the changes between them. [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)

## States

- blocked
- pending (initial) [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)
- ready [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Changes of State

Content translation moves to pending from any prior state when a user translates workspace content into a chosen language. Content translation also moves to pending from any prior state when a translation batch is requested. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) Content translation moves to ready from any prior state. [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) When translation settings are saved while content translation is pending, it moves to blocked. The records do not describe a transition out of blocked. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Translate workspace content into a chosen language, Request content translation batch
    ANY --> ready : BR-CONN-63
    pending --> blocked : Save translation settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONN-62 | `any -> pending` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| BR-CONN-63 | `any -> ready` [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) |
| BR-CONN-64 | `pending -> blocked` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
