# Configuration Settings

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
</details>

## Purpose and Scope

This page lists the configuration values that control the platform's behavior across its core authentication layer (`core/auth`) and the goals and tasks feature modules (`modules/goals`, `modules/tasks`). It covers configuration, build and deployment, and environments. The supplied material documents configuration only in detail.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

## Configuration Values

Values read from the `Settings` object (such as `multi_workspace_enabled`) are listed with their read site.

| Name | Default | Read in |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py` |
| `CSRF_MAX_AGE_SECONDS` | `600` | `core/auth/dependencies.py` |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | `core/auth/routes.py` |
| `_LOGIN_FREE_FAILURES` | `3` | `core/auth/routes.py` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | `core/auth/routes.py` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | `core/auth/routes.py` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py` |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | `core/auth/deletion_routes.py` |
| `MAX_REVISION` | `9_007_199_254_740_991` | `modules/goals/public.py` |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | `modules/goals/public.py` |
| `enabled` (goals descriptor) | `True` | `modules/goals/descriptor.py` |
| `erasure_order` (goals descriptor) | `60` | `modules/goals/descriptor.py` |
| `ERASURE_TABLES` (goals) | `("goals",)` | `modules/goals/erasure.py` |
| `ERASURE_OWNER` (goals) | Not shown in context | `modules/goals/erasure.py` |
| `multi_workspace_enabled` | Not shown in context | `modules/goals/tools.py` |
| `id` (tasks descriptor) | `tasks` | `modules/tasks/descriptor.py` |
| `version` (tasks descriptor) | `1.0.0` | `modules/tasks/descriptor.py` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | `modules/tasks/erasure.py` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67); [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178); [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

The login throttle is controlled by three values in `core/auth/routes.py`. The first three failed attempts are not delayed, the backoff is capped at 900 seconds, and failures are counted within a 3600-second window.

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178)

The name `ERASURE_TABLES` is defined in two modules with different values: `("goals",)` in the goals module and `("tasks",)` in the tasks module. Each value applies only to its own module's account-deletion ownership.

Sources: [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

## Build and Deployment

The only related material is the module descriptor metadata, which declares each module's id, version, and registration details for core registration.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42); [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Environments

The supplied code reads several environment-dependent settings from the `Settings` object. These include the public origin used for origin checks, the secure-cookie flag used when setting the deletion receipt cookie, the Google OpenID Connect client credentials, and an optional session idle timeout in hours.

Sources: [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51); [core/auth/deletion_routes.py:42-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L55); [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)