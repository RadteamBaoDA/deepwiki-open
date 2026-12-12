# Configuration

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
</details>

## Purpose and Scope

This page lists the configuration values the repository reads, with their defaults. It also records what the provided context says about build, deployment, and environments. The outline's scope covers configuration, build and deployment, and environments.

The repository contains a web app and backend modules for owner-scoped goal and task management. It also includes authentication and account-deletion support. The provided text does not state the repository's overall purpose explicitly.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195), [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

Related pages: [Repository Overview](overview), [System Architecture](architecture), and [Key Flows](key_flows).

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

## Configuration Values

The context shows 18 configuration values. They appear as module constants, descriptor fields, and settings reads. The table gives each value's location and default. Where the context gives no scalar default, the Notes column says so.

| Name | Default | Location | Notes |
|---|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) | Lifetime of the signed CSRF cookie. |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) | Tables the tasks module owns for account erasure. |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115) | Page size for goal export snapshots, in bytes. |
| `MAX_REVISION` | 9_007_199_254_740_991 | [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) | Largest revision value. |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) | Bounded wait for the owner row lock. |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) | Cookie name for the deletion status receipt. |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 | [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) | Default receipt lifetime (604800 seconds). |
| `SESSION_COOKIE` | `bbd_session` | [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) | Cookie name for the session token. |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) | Window for counting login failures. |
| `_LOGIN_FREE_FAILURES` | 3 | [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) | Failures allowed before backoff applies. |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) | Maximum login backoff. |
| `ERASURE_OWNER` | Not a scalar | [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14) | An `AccountErasureOwner` built from the goals table tuple. |
| `ERASURE_TABLES` (goals) | `("goals",)` | [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) | Tables the goals module owns for account erasure. |
| `multi_workspace_enabled` | Not given | [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67) | Read from `context["settings"]`; the context gives no default. |
| `goals.enabled` | True | [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) | Module descriptor flag. |
| `goals.erasure_order` | 60 | [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) | Erasure ordering for the goals module. |
| `tasks.id` | "tasks" | [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12) | Module identifier. |
| `tasks.version` | "1.0.0" | [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14) | Module version. |

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115), [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31), [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33), [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178), [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176), [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177), [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14), [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39), [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12), [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)

The login throttling constants work together. Login allows three free failures, then applies backoff up to 900 seconds. Failures are counted within a 3600-second window. Per-address attempt limits are applied separately in `_allow_attempt`.

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173)

## Build and Deployment

The provided context contains no build scripts, container definitions, CI pipeline, or deployment steps. Module descriptors declare metadata for core registration, including id, version, dependencies, routes, events, tools, and erasure settings. This is the only registration detail in the context.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42), [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The client IP resolution comment refers to a proxy or web container in front of the application. The context does not describe how that proxy is deployed.

Sources: [core/auth/routes.py:113-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L113-L130)

## Environments

The context does not name any environments, such as development, staging, or production. It also does not provide per-environment configuration files. The following settings change behavior depending on the environment in which they are set:

- `secure_cookies` sets the `Secure` attribute on the session and CSRF cookies.
- `public_origin` is the origin that request `Origin` headers are compared against.
- `AUTH_CLIENT_IP_HEADER` and `AUTH_TRUST_FORWARDED_FOR` control how the client address is resolved for throttling and audit logging.
- `multi_workspace_enabled` gates account access and tool reads.

Sources: [core/auth/routes.py:800-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L800-L817), [core/auth/dependencies.py:49-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L51), [core/auth/routes.py:113-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L113-L130), [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69)