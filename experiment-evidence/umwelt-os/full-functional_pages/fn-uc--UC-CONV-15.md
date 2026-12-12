# UC-CONV-15: Ask the assistant about today's news on a topic

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONV-15 [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Goal: Give the signed-in user a grounded answer about what is new on a chosen topic today. [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Actors: Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Trigger: Any authenticated user chooses "What's new on {topic} today?" on Streaming bubble [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
- Confidence: inferred [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Main Flow

1. Any authenticated user opens Streaming bubble and chooses "What's new on {topic} today?". [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request so that the data description is at most 500 characters, the description is at most 500 characters, the HTML content is between 1 and the maximum allowed HTML length, the identifier is at most 64 characters, and the name is between 1 and 120 characters. [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)
5. The system reads Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system saves a new chat template using the entry's name and content. [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)
7. The system checks that the request does not break this rule: owner !== accountId. [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive whole number, the system rejects the request with 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with 'A positive membership revision is required'. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the email identifier is longer than 320 characters, does not contain exactly one '@' sign, or contains whitespace, the system rejects it with 'Invalid email identifier'. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no workspace context can be found for the account, the system returns 'Workspace not found'. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)

## Postconditions

- The system saves a new chat template using the entry's name and content. [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264)

## Business Rules

- BR-CONV-05: Data description must be at most 500 characters long [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111)
- BR-CONV-06: Description must be at most 500 characters long [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109)
- BR-CONV-08: Html must be between 1 and MAX_HTML_CHARS characters long [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [generative_ui/prompt.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/prompt.py#L157-L157)
- BR-CONV-09: Html must be between 1 and MAX_HTML_CHARS characters long [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [generative_ui/prompt.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/prompt.py#L157-L157)
- BR-CONV-10: Id must be between 1 and 512 characters long [chat/templates.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L106-L106)
- BR-CONV-12: Rule name must be between 1 and 160 characters long [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108)
- BR-CONV-13: Rule name must be between 1 and 160 characters long [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108)
- BR-CONV-38: Rejected when the owner is not the signed-in account ID [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Screens

- Streaming bubble [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Test Scenarios

- [Test Scenarios: Grounded Conversational Assistant Chat](fn-tests--cap-2cba8aae) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119)

## Traceability

| Item | Code |
|---|---|
| S1 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | — [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109) [chat/templates.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L110-L110) [chat/templates.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L106-L106) [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S6 | `save_template` [chat/templates.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L264-L264) |
| S7 | `syncOne` [templates/template-store.ts:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L121-L121) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| UC-CONV-15 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
