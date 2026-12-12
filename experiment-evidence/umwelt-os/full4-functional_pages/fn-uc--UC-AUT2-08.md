# UC-AUT2-08: Update a chat to-do item

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-08 | The system updates Chat To-Do Item. | Visitor | Visitor chooses "Show tasks" on Todo item | inferred [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Todo item
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data ChatTodo
  a1->>u1: Show tasks
  u1->>s1: Update a chat to-do item
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>d1: reads
  s1->>d2: updates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 3 more exceptions: see table
```

[todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70)

## Main Flow

1. Visitor opens Todo item and chooses "Show tasks". [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and reports the failure if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [chat/todos.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L81-L81)
6. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system updates Chat To-Do Item. [chat/todos.py:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L233-L233)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | Rejected with "Conversation not found" when the conversation is missing [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) | Conversation not found |  | [BR-GEN-1280](fn-rules--cap-gen) |
| E7 | Rejected with "Todo not found" when the chat to-do item for the conversation and actor cannot be found [chat/todos.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L227-L228) | Todo not found |  | [BR-AUT2-36](fn-rules--cap-262f19d2) |


## Postconditions

- The system updates Chat To-Do Item. [chat/todos.py:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L233-L233)

## Business Rules

[BR-AUT2-09](fn-rules--cap-262f19d2), [BR-AUT2-36](fn-rules--cap-262f19d2), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1280](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/todos.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L81-L81) [chat/todos.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L227-L228)

## Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70)

## Traceability

| Item | Code |
|---|---|
| S1 | `patchTodo` [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `apiRequest` [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) |
| S5 | — [chat/todos.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L81-L81) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `update_todo_status` [chat/todos.py:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L233-L233) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E6 | `_conversation` [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) |
| E7 | `update_todo_status` [chat/todos.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L227-L228) |
| UC-AUT2-08 | `patchTodo` [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
