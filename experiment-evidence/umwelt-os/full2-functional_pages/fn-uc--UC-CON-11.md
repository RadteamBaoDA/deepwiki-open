# UC-CON-11: Save a template

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CON-11 [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Goal: Let any authenticated user save a chat template to the template library so it can be reused. [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Actors: Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Trigger: Any authenticated user chooses "Save as template" on Template library [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Confidence: inferred [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Main Flow

1. Any authenticated user chooses Save as template in the Template library. [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the save request. [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)
5. The system reads the related share document. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system creates a new template or updates an existing one. [chat/templates.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L250-L250) [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)
7. The system checks a condition that the request must meet. [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive integer, the system rejects the request with 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with 'A positive membership revision is required'. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with 'Invalid email identifier'. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the workspace cannot be found for the account, the system rejects the request with 'Workspace not found'. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the workspace already holds the maximum number of templates, the system refuses to create another and reports that only a fixed maximum number of templates is allowed. [chat/templates.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L252-L253)
- If the template to update cannot be found, the system rejects the request with 'Template not found'. (only when `payload.id`) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)

## Postconditions

- The system creates a new template or updates an existing one. [chat/templates.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L250-L250) [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)

## Business Rules

- BR-CON-01: Template data description must be at most 500 characters long [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111)
- BR-CON-02: Template description must be at most 500 characters long [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)
- BR-CON-04: Template html must be between 1 and MAX_HTML_CHARS characters long [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [generative_ui/prompt.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/prompt.py#L157-L157)
- BR-CON-05: Template html must be between 1 and MAX_HTML_CHARS characters long [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [generative_ui/prompt.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/prompt.py#L157-L157)
- BR-CON-06: Template id must be at most 64 characters long [chat/templates.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L106-L106)
- BR-CON-08: Template name must be between 1 and 120 characters long [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108)
- BR-CON-09: Template name must be between 1 and 120 characters long [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108)
- BR-CON-22: Rejected with "At most {MAX_TEMPLATES} templates are allowed" when the number of existing templates is at least the maximum number of templates allowed [chat/templates.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L252-L253)
- BR-CON-26: Rejected when the owner differs from the account ID (states: owner; roles: owner) [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121)
- BR-CON-28: Rejected with "Template not found" when the chat template record is missing or its state is None [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Template library [templates/template-library.tsx:36-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L36-L126)

## Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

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
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `save_template` [chat/templates.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L252-L253) |
| E8 | `save_template` [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248) |
| UC-CON-11 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
