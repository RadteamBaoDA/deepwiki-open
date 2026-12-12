# Lifecycle: GraphMapping (status)

## Purpose and Scope

This page lists the stages of the knowledge graph mapping and the shifts that occur between them. [temporal/models.py:89-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L89-L134)

## States

- pending (initial) [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) [temporal/models.py:89-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L89-L134)
- tombstoned [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561)

## Changes of State

Graph mapping records can move from any existing state to pending. [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) Graph mapping records can also move from any existing state to tombstoned. [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) Because both changes apply from any state, neither depends on a particular earlier state. [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-3405
    ANY --> tombstoned : BR-GEN-3406
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3405 | `any -> pending` [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) |
| BR-GEN-3406 | `any -> tombstoned` [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) |
