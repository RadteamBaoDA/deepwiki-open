# Business Rules: Account authentication and account deletion

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ACCO-01 | accountid must be at least 1. [core/auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) | validation | domain |  |
| BR-ACCO-02 | cursor must be at most 512 characters. [modules/tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [modules/tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) | validation | api |  |
| BR-ACCO-03 | The condition of this rule could not be worded in business terms. [core/auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) | validation | api |  |
| BR-ACCO-04 | The condition of this rule could not be worded in business terms. [core/auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | validation | — |  |
| BR-ACCO-05 | The condition of this rule could not be worded in business terms. [core/auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | validation | — |  |
| BR-ACCO-06 | Account Deletion Request can change from any state to complete. [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) | state | — |  |
| BR-ACCO-07 | Account Deletion Request can change from any state to running. [core/auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) | state | — |  |
| BR-ACCO-08 | Account Deletion Request can change from any state to succeeded. [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) | state | — |  |
| BR-ACCO-09 | Account Deletion Request can change from queued, running to failed. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) | state | — |  |
| BR-ACCO-10 | The state is set to the current date and time in UTC. [core/auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) | calculation | — |  |
| BR-ACCO-11 | The condition of this rule could not be worded in business terms. [core/auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) | integrity | db |  |
| BR-ACCO-12 | The condition of this rule could not be worded in business terms. [core/auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ACCO-01 | `validation:AccountSessionRef.account_id:min` [core/auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) |
| BR-ACCO-02 | `TaskFilter.cursor:max_length`, `list_tasks.cursor` [modules/tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [modules/tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) |
| BR-ACCO-03 | `receipt cookie format` Condition: `receipt cookie pattern` [core/auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) |
| BR-ACCO-04 | `status receipt unavailable` Condition: `operation is None` [core/auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| BR-ACCO-05 | `status token invariant` Condition: `token is None` [core/auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| BR-ACCO-06 | `transition:account_deletion_operation:phase_complete` [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| BR-ACCO-07 | `account_deletion.status_running` [core/auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACCO-08 | `transition:account_deletion_operation:status_succeeded` [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACCO-09 | `account_deletion.status_failed` [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACCO-10 | `account_deletion.retry_backoff` [core/auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| BR-ACCO-11 | `account_deletion_operations.account_id` Condition: `accountid unique` [core/auth/deletion_models.py:28-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L28-L28) |
| BR-ACCO-12 | `account_deletion_operations.receipt_hash` Condition: `receipthash unique` [core/auth/deletion_models.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L27-L27) |
