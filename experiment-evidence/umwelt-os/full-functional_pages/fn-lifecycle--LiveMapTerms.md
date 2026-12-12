# Lifecycle: Live Map Terms Acceptance

## Purpose and Scope

This page lists the states of Live Map Terms Acceptance and the changes between them. [dashboard/live_credentials.py:65-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L65-L89)

## States

### approved

The Live Map Terms Acceptance state changes from pending to approved. This change happens when the user saves Live Map provider settings. The available records describe no other states or transitions for this acceptance. [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)

### pending

Live Map Terms Acceptance can move to the pending state from any other state when the Save Live Map provider settings action is taken. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) A Live Map Terms Acceptance record in the pending state moves to approved when the Save Live Map provider settings action is taken. [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) The available records do not describe any other states or transitions for Live Map Terms Acceptance. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Save Live Map provider settings
    pending --> approved : Save Live Map provider settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-OTH-272 | `any -> pending` [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) |
| BR-OTH-273 | `pending -> approved` [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) |
