# Lifecycle: Content Translation Job

## Purpose and Scope

This page lists the states of Content Translation Job and the changes between them. [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)

## States

### blocked

The Content Translation Job state changes from pending to blocked when translation settings are saved. The record does not state why the job becomes blocked or what must happen before it can leave that state. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

### pending

A Content Translation Job moves into the pending state from any other state when someone translates brief text into a chosen language or translates workspace content. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) A pending job can move to the blocked state when translation settings are saved. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) The records do not describe any other transitions into or out of the pending state. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

### ready

The Content Translation Job can move to the ready state from any other state. The available records describe only this transition, so this summary does not cover other states, triggers, or conditions. [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Translate brief text into a chosen language, Translate workspace content
    ANY --> ready : BR-MODU-76
    pending --> blocked : Save translation settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-MODU-75 | `any -> pending` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| BR-MODU-76 | `any -> ready` [translations/worker.py:363-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L363-L363) |
| BR-MODU-77 | `pending -> blocked` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
