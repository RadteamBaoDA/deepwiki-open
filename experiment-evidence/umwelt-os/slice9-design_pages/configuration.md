# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
</details>

## Purpose and Scope

This page lists the configuration values that the repository reads, which affect authentication, persistence, and feature behavior. The page is linked to [Key Flows](key_flows) for the runtime behavior that these values control.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14)

## Configuration Values

The default is the literal value in the code.

| Symbol | Default or value | Area | Location |
|---|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | CSRF token lifetime | core/auth/dependencies.py:20 |
| `SESSION_COOKIE` | `bbd_session` | Session cookie name | core/auth/dependencies.py:18 |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | Owner session lock wait | core/auth/routes.py:67 |
| `_LOGIN_FREE_FAILURES` | 3 | Login failures before backoff | core/auth/routes.py:176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | Maximum login backoff | core/auth/routes.py:177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | Login failure window | core/auth/routes.py:178 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Deletion receipt cookie name | core/auth/deletion_routes.py:31 |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 (604800) | Deletion receipt lifetime | core/auth/deletion_routes.py:33 |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | Tables owned by the tasks module | modules/tasks/erasure.py:12 |
| `ERASURE_TABLES` (goals) | `("goals",)` | Tables owned by the goals module | modules/goals/erasure.py:12 |
| `ERASURE_OWNER` | Built from the goals `ERASURE_TABLES`; no literal default | Goals erasure owner | modules/goals/erasure.py:14 |
| `MAX_REVISION` | 9_007_199_254_740_991 | Maximum goal revision | modules/goals/public.py:114 |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | Goal export page size in bytes | modules/goals/public.py:115 |
| `enabled` (goals descriptor) | `True` | Goals module enabled flag | modules/goals/descriptor.py:16 |
| `erasure_order` (goals descriptor) | 60 | Goals erasure order | modules/goals/descriptor.py:39 |
| `id` (tasks descriptor) | `"tasks"` | Tasks module identifier | modules/tasks/descriptor.py:12 |
| `version` (tasks descriptor) | `"1.0.0"` | Tasks module version | modules/tasks/descriptor.py:14 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

The `ERASURE_TABLES` symbol is defined in both the goals and tasks modules with different values. Each value is scoped to its own module.

Sources: [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

The code also reads the following values from the `Settings` object.

- `public_origin`: compared with the request `Origin` header for write requests.
- `secure_cookies`: sets the `secure` flag on the deletion receipt cookie.
- `session_idle_hours`: read with `getattr`; when it is an integer, idle sessions are rejected.
- `multi_workspace_enabled`: passed to the goal listing and account lookup logic.
- Google client credentials: used to build the Google OpenID Connect client.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51), [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55), [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146), [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69), [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

## Build and Deployment

The context therefore does not describe how the repository is built or deployed. The only deployment-related metadata is the module descriptors, which declare module identity, version, and registration data for core registration.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42), [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Environments

The `Settings` values listed above are read at runtime.

Sources: [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55), [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51)