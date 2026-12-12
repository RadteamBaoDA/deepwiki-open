# UC-MOD-04: Update workspace model settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-04 | The system validates the request. | User with workspace write access | PATCH /api/v1/settings/models | inferred [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Update workspace model settings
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
  Note over s1: 11 more exceptions: see table
```

[settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)

## Preconditions

- Requires workspace write. [settings/routes.py:317-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L317-L317)

## Main Flow

1. A user with workspace write access sends a request to update the workspace's model settings. [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
2. The system checks that the identifiers have the required format, that the expected revision is at most 9007199254740991, that the request timeout seconds is within its value limit, and that the max output tokens is within its value limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
3. The system checks the request content. [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214)
4. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system checks the request against the current workspace configuration, including the actor, membership revision, access configuration revision, configuration revision, gateway, model, embedding, and endpoint destination settings. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)
7. The system checks that the request does not break this rule: Unknown or empty model role mapping. [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322)
8. The system checks that a session digest is provided with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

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
| E12 | Rejected with "Unknown or empty model role mapping" when the model role mapping is empty or includes a role that is not a known model role [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) | Unknown or empty model role mapping |  | [BR-MOD-10](fn-rules--cap-4a5a0a8e) |
| E13 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E14 | If Config ha entity ids is invalid, the system shows "Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers". [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers |  | [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen) |
| E15 | If Models id is invalid, the system shows "Duplicate model id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) | Duplicate model id |  | [BR-GEN-259](fn-rules--cap-gen) |


## Business Rules

[BR-GEN-178](fn-rules--cap-gen), [BR-GEN-196](fn-rules--cap-gen), [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-259](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-397](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MOD-01](fn-rules--cap-4a5a0a8e), [BR-MOD-05](fn-rules--cap-4a5a0a8e), [BR-MOD-06](fn-rules--cap-4a5a0a8e), [BR-MOD-10](fn-rules--cap-4a5a0a8e), [BR-MOD-15](fn-rules--cap-4a5a0a8e), [BR-MOD-16](fn-rules--cap-4a5a0a8e), [BR-MOD-17](fn-rules--cap-4a5a0a8e), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-WOR-01](fn-rules--cap-eeecd959) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)

## Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)

## Traceability

| Item | Code |
|---|---|
| S1 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348) |
| S3 | — [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) |
| S4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| S6 | — [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) |
| S7 | `patch_models` [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) |
| S8 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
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
| E12 | `patch_models` [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) |
| E13 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E14 | `_check_local_service_scope` [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) |
| E15 | `_build_provider_records` [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) |
| UC-MOD-04 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
