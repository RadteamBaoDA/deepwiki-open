# UC-CON-12: Request today's news update for a chosen topic

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-12 | The system creates/updates ChatTemplate. | Visitor | Visitor chooses "What's new on {topic} today?" on Streaming bubble | inferred [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Streaming bubble
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data ChatTemplate
  a1->>u1: What s new on topic today?
  u1->>s1: Request today s news update for a chose…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>d2: writes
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

[templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Main Flow

1. Visitor opens Streaming bubble and chooses "What's new on {topic} today?". [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the incoming request before any further processing. [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)
5. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system creates or updates the saved chat template. [chat/templates.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L250-L250) [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)
7. The system verifies owner, account id. [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | Rejected with "At most {MAX_TEMPLATES} templates are allowed" when the number of existing templates is at least the maximum allowed template count [chat/templates.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L252-L253) | At most {MAX_TEMPLATES} templates are allowed |  | [BR-CON-22](fn-rules--cap-2cba8aae) |
| E7 | Rejected with "Template not found" when the template with the given id is not found for the scope (only when `payload.id`) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248) | Template not found |  | [BR-CON-29](fn-rules--cap-2cba8aae) |


## Postconditions

- The system creates or updates the saved chat template. [chat/templates.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L250-L250) [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)

## Business Rules

[BR-CON-01](fn-rules--cap-2cba8aae), [BR-CON-02](fn-rules--cap-2cba8aae), [BR-CON-04](fn-rules--cap-2cba8aae), [BR-CON-05](fn-rules--cap-2cba8aae), [BR-CON-06](fn-rules--cap-2cba8aae), [BR-CON-08](fn-rules--cap-2cba8aae), [BR-CON-09](fn-rules--cap-2cba8aae), [BR-CON-22](fn-rules--cap-2cba8aae), [BR-CON-27](fn-rules--cap-2cba8aae), [BR-CON-29](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Traceability

| Item | Code |
|---|---|
| S1 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | — [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109) [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [chat/templates.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L106-L106) [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S6 | `save_template` [chat/templates.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L250-L250) [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264) |
| S7 | `syncOne` [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E6 | `save_template` [chat/templates.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L252-L253) |
| E7 | `save_template` [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248) |
| UC-CON-12 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
