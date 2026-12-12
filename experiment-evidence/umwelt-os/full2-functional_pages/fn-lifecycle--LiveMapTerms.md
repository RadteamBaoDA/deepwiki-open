# Lifecycle: Live Map Terms Agreement

## Purpose and Scope

This page lists the states of Live Map Terms Agreement and the changes between them. [dashboard/live_credentials.py:65-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L65-L89)

## States

- approved [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)
- pending (initial) [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) [dashboard/live_credentials.py:65-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L65-L89)

## Changes of State

The Live Map Terms Agreement moves from any prior state to pending when live map provider settings are saved. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) The same save action then moves the agreement from pending to approved. [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) Taken together, the two changes form a sequence in which the agreement is approved only after it has been set to pending during the save of live map provider settings. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : Save live map provider settings
    pending --> approved : Save live map provider settings
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-177 | `any -> pending` [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) |
| BR-AUT-178 | `pending -> approved` [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) |
