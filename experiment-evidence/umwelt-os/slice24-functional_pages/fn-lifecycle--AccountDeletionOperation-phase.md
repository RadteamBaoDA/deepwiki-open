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

The state is set to complete in: Process pending account deletions in a recurring sweep. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) The state changes from queued to auxiliary.  The state changes from auxiliary to remote.  The state changes from remote to graph.  The state changes from graph to storage.  The state changes from storage to shared.  The state changes from shared to database.  The state changes from database to references.  The state changes from references to verify.  The state changes from verify to complete. 

## Rules That Depend on the State

- BR-ACC-19: Rejected with "Account deletion checkpoint changed during cleanup" when the deletion operation is missing, or its phase, cursor or status has changed from the expected checkpoint, or its status is not "running" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    auxiliary --> remote
    database --> references
    graph --> storage
    queued --> auxiliary
    references --> verify
    remote --> graph
    shared --> database
    storage --> shared
    verify --> complete
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-21 | `-> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| — | `queued -> auxiliary`  |
| — | `auxiliary -> remote`  |
| — | `remote -> graph`  |
| — | `graph -> storage`  |
| — | `storage -> shared`  |
| — | `shared -> database`  |
| — | `database -> references`  |
| — | `references -> verify`  |
| — | `verify -> complete`  |
