# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete
- queued (initial) [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)
- auxiliary
- remote
- graph
- storage
- shared
- database
- references
- verify         

## Changes of State

The state is set to complete in: Process pending account deletion requests. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) The state changes from queued to auxiliary.  The state changes from auxiliary to remote.  The state changes from remote to graph.  The state changes from graph to storage.  The state changes from storage to shared. 

## Rules That Depend on the State

- BR-ACC-17: Rejected with "Account deletion checkpoint changed during cleanup" when the deletion operation is missing, or its phase, cursor, or running status no longer matches the checkpoint [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "complete" as complete
    state "database" as database
    state "references" as references
    state "verify" as verify
    auxiliary --> remote
    graph --> storage
    queued --> auxiliary
    remote --> graph
    storage --> shared
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-19 | `-> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| — | `queued -> auxiliary`  |
| — | `auxiliary -> remote`  |
| — | `remote -> graph`  |
| — | `graph -> storage`  |
| — | `storage -> shared`  |
