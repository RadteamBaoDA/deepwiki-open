# UC-CON-01: Use template

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-01 | The system updates Conversation. | Visitor | Visitor chooses "Use template" on Template library | inferred [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |

- Side effects (conditional): Conversation [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Template library
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data Conversation
  a1->>u1: Use template
  u1->>s1: Use template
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
  Note over s1: 5 more exceptions: see table
```

[templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

## Main Flow

1. A visitor chooses Use template from the Template library screen. [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again for a changed workspace after reading the server reply and rejects the request if it has changed. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the request when the server reply is not successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends the template request to the server. [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
6. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system updates the conversation. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | Rejected with "Conversation not found" when the conversation is missing [chat/templates.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L304-L305) | Conversation not found |  | [BR-GEN-1280](fn-rules--cap-gen) |
| E7 | Rejected with "Template not found" when the template with the given id is not found for the scope [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) | Template not found |  | [BR-CON-29](fn-rules--cap-2cba8aae) |
| E8 | Rejected when the template is busy [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18) | error |  | [BR-CON-19](fn-rules--cap-2cba8aae) |
| E9 | Rejected when the send operation reports failure [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19) | error |  | [BR-CON-18](fn-rules--cap-2cba8aae) |


## Postconditions

- The system updates the conversation. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Business Rules

[BR-CON-13](fn-rules--cap-2cba8aae), [BR-CON-14](fn-rules--cap-2cba8aae), [BR-CON-18](fn-rules--cap-2cba8aae), [BR-CON-19](fn-rules--cap-2cba8aae), [BR-CON-29](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1280](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131) [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

## Traceability

| Item | Code |
|---|---|
| S1 | `TemplateLibrary` [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `apiRequest` [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) |
| S5 | — [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `set_pending` [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E6 | `_conversation` [chat/templates.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L304-L305) |
| E7 | `get_template` [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) |
| E8 | `settleWidgetPrompt` [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18) |
| E9 | `settleWidgetPrompt` [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19) |
| UC-CON-01 | `TemplateLibrary.apply` [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
