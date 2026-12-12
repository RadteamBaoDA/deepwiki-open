# Configuration

# Configuration

## Purpose and Scope

This page lists the configuration values that the repository reads and uses to run the web app and the core layer. It covers the four outline topics: configuration values, build and deployment, and environments. The context contains only the configuration values, so the build, deployment, and environment sections state what is missing rather than describe a process. For the overall structure of the system, see [Architecture](architecture).

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12)

## Configuration Values

The table lists each value found in the context, with its literal value or default, and where it is defined. Values read from `settings` have no default in the context, so the table marks them as such.

| Name | Value or default | Defined at |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | core/auth/dependencies.py:20-20 |
| `ERASURE_TABLES` (tasks module) | `("tasks",)` | modules/tasks/erasure.py:12-12 |
| `ERASURE_TABLES` (goals module) | `("goals",)` | modules/goals/erasure.py:12-12 |
| `ERASURE_OWNER` | No literal value; assigned `AccountErasureOwner(ERASURE_TABLES)` | modules/goals/erasure.py:14-14 |
| `GOAL_EXPORT_PAGE_BYTES` | 16777216 (16 MiB) | modules/goals/public.py:115-115 |
| `MAX_REVISION` | 9007199254740991 | modules/goals/public.py:114-114 |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | core/auth/routes.py:67-67 |
| `RECEIPT_COOKIE` | `"bbd_account_deletion"` | core/auth/deletion_routes.py:31-31 |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` (604800) | core/auth/deletion_routes.py:33-33 |
| `SESSION_COOKIE` | `"bbd_session"` | core/auth/dependencies.py:18-18 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | core/auth/routes.py:178-178 |
| `_LOGIN_FREE_FAILURES` | 3 | core/auth/routes.py:176-176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | core/auth/routes.py:177-177 |
| `session_lifetime_hours` | Read from `settings`; no default in context | core/auth/routes.py:686-686 |
| `multi_workspace_enabled` | Read from `context["settings"]`; no default in context | modules/goals/tools.py:67-67 |
| `goals.enabled` | `True` | modules/goals/descriptor.py:16-16 |
| `goals.erasure_order` | 60 | modules/goals/descriptor.py:39-39 |
| `tasks.id` | `"tasks"` | modules/tasks/descriptor.py:12-12 |
| `tasks.version` | `"1.0.0"` | modules/tasks/descriptor.py:14-14 |

The `_LOGIN_*` values control login failure handling: three failures are free, and the backoff is capped at 900 seconds within a 3600-second window. The context does not give the backoff formula. `ERASURE_TABLES` is defined in both the tasks and goals modules, each with its own table name.

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14) [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) [core/auth/routes.py:686-686](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L686-L686) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12) [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)

## Build and Deployment

The context does not describe how the repository is built or deployed. It contains no build scripts, packaging files, container definitions, or deployment pipeline steps. The only build-related value present is the `tasks.version` descriptor field, set to `"1.0.0"`, which is a module version and not a build setting.

Sources: [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)

## Environments

The context does not name any environments, such as development, test, or production, and it contains no per-environment overrides. Most values in the table are fixed literals in code. Two values, `session_lifetime_hours` and `multi_workspace_enabled`, are read from `settings`. Their values for each environment would come from a settings source that is not included in the context.

Sources: [core/auth/routes.py:686-686](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L686-L686) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)