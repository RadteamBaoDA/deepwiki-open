# Dashboard, Briefs and Data Sources

## What It Is For

The Dashboard, Briefs and Data Sources feature covers how information enters a workspace, how it is arranged on dashboards, and how daily briefs are produced and shared. Briefs are generated and read through programmatic interfaces, and a signed-in user can request a new daily brief. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) An external client can retrieve one shared brief, but only one it is authorized to see. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) Before using the Live Map, an external client must review the Live Map terms. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) Users can add a data source from the source list or the datasource picker, and both routes require a registered provider. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) The provider step only continues when the chosen provider and source type are valid and permitted for the workspace, and the source type must match the registered provider. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) A Gmail source can be added through the starter pack wizard when the provider and workspace rules are met. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) Data source names must be between 1 and 200 characters long, and automatic source identifiers are limited to 64 items. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) A bulk gadget change can be previewed only after the system confirms the workspace is current and the source assignments are valid. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) When a weather tile fails to load, the user receives an error that reports the response status. [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DAS2-12 | Read a shared brief by identifier | command | External client [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) |
| UC-DAS2-09 | Review Live Map terms | command | External client [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| UC-DAS2-08 | Generate a daily brief | command | Any authenticated user [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) |
| UC-DAS2-01 | Apply dashboard preset | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-02 | Apply a bulk gadget step to a dashboard | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-03 | Add Gmail source | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-10 | Preview bulk gadget step | command | Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-11 | Add Gmail source | command | Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-04 | Connect an API | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-05 | Continue past the provider step | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-06 | Add a data source from the datasource picker | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-07 | Add Gmail source | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-13 | get brief slot owner | query | Any authenticated user [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) |
| UC-DAS2-16 | View/Search Run history | query | Any authenticated user [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) |
| UC-DAS2-15 | list dashboard presets | query | Any authenticated user [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) |
| UC-DAS2-17 | load | query | Any authenticated user [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) |
| UC-DAS2-14 | Run history | query | Any authenticated user [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) |

### UC-DAS2-12: Read a shared brief by identifier

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-12 [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Goal: Let an external client retrieve one shared brief that it is authorized to see. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Actors: External client [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Trigger: GET /api/v1/briefs/{brief_id} [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Confidence: inferred [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:947-947](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L947-L947)

#### Main Flow

1. An external client requests one brief by its brief identifier. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
2. The system checks that the due time matches the required format and includes a Z or offset. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
3. The system looks up the brief and confirms that it exists. [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
4. The system confirms that a positive actor ID is present. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system confirms that a valid workspace and membership role are present. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system confirms that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the brief is not found, the request fails with "Brief not found". [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
- If the actor ID is missing or is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the request fails with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the due instant is not an ISO 8601 time with Z or an offset, the request fails with dueInstantOffsetRequired. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- Internal checks: BR-GEN-2113, BR-OTH-138 [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)

#### Business Rules

- BR-DAS2-10: Rejected with "Brief not found" when the brief is not found [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-OTH-138: Rejected with "A PublicationFence is required" when the fence is not a publication fence [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)



### UC-DAS2-09: Review Live Map terms

#### Summary

- Id: UC-DAS2-09 [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Goal: Let an external client review the Live Map terms before using the Live Map. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Actors: External client [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Trigger: GET /api/v1/live-map/terms-review [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Confidence: confirmed [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)

#### Preconditions

- Requires owner. [dashboard/live_config_routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L131-L131)

#### Main Flow

1. An external client requests the Live Map terms for review. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
2. The system checks that the terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-AUT-188: The condition of this rule could not be worded in business terms. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: The condition of this rule could not be worded in business terms. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-3601: The condition of this rule could not be worded in business terms. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-150: The condition of this rule could not be worded in business terms. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: The condition of this rule could not be worded in business terms. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)



### UC-DAS2-08: Generate a daily brief

#### Summary

- Id: UC-DAS2-08 [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Goal: An authenticated user requests a new daily brief to be generated. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Actors: Any authenticated user [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Trigger: POST /api/v1/briefs/generate [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Confidence: confirmed [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

#### Main Flow

1. Any authenticated user sends a request to generate a brief. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS2-01: Apply dashboard preset

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-01 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Let an authenticated user apply a dashboard preset in create, append, or replace mode without accidentally overwriting a dashboard. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Apply preset" on Preset picker [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. The user chooses Apply preset from the preset picker. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that append mode includes a target dashboard and a current revision, and no replace confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that create mode does not include a target dashboard, a revision, or a replace confirmation. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that replace mode includes a target dashboard, a current revision, and a replace confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system sends the preset apply request to the server. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "replace mode requires target, expected_revision, and replace_confirmed". [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If the condition is not met, the system shows "append mode requires target and expected_revision, without replace_confirmed". (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If the condition is not met, the system shows "create mode cannot include replacement fields". (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is absent [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when a target dashboard, expected revision, or replace confirmation is supplied (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Preset picker [dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-02: Apply a bulk gadget step to a dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-02 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Let any authenticated user apply a bulk gadget change to a dashboard in create, append, or replace mode, with checks that prevent accidental replacement. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Apply" on Bulk gadget step [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. Any authenticated user chooses Apply on the bulk gadget step. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that append mode has a target dashboard and an expected revision, and no replace confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that create mode has no target dashboard, expected revision, or replace confirmation. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that replace mode has a target dashboard, an expected revision, and a replace confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The apply request is submitted to the workspace for the chosen mode. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "replace mode requires target, expected_revision, and replace_confirmed". [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If the condition is not met, the system shows "append mode requires target and expected_revision, without replace_confirmed". (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If the condition is not met, the system shows "create mode cannot include replacement fields". (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is absent [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when a target dashboard, expected revision, or replace confirmation is supplied (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Bulk gadget step [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-03: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-03 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Add a Gmail source to the workspace through the starter pack wizard. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. The user chooses Add Gmail source on the Starter pack wizard screen. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that append mode has a target and an expected revision and no replace confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that create mode carries no replacement fields. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that replace mode has a target, an expected revision, and a replace confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system checks the apply request before accepting it. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "replace mode requires target, expected_revision, and replace_confirmed". [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If the condition is not met, the system shows "append mode requires target and expected_revision, without replace_confirmed". (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If the condition is not met, the system shows "create mode cannot include replacement fields". (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is absent [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard or expected revision is missing, or replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when a target dashboard, expected revision, or replace confirmation is supplied (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-10: Preview bulk gadget step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-10 [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Goal: Let any authenticated user preview a bulk gadget step after the system confirms the workspace is current and the source assignments are valid. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Actors: Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Trigger: Any authenticated user chooses "Preview" on Bulk gadget step [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Confidence: inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. The user chooses Preview on the Bulk gadget step. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that each slot contains distinct source IDs. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system validates the preview request. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If a slot contains repeated source IDs, the system rejects the request with the message "slot {slot_id} must contain distinct source IDs" as a validation error. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Business Rules

- BR-DAS2-01: Auto source ids may contain at most 64 items [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)
- BR-DAS2-11: Rejected with "slot {slot_id} must contain distinct source IDs" when a slot's source ID list or the auto source ID list contains a repeated source ID [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Bulk gadget step [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-11: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-11 [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Goal: Let an authenticated user add a Gmail source from the starter pack wizard. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Actors: Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Confidence: inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. The authenticated user chooses Add Gmail source in the Starter pack wizard. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that each slot contains distinct source IDs. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system validates the submitted request. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If a slot contains repeated source IDs, the system rejects the request with the message "slot {slot_id} must contain distinct source IDs". [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Business Rules

- BR-DAS2-01: Auto source ids may contain at most 64 items [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)
- BR-DAS2-11: Rejected with "slot {slot_id} must contain distinct source IDs" when a slot's source ID list or the auto source ID list contains a repeated source ID [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-04: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-04 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: An authenticated user connects an external provider as a new source from the source list, provided the provider, source type, and access rules are valid. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Connect an API on the Source list screen. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the type registered for the chosen provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the chosen provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system checks the request for an unregistered provider or a source type that does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the condition is not met, the system shows "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected source type is registered for the provider and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources for that provider already exist in the scope (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not an instance operator (roles: instance operator, instance_operator) [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is set and it has no registered source type [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-05: Continue past the provider step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-05 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: Let an authenticated user continue from the provider step only when the chosen provider and source type are valid and permitted for the workspace. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Continue" on Provider step [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Continue on the Provider step. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the type registered for the provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the source type does not match the registered provider, the system returns "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the provider is not registered, the system returns "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace is not valid or a revision is not positive, the system returns "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is not a positive value, the system returns "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive value, the system returns "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected source type is registered for the provider and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources for that provider already exist in the scope (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not an instance operator (roles: instance operator, instance_operator) [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is set and it has no registered source type [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Provider step [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-06: Add a data source from the datasource picker

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-06 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: Let an authenticated user add a new data source for a registered provider from the datasource picker. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Add source" on Datasource picker [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Add source in the datasource picker. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the source type registered for the provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request when the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the condition is not met, the system shows "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected source type is registered for the provider and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources for that provider already exist in the scope (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not an instance operator (roles: instance operator, instance_operator) [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is set and it has no registered source type [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Datasource picker [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-07: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-07 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: Let an authenticated user add a Gmail source to a workspace from the starter pack wizard, provided the provider and workspace rules are met. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Add Gmail source in the Starter pack wizard. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type does not match the registered provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is not registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request when the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the source type does not match the registered provider, the system rejects the source with the message "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the provider is not registered, the system rejects the source with the message "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace is not valid or a revision is not positive, the system rejects the request with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is not a positive ID, the system rejects the request with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace or membership role is not valid, the system rejects the request with the message "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not positive, the system rejects the request with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected source type is registered for the provider and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources for that provider already exist in the scope (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not an instance operator (roles: instance operator, instance_operator) [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is set and it has no registered source type [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-13: get brief slot owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-13 [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Goal: not stated [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Actors: Any authenticated user [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Trigger: Any authenticated user starts "get brief slot owner" on Brief gadget [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Confidence: inferred [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:914-914](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L914-L914)

#### Main Flow

1. Any authenticated user starts "get brief slot owner" on Brief gadget. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Brief gadget [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)



### UC-DAS2-16: View/Search Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-16 [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
- Goal: not stated [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
- Actors: Any authenticated user [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
- Trigger: Any authenticated user chooses "Run history" on Run history [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
- Confidence: inferred [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)

> Note: +3 more in the rule catalogue [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)

#### Preconditions

- Requires owner. [sources/system_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L31-L31)

#### Main Flow

1. Any authenticated user opens Run history and chooses "Run history". [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
2. The system calls GET /api/v1/connectors/catalog. [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: Operation not found. [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53)
5. The system checks that the request does not break this rule: Operation not found. [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "An explicit Source scope is required". [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21)
- If the condition is not met, the system shows "Workspace owner required". [sources/_scope.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L22-L23)
- If the condition is not met, the system shows "Admin workspace access is read-only". [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67)

#### Business Rules

- BR-DAS2-08: Rejected with "Operation not found" when the error's status code is 401, 403 or 409 [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53)
- BR-DAS2-12: Rejected with "Operation not found" when the source purge operation cannot be found [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58)
- BR-GEN-1557: Rejected with "An explicit Source scope is required" when the scope is neither a workspace context, an admin workspace read context, nor an internal job scope [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1866: Rejected with "Admin workspace access is read-only" when a lock is requested for an admin workspace read context [relationships/_common.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L54-L55) [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)

#### Open Questions

- +3 more in the rule catalogue [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)



### UC-DAS2-15: list dashboard presets

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-15 [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
- Goal: not stated [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
- Actors: Any authenticated user [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
- Trigger: Any authenticated user starts "list dashboard presets" on Preset picker [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
- Confidence: inferred [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)

#### Main Flow

1. Any authenticated user starts "list dashboard presets" on Preset picker. [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Preset picker [dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)



### UC-DAS2-17: load

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-17 [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
- Goal: not stated [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
- Actors: Any authenticated user [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
- Trigger: Any authenticated user starts "load" on the screen [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
- Confidence: inferred [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)

#### Main Flow

1. Any authenticated user starts "load" on the screen. [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
2. The system calls GET /api/v1/live-map/weather/{layer}/1/{x}/{y}. [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
3. The system checks that the request does not break this rule: Weather tile: ${response.status}. [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)
4. The system checks that the request does not break this rule: Canvas unavailable. [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
5. The system recalculates source y. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Weather tile: ${response.status}". [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)
- If the condition is not met, the system shows "Canvas unavailable". [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Business Rules

- BR-DAS2-07: Rejected with "Weather tile: ${response.status}" when the weather tile response is not successful [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)
- BR-GEN-3620: The condition of this rule could not be worded in business terms. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)
- BR-GEN-788: Rejected with "Canvas unavailable" when the 2D canvas context for the source or for the target is missing [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)



### UC-DAS2-14: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-14 [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
- Goal: not stated [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
- Actors: Any authenticated user [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
- Trigger: Any authenticated user chooses "Run history" on Disconnect dialog [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
- Confidence: inferred [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)

#### Preconditions

- Requires workspace observer read. [sources/routes.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L168-L168)

#### Main Flow

1. Any authenticated user opens Disconnect dialog and chooses "Run history". [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Source impact includes private activity counts. [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Source impact includes private activity counts". [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)

#### Business Rules

- BR-DAS2-15: Rejected with "Source impact includes private activity counts" when the caller's role is admin_viewer [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Disconnect dialog [sources/disconnect-dialog.tsx:99-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/disconnect-dialog.tsx#L99-L170)

#### Test Scenarios

- [Test Scenarios: Dashboard, Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)



## Screens

| Screen | Route |
|---|---|
| Brief gadget  | — |
| Disconnect dialog [sources/disconnect-dialog.tsx:99-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/disconnect-dialog.tsx#L99-L170) | — |
| Gadget editor  | — |
| Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942) | — |
| Preset picker [dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427) | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |
| Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643) | — |

## Data

- Source Purge Run [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## Rules

The business rules of this feature are listed in [Business Rules: Dashboard, Briefs and Data Sources](fn-rules--cap-ac507a41) [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21).

## Traceability

| Use case | Code |
|---|---|
| UC-DAS2-12 | `read_brief` [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) |
| UC-DAS2-09 | `pending_live_terms` [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| UC-DAS2-08 | `generate_brief` [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) |
| UC-DAS2-01 | `applyDashboardPreset` [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-02 | `applyDashboardPreset` [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-03 | `applyDashboardPreset` [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-10 | `previewDashboardPreset` [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-11 | `previewDashboardPreset` [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-04 | `createConnectorSource` [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-05 | `createConnectorSource` [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-06 | `createConnectorSource` [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-07 | `createConnectorSource` [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-13 | — [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) |
| UC-DAS2-16 | — [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) |
| UC-DAS2-15 | — [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) |
| UC-DAS2-17 | — [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) |
| UC-DAS2-14 | — [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) |
