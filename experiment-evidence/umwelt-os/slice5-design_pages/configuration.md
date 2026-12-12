# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
</details>

## Purpose and Scope

This page documents the configuration values that operate the application. It covers the 18 values the code reads, with their defaults, and the module descriptor settings that control registration and account erasure. The page is scoped to configuration.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

## Configuration Values


| Name | Value (default) | Defined in |
|---|---|---|
| CSRF_MAX_AGE_SECONDS | 600 | core/auth/dependencies.py |
| ERASURE_TABLES (tasks) | ("tasks",) | modules/tasks/erasure.py |
| GOAL_EXPORT_PAGE_BYTES | 16_777_216 | modules/goals/public.py |
| MAX_REVISION | 9_007_199_254_740_991 | modules/goals/public.py |
| OWNER_LOCK_WAIT_SECONDS | 3.0 | core/auth/routes.py |
| RECEIPT_COOKIE | "bbd_account_deletion" | core/auth/deletion_routes.py |
| RECEIPT_SECONDS | 7 * 24 * 3600 | core/auth/deletion_routes.py |
| SESSION_COOKIE | "bbd_session" | core/auth/dependencies.py |
| _LOGIN_FAILURE_WINDOW_SECONDS | 3600 | core/auth/routes.py |
| _LOGIN_FREE_FAILURES | 3 | core/auth/routes.py |
| _LOGIN_MAX_BACKOFF_SECONDS | 900 | core/auth/routes.py |
| ERASURE_OWNER (goals) | AccountErasureOwner(ERASURE_TABLES); no literal value | modules/goals/erasure.py |
| ERASURE_TABLES (goals) | ("goals",) | modules/goals/erasure.py |
| multi_workspace_enabled | No default shown in the context | modules/goals/tools.py |
| goals.enabled | True | modules/goals/descriptor.py |
| goals.erasure_order | 60 | modules/goals/descriptor.py |
| tasks.id | "tasks" | modules/tasks/descriptor.py |
| tasks.version | "1.0.0" | modules/tasks/descriptor.py |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67); [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67); [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

The login throttling values work together. The first 3 failures (`_LOGIN_FREE_FAILURES`) are not delayed. Further failures back off up to 900 seconds (`_LOGIN_MAX_BACKOFF_SECONDS`), and failures are counted within a 3600-second window (`_LOGIN_FAILURE_WINDOW_SECONDS`).

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178)

The CSRF token validation rejects a cookie whose expiry is already past or more than `CSRF_MAX_AGE_SECONDS` in the future.

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Account deletion receipts are held in the `RECEIPT_COOKIE` cookie for `RECEIPT_SECONDS` (7 days). The cookie is HTTP-only.

Sources: [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55)

## Build and Deployment

No build tooling, deployment steps, or pipeline definitions are included in the sources reviewed for this page, so this section cannot be documented from the current sources. The reviewed code covers authentication, goals, and tasks.

Sources: core/auth/service.py:1-32, modules/goals/descriptor.py:1-42, modules/tasks/descriptor.py:1-41

## Environments

The only environment-related setting visible is the cookie security flag, which is read from the application settings (`secure_cookies`) rather than a fixed default. Per-environment values are not listed.

Sources: [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55)