# Lifecycle: Document Graph Mapping

## Purpose and Scope

This page lists the states of Document Graph Mapping and the changes between them. [temporal/models.py:89-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L89-L134)

## States

### pending

Document Graph Mapping can move into the pending state from any of its other states. The available records do not describe the other states or the conditions for each move. [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518)

### tombstoned

Document Graph Mapping can move from any of its states to the tombstoned state. The available records do not describe the other states, so this summary covers only the move into tombstoned. [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-3443
    ANY --> tombstoned : BR-GEN-3444
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3443 | `any -> pending` [_worker/admission.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/admission.py#L365-L365) [_worker/recover.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_worker/recover.py#L518-L518) [temporal/public.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L345-L345) |
| BR-GEN-3444 | `any -> tombstoned` [temporal/public.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L561-L561) |
