# UC-OWN-09: GET /api/v1/realtime/snapshot Share document

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-09 [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)
- Goal: The system reads replay head. [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)
- Actors: Any authenticated user [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)
- Trigger: GET /api/v1/realtime/snapshot [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)
- Confidence: inferred [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)

> Note: +6 more in the rule catalogue [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)

## Preconditions

- Requires account. [realtime/routes.py:450-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L450-L450)

## Main Flow

1. Any authenticated user calls GET /api/v1/realtime/snapshot. [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)
2. The system checks that the source generation is at least 1 and within its value limit. [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
3. The system validates the contents of the request. [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306)
4. The system confirms that a valid workspace ID is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
6. The system confirms that a positive actor ID is supplied. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
7. The system confirms that a session digest is supplied. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
8. The system reads the replay head for the workspace. [realtime/service.py:990-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L990-L997)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Authentication required". [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Authentication required". [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393)
- If the condition is not met, the request is rejected (http exception). [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- If the condition is not met, the system shows "Workspace not found". [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A typed replay scope is required". [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)

## Business Rules

- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-23: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-OWN-49: Rejected with "Authentication required" when the current record is None, with state None [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393)
- BR-OWN-50: Rejected when the current ID is not 1 (code workspace_required) (only when `selected is None`) [realtime/routes.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L397-L398)
- BR-OWN-58: Rejected with "Realtime replay storage unavailable" [realtime/service.py:1000-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L1000-L1005)
- BR-OWN-59: The condition of this rule could not be worded in business terms. (code workspace_selection_conflict) [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- BR-OWN-76: Rejected with "Authentication required" when the account is not a readable account record [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)

## Open Questions

- +6 more in the rule catalogue [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447)

## Traceability

| Item | Code |
|---|---|
| S1 | `get_snapshot` [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| S2 | — [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) |
| S3 | — [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) |
| S4 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| S5 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| S6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S7 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S8 | `current_head` [realtime/service.py:990-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L990-L997) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E7 | `_select_realtime_workspace` [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386) |
| E8 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E9 | `_select_realtime_workspace` [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393) |
| E10 | `_select_realtime_workspace` [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401) |
| E11 | `_select_realtime_workspace` [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E13 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E14 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E15 | `_validate_replay_fence` [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) |
| UC-OWN-09 | `get_snapshot` [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
