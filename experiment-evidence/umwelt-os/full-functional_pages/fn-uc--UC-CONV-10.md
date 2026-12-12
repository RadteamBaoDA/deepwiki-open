# UC-CONV-10: Update conversation settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONV-10 [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Goal: The system updates Conversation. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Actors: Any authenticated user [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Trigger: Any authenticated user chooses "Cancel" on Delete conversation dialog [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Confidence: inferred [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

## Main Flow

1. The authenticated user chooses Cancel in the Delete conversation dialog. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system requires the title to be at most 255 characters long. [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271)
5. The system reads Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the conversation exists in the user's workspace. [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521)
7. The system updates the conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no workspace context is found for the account, the system returns "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the conversation is not found in the workspace, the system returns "Conversation not found". [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)

## Postconditions

- The system updates the conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Business Rules

- BR-CONV-23: Conversation title must be between 1 and 500 characters long [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271)
- BR-CONV-30: Rejected with "Conversation not found" when the conversation is None, with state None [_public/scheduled_task_threads.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/scheduled_task_threads.py#L135-L136) [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1154: Rejected with "This temporary conversation has expired" when the conversation is ephemeral and its expiry time is None or is at or before the current time (states None, expired) [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Screens

- Delete conversation dialog [chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102)

## Test Scenarios

- [Test Scenarios: Grounded Conversational Assistant Chat](fn-tests--cap-2cba8aae) [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

## Traceability

| Item | Code |
|---|---|
| S1 | `patchConversation` [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | — [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S6 | `patch_conversation` [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521) |
| S7 | `patch_conversation` [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `patch_conversation` [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521) |
| E8 | `_reject_expired_conversation` [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) |
| UC-CONV-10 | `patchConversation` [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
