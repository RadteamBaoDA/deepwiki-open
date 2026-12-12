# Lifecycle: Content translation job

## Purpose and Scope

This page lists the states of Content translation job and the changes between them. [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)

## States

- blocked [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)
- pending (initial) [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)
- ready [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Changes of State

A content translation job moves to pending from any prior state when someone translates selected content into a chosen language. The same move to pending happens when the translate content action is used. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) A content translation job can move to ready from any state. [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) A pending content translation job moves to blocked when translation settings are saved. The records do not show how a blocked job leaves that state. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Translate selected content into a chosen language, Translate content
    ANY --> ready : BR-CONN-62
    pending --> blocked : Save translation settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONN-61 | `any -> pending` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| BR-CONN-62 | `any -> ready` [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) |
| BR-CONN-63 | `pending -> blocked` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
