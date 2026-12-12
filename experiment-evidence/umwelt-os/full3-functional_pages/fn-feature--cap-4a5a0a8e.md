# Configure AI models and privacy settings

## What It Is For

This feature lets owners read and update their AI model and privacy settings through the settings interface and the web screens. Owners can review and change how AI models are assigned to each role in the workspace, and the system validates each request before it is applied. Owners can also manage privacy settings, including the number of destinations allowed for reasoning, which is capped at eight. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) External clients can read a workspace's model settings only after their identity, workspace membership, and membership revision have been verified. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) External clients can read their own privacy settings once their identity, membership, and request validity have been confirmed. [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) External clients can change privacy settings only after their identity, membership, and revision have been verified, so updates are checked against the current version. [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) Before remote visualization routing is used, an authenticated user can test the visualization router state on the Models page to confirm it works. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) If the visualization router settings change after they were resolved, the test is rejected and the user must run it again. [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) Revision numbers for AI settings and visualization router settings must be at least 1, which helps reject invalid or outdated updates. [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286) Visualization router provider identifiers are limited to 32 characters. [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) Model test results are based on the saved AI settings state, which the system validates before use. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) If the resolved API key is empty, the request is rejected and the user is told that a credential is required. [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) When multi-workspace execution is disabled and the actor is not permitted to use it, the request is rejected. [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) Request timeouts are subject to a maximum value limit. [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MOD-06 | Read the model settings list | command | External client [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-07 | [Read privacy settings for an external client](fn-uc--UC-MOD-07) | command | External client [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-04 | [Update model role settings](fn-uc--UC-MOD-04) | command | External client [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-05 | [Update privacy settings](fn-uc--UC-MOD-05) | command | External client [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-08 | Use AI settings state for model test results | command | Any authenticated user [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) |
| UC-MOD-09 | Test visualization router state | command | Any authenticated user [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) |
| UC-MOD-01 | Create workflow | command | Any authenticated user [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) |
| UC-MOD-02 | set active | command | Any authenticated user [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) |
| UC-MOD-03 | Update workflow | command | Any authenticated user [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) |
| UC-MOD-10 | find workflows | query | Any authenticated user [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) |

### UC-MOD-06: Read the model settings list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-06 [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Goal: Let an external client read the model settings for a workspace only after its identity, workspace membership, and membership revision are verified. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Actors: External client [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Trigger: GET /api/v1/settings/models [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
- Confidence: inferred [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)

#### Preconditions

- Requires workspace read. [settings/routes.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L305-L305)

#### Main Flow

1. The external client requests the model settings list. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
2. The system checks that the request identifiers match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a positive actor ID is provided. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that a valid workspace and a valid membership role are provided. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that a positive membership revision is provided. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
6. The system checks the request content before processing it. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the actor ID is not a positive whole number, the system rejects the request with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the same model id appears more than once in the models list, the system rejects the request with the message "Duplicate model id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- Internal checks: BR-GEN-2256, BR-GEN-2907, BR-GEN-3135, BR-GEN-828, BR-MOD-06, BR-MOD-15, BR-MOD-16, BR-MOD-17 [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-259: Duplicate model id [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-397: Models must be at most MAX_DECISION_MODELS [generative_ui/external_router.py:327-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/external_router.py#L327-L328)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-06: Rejected with "Multi-workspace execution is disabled" when the actor is not 1 and multi-workspace execution is disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-15: Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-16: Rejected with "Cache scope does not match execution configuration" when the scope's workspace differs from the configuration's workspace, or the actor differs from the configuration's actor user, or the scope's membership revision differs from the configuration's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-17: Rejected with "Explicit configured feature flag is required" when the multi-workspace enabled flag is not a boolean [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)



### UC-MOD-08: Use AI settings state for model test results

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-08 [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Goal: The system validates the request. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Actors: Any authenticated user [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Trigger: Any authenticated user starts "Use AI settings state for model test results" on Budgets & timeouts [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
- Confidence: inferred [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)

#### Preconditions

- Requires workspace read, workspace write. [model_gateway/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L100-L100) [settings/routes.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L203-L203)

#### Main Flow

1. Any authenticated user opens Budgets & timeouts and chooses "['Cancel changes', 'use ai settings state']". [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the response and, when it is not successful, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system requires a session digest to be included in the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- Internal checks: BR-GEN-2256, BR-GEN-2907, BR-GEN-3135, BR-GEN-828, BR-MOD-06, BR-MOD-15, BR-MOD-16, BR-MOD-17 [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-01: Ai settings expected revision must be at least 1 [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)
- BR-MOD-05: Request timeout (seconds) has a value limit [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52)
- BR-MOD-06: Rejected with "Multi-workspace execution is disabled" when the actor is not 1 and multi-workspace execution is disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-15: Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-16: Rejected with "Cache scope does not match execution configuration" when the scope's workspace differs from the configuration's workspace, or the actor differs from the configuration's actor user, or the scope's membership revision differs from the configuration's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-17: Rejected with "Explicit configured feature flag is required" when the multi-workspace enabled flag is not a boolean [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)



### UC-MOD-09: Test visualization router state

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-09 [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Goal: Allow an authenticated user to verify the visualization router state on the Models page before remote visualization routing is used. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Actors: Any authenticated user [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Trigger: Any authenticated user starts "Test visualization router state" on Models page [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
- Confidence: inferred [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

> Note: flow may be incomplete [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L203-L203) [settings/routes.py:530-530](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L530-L530)

#### Main Flow

1. Any authenticated user starts the visualization router state test from the Models page. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
2. The system checks that a session digest is present and that credential_required, internal_router, and consent_required do not apply. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286)
3. The system calculates whether remote visualization routing is allowed. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the request is rejected (credential required). [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791)
- If the condition is not met, the request is rejected (internal router). [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681)
- If the condition is not met, the request is rejected (consent required). [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683)
- If the condition is not met, the request is rejected (credential required). [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564)
- If the condition is not met, the system shows "Web search endpoint host is not allowed by deployment policy". [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- The test is stopped with the message "Visualization router settings changed; test again" when the router settings changed during the test. [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709)
- Internal checks: BR-GEN-2256, BR-GEN-2907, BR-GEN-3135, BR-GEN-828, BR-MOD-06, BR-MOD-15, BR-MOD-16, BR-MOD-17, BR-OTH-170, BR-OTH-205, BR-OTH-59, BR-OTH-85 [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-24: Viz decision models api key must be at most 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-393: Viz router model must be at most 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-MOD-02: Viz router expected revision must be at least 1 [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286)
- BR-MOD-03: Viz router provider id must be at most 32 characters long [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288)
- BR-MOD-06: Rejected with "Multi-workspace execution is disabled" when the actor is not 1 and multi-workspace execution is disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22)
- BR-MOD-07: Rejected with "Visualization router settings changed; test again" when the resolved visualization router revision differs from the revision resolved earlier [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709)
- BR-MOD-08: Rejected when the resolved API key is empty (code credential_required) [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791)
- BR-MOD-11: Rejected when the resolved visualization router does not allow remote use (code consent_required) [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683)
- BR-MOD-12: Rejected when the resolved visualization router is of the internal kind (code internal_router) [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681)
- BR-MOD-13: Rejected when the router kind requires a key and the API key or base URL is missing [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695)
- BR-MOD-14: Rejected when the resolved typesafe credential is missing (code credential_required) [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564)
- BR-MOD-15: Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18)
- BR-MOD-16: Rejected with "Cache scope does not match execution configuration" when the scope's workspace differs from the configuration's workspace, or the actor differs from the configuration's actor user, or the scope's membership revision differs from the configuration's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28)
- BR-MOD-17: Rejected with "Explicit configured feature flag is required" when the multi-workspace enabled flag is not a boolean [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20)
- BR-MOD-18: No calculation logic is provided for this rule, so no derived value is specified. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-170: Rejected with "Web search endpoint is invalid" when the origin scheme is not allowed (only https, or http when HTTP is allowed), the origin has no raw host, or the origin carries userinfo [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251)
- BR-OTH-205: Rejected with "Model gateway is not configured" when the base URL is missing or no API key is present [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030)
- BR-OTH-48: Rejected with "Web search endpoint host is not allowed by deployment policy" when the origin's host, with the port appended unless it is the default port for the scheme, is not in the deployment's allowed host list [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-85: Rejected with "Web search endpoint is invalid" (condition: ipaddress.ip_address(host) raises ValueError) [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Models page [models/page.tsx:5-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/models/page.tsx#L5-L12)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Open Questions

- flow may be incomplete [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MOD-01: Create workflow

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-01 [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
- Goal: Create a new workflow from the Drive workflow operation so that an authenticated user gets a usable workflow identifier. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
- Actors: Any authenticated user [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
- Trigger: Any authenticated user starts "Create workflow" on Drive workflow operation [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
- Confidence: inferred [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)

#### Main Flow

1. An authenticated user starts the create workflow action from the Drive workflow operation screen. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
2. The system sends the new workflow definition to the external workflow service to create it. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
3. The system checks that the workflow service's response contains a non-empty workflow identifier. [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362)

#### Alternative and Exception Flows

- The workflow creation fails because the workflow service's response did not include a workflow ID. [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362)

#### Postconditions

- The system sends the new workflow definition to the external workflow service to create it. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)

#### Business Rules

- BR-MOD-09: Rejected with "n8n workflow create response omitted its ID" when the identifier in the workflow creation response is not a non-empty text value [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362)

#### Screens

- Drive workflow operation [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)



### UC-MOD-02: set active

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-02 [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
- Goal: The system calls POST /api/v1/workflows/{workflow_id}/{action}. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
- Actors: Any authenticated user [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
- Trigger: Any authenticated user starts "set active" on Drive workflow operation [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
- Confidence: inferred [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Main Flow

1. Any authenticated user starts "set active" on Drive workflow operation. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
2. The system calls POST /api/v1/workflows/{workflow_id}/{action}. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Postconditions

- The system calls POST /api/v1/workflows/{workflow_id}/{action}. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Screens

- Drive workflow operation [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)



### UC-MOD-03: Update workflow

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-03 [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
- Goal: Let any authenticated user update an existing workflow. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
- Actors: Any authenticated user [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
- Trigger: Any authenticated user starts "Update workflow" on Drive workflow operation [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
- Confidence: inferred [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Main Flow

1. Any authenticated user starts the update workflow action on the Drive workflow operation screen. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
2. The system sends the workflow update request to the external system. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Postconditions

- The system sends the workflow update request to the external system. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Screens

- Drive workflow operation [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)



### UC-MOD-10: find workflows

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MOD-10 [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
- Goal: not stated [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
- Actors: Any authenticated user [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
- Trigger: Any authenticated user starts "find workflows" on Drive workflow operation [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
- Confidence: inferred [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)

#### Main Flow

1. Any authenticated user starts "find workflows" on Drive workflow operation. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
2. The system calls GET /api/v1/workflows. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320)
3. The system checks that the request does not break this rule: n8n workflow lookup returned an invalid list. [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325)
4. The system checks that the request does not break this rule: n8n workflow lookup exceeded its pagination bound. [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335)
5. The system calls GET /api/v1/workflows/{workflow_id}. [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
6. The system checks that the request does not break this rule: n8n workflow response is invalid. [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "n8n workflow lookup returned an invalid list". [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325)
- If the condition is not met, the system shows "n8n workflow lookup exceeded its pagination bound". [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335)
- If the condition is not met, the system shows "n8n workflow response is invalid". [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348)

#### Business Rules

- BR-GEN-2180: Rejected with "n8n workflow response is invalid" when the payload is not a JSON object [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348)
- BR-GEN-2288: Rejected with "n8n workflow lookup returned an invalid list" when the workflows returned by the lookup are not a list [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325)
- BR-GEN-2484: Rejected with "n8n workflow lookup exceeded its pagination bound" when the lookup page number equals 19 [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335)

#### Screens

- Drive workflow operation [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)

#### Test Scenarios

- [Test Scenarios: Configure AI models and privacy settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)



## Screens

| Screen | Route |
|---|---|
| Models page [models/page.tsx:5-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/models/page.tsx#L5-L12) | — |
| Drive workflow operation  | — |

## Data

- ModelTestResultRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Configure AI models and privacy settings](fn-rules--cap-4a5a0a8e) [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286).

## Traceability

| Use case | Code |
|---|---|
| UC-MOD-06 | `read_models` [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-07 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-04 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-05 | `patch_privacy` [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-08 | `useAiSettingsState` [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) [settings/ai-settings.tsx:580-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L580-L581) |
| UC-MOD-09 | `useVizRouterState` [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) [settings/viz-router-card.tsx:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L527-L527) [settings/viz-router-card.tsx:503-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L503-L508) |
| UC-MOD-01 | `N8nApi.create_workflow` [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) |
| UC-MOD-02 | `N8nApi.set_active` [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) |
| UC-MOD-03 | `N8nApi.update_workflow` [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) |
| UC-MOD-10 | — [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) |
