# UC-ACC-05: Process account deletion requests

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-05 [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Goal: The system deletes Account Deletion Request. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Actors: Timer [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Trigger: every thirty seconds [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Side effects: Account Owner, Sign-in Session, Google Sign-In Link [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Confidence: inferred [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Preconditions

- Account Deletion Request status is one of: queued, running. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Main Flow

1. The Timer starts the account deletion sweep every thirty seconds. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
2. The system deletes the Account Deletion Request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
3. The system checks that the deletion request has an account and workspace, that the erasure scope is authorized, and that the deletion lock is still held by the same connection. [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
4. The system reads the Account Owner. [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34)
5. The system moves the Account Deletion Request to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
6. The system reads the Google Sign-In Link and the Account Owner. [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76)
7. The system deletes or updates the Sign-in Session, the Google Sign-In Link, and the Account Owner. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
8. The system marks the Account Deletion Request as complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
9. The system updates the Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
10. The system moves the Account Deletion Request from queued or running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
11. The system updates the Account Deletion Request. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)
12. The system calculates the next attempt time for the operation. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151)

## Alternative and Exception Flows

- If the deletion operation has no account or no workspace, the process stops with "invariant violated: operation.account_id and operation.workspace_id must not be None". [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90)
- If the condition is not met, the system shows "Account erasure scope is not authorized". [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
- If the workspace does not match the erasure scope, the process stops with "Account erasure scope is not authorized". [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39)
- If the cache scan checkpoint is not a non-negative whole number, the process stops with a value error. [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81)
- If the table checkpoint is not a valid position in the erasure table list, the process stops with a value error. [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128)
- If a table to be erased is not registered to any owner, the process stops with a value error. [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68)
- If the erasure phase does not match any known stage, the process stops with a value error. [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240)
- If the database connection holding the deletion lock has changed, the process stops with "Account deletion lock connection changed". [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
- If the deletion checkpoint changed during cleanup, the process stops with "Account deletion checkpoint changed during cleanup". [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)
- If the owner is missing, the process stops with "invariant violated: owner must not be None". [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36)
- For Google sign-in state or enrollment cache entries, if an entry is larger than 8192 bytes, the process stops with a runtime error. (only when `key.startswith(("auth:google:state:", "auth:google:enrollment:")) and raw is not None`) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95)

## Postconditions

- The system deletes the Account Deletion Request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
- The system moves the Account Deletion Request to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
- The system deletes or updates the Sign-in Session, the Google Sign-In Link, and the Account Owner. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40)
- The system marks the Account Deletion Request as complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
- The system updates the Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
- The system moves the Account Deletion Request from queued or running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- The system updates the Account Deletion Request. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

## Business Rules

- BR-ACC-07: Rejected with "Account deletion lock connection changed" when the database backend process ID of the lock connection has changed [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
- BR-ACC-12: Rejected when a stored OAuth cleanup state entry exceeds 8192 characters in length (only when `key.startswith(("auth:google:state:", "auth:google:enrollment:")) and raw is not None`) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95)
- BR-ACC-16: Rejected with "Account erasure scope is not authorized" when the erasure operation is missing, the owner is missing, or the owner's account state is not 'disabled' [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
- BR-ACC-18: Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the deletion operation has no account or no workspace recorded [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31)
- BR-ACC-21: Rejected with "invariant violated: owner must not be None" when the owner for the erasure operation is missing [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36)
- BR-ACC-25: Rejected (condition: table not found in any registered owner) [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68)
- BR-ACC-31: Rejected when the erasure table checkpoint is not an integer or lies outside the table inventory range [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128)
- BR-ACC-32: Rejected when the Redis erasure continuation is not an integer or is negative [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81)
- BR-ACC-34: Rejected with "Account erasure scope is not authorized" when the workspace in the account erasure request differs from the workspace in its authorized scope [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39)
- BR-ACC-35: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor no longer matches the checkpoint, or its status is no longer running [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)
- BR-ACC-36: Rejected (condition: phase matches no known stage) [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240)
- BR-ACC-38: Account Deletion Request can change from any state to complete. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
- BR-ACC-39: Account Deletion Request can change from any state to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
- BR-ACC-40: Account Deletion Request can change from any state to succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)
- BR-ACC-41: Account Deletion Request can change from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- BR-ACC-43: No calculation logic is specified for this rule. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151)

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
| E4 | `erase_auxiliary_data` [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81) |
| E5 | `_erase_database_stage` [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128) |
| E6 | `_table_owner` [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68) |
| E7 | `erase_account_data` [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240) |
| E8 | `process_account_deletion` [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| E9 | `process_account_deletion` [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) |
| E10 | `finalize_account_erasure` [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) |
| E11 | `erase_auxiliary_data` [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) |
| UC-ACC-05 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
