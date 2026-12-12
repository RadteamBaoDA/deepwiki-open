# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
</details>

## Purpose and Scope

The related page is [Flows](key_flows).

The system is an owner-scoped web and API application for strategic goals and tasks. It also handles sign-in, session control, and account deletion for signed-in users.

Sources: [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Configuration Values


| Name | Value or default | Location |
|---|---|---|
| `SESSION_COOKIE` | `"bbd_session"` | core/auth/dependencies.py:18-18 |
| `CSRF_MAX_AGE_SECONDS` | `600` | core/auth/dependencies.py:20-20 |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | core/auth/routes.py:67-67 |
| `_LOGIN_FREE_FAILURES` | `3` | core/auth/routes.py:176-176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | core/auth/routes.py:177-177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | core/auth/routes.py:178-178 |
| `RECEIPT_COOKIE` | `"bbd_account_deletion"` | core/auth/deletion_routes.py:31-31 |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | core/auth/deletion_routes.py:33-33 |
| `MAX_REVISION` | `9_007_199_254_740_991` | modules/goals/public.py:114-114 |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | modules/goals/public.py:115-115 |
| `ERASURE_TABLES` (goals) | `("goals",)` | modules/goals/erasure.py:12-12 |
| `ERASURE_OWNER` (goals) | Built from the goals `ERASURE_TABLES`; no literal default | modules/goals/erasure.py:14-14 |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | modules/tasks/erasure.py:12-12 |
| `enabled` (goals descriptor) | `True` | modules/goals/descriptor.py:16-16 |
| `erasure_order` (goals descriptor) | `60` | modules/goals/descriptor.py:39-39 |
| `id` (tasks descriptor) | `"tasks"` | modules/tasks/descriptor.py:12-12 |
| `version` (tasks descriptor) | `"1.0.0"` | modules/tasks/descriptor.py:14-14 |
| `multi_workspace_enabled` | Read from `context["settings"]`; default not in the provided material | modules/goals/tools.py:67-67 |

They set how many failures are allowed before backoff starts, the maximum backoff, and the window for counting failures. The `ERASURE_TABLES` name appears in two modules with different values. Each module owns its own table list.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14) [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

## Build and Deployment

The layering is described in the component text rather than in build files.

Sources:
- modules/goals/descriptor.py:1-42

## Environments

One setting that differs by environment is referenced: `set_receipt_cookie` reads `secure_cookies` from `request.app.state.settings` when it sets the deletion receipt cookie. The provided material does not give the values of `secure_cookies` for any environment.

Sources: [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55)