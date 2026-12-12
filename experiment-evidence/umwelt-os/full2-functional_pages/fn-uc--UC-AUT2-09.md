# UC-AUT2-09: Show tasks

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT2-09 [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)
- Goal: An authenticated user chooses Show tasks so that the conversation's Chat To-do Items are replaced with the submitted list. [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)
- Actors: Any authenticated user [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)
- Trigger: Any authenticated user chooses "Show tasks" on Use todo actions add [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)
- Confidence: inferred [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)

## Main Flow

1. Any authenticated user opens Use todo actions add and chooses "Show tasks". [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the response and, if it is not successful, surfaces the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [chat/todos.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L72-L72)
6. The system reads the share document. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system checks the request. [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51) [chat/todos.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L52-L52)
8. The system creates or deletes Chat To-do Items to match the submitted list. [chat/todos.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L192-L192) [chat/todos.py:200-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L200-L200)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The system returns Invalid email identifier when the identifier is too long, does not contain exactly one @, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The system returns Workspace not found when no workspace context can be resolved. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "At most 50 todos are allowed". [chat/todos.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L171-L172)
- The system returns Conversation not found when the conversation does not exist or belongs to another user. [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116)

## Postconditions

- The system creates or deletes Chat To-do Items to match the submitted list. [chat/todos.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L192-L192) [chat/todos.py:200-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L200-L200)

## Business Rules

- BR-AUT2-03: Todo item description must be at most 1000 characters long [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51)
- BR-AUT2-04: Todo item emoji must be at most 8 characters long [chat/todos.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L52-L52)
- BR-AUT2-07: Todo item title must be between 1 and 200 characters long [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50)
- BR-AUT2-08: Todo item title must be between 1 and 200 characters long [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50)
- BR-AUT2-10: Todo replace todos may contain at most 50 items [chat/todos.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L72-L72) [todos/api.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L4-L4)
- BR-AUT2-14: Rejected with "At most 50 todos are allowed" when the number of to-do items being replaced is greater than the maximum allowed number of to-dos, in state todo [chat/todos.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L171-L172)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1159: Rejected with "Conversation not found" when the conversation is missing (state: None) [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Use todo actions add [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Integration](fn-tests--cap-262f19d2) [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48)

## Traceability

| Item | Code |
|---|---|
| S1 | `replaceTodos` [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `apiRequest` [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) |
| S5 | — [chat/todos.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L72-L72) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | — [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51) [chat/todos.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L52-L52) [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50) |
| S8 | `replace_todos` [chat/todos.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L192-L192) [chat/todos.py:200-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L200-L200) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `replace_todos` [chat/todos.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L171-L172) |
| E8 | `_conversation` [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) |
| UC-AUT2-09 | `replaceTodos` [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
