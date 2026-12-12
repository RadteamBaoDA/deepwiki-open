# UC-MOD-07: View privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-07 | The system validates the request. | User with workspace read access | GET /api/v1/settings/privacy | inferred [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant s1 as System
  a1->>s1: View privacy settings
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  Note over s1: 7 more exceptions: see table
```

[settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

## Preconditions

- Requires workspace read. [settings/routes.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L350-L350)

## Main Flow

1. The signed-in user with workspace read access requests the privacy settings. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
2. The system checks that reasoning destinations contain at most 8 items. [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145)
3. The system checks that the request is well formed. [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145)
4. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
7. The system checks the request before returning the privacy settings. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | Explicit owner scope is required |  | [BR-MOD-15](fn-rules--cap-4a5a0a8e) |
| E9 | Rejected with "Explicit configured feature flag is required" when the configured multi-workspace feature flag is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | Explicit configured feature flag is required |  | [BR-MOD-17](fn-rules--cap-4a5a0a8e) |
| E10 | Rejected with "Multi-workspace execution is disabled" when the actor is not account 1 and multi-workspace execution is not enabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | Multi-workspace execution is disabled |  | [BR-MOD-06](fn-rules--cap-4a5a0a8e) |
| E11 | Rejected with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision of the access scope differs from that of the stored execution configuration [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | Cache scope does not match execution configuration |  | [BR-MOD-16](fn-rules--cap-4a5a0a8e) |


## Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MOD-04](fn-rules--cap-4a5a0a8e), [BR-MOD-06](fn-rules--cap-4a5a0a8e), [BR-MOD-15](fn-rules--cap-4a5a0a8e), [BR-MOD-16](fn-rules--cap-4a5a0a8e), [BR-MOD-17](fn-rules--cap-4a5a0a8e), [BR-OTH-08](fn-rules--cap-d0941e68) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)

## Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

## Traceability

| Item | Code |
|---|---|
| S1 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| S2 | — [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) |
| S3 | — [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) |
| S4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| S6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| S7 | — [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) |
| E1 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E8 | `validate_capability_scope` [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) |
| E9 | `validate_capability_scope` [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) |
| E10 | `validate_capability_scope` [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) |
| E11 | `validate_capability_scope` [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) |
| UC-MOD-07 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
