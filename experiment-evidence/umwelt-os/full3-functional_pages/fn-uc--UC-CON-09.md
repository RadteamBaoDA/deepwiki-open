# UC-CON-09: Cancel conversation deletion

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CON-09 [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Goal: The system updates Conversation. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Actors: Any authenticated user [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Trigger: Any authenticated user chooses "Cancel" on Delete conversation dialog [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
- Confidence: inferred [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

## Main Flow

1. The authenticated user chooses Cancel in the Delete conversation dialog. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271)
5. The system reads the User account of the requester. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the conversation exists in the current workspace. [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521)
7. The system updates Conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the actor ID is not a positive whole number, the system rejects the request with the message: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with the message: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If no workspace is found for the account, the system rejects the request with the message: Workspace not found. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the conversation is not found in the workspace, the system rejects the request with the message: Conversation not found. [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- Internal checks: BR-GEN-1756, BR-GEN-2457, BR-GEN-905 [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)

## Postconditions

- The system updates Conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Business Rules

- BR-CON-17: Conversation title must be at most 255 characters long [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271)
- BR-CON-20: Rejected with "Conversation not found" when no conversation with the given identity exists in the workspace [_public/scheduled_task_threads.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/scheduled_task_threads.py#L135-L136) [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the workspace context is missing [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1161: Rejected with "This temporary conversation has expired" when the conversation is temporary and either has no expiry time or its expiry time is at or before the current time [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Delete conversation dialog [chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102)

## Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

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
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E6 | `patch_conversation` [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521) |
| E7 | `_reject_expired_conversation` [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) |
| UC-CON-09 | `patchConversation` [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
