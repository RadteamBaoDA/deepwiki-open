# Lifecycle: Source purge run

## Purpose and Scope

This page lists the states of Source purge run and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

### failed

The source purge run can move from any of its states to failed. A run can therefore be marked as failed regardless of how far it has progressed. The available records do not describe any other states for the source purge run. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301)

### running

The Source purge run moves into the running state from any other state. The change applies no matter which state the run was in beforehand. The available records contain no further conditions or details for this change. [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884)

### succeeded

The Source purge run can move from any of its states to the succeeded state. Because the transition is open from any starting state, reaching succeeded does not depend on the run's earlier progress. The available record does not list the other states of a Source purge run, so this summary covers only the transition to succeeded. [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-CONN-22
    ANY --> running : BR-CONN-23
    ANY --> succeeded : BR-CONN-24
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONN-22 | `any -> failed` [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) |
| BR-CONN-23 | `any -> running` [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) |
| BR-CONN-24 | `any -> succeeded` [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) |
