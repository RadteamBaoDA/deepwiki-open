# Business Rules: Account Deletion and Lifecycle

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ACC-01 | Account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) | validation | domain |  |
| BR-ACC-02 | Cursor must be at most 512 characters long [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) | validation | api |  |
| BR-ACC-03 | Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) | validation | api |  |
| BR-ACC-04 | Account deletion proceeds only when no blockers are present. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) | validation | — |  |
| BR-ACC-05 | The condition of this rule could not be worded in business terms. [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) | validation | — |  |
| BR-ACC-06 | The condition of this rule could not be worded in business terms. [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) | validation | — |  |
| BR-ACC-07 | Account erasure is refused as not authorized unless an operation and an owner exist and the owner's account state is disabled. [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) | validation | — |  |
| BR-ACC-08 | The deletion receipt is reported as "deletion_receipt_unavailable" when no erasure operation is found. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | validation | — |  |
| BR-ACC-09 | An invariant violation with the message "invariant violated: operation.account_id and operation.workspace_id must not be None" is raised when an operation is missing its account or workspace identifier. [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) | validation | — |  |
| BR-ACC-10 | The condition of this rule could not be worded in business terms. [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) | validation | — |  |
| BR-ACC-11 | A deletion status request fails with "Deletion status unavailable" when the response indicates success. [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) | validation | — |  |
| BR-ACC-12 | The condition of this rule could not be worded in business terms. [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) | validation | — |  |
| BR-ACC-13 | The system reports the invariant violation "invariant violated: token must not be None" when a required token is missing. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | validation | — |  |
| BR-ACC-14 | The system rejects the request when the current password entered does not match the owner's stored password, with the message 'Password is incorrect.' [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) | validation | — |  |
| BR-ACC-15 | The system rejects an account erasure request with the message 'Account erasure scope is not authorized' when the workspace does not match the workspace named in the erasure scope. [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | validation | — |  |
| BR-ACC-16 | The account deletion checkpoint must remain unchanged during cleanup, and the system rejects the cleanup with the message 'Account deletion checkpoint changed during cleanup' if the operation is missing, its phase or cursor has changed, or it is no longer in the running state. [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) | state | — |  |
| BR-ACC-17 | Account Deletion Request can change from any state to complete. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) | state | — |  |
| BR-ACC-18 | Account Deletion Request can change from any state to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) | state | — |  |
| BR-ACC-19 | Account Deletion Request can change from any state to succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) | state | — |  |
| BR-ACC-20 | Account Deletion Request can change from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) | state | — |  |
| BR-ACC-21 | The record is stamped with the current UTC date and time when this rule runs. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) | calculation | — |  |
| BR-ACC-22 | Account id must be unique [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) | integrity | db |  |
| BR-ACC-23 | Receipt hash must be unique [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ACC-01 | `AccountSessionRef.account_id (min)` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) |
| BR-ACC-02 | `TaskFilter.cursor (max_length)`, `cursor (max_length)` [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) |
| BR-ACC-03 | `receipt cookie (pattern)` [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) |
| BR-ACC-04 | `accept account has deletion blockers` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| BR-ACC-05 | `account_deletion.lock_connection_changed` Condition: `connection.scalar(...) != backend_pid` [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| BR-ACC-06 | `accept receipt already bound` Condition: `existing is not None` [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) |
| BR-ACC-07 | `erasure_scope_not_authorized` [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) |
| BR-ACC-08 | `status receipt unavailable` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| BR-ACC-09 | `account_deletion.invariant_account_workspace`, `guard:finalize_account_erasure:account_or_workspace_missing` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) |
| BR-ACC-10 | `guard:finalize_account_erasure:owner_missing` Condition: `owner is None` [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) |
| BR-ACC-11 | `readAccountDeletionStatus response not ok` [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) |
| BR-ACC-12 | `accept missing receipt` Condition: `token is None` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| BR-ACC-13 | `status token invariant` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| BR-ACC-14 | `accept password incorrect` [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) |
| BR-ACC-15 | `erasure_workspace_mismatch` [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) |
| BR-ACC-16 | `account_deletion.checkpoint_changed` [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) |
| BR-ACC-17 | `transition:account_deletion_operation:phase_complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| BR-ACC-18 | `account_deletion.status_running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-19 | `transition:account_deletion_operation:status_succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACC-20 | `account_deletion.status_failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-21 | `account_deletion.retry_backoff` [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| BR-ACC-22 | `account_id (unique)` [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) |
| BR-ACC-23 | `receipt_hash (unique)` [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) |
