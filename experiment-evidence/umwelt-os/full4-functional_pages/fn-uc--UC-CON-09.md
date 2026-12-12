# UC-CON-09: Cancel conversation update

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-09 | The system updates Conversation. | User (not determined) | User (not determined) chooses "Cancel" on Delete conversation dialog | inferred [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Delete conversation dialog
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data Conversation
  a1->>u1: Cancel
  u1->>s1: Cancel conversation update
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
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

[chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

## Main Flow

1. The user chooses Cancel in the Delete conversation dialog. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271)
5. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the request does not break this rule: Conversation not found. [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521)
7. The system updates the conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | Rejected with "Conversation not found" when the conversation is missing [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521) | Conversation not found |  | [BR-CON-20](fn-rules--cap-2cba8aae) |
| E7 | Rejected with "This temporary conversation has expired" when the conversation is ephemeral and either has no expiry time or its expiry time has passed [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) | This temporary conversation has expired |  | [BR-GEN-1282](fn-rules--cap-gen) |


## Postconditions

- The system updates the conversation. [chat/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L542-L543)

## Business Rules

[BR-CON-17](fn-rules--cap-2cba8aae), [BR-CON-20](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1282](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/schemas.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L271-L271) [_public/scheduled_task_threads.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/scheduled_task_threads.py#L135-L136)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441)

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
| E5 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E6 | `patch_conversation` [chat/routes.py:520-521](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L520-L521) |
| E7 | `_reject_expired_conversation` [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) |
| UC-CON-09 | `patchConversation` [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
