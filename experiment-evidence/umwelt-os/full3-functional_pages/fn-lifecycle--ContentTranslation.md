# Lifecycle: Content translation

## Purpose and Scope

This page lists the states of Content translation and the changes between them. [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)

## States

- blocked
- pending (initial) [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)
- ready [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Changes of State

Content translation moves to pending when someone translates content into a chosen language. It also moves to pending when a content translation batch is submitted. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) It can move to ready from any state, but the records do not name the action that causes this change. [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) If translation settings are saved while a translation is pending, the translation moves to blocked. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Translate content to a chosen language, Submit content translation batch
    ANY --> ready : BR-CONN-62
    pending --> blocked : Save translation settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONN-61 | `any -> pending` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| BR-CONN-62 | `any -> ready` [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) |
| BR-CONN-63 | `pending -> blocked` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
