# Lifecycle: Graph Partition

## Purpose and Scope

This page lists the states of Graph Partition and the changes between them. [temporal/models.py:52-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L52-L86)

## States

### True

The Graph Partition state is now True, and business readers should read it that way. Under the stated rule, the state moves from any prior state to True, so earlier values do not matter for this reading. [temporal/public.py:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L153-L153)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> False
    state "[any]" as ANY
    ANY --> True : BR-GEN-3449
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3449 | `any -> True` [temporal/public.py:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L153-L153) |
