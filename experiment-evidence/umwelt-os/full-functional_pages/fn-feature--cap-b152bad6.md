# Workspace AI and privacy settings

## What It Is For

The Workspace AI and privacy settings feature gives workspace administrators one place in the web settings to manage AI providers, embeddings, and privacy screens. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) The endpoint, credential, and query are checked before any outbound request is sent. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) AI discovery runs from the Budgets & timeouts screen only when the workspace is current, a gateway credential or local provider is available, and the session is verified. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) A provider list may contain at most 4 items, and reasoning destinations may contain at most 8 items. [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) Provider identifiers must be between 1 and 32 characters long. [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) Request timeouts have a value limit, and updates must reference an expected revision number within a defined range. [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) They can read model settings only after their identity, workspace membership, and configuration pass checks. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) They can read privacy settings only after identity, membership, and request contents are validated. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) They can change model settings only when every identity, revision, limit, and mapping check passes, and they can update privacy settings only after the request is validated and their identity, membership, and session are confirmed. [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) Any signed-in user can check the visualization router model test result from the Models page. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MOD-05 | Retrieve model settings for an external client | command | External client [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-06 | [Read privacy settings for an external client](fn-uc--UC-MOD-06) | command | External client [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-02 | [Update model settings](fn-uc--UC-MOD-02) | command | External client [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-03 | [Update privacy settings](fn-uc--UC-MOD-03) | command | External client [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-04 | poll pick session | command | Any authenticated user [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |
| UC-MOD-12 | Use the AI settings state | command | Any authenticated user [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) |
| UC-MOD-14 | Use the visualization router state for model test results | command | Any authenticated user [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) |
| UC-MOD-15 | Use web search editor | command | Any authenticated user [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) |
| UC-MOD-01 | Create pick session | command | owner [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |
| UC-MOD-07 | Request search reindex | command | Any authenticated user [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MOD-09 | Use AI discovery | command | Any authenticated user [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MOD-10 | [Test draft AI model settings](fn-uc--UC-MOD-10) | command | Any authenticated user [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MOD-13 | Submit workspace mutation requests | command | Any authenticated user [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |
| UC-MOD-08 | Scan pick session | command | Any authenticated user [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |
| UC-MOD-11 | Cancel changes | command | Any authenticated user [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |
| UC-MOD-16 | Pick a prompt from your phone | query | owner [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |

### UC-MOD-05: Retrieve model settings for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-05 [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Goal: Give an external client read access to the model settings only after its identity, workspace membership and configuration checks pass. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Actors: External client [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Trigger: GET /api/v1/settings/models [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Confidence: inferred [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)

#### Preconditions

- Requires workspace read. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)

#### Main Flow

1. The external client sends a request to read the model settings. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
2. The system checks that the identifier supplied in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a positive actor ID is present. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that a valid workspace and a valid membership role are present. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that a positive membership revision is present. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
6. The system checks that the gateway identity matches the required format. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Explicit owner scope is required". [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- If the condition is not met, the system shows "Explicit configured feature flag is required". [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- If the condition is not met, the system shows "Multi-workspace execution is disabled". [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- If the condition is not met, the system shows "Cache scope does not match execution configuration". [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- If id is invalid, the system shows "Duplicate model id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)

#### Business Rules

- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-267: Duplicate model id [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-407: Models must be at most MAX_DECISION_MODELS [generative_ui/external_router.py:327-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/external_router.py#L327-L328)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-08: Rejected with "Multi-workspace execution is disabled" when the acting user is not user 1 and multi-workspace mode is not enabled; states: disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-28: Rejected with "Explicit owner scope is required" when the scope is neither an internal job scope nor a workspace context with role owner [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-29: Rejected with "Cache scope does not match execution configuration" when the scope's workspace ID differs from the config's workspace ID, or the actor differs from the config's actor user ID, or the scope's membership revision differs from the config's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-30: Rejected with "Explicit configured feature flag is required" when the multi-workspace setting is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)



### UC-MOD-04: poll pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-04 [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Goal: Let an authenticated user check whether a pick session has been picked and receive its prompt once before the session is consumed. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Actors: Any authenticated user [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Trigger: Any authenticated user starts "poll pick session" on Pick qr dialog [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Confidence: inferred [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)

#### Preconditions

- PickSession state is one of: picked. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Requires account. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)

#### Main Flow

1. Any authenticated user starts polling for a pick session from the Pick QR dialog. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system confirms that the response reports success before accepting the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The pick session moves from picked to consumed once its prompt has been returned. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)

#### Postconditions

- The pick session moves from picked to consumed once its prompt has been returned. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2053: The condition of this rule could not be worded in business terms. [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2372: Rejected when the session identifier does not match the required format [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-MOD-18: Rejected when there is no document, or its expiry time is no later than the current time [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112)
- BR-MOD-32: PickSession can change from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Screens

- Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)



### UC-MOD-12: Use the AI settings state

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-12 [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Goal: The system validates the request. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Actors: Any authenticated user [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Trigger: Any authenticated user starts "Use the AI settings state" on Budgets & timeouts [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Confidence: inferred [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)

#### Preconditions

- Requires workspace read, workspace write. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)

#### Main Flow

1. Any authenticated user opens Budgets & timeouts and chooses "['Cancel changes', 'use ai settings state']". [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request, requiring a gateway identity in the required format, an expected revision of at least 1, a request timeout within its value limit, an account id of at least 1, and a session digest. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system refuses the request with the message 'A positive actor ID is required' when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system refuses the request with the message 'A positive membership revision is required' when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The system refuses the request with the message 'A valid workspace ID is required' when the workspace ID is not valid. [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- The system refuses the request with the message 'A positive actor ID is required' when the acting user ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system refuses the request with the message 'Source identity and generation must be supplied together' when only one of the source identity or generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system refuses the request with the message 'A valid source ID and positive generation are required' when the source ID is invalid or the generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Explicit owner scope is required". [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- If the condition is not met, the system shows "Explicit configured feature flag is required". [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- If the condition is not met, the system shows "Multi-workspace execution is disabled". [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- The system refuses the request with the message 'Cache scope does not match execution configuration' when the workspace, acting user or membership revision differs from the configured execution settings. [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- The system refuses the request with the message 'Authentication required' when the session or account is not valid or does not match the supplied user identity. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-01: Expected revision must be between 1 and 9007199254740991 [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)
- BR-MOD-06: Request timeout (seconds) has a value limit [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52)
- BR-MOD-08: Rejected with "Multi-workspace execution is disabled" when the acting user is not user 1 and multi-workspace mode is not enabled; states: disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-28: Rejected with "Explicit owner scope is required" when the scope is neither an internal job scope nor a workspace context with role owner [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-29: Rejected with "Cache scope does not match execution configuration" when the scope's workspace ID differs from the config's workspace ID, or the actor differs from the config's actor user ID, or the scope's membership revision differs from the config's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-30: Rejected with "Explicit configured feature flag is required" when the multi-workspace setting is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)



### UC-MOD-14: Use the visualization router state for model test results

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-14 [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Goal: Allow any signed-in user to check the visualization router model test result from the Models page. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Actors: Any authenticated user [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Trigger: Any authenticated user starts "Use the visualization router state for model test results" on Models page [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Confidence: inferred [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

> Note: +6 more in the rule catalogue [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Preconditions

- Requires workspace read, workspace write. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Main Flow

1. Any authenticated user starts using the visualization router state from the Models page. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
2. The system checks that the gateway identity matches the required format, the expected revision is at least 1, the model is at most 200 characters, the provider ID is at most 32 characters, the API key is at most 4096 characters, the account ID is at least 1, and a session digest is provided, and it reports the states credential_required, internal_router, and consent_required when they apply. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286)
3. The system calculates allow remote visualization routing (value.kind !== 'internal' && value.allow_remote_visualization_routing). [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with "A positive actor ID is required" when the user ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system rejects the request with "A positive membership revision is required" when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The system rejects the request with "A valid workspace ID is required" when the workspace ID is not valid. [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- The system rejects the request with "A positive actor ID is required" when the actor user ID is not a positive integer. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with "Source identity and generation must be supplied together" when only one of the source identity or generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with "A valid source ID and positive generation are required" when the source ID is not valid or the generation is not a positive integer. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Explicit owner scope is required". [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- If the condition is not met, the system shows "Explicit configured feature flag is required". [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- If the condition is not met, the system shows "Multi-workspace execution is disabled". [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- The system rejects the request with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision in the cache scope differs from the execution configuration. [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- The system rejects the request with the credential required error when no API key is supplied. [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791)
- The system returns the test result with the error internal_router when the resolved router is internal. [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681)
- The system returns the test result with the error consent_required when remote routing has not been allowed. [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-25: API key must be between 1 and 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-402: Model must be between 1 and 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-02: Expected revision must be between 1 and 9007199254740991 [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286)
- BR-MOD-03: Provider id must be between 1 and 32 characters long [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288)
- BR-MOD-07: Rejected with "Web search endpoint host is not allowed by deployment policy" when the authority, with the port included only when it is not the default port, is not among the allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- BR-MOD-08: Rejected with "Multi-workspace execution is disabled" when the acting user is not user 1 and multi-workspace mode is not enabled; states: disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-10: Rejected with "Visualization router settings changed; test again" when the current revision differs from the resolved revision [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709)
- BR-MOD-14: Rejected with "Web search endpoint is invalid" when the host value cannot be parsed as an IP address [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- BR-MOD-15: The condition of this rule could not be worded in business terms. (code credential_required) [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791)
- BR-MOD-22: Rejected with "Web search endpoint is invalid" when the origin's scheme is not an allowed scheme, or the origin has no raw host, or the origin has userinfo [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- BR-MOD-24: Rejected when the resolved configuration does not allow remote access (code consent_required) [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683)
- BR-MOD-25: Rejected when the resolved kind is internal (code internal_router) [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681)
- BR-MOD-26: Rejected when the resolved kind is a public keyed kind and the resolved entry lacks either an API key or a base URL [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695)
- BR-MOD-27: Rejected when the resolved typesafe key is absent or empty (code credential_required) [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564)
- BR-MOD-28: Rejected with "Explicit owner scope is required" when the scope is neither an internal job scope nor a workspace context with role owner [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-29: Rejected with "Cache scope does not match execution configuration" when the scope's workspace ID differs from the config's workspace ID, or the actor differs from the config's actor user ID, or the scope's membership revision differs from the config's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-30: Rejected with "Explicit configured feature flag is required" when the multi-workspace setting is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- BR-MOD-34: The calculation applies to the use, viz, router, state and ModelTestResultRecord elements, but no calculation logic is specified. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81)

#### Screens

- Models page [models/page.tsx:5-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/models/page.tsx#L5-L12)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Open Questions

- +6 more in the rule catalogue [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)



### UC-MOD-15: Use web search editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-15 [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Goal: A signed-in user configures and tests a web search provider from the web search settings page, with the endpoint, credential, and query checked before any outbound request is sent. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Actors: Any authenticated user [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Trigger: Any authenticated user starts "Use web search editor" on Web search settings page [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
- Confidence: inferred [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)

#### Preconditions

- Requires workspace read, workspace write. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)

#### Main Flow

1. Any authenticated user starts the use web search editor from the Web search settings page. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request: providers may contain at most 4 items, account id must be at least 1, a session digest is required, and the api key must be at most 4096 characters long. [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system checks that an endpoint exists and that a credential is supplied unless the provider is searxng, and returns credential_required if either is missing. [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the session or account is not valid, or the account identifiers are missing or do not match, the system responds with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If no endpoint is configured, or no key is given for a provider other than searxng, the system raises a credential required error. [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)
- If the endpoint uses a scheme that is not allowed, has no valid host, or includes user information, the system responds with "Web search endpoint is invalid". [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- If the endpoint host cannot be read as an IP address literal, the system responds with "Web search endpoint is invalid". [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- If the endpoint host and port are not on the deployment's allowed host list, the system responds with "Web search endpoint host is not allowed by deployment policy". [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- If the query is empty after surrounding and repeated whitespace is removed, the system raises a web search error. [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107)
- If the query is longer than the allowed maximum length, the system raises a web search error and refuses it rather than truncating it. [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109)
- If the provider is not one of tavily, brave, searxng, or omniroute, or the api key contains non-ASCII or non-printable characters, the system raises a web search error. [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364)
- If the provider's response is not successful, the system raises a web search error. [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-25: API key must be between 1 and 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MOD-04: Providers (comma separated) may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-MOD-07: Rejected with "Web search endpoint host is not allowed by deployment policy" when the authority, with the port included only when it is not the default port, is not among the allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- BR-MOD-11: The condition of this rule could not be worded in business terms. (code credential_required) [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)
- BR-MOD-14: Rejected with "Web search endpoint is invalid" when the host value cannot be parsed as an IP address [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- BR-MOD-16: Rejected when the query length is greater than the web query maximum character limit (code query_too_long) [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109)
- BR-MOD-19: Rejected when no query is provided (code empty_query) [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107)
- BR-MOD-20: Rejected when the web search editor response is successful [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327)
- BR-MOD-22: Rejected with "Web search endpoint is invalid" when the origin's scheme is not an allowed scheme, or the origin has no raw host, or the origin has userinfo [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- BR-MOD-23: The condition of this rule could not be worded in business terms. [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364)

#### Screens

- Web search settings page [web-search/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/web-search/page.tsx#L5-L5)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)



### UC-MOD-01: Create pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-01 [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Goal: The system checks that the request does not break this rule: response.ok. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Actors: owner [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Trigger: owner starts "Create pick session" on Pick qr dialog [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Confidence: inferred [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Requires account write. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Main Flow

1. owner starts "create pick session" on Pick qr dialog. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the server response was successful before it accepts the new session. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the user does not have the required role, the action is denied. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2372: Rejected when the session identifier does not match the required format [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2695: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)



### UC-MOD-07: Request search reindex

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-07 [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Goal: The system checks that the request does not break this rule: Index generation is not available. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Actors: Any authenticated user [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Trigger: Any authenticated user starts "Request search reindex" on Budgets & timeouts [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Confidence: inferred [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)

#### Preconditions

- Requires workspace write. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)

#### Main Flow

1. Any authenticated user requests a search reindex from the Budgets & timeouts screen. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
2. The system checks that the request does not break this rule: Configure and permit a remote embedding model first. [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
3. The system checks that the request does not break this rule: An index generation for another gateway is still running. [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
4. The system checks that the request does not break this rule: Index generation is not available. [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Configure and permit a remote embedding model first". [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
- If the condition is not met, the system shows "An index generation for another gateway is still running". [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
- If the condition is not met, the system shows "Index generation is not available". [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-MOD-09: Rejected with "Configure and permit a remote embedding model first" when the authority check does not permit the request [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
- BR-MOD-12: Rejected when the request does not produce an API error with status 409 [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56)
- BR-MOD-13: Rejected with "Index generation is not available" when the generation is missing for a search or reindex request [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)
- BR-MOD-31: Rejected with "An index generation for another gateway is still running" when a ValueError is raised while creating an index generation during a search reindex request, while the state is running [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)



### UC-MOD-09: Use AI discovery

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-09 [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Goal: An authenticated user runs AI discovery from the Budgets & timeouts screen only when the workspace is current, a gateway credential or local provider is available, and the session is verified. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Actors: Any authenticated user [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Trigger: Any authenticated user starts "Use AI discovery" on Budgets & timeouts [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Confidence: inferred [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

#### Main Flow

1. Any authenticated user starts AI discovery from the Budgets & timeouts screen by choosing the use ai discovery action. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system confirms that a gateway credential or a local provider is available, and otherwise refuses the request with the message "Configure a gateway credential first". [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
5. The system confirms that the account id is at least 1 and that a session digest is provided, and otherwise rejects the request with "Account id must be at least 1; A session digest is required". [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If neither a gateway credential nor a local provider is available, the system refuses the request with the message "Configure a gateway credential first". [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- If the session or account cannot be verified, or the account identifiers do not match, the system rejects the request with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MOD-17: Rejected with "Configure a gateway credential first" when no credential is provided and the connection is not local [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)



### UC-MOD-13: Submit workspace mutation requests

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-13 [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Goal: An authenticated user gets a workspace mutation result from the external operator terms-review endpoints only while the workspace is still current. [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Actors: Any authenticated user [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Trigger: Any authenticated user starts "Submit workspace mutation requests" on the screen [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Confidence: inferred [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)

#### Main Flow

1. An authenticated user starts a mutation in the workspace. [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success, and if it does not, it dispatches failure events and returns the error from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends a PUT request to the operator terms-review endpoint for the workspace connector or the live-map provider. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a PUT request to the operator terms-review endpoint for the workspace connector or the live-map provider. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)



### UC-MOD-08: Scan pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-08 [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Goal: Move a waiting pick session to scanned when an authenticated user scans it from the Pick phone screen. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Actors: Any authenticated user [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Trigger: Any authenticated user starts "Scan pick session" on Pick phone [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Confidence: inferred [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Preconditions

- PickSession state is one of: waiting. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Main Flow

1. Any authenticated user starts the scan pick session action from the Pick phone screen. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response is successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)

#### Postconditions

- PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2053: The condition of this rule could not be worded in business terms. [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2372: Rejected when the session identifier does not match the required format [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2695: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-MOD-33: PickSession can change from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Screens

- Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)



### UC-MOD-11: Cancel changes

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-11 [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Goal: The system checks that the request does not break this rule: Test result could not be stored. [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Actors: Any authenticated user [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Trigger: Any authenticated user chooses "Cancel changes" on Budgets & timeouts [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Confidence: inferred [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)

#### Preconditions

- Requires workspace write. [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)

#### Main Flow

1. Any authenticated user opens Budgets & timeouts and chooses "Cancel changes". [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request so that the model name is 1 to 256 characters long and the provider id is 1 to 64 characters long. [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
5. The system checks whether the stored test result is missing. [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If no test result is returned, the system fails with the message "Test result could not be stored". [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2793: Rejected with "Test result could not be stored" when the AI model test record cannot be found [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- BR-GEN-402: Model must be between 1 and 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-403: Model must be between 1 and 200 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-GEN-488: Provider id must be between 1 and 32 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-GEN-490: Provider id must be between 1 and 32 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)



### UC-MOD-16: Pick a prompt from your phone

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-16 [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Goal: not stated [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Actors: owner [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Trigger: owner chooses "Pick a prompt from your phone" on Pick qr button [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Confidence: inferred [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Requires account. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Main Flow

1. owner opens Pick qr button and chooses "Pick a prompt from your phone". [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Pick qr button [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)



## Screens

| Screen | Route |
|---|---|
| Models page [models/page.tsx:5-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/models/page.tsx#L5-L12) | — |
| Pick qr button  | — |
| Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119) | — |
| Web search settings page [web-search/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/web-search/page.tsx#L5-L5) | — |
| Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226) | — |
| Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95) | — |

## Data

- ModelTestResultRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Workspace AI and privacy settings](fn-rules--cap-b152bad6) [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286).

## Traceability

| Use case | Code |
|---|---|
| UC-MOD-05 | `read_models` [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-06 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-02 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-03 | `patch_privacy` [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-04 | `pollPickSession` [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |
| UC-MOD-12 | `useAiSettingsState` [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) [settings/ai-settings.tsx:580-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L580-L581) |
| UC-MOD-14 | `useVizRouterState` [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) [settings/viz-router-card.tsx:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L527-L527) [settings/viz-router-card.tsx:503-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L503-L508) |
| UC-MOD-15 | `useWebSearchEditor` [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) [settings/web-search-settings.tsx:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L247-L248) |
| UC-MOD-01 | `createPickSession` [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |
| UC-MOD-07 | `requestSearchReindex` [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MOD-09 | `useAiDiscovery` [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MOD-10 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MOD-13 | `useProviderReviewController.mutationFn` [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |
| UC-MOD-08 | `scanPickSession` [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |
| UC-MOD-11 | `useAiModelTest.finishTest` [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |
| UC-MOD-16 | — [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |
