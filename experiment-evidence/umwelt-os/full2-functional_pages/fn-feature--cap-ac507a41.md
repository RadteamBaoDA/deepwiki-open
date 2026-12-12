# Dashboards, Daily Briefs and Data Sources

## What It Is For

The live map feeds daily briefs that are revised over time, so each brief reflects the map as it stood when it was produced. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) Any signed-in user can request a new brief when they need a fresh summary. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) A brief can also be shared with an external client, who gets read access only after identity, workspace and membership checks pass. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) Before using the live map, the user must accept its terms, and the system checks that the terms version matches the required format. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) Dashboards are built from gadgets, which can be created, configured, previewed, evaluated for highlights and removed. Dashboard presets can be applied in create, replace or append mode, with target and revision checks that prevent accidental overwrites. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) Data Sources bring external information into the workspace, and users can add one from the source picker only when the chosen provider is registered and the source type matches it. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) The starter pack wizard offers a guided route, such as adding a Gmail source to a slot so the workspace starts collecting that mail data. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) The provider step checks every request, so only registered providers, matching source types and authorized operators can add a source. Local-service connectors are restricted to the instance operator, so ordinary users cannot connect them. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) Source names must be between 1 and 200 characters, which keeps labels clear and manageable. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) A single request can include at most 64 automatic source identifiers. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) Preview fingerprints must match the required format. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) When a load fails, the user sees a clear status message rather than a silent failure, and requests that are unauthorized or conflict with existing state return an "Operation not found" message. [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116) [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DAS2-12 | Read a shared brief | command | External client [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) |
| UC-DAS2-09 | Review live map terms | command | External client [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| UC-DAS2-08 | Generate a brief | command | Any authenticated user [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) |
| UC-DAS2-01 | Apply dashboard preset | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-02 | Apply bulk gadget step | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-03 | Add Gmail source | command | Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-10 | Preview the bulk gadget step | command | Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-11 | Add a Gmail source from the starter pack wizard | command | Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-04 | Connect an API | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-05 | Continue from the provider step | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-06 | Add source | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-07 | Add Gmail source | command | Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-13 | get brief slot owner | query | Any authenticated user [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) |
| UC-DAS2-16 | View/Search Run history | query | Any authenticated user [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) |
| UC-DAS2-15 | list dashboard presets | query | Any authenticated user [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) |
| UC-DAS2-17 | load | query | Any authenticated user [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) |
| UC-DAS2-14 | Run history | query | Any authenticated user [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) |

### UC-DAS2-12: Read a shared brief

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-12 [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Goal: Give an external client read access to one shared brief once its identity, workspace and membership checks pass. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Actors: External client [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Trigger: GET /api/v1/briefs/{brief_id} [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
- Confidence: inferred [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:947-947](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L947-L947)

#### Main Flow

1. The external client requests one brief by its brief ID. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
2. The system validates that any due instant in the request matches the required format. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
3. The system checks whether the requested brief exists and stops with a not-found response if it does not. [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
4. The system checks that the actor ID is a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system checks that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Brief not found". [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A PublicationFence is required". [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If Due instant (ISO 8601 with Z or offset) is invalid, the system shows "dueInstantOffsetRequired". [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

#### Business Rules

- BR-DAS2-10: Rejected with "Brief not found" when the requested item is not found [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-OTH-138: Rejected with "A PublicationFence is required" when the fence is not a publication fence [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)



### UC-DAS2-09: Review live map terms

#### Summary

- Id: UC-DAS2-09 [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Goal: The system checks the entered data (Terms version must match the required format). [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Actors: External client [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Trigger: GET /api/v1/live-map/terms-review [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
- Confidence: confirmed [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)

#### Preconditions

- Requires owner. [dashboard/live_config_routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L131-L131)

#### Main Flow

1. The external client requests the live map terms review. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
2. The system checks that the terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-AUT-188: For the listed operations and the Live Map credential put, no calculation is defined. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: For the listed operations, the calculation applies when the state is complete or completed, and the onboarding step is saved with the current UTC time. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-150: For the listed operations, the calculation applies when the state is active. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: For the listed operations, no calculation is defined. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)



### UC-DAS2-08: Generate a brief

#### Summary

- Id: UC-DAS2-08 [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Goal: Allow any authenticated user to request generation of a brief. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Actors: Any authenticated user [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Trigger: POST /api/v1/briefs/generate [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)
- Confidence: confirmed [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

#### Main Flow

1. Any authenticated user submits a request to generate a brief. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS2-01: Apply dashboard preset

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-01 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Let an authenticated user apply a dashboard preset in create, replace, or append mode, with the target and revision checks that prevent accidental overwrites. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Apply preset" on Preset picker [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. Any authenticated user chooses Apply preset in the Preset picker. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. In append mode, the system requires a target dashboard and an expected revision, and it rejects any replacement confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. In create mode, the system rejects any target dashboard, expected revision, or replacement confirmation. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. In replace mode, the system requires a target dashboard, an expected revision, and an explicit replacement confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system validates the preset apply request, which requires an explicit target and current revision for replace and append, and defaults to create. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If replace mode is missing the target dashboard, the expected revision, or the replacement confirmation, the system rejects the request. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If append mode is missing the target dashboard or the expected revision, or includes a replacement confirmation, the system rejects the request. (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If create mode includes a target dashboard, an expected revision, or a replacement confirmation, the system rejects the request. (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is not confirmed [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is confirmed (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when the target dashboard ID is provided, or the expected revision is provided, or the replacement is confirmed (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Preset picker [dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-02: Apply bulk gadget step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-02 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Let any authenticated user apply a bulk gadget change to a dashboard in create, append, or replace mode, with checks that prevent accidental replacement. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Apply" on Bulk gadget step [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. Any authenticated user chooses Apply on the Bulk gadget step. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that append mode has a target and an expected revision, without replacement confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that create mode carries no replacement fields. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that replace mode has a target, an expected revision, and replacement confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system submits the apply request. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If replace mode lacks a target, an expected revision, or replacement confirmation, the system rejects the request with "replace mode requires target, expected_revision, and replace_confirmed". [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If append mode lacks a target or an expected revision, or includes replacement confirmation, the system rejects the request with "append mode requires target and expected_revision, without replace_confirmed". (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If create mode includes a target, an expected revision, or replacement fields, the system rejects the request with "create mode cannot include replacement fields". (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is not confirmed [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is confirmed (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when the target dashboard ID is provided, or the expected revision is provided, or the replacement is confirmed (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Bulk gadget step [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-03: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-03 [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Goal: Allow any authenticated user to add a Gmail source from the starter pack wizard. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Actors: Any authenticated user [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
- Confidence: inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. Any authenticated user chooses Add Gmail source in the Starter pack wizard. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that an append request includes the target dashboard and expected revision, without replace confirmation. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that a create request does not include replacement fields. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that a replace request includes the target dashboard, expected revision, and replace confirmation. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system checks the incoming request. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If a replace request lacks the target dashboard, expected revision, or replace confirmation, the system rejects it with "replace mode requires target, expected_revision, and replace_confirmed". [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- If an append request lacks the target dashboard or expected revision, or includes replace confirmation, the system rejects it with "append mode requires target and expected_revision, without replace_confirmed". (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- If a create request includes a target dashboard, expected revision, or replace confirmation, the system rejects it with "create mode cannot include replacement fields". (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)

#### Business Rules

- BR-DAS2-04: Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)
- BR-DAS2-17: Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is not confirmed [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
- BR-DAS2-18: Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is confirmed (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
- BR-DAS2-19: Rejected with "create mode cannot include replacement fields" when the target dashboard ID is provided, or the expected revision is provided, or the replacement is confirmed (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-10: Preview the bulk gadget step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-10 [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Goal: The system validates the request. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Actors: Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Trigger: Any authenticated user chooses "Preview" on Bulk gadget step [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Confidence: inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. The user chooses Preview on the Bulk gadget step screen. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that each slot lists each source only once. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system sends the preview request to the server. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "slot {slot_id} must contain distinct source IDs". [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Business Rules

- BR-DAS2-01: Auto source ids may contain at most 64 items [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)
- BR-DAS2-11: Rejected with "slot {slot_id} must contain distinct source IDs" when the source identifiers contain duplicate values [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Bulk gadget step [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-11: Add a Gmail source from the starter pack wizard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-11 [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Goal: An authenticated user adds a Gmail source to a slot in the starter pack wizard so that the workspace collects Gmail data. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Actors: Any authenticated user [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
- Confidence: inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. Any authenticated user chooses Add Gmail source in the Starter pack wizard. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the source IDs in each slot are distinct. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system sends the request to add the Gmail source. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If a slot contains repeated source IDs, the system rejects the request with the message slot {slot_id} must contain distinct source IDs. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Business Rules

- BR-DAS2-01: Auto source ids may contain at most 64 items [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)
- BR-DAS2-11: Rejected with "slot {slot_id} must contain distinct source IDs" when the source identifiers contain duplicate values [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-04: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-04 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. The authenticated user chooses Connect an API on the Source list. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks that the source type matches the source type registered for the chosen provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks that the chosen provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request with "Provider is not registered" or "Source type does not match the registered provider" when either check fails. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with "Source type does not match the registered provider" when the provider has an expected source type that differs from the submitted type. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- The system rejects the request with "Provider is not registered" when a provider is given but has no registration. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with "A valid workspace and positive revisions are required" when the workspace identity or a revision value is invalid. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The system rejects the request with "A positive actor ID is required" when the acting user identity is missing or invalid. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The system rejects the request with "A valid workspace and membership role are required" when the workspace identity or membership role is invalid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system rejects the request with "A positive membership revision is required" when the membership revision is missing or invalid. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected value is supplied and the object's type differs from the expected type; the state is None [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources already exist for it in the public provider listing (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local service provider and the user is not an instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is selected and no expected value is provided [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-05: Continue from the provider step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-05 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: Validate a provider-based source request so that only registered providers, matching source types and authorized operators can add a source to the workspace. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Continue" on Provider step [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Continue on the Provider step. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the registered provider and rejects the request with "Source type does not match the registered provider" if it does not. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is registered and rejects the request with "Provider is not registered" if it is not. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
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
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected value is supplied and the object's type differs from the expected type; the state is None [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources already exist for it in the public provider listing (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local service provider and the user is not an instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is selected and no expected value is provided [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Provider step [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-06: Add source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-06 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: An authenticated user adds a data source with a registered provider and matching source type to a workspace from the Datasource picker. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Add source" on Datasource picker [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Add source on the Datasource picker. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the type registered for the provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the source type does not match the registered provider, the system returns the error "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the provider is not registered, the system returns the error "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace identifier or a revision value is invalid, the system returns the error "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is not a positive integer, the system returns the error "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace identifier or membership role is invalid, the system returns the error "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system returns the error "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected value is supplied and the object's type differs from the expected type; the state is None [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources already exist for it in the public provider listing (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local service provider and the user is not an instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is selected and no expected value is provided [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Datasource picker [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-07: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-07 [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Goal: An authenticated user adds a Gmail source to the workspace through the Starter pack wizard only when the provider, source type, and permissions are valid. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Actors: Any authenticated user [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
- Confidence: inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. Any authenticated user chooses Add Gmail source in the Starter pack wizard. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks whether the source type matches the type registered for the provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks whether the provider is registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the source type does not match the registered provider, the system fails the request with "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- If the provider is not registered, the system fails the request with "Provider is not registered". [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace identifier or the revisions are invalid, the system fails the request with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is not a positive user ID, the system fails the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace or membership role is invalid, the system fails the request with "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not positive, the system fails the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "Local-service connectors are restricted to the instance operator". [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- If the condition is not met, the request is rejected (http exception). [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)

#### Business Rules

- BR-DAS2-02: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-03: Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21)
- BR-DAS2-05: Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-09: Rejected with "Source type does not match the registered provider" when an expected value is supplied and the object's type differs from the expected type; the state is None [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
- BR-DAS2-13: Rejected when the provider is a built-in provider and sources already exist for it in the public provider listing (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131)
- BR-DAS2-14: Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local service provider and the user is not an instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)
- BR-DAS2-16: Rejected with "Provider is not registered" when a provider is selected and no expected value is provided [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-13: get brief slot owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS2-13 [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Goal: not stated [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Actors: Any authenticated user [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Trigger: Any authenticated user starts "get brief slot owner" on Brief gadget [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
- Confidence: inferred [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

> Note: +1 more in the rule catalogue [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:914-914](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L914-L914)

#### Main Flow

1. Any authenticated user starts "get brief slot owner" on Brief gadget. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Brief gadget [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Open Questions

- +1 more in the rule catalogue [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)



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

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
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

- BR-DAS2-08: Rejected with "Operation not found" when the exception status code is 401, 403, or 409, and the state is status [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53)
- BR-DAS2-12: Rejected with "Operation not found" when the operation is missing for a source purge view or search [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58)
- BR-GEN-1557: Rejected with "An explicit Source scope is required" when the caller's scope is not a workspace, admin workspace read, or internal job scope [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21)
- BR-GEN-1568: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1866: Rejected with "Admin workspace access is read-only" when a lock is held and the scope is an admin workspace read context [relationships/_common.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L54-L55) [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)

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

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Preset picker [dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)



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

- BR-DAS2-07: Rejected with "Weather tile: ${response.status}" when the load response is not successful and the state is status [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)
- BR-GEN-3620: The condition of this rule could not be worded in business terms. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)
- BR-GEN-788: Rejected with "Canvas unavailable" when the source or the target is missing, in the unavailable state [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)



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

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Source impact includes private activity counts". [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)

#### Business Rules

- BR-DAS2-15: Rejected with "Source impact includes private activity counts" when the access role is the admin viewer role [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Disconnect dialog [sources/disconnect-dialog.tsx:99-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/disconnect-dialog.tsx#L99-L170)

#### Test Scenarios

- [Test Scenarios: Dashboards, Daily Briefs and Data Sources](fn-tests--cap-ac507a41) [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)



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

The business rules of this feature are listed in [Business Rules: Dashboards, Daily Briefs and Data Sources](fn-rules--cap-ac507a41) [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-9 | Which business capability do the labels of cap-ac507a41 describe?  | open |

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
