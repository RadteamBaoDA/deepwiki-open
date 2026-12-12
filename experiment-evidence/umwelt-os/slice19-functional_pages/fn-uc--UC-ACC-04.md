# UC-ACC-04: Erase deleted account data

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-04 | Complete account deletion requests in the background by erasing the account's data in safe, checkpointed stages and recording the outcome. | Timer | every thirty seconds | inferred [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |

- Side effects: Account Owner, auth session and Google Sign-In Link [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data AccountDeletionOperation
  participant d2 as Data Owner
  participant d3 as Data GoogleIdentity
  participant d4 as Data
  a1->>s1: Erase deleted account data
  s1->>d1: deletes
  s1->>s1: checks
  s1->>d2: reads
  Note over d1: status: any -> running
  s1->>d3: reads
  s1->>d2: reads
  s1->>d4: writes
  s1->>d3: writes
  s1->>d2: writes
  Note over d1: status set from request
  s1->>d1: updates
  Note over d1: status: queued -> failed
  s1->>d1: updates
  s1-->>a1: result
  break invariant violated operation.account_id and…
  s1-->>a1: invariant violated operation.account_id and…
  end
  break Account erasure scope is not authorized
  s1-->>a1: Account erasure scope is not authorized
  end
  break Account deletion lock connection changed
  s1-->>a1: Account deletion lock connection changed
  end
  break Account deletion checkpoint changed during cleanup
  s1-->>a1: Account deletion checkpoint changed during cleanup
  end
  Note over s1: 2 more exceptions: see table
```

[auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Preconditions

- Account Deletion Request status is one of: failed, queued, running. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Main Flow

1. A timer runs this job every thirty seconds. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
2. The system removes the account deletion request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
3. The system checks the erasure scope and deletion lock, and stops with "invariant violated: operation.account_id and operation.workspace_id must not be None", "Account erasure scope is not authorized", or "Account deletion lock connection changed" when a check fails. [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
4. The system reads the Account Owner record. [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34)
5. The system moves the Account Deletion Request to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
6. The system reads the Google Sign-In Link and Account Owner records. [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76)
7. The system deletes or updates the sign-in sessions, Google Sign-In Links, and Account Owner records. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
8. The system moves the Account Deletion Request to complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
9. The system updates the Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
10. The system moves the Account Deletion Request from queued or running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
11. The system updates the Account Deletion Request with the failure details. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)
12. The system calculates when the operation's next attempt should occur. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the operation has no account reference or no workspace reference [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) | invariant violated: operation.account_id and operation.workspace_id must not be None | — | [BR-ACC-09](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "Account erasure scope is not authorized" when the operation is missing, the owner is missing, or the owner's account state is not "disabled" [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) | Account erasure scope is not authorized | — | [BR-ACC-07](fn-rules--cap-b5c9ffed) |
| E3 | Rejected with "Account erasure scope is not authorized" when the workspace linked to the account differs from the workspace in the erasure scope [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | Account erasure scope is not authorized | — | [BR-ACC-18](fn-rules--cap-b5c9ffed) |
| E4 | Rejected with "Account deletion lock connection changed" when the value returned by SELECT pg_backend_pid() on the connection is not equal to backend_pid [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) | Account deletion lock connection changed | — | [BR-ACC-04](fn-rules--cap-b5c9ffed) |
| E5 | Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor has changed from the checkpoint, or its status is not 'running' [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) | Account deletion checkpoint changed during cleanup | — | [BR-ACC-19](fn-rules--cap-b5c9ffed) |
| E6 | Rejected with "invariant violated: owner must not be None" when the owner is missing [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) | invariant violated: owner must not be None | — | [BR-ACC-10](fn-rules--cap-b5c9ffed) |

- Internal checks: BR-ACC-06, BR-ACC-12, BR-ACC-15, BR-ACC-16, BR-ACC-20 [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68)

## Postconditions

- The system removes the account deletion request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
- The system moves the Account Deletion Request to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
- The system deletes or updates the sign-in sessions, Google Sign-In Links, and Account Owner records. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
- The system moves the Account Deletion Request to complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
- The system updates the Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
- The system moves the Account Deletion Request from queued or running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- The system updates the Account Deletion Request with the failure details. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

## Business Rules

[BR-ACC-04](fn-rules--cap-b5c9ffed), [BR-ACC-06](fn-rules--cap-b5c9ffed), [BR-ACC-07](fn-rules--cap-b5c9ffed), [BR-ACC-09](fn-rules--cap-b5c9ffed), [BR-ACC-10](fn-rules--cap-b5c9ffed), [BR-ACC-12](fn-rules--cap-b5c9ffed), [BR-ACC-15](fn-rules--cap-b5c9ffed), [BR-ACC-16](fn-rules--cap-b5c9ffed), [BR-ACC-18](fn-rules--cap-b5c9ffed), [BR-ACC-19](fn-rules--cap-b5c9ffed), [BR-ACC-20](fn-rules--cap-b5c9ffed), [BR-ACC-21](fn-rules--cap-b5c9ffed), [BR-ACC-22](fn-rules--cap-b5c9ffed), [BR-ACC-23](fn-rules--cap-b5c9ffed), [BR-ACC-24](fn-rules--cap-b5c9ffed), [BR-ACC-26](fn-rules--cap-b5c9ffed) [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95)

## Test Scenarios

- [Test Scenarios: Account deletion and erasure](fn-tests--cap-b5c9ffed) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Traceability

| Item | Code |
|---|---|
| S1 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| S2 | `recover_account_deletions` [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184) |
| S3 | `process_account_deletion` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| S4 | `authorize_account_erasure` [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34) |
| S5 | `process_account_deletion` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| S6 | `erase_auxiliary_data` [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76) |
| S7 | `finalize_account_erasure` [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40) [auth/deletion_worker.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L41-L41) [auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49) |
| S8 | `finalize_account_erasure` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| S9 | `process_account_deletion` [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) |
| S10 | `process_account_deletion` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| S11 | `process_account_deletion` [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) |
| S12 | `process_account_deletion` [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| E1 | `process_account_deletion` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) |
| E2 | `authorize_account_erasure` [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) |
| E3 | `authorize_account_erasure` [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) |
| E4 | `process_account_deletion` [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| E5 | `process_account_deletion` [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) |
| E6 | `finalize_account_erasure` [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) |
| UC-ACC-04 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
