# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
</details>

## Purpose and Scope

This page lists the configuration values that govern the application's runtime behavior across its modules and layers. The outline also covers build and deployment and the environments the configuration is set up for.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

## Configuration Values

Two entries have no default in the context: `ERASURE_OWNER` is built from the goals erasure table list, and `multi_workspace_enabled` is read from settings.

| Name | Default | Location |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | core/auth/dependencies.py:20-20 |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | modules/tasks/erasure.py:12-12 |
| `ERASURE_TABLES` (goals) | `("goals",)` | modules/goals/erasure.py:12-12 |
| `ERASURE_OWNER` | Not stated; built from the goals `ERASURE_TABLES` | modules/goals/erasure.py:14-14 |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | modules/goals/public.py:115-115 |
| `MAX_REVISION` | 9_007_199_254_740_991 | modules/goals/public.py:114-114 |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | core/auth/routes.py:67-67 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py:31-31 |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 (604800) | core/auth/deletion_routes.py:33-33 |
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py:18-18 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | core/auth/routes.py:178-178 |
| `_LOGIN_FREE_FAILURES` | 3 | core/auth/routes.py:176-176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | core/auth/routes.py:177-177 |
| `multi_workspace_enabled` | Not stated in context | modules/goals/tools.py:67-67 |
| `goals.enabled` | True | modules/goals/descriptor.py:16-16 |
| `goals.erasure_order` | 60 | modules/goals/descriptor.py:39-39 |
| `tasks.id` | `tasks` | modules/tasks/descriptor.py:12-12 |
| `tasks.version` | 1.0.0 | modules/tasks/descriptor.py:14-14 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67); [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67); [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

The login throttling values in `core/auth/routes.py` work together. The first 3 failures (`_LOGIN_FREE_FAILURES`) are not delayed. Failures are counted within a 3600-second window (`_LOGIN_FAILURE_WINDOW_SECONDS`), and the backoff is capped at 900 seconds (`_LOGIN_MAX_BACKOFF_SECONDS`).

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178)

The erasure table constants are scoped per module. Each module declares its own `ERASURE_TABLES`, and the goals descriptor sets `erasure_order` to 60. The erasure module's docstring says callers must validate the persisted deletion operation before acting on these tables.

Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14); [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14); [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39)

## Build and Deployment

It contains no build scripts, packaging steps, container definitions, or deployment targets. The configuration values above are the only deployment-relevant information available here.

Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

## Environments

The values above appear as code-level defaults. The only explicit on/off switch in the context is `goals.enabled`, which defaults to True.

Sources: [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16)