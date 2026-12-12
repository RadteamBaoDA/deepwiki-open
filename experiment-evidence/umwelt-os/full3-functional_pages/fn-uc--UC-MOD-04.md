# UC-MOD-04: Update model role settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MOD-04 [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
- Goal: The system validates the request. [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
- Actors: External client [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
- Trigger: PATCH /api/v1/settings/models [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
- Confidence: inferred [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)

## Preconditions

- Requires workspace write. [settings/routes.py:317-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L317-L317)

## Main Flow

1. An external client submits a request to change the model role settings. [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)
2. The system validates the input: the identifier must match the required format, the expected revision must be at most 9007199254740991, and the request timeout seconds and max output tokens must stay within their value limits. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
3. The system checks the request contents. [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214)
4. The system checks that the acting user has a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the workspace and membership role are valid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system checks the request contents against the current settings. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)
7. The system checks that the submitted values are not empty and that every role is a known model role. [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322)
8. The system checks that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Unknown or empty model role mapping". [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If Config ha entity ids is invalid, the system shows "Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers". [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- If Models id is invalid, the system shows "Duplicate model id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- Internal checks: BR-GEN-2256, BR-GEN-2907, BR-GEN-3135, BR-GEN-828, BR-MOD-06, BR-MOD-15, BR-MOD-16, BR-MOD-17 [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)

## Business Rules

- BR-GEN-178: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-196: Config fhir patient id must match the required format [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-242: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-243: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-259: Duplicate model id [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-397: Models must be at most MAX_DECISION_MODELS [generative_ui/external_router.py:327-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/external_router.py#L327-L328)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-01: Ai settings expected revision must be at least 1 [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)
- BR-MOD-05: Request timeout (seconds) has a value limit [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52)
- BR-MOD-06: Rejected with "Multi-workspace execution is disabled" when the actor is not 1 and multi-workspace execution is disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-10: Rejected with "Unknown or empty model role mapping" when the model role mapping is empty or contains an unknown model role [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322)
- BR-MOD-15: Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-16: Rejected with "Cache scope does not match execution configuration" when the scope's workspace differs from the configuration's workspace, or the actor differs from the configuration's actor user, or the scope's membership revision differs from the configuration's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-17: Rejected with "Explicit configured feature flag is required" when the multi-workspace enabled flag is not a boolean [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316)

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
| E4 | `patch_models` [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) |
| E5 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E6 | `_check_local_service_scope` [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) |
| E7 | `_build_provider_records` [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) |
| UC-MOD-04 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
