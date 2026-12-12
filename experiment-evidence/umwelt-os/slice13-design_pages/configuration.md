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
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [apps/web/src/modules/account/google-link.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
</details>

## Purpose and Scope

The supplied material is limited. The Configuration Values section states that it lists the configuration values the code reads, with their literal defaults. Those sections cannot be documented from this material.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

## Configuration Values

| Name | Default | Area | Defined in |
|---|---|---|---|
| `SESSION_COOKIE` | `"bbd_session"` | Auth sessions | `core/auth/dependencies.py` |
| `CSRF_MAX_AGE_SECONDS` | `600` | Auth CSRF tokens | `core/auth/dependencies.py` |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Owner session locking | `core/auth/routes.py` |
| `_LOGIN_FREE_FAILURES` | `3` | Login throttling | `core/auth/routes.py` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Login throttling | `core/auth/routes.py` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Login throttling | `core/auth/routes.py` |
| `RECEIPT_COOKIE` | `"bbd_account_deletion"` | Account deletion receipts | `core/auth/deletion_routes.py` |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` (604800) | Account deletion receipts | `core/auth/deletion_routes.py` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | Task erasure | `modules/tasks/erasure.py` |
| `ERASURE_TABLES` (goals) | `("goals",)` | Goal erasure | `modules/goals/erasure.py` |
| `ERASURE_OWNER` | No literal; `AccountErasureOwner(ERASURE_TABLES)` | Goal erasure | `modules/goals/erasure.py` |
| `MAX_REVISION` | `9_007_199_254_740_991` | Goal revisions | `modules/goals/public.py` |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | Goal export paging | `modules/goals/public.py` |
| `multi_workspace_enabled` | No default in context; read from `context["settings"]` | Goal tool listing | `modules/goals/tools.py` |
| `enabled` (goals descriptor) | `True` | Goal module registration | `modules/goals/descriptor.py` |
| `erasure_order` (goals descriptor) | `60` | Goal module registration | `modules/goals/descriptor.py` |
| `id` (tasks descriptor) | `"tasks"` | Task module registration | `modules/tasks/descriptor.py` |
| `version` (tasks descriptor) | `"1.0.0"` | Task module registration | `modules/tasks/descriptor.py` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67); [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

`ERASURE_TABLES` is defined in two modules with different values. Each applies to its own module's erasure, so the tasks and goals values are not interchangeable. `ERASURE_OWNER` has no literal default; it is built from the goals `ERASURE_TABLES` value.

Sources: [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

## Build and Deployment

Not covered by the indexed sources. None of the available sources document build or deployment, so this section has no supporting citation.

## Environments

One runtime switch does appear in the code. The `linked_task_completion` function takes a `multi_workspace_enabled` flag and passes it through to workspace admission, so the same code path runs with or without multi-workspace support.

Sources: [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928)
