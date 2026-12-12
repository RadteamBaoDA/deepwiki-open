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
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

This page lists the configurable values that control platform behavior across the goals and tasks modules and the core auth package. The page links to [Key Flows](key_flows) for the user-facing flows that these values affect.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114)

## Configuration Values

`ERASURE_TABLES` is defined in both the goals and tasks modules, and each definition applies only to its own module.

| Name | Value | Module |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py |
| `CSRF_MAX_AGE_SECONDS` | `600` | core/auth/dependencies.py |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | core/auth/routes.py |
| `_LOGIN_FREE_FAILURES` | `3` | core/auth/routes.py |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | core/auth/routes.py |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | core/auth/routes.py |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` (604800) | core/auth/deletion_routes.py |
| `MAX_REVISION` | `9_007_199_254_740_991` | modules/goals/public.py |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | modules/goals/public.py |
| `ERASURE_TABLES` (goals) | `("goals",)` | modules/goals/erasure.py |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | modules/tasks/erasure.py |
| `enabled` (goals descriptor) | `True` | modules/goals/descriptor.py |
| `erasure_order` (goals descriptor) | `60` | modules/goals/descriptor.py |
| `id` (tasks descriptor) | `tasks` | modules/tasks/descriptor.py |
| `version` (tasks descriptor) | `1.0.0` | modules/tasks/descriptor.py |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

The following values are read from settings or from configuration in the auth code.

- `multi_workspace_enabled`, read from `settings` by the goal agent tool and by the session resolver.
- `session_idle_hours`, read with `getattr` in the session resolver. Its absence disables the idle check.
- `public_origin`, compared against the request `Origin` header for write requests.
- `secure_cookies`, which sets the `secure` flag on the receipt cookie.
- Google client credentials, used when building the Google OpenID Connect client.

Sources: [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

`ERASURE_OWNER` is built from the goals `ERASURE_TABLES` value and has no separate default.

Sources: [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14)

## Build and Deployment

It has no build scripts, container definitions, CI configuration, or deployment steps, so this section cannot describe how the repository is built or deployed.

Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32) [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Environments

The settings that most likely vary by environment are `public_origin`, `secure_cookies`, and the Google client credentials.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)