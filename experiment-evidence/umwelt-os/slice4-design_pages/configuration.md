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
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
</details>

## Purpose and Scope

This page lists the configuration values that control the application's runtime behavior across its backend and web components. It also covers build and deployment, and the environments the configuration applies to. It does not describe the build pipeline, deployment steps, or environment definitions.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Configuration Values


| Name | Default or value | Defined in |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py |
| `CSRF_MAX_AGE_SECONDS` | `600` | core/auth/dependencies.py |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` (604800 seconds) | core/auth/deletion_routes.py |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | core/auth/routes.py |
| `_LOGIN_FREE_FAILURES` | `3` | core/auth/routes.py |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | core/auth/routes.py |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | core/auth/routes.py |
| `MAX_REVISION` | `9_007_199_254_740_991` | modules/goals/public.py |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | modules/goals/public.py |
| `goals.enabled` | `True` | modules/goals/descriptor.py |
| `goals.erasure_order` | `60` | modules/goals/descriptor.py |
| `goals` erasure `ERASURE_TABLES` | `("goals",)` | modules/goals/erasure.py |
| `tasks.id` | `tasks` | modules/tasks/descriptor.py |
| `tasks.version` | `1.0.0` | modules/tasks/descriptor.py |
| `tasks` erasure `ERASURE_TABLES` | `("tasks",)` | modules/tasks/erasure.py |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

The login throttling values work together. The first 3 failures in the window are free. After that, the backoff grows up to a cap of 900 seconds. Failures are counted over a 3600-second window. `ERASURE_OWNER` is also defined in modules/goals/erasure.py. It is an `AccountErasureOwner` object built from the goals table tuple, not a plain value.

Sources: [core/auth/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L148) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14)

These are `multi_workspace_enabled`, `public_origin`, `secure_cookies`, and `session_idle_hours`. `multi_workspace_enabled` is passed to account lookup and to the goals tools. `public_origin` is the origin that request `Origin` headers are compared against. `secure_cookies` sets the `Secure` flag on the receipt cookie. `session_idle_hours` is checked only when it is an integer. The Google OAuth client takes its client credentials from settings.

Sources: [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

## Build and Deployment

It contains no build manifests, container definitions, CI configuration, or deployment scripts. The recovery routine purges expired succeeded operations and runs up to four pending operations.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Environments

The settings that most likely differ between deployments are `public_origin` and `secure_cookies`.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55)