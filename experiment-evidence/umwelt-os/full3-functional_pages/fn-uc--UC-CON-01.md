# UC-CON-01: Apply a template

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CON-01 [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Goal: Let any signed-in user apply a chosen template so that their conversation is updated with it. [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Actors: Any authenticated user [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Trigger: Any authenticated user chooses "Use template" on Template library [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Side effects (conditional): Conversation [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
- Confidence: inferred [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

## Main Flow

1. The user chooses Use template in the Template library. [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)
2. The system checks whether the request has become outdated after the server's reply is received. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the request has become outdated before it uses the reply. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends the request to apply the template. [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
6. The system reads the user account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system updates the conversation with the applied template. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Alternative and Exception Flows

- If another action is still busy, the system stops and reports an error. [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18)
- If the condition is not met, the request is rejected (error). [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19)
- Internal checks: BR-CON-28, BR-GEN-1144, BR-GEN-1159, BR-GEN-1756, BR-GEN-2255, BR-GEN-2457, BR-GEN-3136, BR-GEN-3137, BR-GEN-905, BR-OWN-105, BR-OWN-61 [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)

## Postconditions

- The system updates the conversation with the applied template. [chat/templates.py:319-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L319-L320)

## Business Rules

- BR-CON-13: Pending template id must be between 1 and 64 characters long [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
- BR-CON-14: Pending template id must be between 1 and 64 characters long [chat/templates.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L131-L131)
- BR-CON-18: Rejected when the send attempt does not succeed [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19)
- BR-CON-19: The condition of this rule could not be worded in business terms. [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18)
- BR-CON-28: Rejected with "Template not found" when no chat template matches the requested template id within the caller's scope [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the workspace context is missing [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1159: Rejected with "Conversation not found" when the conversation is missing [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Template library [templates/template-library.tsx:36-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L36-L126)

## Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108)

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
| E1 | `settleWidgetPrompt` [bridge/widget-prompt.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L18-L18) |
| E2 | `settleWidgetPrompt` [bridge/widget-prompt.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/widget-prompt.ts#L19-L19) |
| UC-CON-01 | `TemplateLibrary.apply` [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
