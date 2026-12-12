# Business Rules: Account deletion and recovery

## Rules

| Class | Rules |
|---|---|
| validation | 16 |
| state | 7 |
| calculation | 1 |
| integrity | 2 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ACC-01 | Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) | validation | domain |  |
| BR-ACC-02 | Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) | validation | api |  |
| BR-ACC-03 | Rejected when account deletion blockers are present for the owner [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) | validation | — |  |
| BR-ACC-04 | Rejected with "Account deletion lock connection changed" when the connection's current backend PID returned by pg_backend_pid() differs from backend_pid, so the new backend no longer owns the account deletion lock [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) | validation | — |  |
| BR-ACC-05 | Rejected when an account deletion operation already exists for the receipt token (code deletion_preview_required) [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) | validation | — |  |
| BR-ACC-06 | Rejected when the stored OAuth cleanup state exceeds 8192 characters (only when `key.startswith(("auth:google:state:", "auth:google:enrollment:")) and raw is not None`) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) | validation | — |  |
| BR-ACC-07 | Rejected with "Account erasure scope is not authorized" when the erasure operation or the owner is not found, or the owner's account state is not "disabled" [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | validation | — |  |
| BR-ACC-08 | Rejected when no deletion operation is found for the receipt token (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | validation | — |  |
| BR-ACC-09 | Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the deletion operation has no account or no workspace recorded [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) | validation | — |  |
| BR-ACC-10 | Rejected with "invariant violated: owner must not be None" when the owner is not found [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) | validation | — |  |
| BR-ACC-11 | Rejected with "Deletion status unavailable" when the response is not successful [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) | validation | — |  |
| BR-ACC-12 | Rejected (condition: table not found in any registered owner) [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68) | validation | — |  |
| BR-ACC-13 | Rejected when the deletion receipt token is missing from the request (code deletion_preview_required) [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) | validation | — |  |
| BR-ACC-14 | Rejected with "The request could not be completed" (HTTP 500) when the deletion receipt token is missing from the request [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | validation | — |  |
| BR-ACC-15 | Rejected when the erasure table checkpoint is not a whole number or falls outside the range of the account erasure table list [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128) | validation | — |  |
| BR-ACC-16 | Rejected when the Redis erasure scan cursor is not a whole number or is negative [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81) | validation | — |  |
| BR-ACC-17 | Rejected with "Account deletion checkpoint changed during cleanup" when the deletion operation is missing, or its phase, cursor, or running status no longer matches the checkpoint [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) | state | — |  |
| BR-ACC-18 | Rejected (condition: phase matches no known stage) [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240) | state | — |  |
| BR-ACC-19 | Account Deletion Request can change from any state to complete. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) | state | — |  |
| BR-ACC-20 | Account Deletion Request can change from queued, failed to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) | state | — |  |
| BR-ACC-21 | Account Deletion Request can change from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) | state | — |  |
| BR-ACC-22 | Account Deletion Request can change from running to succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) | state | — |  |
| BR-ACC-23 | Account Owner can change from any state to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) | state | — |  |
| BR-ACC-24 | Operation next attempt at is calculated as the current time plus 1 minute. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) | calculation | — |  |
| BR-ACC-25 | Account id must be unique [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) | integrity | db |  |
| BR-ACC-26 | Receipt hash must be unique [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ACC-01 | `AccountSessionRef.account_id (min)` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) |
| BR-ACC-02 | `receipt cookie (pattern)` [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) |
| BR-ACC-03 | `accept account has deletion blockers` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| BR-ACC-04 | `account_deletion.lock_connection_changed` [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| BR-ACC-05 | `accept receipt already bound` [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) |
| BR-ACC-06 | `erase_auxiliary_data:oauth_state_oversized` [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) |
| BR-ACC-07 | `erasure_scope_not_authorized`, `erasure_workspace_mismatch` [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) |
| BR-ACC-08 | `status receipt unavailable` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| BR-ACC-09 | `account_deletion.invariant_account_workspace`, `guard:finalize_account_erasure:account_or_workspace_missing` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) |
| BR-ACC-10 | `guard:finalize_account_erasure:owner_missing` [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) |
| BR-ACC-11 | `readAccountDeletionStatus response not ok` [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) |
| BR-ACC-12 | `table_owner.unregistered_table` [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68) |
| BR-ACC-13 | `accept missing receipt` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| BR-ACC-14 | `status token invariant` raised as `invariant violated: token must not be None` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| BR-ACC-15 | `erase_database_stage.invalid_checkpoint` [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128) |
| BR-ACC-16 | `erase_auxiliary_data:scan_cursor_invalid` [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81) |
| BR-ACC-17 | `account_deletion.checkpoint_changed` [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) |
| BR-ACC-18 | `erase_account_data.unknown_phase` [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240) |
| BR-ACC-19 | `transition:account_deletion_operation:phase_complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| BR-ACC-20 | `account_deletion.status_running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-21 | `account_deletion.status_failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-22 | `transition:account_deletion_operation:status_succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACC-23 | `transition:core/auth/deletion_routes.py:127` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-ACC-24 | `account_deletion.retry_backoff` [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| BR-ACC-25 | `account_id (unique)` [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) |
| BR-ACC-26 | `receipt_hash (unique)` [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) |
