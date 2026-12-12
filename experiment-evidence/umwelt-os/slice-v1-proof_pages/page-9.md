# Account Deletion Workflow

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/erasure_contracts.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/erasure_contracts.py)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
</details>

# Account Deletion Workflow

The account deletion workflow erases a user account and its owned data asynchronously. A deletion request is persisted as an `AccountDeletionOperation` row, and a background worker in `core/auth/deletion_worker.py` claims and processes those rows. Progress is checkpointed through the operation's `status` and `phase` fields, and failures are recorded as safe, retryable states rather than leaving partial work undocumented. The frontend account module provides a confirmation dialog that gates the request.

The provided context covers the worker, the operation state transitions exercised by unit tests, the frontend confirmation UI, and the connector cleanup that runs alongside erasure. The context does not include the request-creation service, the erasure implementation in `core/auth/deletion_cleanup.py`, or the status view in `deletion-status.tsx`. Behavior in those areas is therefore not documented here.

## Worker Scheduling

The worker selects a bounded batch of pending operations, commits the selection, and then processes each operation independently. An operation is eligible when its status is not `succeeded` and its `next_attempt_at` is due. Results are ordered by `next_attempt_at` and limited to four rows per tick.

```python
await session.scalars(
    select(AccountDeletionOperation.id)
    .where(
        AccountDeletionOperation.status != "succeeded",
        AccountDeletionOperation.next_attempt_at <= datetime.now(UTC),
    )
    .order_by(AccountDeletionOperation.next_attempt_at)
    .limit(4)
)
...
await session.commit()
count = 0
for operation_id in ids:
    count += await process_account_deletion(ctx, operation_id)
return count
```

Sources: [core/auth/deletion_worker.py:187-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L203)

The function returns the number of operations that completed in the batch. The per-operation work is delegated to `process_account_deletion`, so one failing operation does not prevent others in the same batch from being attempted.

## Operation Processing and Safe Failure

`process_account_deletion` claims the operation, runs erasure, and records the outcome. The unit test shows the expected behavior when an erasure step reports incomplete auxiliary cleanup:

- `erase_account_data` is patched to return `ErasureProgress("auxiliary")`.
- The function returns `False`.
- The operation ends with `status == "failed"` and `phase == "queued"`, so it can be retried.
- The session commits exactly twice: once for the running claim and once for the safe failure. No progress checkpoint is written.

```mermaid
sequenceDiagram
    autonumber
    participant W as Deletion worker
    participant DB as Database
    participant P as process_account_deletion
    participant E as erase_account_data
    W->>DB: Select due operations (limit 4)
    W->>DB: Commit selection
    loop each operation id
        W->>P: process_account_deletion(ctx, id)
        P->>DB: Claim operation (status running), commit
        P->>E: Erase account data
        alt Auxiliary cleanup incomplete
            E-->>P: ErasureProgress("auxiliary")
            P->>DB: Set status failed, phase queued, commit
            P-->>W: False
        else Erasure complete
            E-->>P: Complete
            P->>DB: Mark succeeded
            P-->>W: True
        end
    end
```

Sources: [core/auth/deletion_worker.py:187-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L203), [tests/unit/core/test_account_deletion_auth.py:223-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_account_deletion_auth.py#L223-L235)

The diagram shows the claim and failure path as tested. The success branch is inferred from the worker's return count and is not shown directly in the provided tests.

## Frontend Confirmation Flow

The account deletion UI requires two inputs before submission: the current password and the literal string `DELETE`. The password field uses `autoComplete="current-password"` with `maxLength={128}`. Both fields are disabled while the mutation is pending. Errors are shown in an element with `role="alert"`.

```mermaid
flowchart TD
    A[Click Delete my account] --> B[Open alertdialog]
    B --> C[Enter current password]
    C --> D[Type DELETE exactly]
    D --> E{Confirmation matches?}
    E -- No --> F[Submit stays disabled]
    E -- Yes --> G[Submit enabled]
    G --> H[POST with X-CSRF-Token]
    H --> I[Clear password field]
```

The test checks each step: it confirms the workspace count message appears, keeps submit disabled for `delete`, enables it for `DELETE`, verifies the `X-CSRF-Token` header on the POST request, and expects the password field to be cleared afterward.

Sources: [apps/web/src/modules/account/account-deletion.tsx:98-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L98-L121), [apps/web/src/modules/account/account-deletion.test.tsx:107-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.test.tsx#L107-L124)

## Provider Credential Removal During Connector Cleanup

Connector cleanup runs alongside account erasure. When a provider credential is removed, the activation route creates a delete intent. If no intent is created and an existing credential operation is still active, the route rejects the change with HTTP 409 until that operation settles. When an intent is created, the route marks the record with `error_code = "credential_delete_pending"` before committing.

```python
if intent is None:
    existing = await provisioning.get_managed_credential(...)
    if existing is not None and existing.credential_id is not None:
        raise HTTPException(
            status_code=409,
            detail="Provider credential operation cannot be changed until its current operation settles",
        )
    updated.error_code = None
else:
    updated, _, _ = intent
    updated.error_code = "credential_delete_pending"
return await _commit_removal(...)
```

Sources: [modules/connectors/provisioning/_routes/activation.py:803-844](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L803-L844)

The reconcile worker processes credential deletions and workflow drives in separate loops. Each step runs in its own session. On `DomainError` or `HTTPException`, the session is rolled back, and the error is re-raised only when its status code is not in `_DENIED`. Denied outcomes are therefore absorbed so the loop continues.

Sources: [modules/connectors/_worker/reconcile.py:522-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/reconcile.py#L522-L544)

## Related Session Revocation

Individual session revocation in `core/auth/routes.py` is a separate endpoint but uses the same ownership scoping. It rejects malformed IDs (length not 16) and the current session (409), deletes only sessions owned by the caller that match the ID prefix, commits, and returns 404 when no row is removed. It records a `session_revoke` audit event.

Sources: [core/auth/routes.py:1258-1278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1258-L1278)

## Summary

The account deletion workflow combines a bounded, retry-safe background worker, explicit failure states that preserve retryability, a frontend that requires password and typed confirmation with CSRF protection, and connector-side cleanup that blocks conflicting credential operations. Together these ensure deletion either completes or lands in a recoverable state. Several components named in the file list, including the erasure logic and status UI, were not available in the provided context and should be documented from their own sources.