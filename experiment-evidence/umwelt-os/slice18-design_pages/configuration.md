# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
</details>

## Purpose and Scope

The view is partial: it includes the account, goals, and tasks web modules, the core auth package, the backend goals and tasks modules, and their tests. For the user-facing flows these settings support, see [Key flows](key_flows).

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Configuration Values

The code reads the values below. Most are module-level constants in the file named in the table, and the in-code value is the default shown. These are code defaults and may be overridden elsewhere. The `ERASURE_TABLES` name appears in two modules with different values; each applies only to its own module.

| Name | Default | Defined in |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py:18 |
| `CSRF_MAX_AGE_SECONDS` | `600` | core/auth/dependencies.py:20 |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | core/auth/routes.py:67 |
| `_LOGIN_FREE_FAILURES` | `3` | core/auth/routes.py:176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | core/auth/routes.py:177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | core/auth/routes.py:178 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py:31 |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` (604800) | core/auth/deletion_routes.py:33 |
| `MAX_REVISION` | `9_007_199_254_740_991` | modules/goals/public.py:114 |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | modules/goals/public.py:115 |
| `ERASURE_TABLES` (goals) | `("goals",)` | modules/goals/erasure.py:12 |
| `ERASURE_OWNER` | Built from the goals `ERASURE_TABLES`; no literal value | modules/goals/erasure.py:14 |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | modules/tasks/erasure.py:12 |
| `enabled` (goals descriptor) | `True` | modules/goals/descriptor.py:16 |
| `erasure_order` (goals descriptor) | `60` | modules/goals/descriptor.py:39 |
| `id` (tasks descriptor) | `"tasks"` | modules/tasks/descriptor.py:12 |
| `version` (tasks descriptor) | `"1.0.0"` | modules/tasks/descriptor.py:14 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

Several values are read from a `Settings` object rather than defined as constants.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

## Build and Deployment

The README and build files were empty, so the build and deployment steps cannot be described from this view.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

Module registration is the only deployment-related structure visible here. Each module declares descriptor metadata, including id, version, dependencies, routes, events, and tools, for core registration. Account-deletion recovery also runs at sweep time: `recover_account_deletions` purges expired succeeded operations and advances up to four pending operations.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Environments

The settings that could differ between deployments are the ones read from `Settings` (see Configuration Values). These include the public origin used for request origin checks, the secure-cookie flag, the idle-session limit, and the multi-workspace switch.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51) [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)