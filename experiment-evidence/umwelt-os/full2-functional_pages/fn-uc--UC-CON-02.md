# UC-CON-02: Cancel chat response

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CON-02 [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
- Goal: The system deletes/updates ChatTemplate, Chat To-do Item, response run, Stream Event. [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
- Actors: Any authenticated user [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
- Trigger: Any authenticated user starts "Cancel chat response" on Chat session [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
- Side effects: response run, Chat To-do Item, ChatTemplate [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
- Confidence: inferred [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

> Note: +12 more in the rule catalogue [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Main Flow

1. An authenticated user starts cancelling a response from the chat session. [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
2. The response run is moved to cancelled. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871)
3. The system checks that the response run and its conversation exist. [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891)
4. The system reads the share document record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system deletes or updates chat templates, chat to-do items, response runs, and stream events. [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118)
6. The response run is moved to cancelled again. [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)
7. A stream event is created. [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200)
8. The response run is moved to cancelled. [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211)
9. A stream event is created. [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227)
10. A cancellation update is published to the chat response channel for that response. [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If no response run matches the request hint, the system reports "Response run not found". [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The system reports "Invalid email identifier" when the email is longer than 320 characters, does not contain exactly one @ sign, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The system reports "Workspace not found" when no workspace context can be resolved. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Response run not found". [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891)
- The system reports "Conversation not found" when the conversation does not exist. [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- If the condition is not met, the system shows "Response run not found". [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929)
- If the condition is not met, the system shows "History consent is unavailable". [_worker/base.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L330-L331)
- A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)

## Postconditions

- The response run is moved to cancelled. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871)
- The system deletes or updates chat templates, chat to-do items, response runs, and stream events. [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118)
- The response run is moved to cancelled again. [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)
- A stream event is created. [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200)
- The response run is moved to cancelled. [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211)
- A stream event is created. [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227)
- A cancellation update is published to the chat response channel for that response. [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46)

## Business Rules

- BR-CON-25: Rejected with "History consent fence is missing" when the expected value is not an object, in the history state [_worker/base.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L339-L340)
- BR-CON-29: Rejected with "Response run not found" [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929)
- BR-CON-30: Rejected with "Response run not found" when the run hint is None (state: None) [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888)
- BR-CON-31: Rejected with "Response run not found" when the workspace of the run hint differs from the workspace of the scope, or the actor user of the run hint differs from the owner (states: owner; role: owner) [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891)
- BR-CON-32: Rejected with "History consent is unavailable" when the access scope is missing, in state None, history or unavailable [_worker/base.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L330-L331)
- BR-CON-35: Rejected with "History consent changed after response admission" [_worker/base.py:345-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L345-L352)
- BR-CON-36: Rejected with "Memory export privacy state is invalid" when the store-history flag is not a boolean or the updated timestamp is not a date-time value (state: history) [memory/_privacy_cleanup.py:343-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L343-L349)
- BR-CON-42: response run can change from any state to cancelled. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1159: Rejected with "Conversation not found" when the conversation is missing (state: None) [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1161: Rejected with "This temporary conversation has expired" when the conversation is ephemeral, its expiry is missing or no later than now, and its state is None or expired [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Chat session [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Open Questions

- +12 more in the rule catalogue [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Traceability

| Item | Code |
|---|---|
| S1 | `cancelResponse` [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| S2 | `cancel_response` [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) |
| S3 | `cancel_response` [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891) [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `_privacy_cancel_locked` [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118) [_worker/settle.py:130-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L130-L134) [_worker/settle.py:136-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L136-L142) [_worker/settle.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L143-L143) [_worker/settle.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L145-L145) |
| S6 | `_privacy_cancel_locked` [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) |
| S7 | `_privacy_cancel_locked` [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200) |
| S8 | `_cancel_response_locked` [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211) |
| S9 | `_cancel_response_locked` [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227) |
| S10 | `publish_response_signal` [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `cancel_response` [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E7 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E8 | `cancel_response` [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891) |
| E9 | `cancel_response` [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896) |
| E10 | `_reject_expired_conversation` [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) |
| E11 | `cancel_response` [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929) |
| E12 | `_require_privacy_fence` [_worker/base.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L330-L331) |
| E13 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E14 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E15 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| UC-CON-02 | `cancelResponse` [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
