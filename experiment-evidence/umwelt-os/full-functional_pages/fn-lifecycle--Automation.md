# Lifecycle: Automation Rule

## Purpose and Scope

This page lists the states of Automation Rule and the changes between them. [automations/models.py:28-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L28-L73)

## States

### false

- The state of an Automation Rule changes to false from any of its current states. - One of the actions that triggers this change is deleting the Automation Rule. [automations/public.py:628-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L628-L628)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> True
    state "[any]" as ANY
    ANY --> false : Cancel deletion confirmation, Delete Automation Rule, Delete scheduled task
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-99 | `any -> false` [automations/public.py:628-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L628-L628) |
