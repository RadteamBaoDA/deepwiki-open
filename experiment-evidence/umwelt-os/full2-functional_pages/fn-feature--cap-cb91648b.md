# Workspace and account settings management

## What It Is For

Each prompt must be at least one character long. [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) They receive either a clear result or a stated reason for refusal. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) - Model roles can be checked with synthetic requests to confirm their capabilities before they are relied on. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) - A provider and a model must be supplied together, and a request with only one of them is rejected. [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) [chat/schemas.py:816-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L816-L817) - Requests to use a model for embeddings or reranking are refused when the privacy policy does not allow embeddings and the model is not local. [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) - An embedding capability must be proven by a reduced test, and its output size must fit the maximum index dimensions, or the setting is rejected. [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347) The browse limit must be at least one. [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345) - Input rules keep settings consistent: a provider list may hold at most four items, role values must match the required format, and total counts are subject to a value limit. [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)

## Who Uses It

- browser.owner_principal
- umwelt_app

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-SET-03 | Read settings preferences | command | External client [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-SET-02 | [Test a model role configuration](fn-uc--UC-SET-02) | command | External client [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-SET-05 | Save workflow connection draft | command | Any authenticated user [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) |
| UC-SET-01 | Edit system prompts workspace settings | command | Any authenticated user [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-SET-07 | Edit web search settings | command | Any authenticated user [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) |
| UC-SET-04 | Browse open router models | command | Any authenticated user [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-SET-06 | Save user preferences | command | Any authenticated user [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |

### UC-SET-03: Read settings preferences

#### Summary

- Id: UC-SET-03 [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Goal: An external client retrieves the current settings preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Actors: External client [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Trigger: GET /api/v1/settings/preferences [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Confidence: confirmed [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Preconditions

- Requires account. [settings/routes.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L72-L72)

#### Main Flow

1. The external client requests the settings preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SET-05: Save workflow connection draft

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SET-05 [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Goal: Let an authenticated user save a workflow service connection draft from workspace settings once the workspace, session, and credential are confirmed current and valid. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Actors: Any authenticated user [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Trigger: Any authenticated user starts "Save workflow connection draft" on N 8 n settings workspace [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Confidence: inferred [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:476-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L476-L476) [settings/routes.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L483-L483)

#### Main Flow

1. Any authenticated user chooses Save on the workspace settings screen to start the workflow connection draft. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that a session digest is present and well formed and may reject the request if it is not. [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system checks that a credential key is available and may return a credential required result if none is available. [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If no credential key is supplied or stored, the system reports a credential required result. [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-24: Viz decision models api key must be at most 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-19: Rejected when no key is provided (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)



### UC-SET-01: Edit system prompts workspace settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SET-01 [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Goal: An authenticated user views and saves system prompts in the workspace from the Settings prompts screen. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Actors: Any authenticated user [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Trigger: Any authenticated user starts "Edit system prompts workspace settings" on Settings prompts [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Confidence: inferred [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L384-L384) [settings/routes.py:393-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L393-L393)

#### Main Flow

1. The user chooses to start the system prompts workspace from the Settings prompts screen, or chooses Cancel to leave it. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the session or account cannot be verified, the request is refused with the message Authentication required. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the system prompts cannot be loaded, the user sees Could not load system prompts. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103)
- If the system prompts cannot be saved, the user sees Could not save system prompts. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134)
- If the system prompts cannot be loaded, the user sees Could not load system prompts. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103)
- If the system prompts cannot be saved, the user sees Could not save system prompts. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-02: Prompts must be at least 1 characters long [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Settings prompts [prompts/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/prompts/page.tsx#L5-L5)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)



### UC-SET-07: Edit web search settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SET-07 [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Goal: Let a signed-in user configure and test a web search provider connection for the workspace. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Actors: Any authenticated user [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Trigger: Any authenticated user starts "Edit web search settings" on Web search settings page [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Confidence: inferred [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L408-L408) [settings/routes.py:417-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L417-L417)

#### Main Flow

1. Any authenticated user opens the web search settings page and starts the use web search editor. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system requires a valid session digest on the request. [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system checks that an endpoint is set and that a key is provided, unless the provider is searxng, before it tests the connection. [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the session or account cannot be verified, or the account does not match the session, the user sees "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the request is rejected (credential required). [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)
- If the endpoint scheme is not allowed, the host is missing, or the endpoint contains user information, the system reports "Web search endpoint is invalid". [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- If the endpoint host cannot be read as a valid IP address, the system reports "Web search endpoint is invalid". [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- If the endpoint host and port are not on the deployment allowed list, the system reports "Web search endpoint host is not allowed by deployment policy". [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- If the condition is not met, the request is rejected (web search error). [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107)
- If the condition is not met, the request is rejected (web search error). [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109)
- If the condition is not met, the request is rejected (web search error). [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364)
- If the condition is not met, the request is rejected (web search error). [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-24: Viz decision models api key must be at most 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-OTH-170: Rejected with "Web search endpoint is invalid" when the origin scheme is not an allowed scheme, or the origin has no raw host, or the origin has userinfo, for a viz router state ModelTestResultRecord or web search editor use [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- BR-OTH-48: Rejected with "Web search endpoint host is not allowed by deployment policy" when the authority, with the port included only when it is not the default port, is not among the allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- BR-OTH-85: Rejected with "Web search endpoint is invalid" when the host is not a valid IP address value [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-03: Providers may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-SET-12: Rejected when the endpoint is missing, or the provider is not 'searxng' and no key is supplied (code credential_required) [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)
- BR-SET-16: Rejected when the web search query is longer than the maximum web query character limit (code query_too_long) [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109)
- BR-SET-21: Rejected when no query is provided (code empty_query) [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107)
- BR-SET-22: Rejected when the response is successful [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327)
- BR-SET-23: Rejected when the provider is not one of Tavily, Brave, SearXNG or OmniRoute, or the API key contains non-ASCII or non-printable characters [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Web search settings page [web-search/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/web-search/page.tsx#L5-L5)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)



### UC-SET-04: Browse open router models

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SET-04 [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Goal: Let an authenticated user browse the open router model catalog only when the session, workspace, credential and network checks all pass. [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Actors: Any authenticated user [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Trigger: Any authenticated user starts "Browse open router models" on the screen [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Confidence: inferred [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

> Note: flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Main Flow

1. Any authenticated user starts browsing open router models. [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system validates the catalog request's provider, filters, offset and limit against their allowed bounds. [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345)
4. The system checks that a usable API key is available for the open router request, and if not returns credential_required. [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864)
5. The system checks that the request does not break this rule: network_denied. [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
6. The system requires a valid session digest before it continues with the browse. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- No API key is available for the request, so the system returns credential required and does not contact the provider. [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864)
- If the condition is not met, the request is rejected (network denied). [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
- The session or account identity cannot be confirmed, so the system responds with Authentication required. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- The model gateway base address or API key is missing, so the system responds with Model gateway is not configured. [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-OTH-205: Rejected with "Model gateway is not configured" when the base URL is missing or there is no API key, and the state is None [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-01: Open router browse limit must be at least 1 [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345)
- BR-SET-05: Total count has a value limit [settings/openrouter_models.py:223-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L223-L223)
- BR-SET-11: Rejected when the gateway base URL is None, in the None state (code network_denied) [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
- BR-SET-18: Rejected when the value is not text or is longer than 32 characters [settings/openrouter_models.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L152-L153)
- BR-SET-19: Rejected when no key is provided (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SET-06: Save user preferences

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SET-06 [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Goal: The system validates the request. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Actors: Any authenticated user [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Trigger: Any authenticated user submits User settings [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Confidence: inferred [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

#### Preconditions

- Requires account write. [settings/routes.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L86-L86)

#### Main Flow

1. Any authenticated user submits the preferences save from the User settings screen. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request by rejecting control characters or names over 80 characters, requiring a valid IANA timezone, and requiring a session digest. [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-143: Reject control characters or names over 80 characters [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-637: Time zone must be at least 1 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OWN-07: Your name (optional) must be at most 200 characters long [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104)

#### Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)



## Screens

| Screen | Route |
|---|---|
| N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) | — |
| User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) | — |
| Web search settings page [web-search/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/web-search/page.tsx#L5-L5) | — |
| Settings prompts [prompts/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/prompts/page.tsx#L5-L5) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Workspace and account settings management](fn-rules--cap-cb91648b) [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345) [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-12 | Which business capability do the labels of cap-cb91648b describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-SET-03 | `read_owner_preferences` [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-SET-02 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-SET-05 | `useN8nDraft` [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) [settings/n8n-settings.tsx:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L461-L462) |
| UC-SET-01 | `SystemPromptsWorkspace` [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-SET-07 | `useWebSearchEditor` [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) [settings/web-search-settings.tsx:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L247-L248) |
| UC-SET-04 | `useAiDiscovery.browseOpenRouter` [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-SET-06 | `usePreferencesSave` [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
