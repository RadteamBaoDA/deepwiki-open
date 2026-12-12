# UC-CONV-01: Use chat template

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONV-01 [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Goal: An authenticated user applies a chat template to an existing conversation from the template library. [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Actors: Any authenticated user [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Trigger: Any authenticated user chooses "Use template" on Template library [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Side effects (conditional): Conversation [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Confidence: inferred [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

## Main Flow

1. The user chooses Use template in the Template library. [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the template id is between 1 and 64 characters long. [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
6. The system reads Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system updates the Conversation with the chosen template. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace identifier or membership role is invalid, the system rejects the request with "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If an email identifier is empty, too long, lacks exactly one @ sign, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no workspace can be found for the account, the system rejects the request with "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the conversation cannot be found for the user in this workspace, the system rejects the request with "Conversation not found". [chat/templates.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L304-L305)
- If the chosen template cannot be found for the user in this workspace, the system rejects the request with "Template not found". [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199)
- If the conversation is busy, the system raises an error and does not apply the template. [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18)
- If the condition is not met, the request is rejected (error). [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19)

## Postconditions

- The system updates the Conversation with the chosen template. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Business Rules

- BR-CONV-19: Template id must be between 1 and 64 characters long [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
- BR-CONV-20: Template id must be between 1 and 64 characters long [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
- BR-CONV-28: Rejected when the send step does not succeed in the Use template flow [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19)
- BR-CONV-29: Rejected when the system is busy [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18)
- BR-CONV-43: Rejected with "Template not found" when the template record cannot be found [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1152: Rejected with "Conversation not found" when the conversation is None, with state None [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Screens

- Template library [templates/template-library.tsx:36-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L36-L126)

## Test Scenarios

- [Test Scenarios: Grounded Conversational Assistant Chat](fn-tests--cap-2cba8aae) [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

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
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `_conversation` [chat/templates.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L304-L305) |
| E8 | `get_template` [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) |
| E9 | `settleWidgetPrompt` [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18) |
| E10 | `settleWidgetPrompt` [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19) |
| UC-CONV-01 | `TemplateLibrary.apply` [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
