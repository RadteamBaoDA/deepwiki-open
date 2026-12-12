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
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
</details>

## Purpose and Scope

For the runtime flows these values affect, see [Key Flows](key_flows).

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16)

## Configuration Values


| Name | Default | Defined at |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | core/auth/dependencies.py:20 |
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py:18 |
| `ERASURE_TABLES` (tasks module) | `("tasks",)` | modules/tasks/erasure.py:12 |
| `ERASURE_TABLES` (goals module) | `("goals",)` | modules/goals/erasure.py:12 |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | modules/goals/public.py:115 |
| `MAX_REVISION` | 9_007_199_254_740_991 | modules/goals/public.py:114 |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | core/auth/routes.py:67 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py:31 |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 (604800) | core/auth/deletion_routes.py:33 |
| `_LOGIN_FREE_FAILURES` | 3 | core/auth/routes.py:176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | core/auth/routes.py:177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | core/auth/routes.py:178 |
| `enabled` (goals descriptor) | True | modules/goals/descriptor.py:16 |
| `erasure_order` (goals descriptor) | 60 | modules/goals/descriptor.py:39 |
| `id` (tasks descriptor) | `"tasks"` | modules/tasks/descriptor.py:12 |
| `version` (tasks descriptor) | `"1.0.0"` | modules/tasks/descriptor.py:14 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67); [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

Some values are read at runtime without a default in this context. `multi_workspace_enabled` is read from `context["settings"]` by the `_list` goal tool, and its default is not shown. The `public_origin`, `secure_cookies`, and `session_idle_hours` settings are also read, but their values are not given here. `ERASURE_OWNER` is built from the goals `ERASURE_TABLES` and is an object rather than a value.

Sources: [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14)

## Build and Deployment

Module metadata is declared in each module's descriptor, which core uses for registration. That metadata covers the module id, version, dependencies, routes, events, tools, and erasure settings.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Environments

Two settings that depend on the deployment origin and transport are read by the code. `_origin_allowed` compares the request `Origin` with `public_origin` after trimming trailing slashes. `set_receipt_cookie` sets the cookie's `secure` flag from `secure_cookies`.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51); [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55)