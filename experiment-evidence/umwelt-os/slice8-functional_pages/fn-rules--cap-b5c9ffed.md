# Business Rules: Account deletion and erasure

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ACC-01 | Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) | validation | domain |  |
| BR-ACC-02 | Userinfo email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) | validation | api |  |
| BR-ACC-03 | Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) | validation | api |  |
| BR-ACC-04 | State must be at most 256 characters long [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) | validation | api |  |
| BR-ACC-05 | Userinfo sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) | validation | api |  |
| BR-ACC-06 | Rejected when the account has one or more deletion blockers [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) | validation | — |  |
| BR-ACC-07 | Rejected with "Account deletion lock connection changed" when the database backend process ID of the lock connection has changed [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) | validation | — |  |
| BR-ACC-08 | Rejected when a deletion operation already exists for this receipt (code deletion_preview_required) [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) | validation | — |  |
| BR-ACC-09 | The condition of this rule could not be worded in business terms. [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109) | validation | — |  |
| BR-ACC-10 | Rejected when the identity is missing or belongs to an owner other than the current owner [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920) | validation | — |  |
| BR-ACC-11 | Rejected when the owner identifier is not an integer or is a boolean [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944) | validation | — |  |
| BR-ACC-12 | Rejected when a stored OAuth cleanup state entry exceeds 8192 characters in length (only when `key.startswith(("auth:google:state:", "auth:google:enrollment:")) and raw is not None`) [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) | validation | — |  |
| BR-ACC-13 | Rejected when the Google identity is already linked to a different owner account [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953) | validation | — |  |
| BR-ACC-14 | Rejected (condition: normalize account email raises ValueError) [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) | validation | — |  |
| BR-ACC-15 | Rejected when the Google user information returned by the provider fails validity checks [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) | validation | — |  |
| BR-ACC-16 | Rejected with "Account erasure scope is not authorized" when the erasure operation is missing, the owner is missing, or the owner's account state is not 'disabled' [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) | validation | — |  |
| BR-ACC-17 | Rejected when no deletion operation is found for the presented receipt token (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | validation | — |  |
| BR-ACC-18 | Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the deletion operation has no account or no workspace recorded [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) | validation | — |  |
| BR-ACC-19 | The condition of this rule could not be worded in business terms. [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916) | validation | — |  |
| BR-ACC-20 | Rejected when the owner for the linked session is missing [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957) | validation | — |  |
| BR-ACC-21 | Rejected with "invariant violated: owner must not be None" when the owner for the erasure operation is missing [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) | validation | — |  |
| BR-ACC-22 | Rejected with "Deletion status unavailable" when the deletion status response is not ok [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) | validation | — |  |
| BR-ACC-23 | Rejected when the enrollment proof is not stored [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) | validation | — |  |
| BR-ACC-24 | Rejected when the subject is already linked to a different owner, or the owner's existing Google identity has a different issuer or subject [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979) | validation | — |  |
| BR-ACC-25 | Rejected (condition: table not found in any registered owner) [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68) | validation | — |  |
| BR-ACC-26 | Rejected when the invitation target email differs from the Google account email [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) | validation | — |  |
| BR-ACC-27 | Rejected when no receipt token is present on the request (code deletion_preview_required) [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) | validation | — |  |
| BR-ACC-28 | Rejected with "invariant violated: token must not be None" when no receipt token is present on the request [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | validation | — |  |
| BR-ACC-29 | Rejected when the Google transaction is not a valid dictionary, its purpose is not login, link, or invitation, its binding is missing, empty, or does not match the binding cookie, or Google sign-in is not configured [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) | validation | — |  |
| BR-ACC-30 | The condition of this rule could not be worded in business terms. [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971) | validation | — |  |
| BR-ACC-31 | Rejected when the erasure table checkpoint is not an integer or lies outside the table inventory range [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128) | validation | — |  |
| BR-ACC-32 | Rejected when the Redis erasure continuation is not an integer or is negative [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81) | validation | — |  |
| BR-ACC-33 | Rejected with "Password is incorrect" when the supplied current password does not match the owner's stored password [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) | validation | — |  |
| BR-ACC-34 | Rejected with "Account erasure scope is not authorized" when the workspace in the account erasure request differs from the workspace in its authorized scope [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | validation | — |  |
| BR-ACC-35 | Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor no longer matches the checkpoint, or its status is no longer running [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) | state | — |  |
| BR-ACC-36 | Rejected (condition: phase matches no known stage) [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240) | state | — |  |
| BR-ACC-37 | Rejected with "Authentication is temporarily unavailable" (condition: RedisError or TimeoutError raised while taking OAuth state) [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) | state | — |  |
| BR-ACC-38 | Account Deletion Request can change from any state to complete. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) | state | — |  |
| BR-ACC-39 | Account Deletion Request can change from any state to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) | state | — |  |
| BR-ACC-40 | Account Deletion Request can change from any state to succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) | state | — |  |
| BR-ACC-41 | Account Deletion Request can change from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) | state | — |  |
| BR-ACC-42 | Account Owner can change from any state to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) | state | — |  |
| BR-ACC-43 | No calculation logic is specified for this rule. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) | calculation | — |  |
| BR-ACC-44 | Account id must be unique [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) | integrity | db |  |
| BR-ACC-45 | Receipt hash must be unique [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ACC-01 | `AccountSessionRef.account_id (min)` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) |
| BR-ACC-02 | `userinfo.email_verified (custom)` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) |
| BR-ACC-03 | `receipt cookie (pattern)` [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) |
| BR-ACC-04 | `state (max_length)` [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) |
| BR-ACC-05 | `userinfo.sub (max_length)` [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| BR-ACC-06 | `accept account has deletion blockers` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| BR-ACC-07 | `account_deletion.lock_connection_changed` [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| BR-ACC-08 | `accept receipt already bound` [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) |
| BR-ACC-09 | `guard:owner-inactive-after-lock` Condition: `await get_active_account( session, owner.id, multi_workspace_enabled=settings.multi_workspace_enabled ) is None` [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109) |
| BR-ACC-10 | `rule.guard:_google_login_branch:918` [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920) |
| BR-ACC-11 | `rule.guard:_google_link_branch:943` [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944) |
| BR-ACC-12 | `erase_auxiliary_data:oauth_state_oversized` [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) |
| BR-ACC-13 | `rule.guard:_google_link_branch:951` [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953) |
| BR-ACC-14 | `guard:email-normalization-failed` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| BR-ACC-15 | `guard:userinfo-invalid` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| BR-ACC-16 | `erasure_scope_not_authorized` [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) |
| BR-ACC-17 | `status receipt unavailable` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| BR-ACC-18 | `account_deletion.invariant_account_workspace`, `guard:finalize_account_erasure:account_or_workspace_missing` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_worker.py:28-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L28-L31) |
| BR-ACC-19 | `rule.guard:_google_login_branch:906` Condition: `owner is None or await get_active_account( session, owner.id, multi_workspace_enabled=settings.multi_workspace_enabled, ) is None` [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916) |
| BR-ACC-20 | `rule.guard:_google_link_branch:955` [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957) |
| BR-ACC-21 | `guard:finalize_account_erasure:owner_missing` [auth/deletion_worker.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L35-L36) |
| BR-ACC-22 | `readAccountDeletionStatus response not ok` [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) |
| BR-ACC-23 | `rule.guard:_google_invitation_branch:870` [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) |
| BR-ACC-24 | `guard:identity-owner-or-issuer-mismatch` [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979) |
| BR-ACC-25 | `table_owner.unregistered_table` [auth/deletion_cleanup.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L68-L68) |
| BR-ACC-26 | `rule.guard:_google_invitation_branch:851` [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) |
| BR-ACC-27 | `accept missing receipt` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| BR-ACC-28 | `status token invariant` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| BR-ACC-29 | `guard:binding-or-transaction-invalid` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| BR-ACC-30 | `guard:session-hash-or-active-account` Condition: `transaction.get("session_hash") != auth.token_hash or await get_active_account( session, owner.id, multi_workspace_enabled=settings.multi_workspace_enabled, ) is None` [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971) |
| BR-ACC-31 | `erase_database_stage.invalid_checkpoint` [auth/deletion_cleanup.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L127-L128) |
| BR-ACC-32 | `erase_auxiliary_data:scan_cursor_invalid` [auth/deletion_auxiliary.py:80-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L80-L81) |
| BR-ACC-33 | `accept password incorrect` [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) |
| BR-ACC-34 | `erasure_workspace_mismatch` [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) |
| BR-ACC-35 | `account_deletion.checkpoint_changed` [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) |
| BR-ACC-36 | `erase_account_data.unknown_phase` [auth/deletion_cleanup.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L240-L240) |
| BR-ACC-37 | `guard:redis-unavailable` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| BR-ACC-38 | `transition:account_deletion_operation:phase_complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| BR-ACC-39 | `account_deletion.status_running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-40 | `transition:account_deletion_operation:status_succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACC-41 | `account_deletion.status_failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-42 | `transition:core/auth/deletion_routes.py:127` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-ACC-43 | `account_deletion.retry_backoff` [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| BR-ACC-44 | `account_id (unique)` [auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) |
| BR-ACC-45 | `receipt_hash (unique)` [auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) |
