# UC-MOD-06: Read privacy settings for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MOD-06 [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
- Goal: An external client reads the workspace privacy settings only after its identity, workspace membership, and request contents pass validation. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
- Actors: External client [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
- Trigger: GET /api/v1/settings/privacy [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
- Confidence: inferred [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

## Preconditions

- Requires workspace read. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

## Main Flow

1. The external client sends a request to read the privacy settings. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)
2. The system validates the input so that reasoning destinations contain at most 8 items. [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145)
3. The system checks the request to confirm that reasoning destinations contain at most 8 items. [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145)
4. The system checks that a positive actor ID is supplied. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that a valid workspace and membership role are supplied. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system checks that a positive membership revision is supplied. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
7. The system checks that the gateway identity matches the required format. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Explicit owner scope is required". [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- If the condition is not met, the system shows "Explicit configured feature flag is required". [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- If the condition is not met, the system shows "Multi-workspace execution is disabled". [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- If the condition is not met, the system shows "Cache scope does not match execution configuration". [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)

## Business Rules

- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-05: Reasoning destinations may contain at most 8 items [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145)
- BR-MOD-08: Rejected with "Multi-workspace execution is disabled" when the acting user is not user 1 and multi-workspace mode is not enabled; states: disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-28: Rejected with "Explicit owner scope is required" when the scope is neither an internal job scope nor a workspace context with role owner [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-29: Rejected with "Cache scope does not match execution configuration" when the scope's workspace ID differs from the config's workspace ID, or the actor differs from the config's actor user ID, or the scope's membership revision differs from the config's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-30: Rejected with "Explicit configured feature flag is required" when the multi-workspace setting is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)

## Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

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
| UC-MOD-06 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
