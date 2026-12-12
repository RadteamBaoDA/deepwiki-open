# UC-ACC-05: Process scheduled account deletions

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-05 | The system deletes Account deletion request. | Timer | every thirty seconds | inferred [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |

- Side effects: Account owner, Sign-in Session, Google sign-in link [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data AccountDeletionOperation
  participant d2 as Data Owner
  participant d3 as Data GoogleIdentity , Owner
  participant d4 as Data
  a1->>s1: Process scheduled account deletions
  s1->>d1: deletes
  s1->>s1: checks
  s1->>d2: reads
  Note over d1: status: any -> running
  s1->>d3: reads
  s1->>d4: writes
  Note over d4: status set from request
  s1->>d1: updates
  Note over d1: status: queued -> failed
  s1->>d1: updates
  s1-->>a1: result
  break rejected
  s1-->>a1: invariant violated operation.account_id…
  end
  break rejected
  s1-->>a1: Account erasure scope is not authorized
  end
  break rejected
  s1-->>a1: Account deletion lock connection changed
  end
  break rejected
  s1-->>a1: Account deletion checkpoint changed dur…
  end
  Note over s1: 2 more exceptions: see table
```

[auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Preconditions

- Account deletion request status is one of: queued, running. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Main Flow

1. Every thirty seconds, the timer starts a background sweep of pending account deletion requests. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
2. The system removes the account deletion request from the pending queue. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
3. The system checks the deletion request: it must name an account and a workspace, the erasure scope must be authorized, and the deletion lock connection must be unchanged. [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
4. The system reads the Account owner record. [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34)
5. The system marks the account deletion request as running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
6. The system reads the Google sign-in link and the Account owner record. [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76)
7. The system deletes or updates the Sign-in Session, Google sign-in link, and Account owner records. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
8. The system marks the account deletion request as complete and succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
9. The system updates the account deletion request with the progress made in this pass. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
10. The system marks the account deletion request as failed when it moves from queued or running. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
11. The system updates the account deletion request with the failure details. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)
12. The system calculates when the next attempt for the operation should run. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the deletion operation has no account or no workspace recorded [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) | invariant violated: operation.account_id and operation.workspace_id must not be None |  | [BR-ACC-18](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "Account erasure scope is not authorized" when no account deletion operation exists, the owner account is missing, or the owner account state is not "disabled" [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) | Account erasure scope is not authorized |  | [BR-ACC-16](fn-rules--cap-b5c9ffed) |
| E3 | Rejected with "Account erasure scope is not authorized" when the account's current workspace differs from the workspace in the erasure scope [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | Account erasure scope is not authorized |  | [BR-ACC-34](fn-rules--cap-b5c9ffed) |
| E4 | Rejected with "Account deletion lock connection changed" when the current backend process ID differs from the one recorded when the lock was taken [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) | Account deletion lock connection changed |  | [BR-ACC-07](fn-rules--cap-b5c9ffed) |
| E5 | Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase, cursor, or status differs from the checkpoint being processed, or its status is not "running" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) | Account deletion checkpoint changed during cleanup |  | [BR-ACC-35](fn-rules--cap-b5c9ffed) |
| E6 | Rejected with "invariant violated: owner must not be None" when the owner of the erasure operation is missing [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) | invariant violated: owner must not be None |  | [BR-ACC-21](fn-rules--cap-b5c9ffed) |

- Internal checks: BR-ACC-12, BR-ACC-25, BR-ACC-31, BR-ACC-32, BR-ACC-36 [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68)

## Postconditions

- The system removes the account deletion request from the pending queue. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
- The system marks the account deletion request as running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
- The system deletes or updates the Sign-in Session, Google sign-in link, and Account owner records. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
- The system marks the account deletion request as complete and succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
- The system updates the account deletion request with the progress made in this pass. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
- The system marks the account deletion request as failed when it moves from queued or running. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- The system updates the account deletion request with the failure details. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

## Business Rules

[BR-ACC-07](fn-rules--cap-b5c9ffed), [BR-ACC-12](fn-rules--cap-b5c9ffed), [BR-ACC-16](fn-rules--cap-b5c9ffed), [BR-ACC-18](fn-rules--cap-b5c9ffed), [BR-ACC-21](fn-rules--cap-b5c9ffed), [BR-ACC-25](fn-rules--cap-b5c9ffed), [BR-ACC-31](fn-rules--cap-b5c9ffed), [BR-ACC-32](fn-rules--cap-b5c9ffed), [BR-ACC-34](fn-rules--cap-b5c9ffed), [BR-ACC-35](fn-rules--cap-b5c9ffed), [BR-ACC-36](fn-rules--cap-b5c9ffed), [BR-ACC-38](fn-rules--cap-b5c9ffed), [BR-ACC-39](fn-rules--cap-b5c9ffed), [BR-ACC-40](fn-rules--cap-b5c9ffed), [BR-ACC-41](fn-rules--cap-b5c9ffed), [BR-ACC-43](fn-rules--cap-b5c9ffed) [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95)

## Test Scenarios

- [Test Scenarios: Account deletion and management](fn-tests--cap-b5c9ffed) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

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
| UC-ACC-05 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
