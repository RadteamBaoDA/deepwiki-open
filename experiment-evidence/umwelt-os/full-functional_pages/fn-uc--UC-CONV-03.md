# UC-CONV-03: Cancel a browser read job

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONV-03 [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Goal: The system deletes BrowserPageEvidence. [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Actors: External client [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Trigger: POST /api/v1/agent-browser-jobs/{job_id}/cancel [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Side effects (conditional): Replay Position, ReplayRecord [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Confidence: inferred [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)

> Note: +22 more in the rule catalogue [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)

## Preconditions

- BrowserReadJob status is one of: queued, running, succeeded, uncertain. [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
- Requires account write, workspace write. [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)

## Main Flow

1. An external client requests cancellation of a browser read job. [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)
2. The system checks that the job ID has the required format, that the source generation is at least 1, that the max pages value is between 1 and 3, that the terms version has the required format, and that the browser request arguments are valid. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system verifies the workspace rules, including the max pages and tool slot limits, the page number limit, the raw content limit of 5242880, the connector state limit of 48 characters, and the minimum values for generation, floor sequence and sequence, and it reports "Browser job not found" when no matching job exists. [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
4. The system reads the browser read job. [tools/browser_public.py:331-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L331-L339)
5. The system moves the browser read job from queued, running, succeeded or uncertain to cancel_requested or cancelled. [tools/browser_public.py:342-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L342-L344) [tools/browser_public.py:345-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L345-L347)
6. The system deletes the browser page evidence linked to the job. [tools/browser_public.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L106-L106)
7. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
8. The system may create, delete or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

- A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- A positive membership revision is required. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- Source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- An explicit &lt;label&gt; scope is required. [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- Admin workspace access is read-only. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- The configured multi-workspace feature flag must be a boolean. [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

## Postconditions

- The system moves the browser read job from queued, running, succeeded or uncertain to cancel_requested or cancelled. [tools/browser_public.py:342-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L342-L344) [tools/browser_public.py:345-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L345-L347)
- The system deletes the browser page evidence linked to the job. [tools/browser_public.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L106-L106)
- The system may create, delete or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-CONV-41: Rejected with "Browser job not found" when the agent browser job record cannot be found [tools/browser_public.py:340-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L340-L341)
- BR-CONV-58: BrowserReadJob can change from queued, running, uncertain to cancel_requested. [tools/browser_public.py:342-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L342-L344)
- BR-CONV-59: BrowserReadJob can change from succeeded to cancelled. [tools/browser_public.py:345-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L345-L347)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1545: Rejected with "Workspace owner required" [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2769: Rejected with "Browser job not found" when no matching record is found, or its auth session hash differs from the owner's token hash [tools/routes.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L249-L250) [tools/routes.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L209-L210)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3151: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace setting is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-3679: Page number has a value limit [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129)
- BR-GEN-3688: Raw content must be at most 5242880 [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131)
- BR-GEN-381: Max pages must be between 1 and 10 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-383: Max pages must be between 1 and 10 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-385: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-635: Terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-679: Tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-02: Citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MEMO-40: A calculation applies to each operation listed in its scope. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-OTH-291: A calculation applies to the Live Map credential put operation and to each operation listed in its scope. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-REP-151: A calculation applies when the state is active for each operation listed in its scope. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

## Test Scenarios

- [Test Scenarios: Grounded Conversational Assistant Chat](fn-tests--cap-2cba8aae) [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)

## Open Questions

- +22 more in the rule catalogue [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230)

## Traceability

| Item | Code |
|---|---|
| S1 | `cancel_browser_job_route` [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) |
| S3 | — [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) [tools/routes.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L249-L250) [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129) [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S4 | `cancel_browser_job_in_uow` [tools/browser_public.py:331-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L331-L339) |
| S5 | `cancel_browser_job_in_uow` [tools/browser_public.py:342-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L342-L344) [tools/browser_public.py:345-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L345-L347) |
| S6 | `_erase_evidence_in_uow` [tools/browser_public.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L106-L106) |
| S7 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S8 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E12 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E13 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E14 | `admit_scope` [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) |
| E15 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| UC-CONV-03 | `cancel_browser_job_route` [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
