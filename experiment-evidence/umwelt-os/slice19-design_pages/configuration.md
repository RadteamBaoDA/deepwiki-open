# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
</details>

## Purpose and Scope

This page documents the configuration values that control the system's behavior: the constants and settings the code reads, and their defaults. Build and deployment steps and environment-specific setup are outside the context, so those sections state that no details are available.

Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Configuration Values

| Name | Default | Defined in |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | `core/auth/dependencies.py:20-20` |
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py:18-18` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py:31-31` |
| `RECEIPT_SECONDS` | 7 × 24 × 3600 (604800) | `core/auth/deletion_routes.py:33-33` |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | `core/auth/routes.py:67-67` |
| `_LOGIN_FREE_FAILURES` | 3 | `core/auth/routes.py:176-176` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | `core/auth/routes.py:177-177` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | `core/auth/routes.py:178-178` |
| `MAX_REVISION` | 9_007_199_254_740_991 | `modules/goals/public.py:114-114` |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | `modules/goals/public.py:115-115` |
| `ERASURE_TABLES` (goals) | `("goals",)` | `modules/goals/erasure.py:12-12` |
| `ERASURE_OWNER` | No default in context | `modules/goals/erasure.py:14-14` |
| `multi_workspace_enabled` | No default in context | `modules/goals/tools.py:67-67` |
| `enabled` (goals descriptor) | `True` | `modules/goals/descriptor.py:16-16` |
| `erasure_order` (goals descriptor) | 60 | `modules/goals/descriptor.py:39-39` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | `modules/tasks/erasure.py:12-12` |
| `id` (tasks descriptor) | `tasks` | `modules/tasks/descriptor.py:12-12` |
| `version` (tasks descriptor) | `1.0.0` | `modules/tasks/descriptor.py:14-14` |

The login throttle uses three free failures, a backoff capped at 900 seconds, and a 3600-second failure window. The CSRF cookie's expiry must fall within `CSRF_MAX_AGE_SECONDS` of the current time.

Some values are read from the `Settings` object rather than defined as constants. These include `public_origin`, which request origins are compared against after trailing slashes are trimmed, `secure_cookies`, which controls the receipt cookie's `secure` flag, and `session_idle_hours`, which sets the idle timeout for sessions.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20), [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31), [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176), [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177), [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178), [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114), [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115), [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12), [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12), [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

## Build and Deployment

Not covered by the indexed sources.

Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

## Environments

The settings described above are read at runtime.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

