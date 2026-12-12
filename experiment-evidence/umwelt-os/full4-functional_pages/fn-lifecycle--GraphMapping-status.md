# Lifecycle: Graph Mapping (status)

## Purpose and Scope

This page lists the states of Graph Mapping and the changes between them. [temporal/models.py:89-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L89-L134)

## States

- pending (initial) [temporal/models.py:89-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L89-L134)
- tombstoned [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561)

## Changes of State

Graph Mapping can move from any state to pending. [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) Graph Mapping can also move from any state to tombstoned. [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) The available records do not describe what triggers either change, so this summary covers only the transitions themselves. [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-4129
    ANY --> tombstoned : BR-GEN-4130
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4129 | `any -> pending` [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) |
| BR-GEN-4130 | `any -> tombstoned` [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) |
