# Automation Rules and Scheduled Tasks

## What It Is For

Owners can create, edit, preview, run and delete rules from the rule editor. Rules can be started by a schedule, by a stored credential, or by an inbound post from an outside service. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) Inbound posts must carry a valid credential, and requests without one are refused. [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) Owners can revoke an inbound access token from the rule editor at any time. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) Schedules must follow a five-part timing pattern and stay within a fixed length limit. [automations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L64-L65) [automations/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L53-L53) Conditions and event descriptions also have length limits to keep entries clear and valid. [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277) [automations/routes.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L75-L75) Each rule must include at least one action, and the system checks this when the rule is saved. [automations/tools.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L83-L83) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) Deleting a scheduled task or rule requires a confirmation step, and cancelling that step leaves everything in place. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) Rules can also be moved up or down in the editor, subject to the same checks. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUT-17 | Receive inbound automation webhook events | command | External client [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) |
| UC-AUT-01 | [View notifications with unread count](fn-uc--UC-AUT-01) | command | Any authenticated user [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) |
| UC-AUT-02 | [Display notification items](fn-uc--UC-AUT-02) | command | Any authenticated user [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) |
| UC-AUT-18 | Revoke inbound token | command | Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-AUT-19 | Delete scheduled task | command | Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-AUT-06 | [Cancel deletion confirmation](fn-uc--UC-AUT-06) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-07 | [Delete Automation Rule](fn-uc--UC-AUT-07) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-08 | [Delete scheduled task](fn-uc--UC-AUT-08) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-11 | Save brief task edits | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-12 | Save | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-13 | Edit automation settings | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-14 | Move down a rule in the rule editor | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-03 | [Create a blank scheduled task](fn-uc--UC-AUT-03) | command | Any authenticated user [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUT-04 | [Add condition to an automation rule](fn-uc--UC-AUT-04) | command | Any authenticated user [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUT-15 | Preview automation rule | command | Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUT-16 | Create a blank task | command | Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUT-05 | Decide action | command | Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-AUT-09 | Issue or rotate inbound token | command | Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-AUT-10 | Create blank task | command | Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-AUT-20 | Run history | command | Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUT-21 | Run history | command | Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUT-22 | View/Search Automation | query | Any authenticated user [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUT-23 | get capabilities | query | Any authenticated user [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUT-25 | View/Search Automation | query | Any authenticated user [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUT-24 | View/Search Automation | query | Any authenticated user [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |

### UC-AUT-17: Receive inbound automation webhook events

#### Summary

- Id: UC-AUT-17 [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)
- Goal: The system checks that the request does not break this rule: Webhook credentials are required. [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)
- Actors: External client [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)
- Trigger: POST /api/v1/automations/inbound/{alias} [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)
- Confidence: confirmed [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)

#### Main Flow

1. An external client sends an inbound automation request to the webhook address for the automation's alias. [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)
2. The system checks that the alias, the event identifier and the terms version match their required formats, and that capabilities contain at most 200 items and at most 20 items. [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the token and event key are present and that the event key has the valid format. [automations/routes.py:384-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L384-L385)

#### Alternative and Exception Flows

- The request is refused with the message "Webhook credentials are required" when the token or event key is missing or the event key has an invalid format. [automations/routes.py:384-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L384-L385)

#### Business Rules

- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-AUT-72: Rejected with "Webhook credentials are required" when the token is missing, the event key is missing, or the event key is not in the valid event key format [automations/routes.py:384-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L384-L385)
- BR-CONV-03: Capability labels (comma separated) must be at most 20 [sources/mcp-model.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-model.ts#L178-L178)
- BR-CONV-04: Capability labels (comma separated) may contain at most 200 items [tools/mcp_schemas.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L147-L147) [tools/mcp_schemas.py:296-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L296-L296)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-21: Webhook alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-635: Terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-02: Citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-MEMO-40: A calculation applies to each operation listed in its scope. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-OTH-291: A calculation applies to the Live Map credential put operation and to each operation listed in its scope. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-REP-151: A calculation applies when the state is active for each operation listed in its scope. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366)



### UC-AUT-18: Revoke inbound token

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-18 [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Goal: Let any authenticated user revoke an inbound token from the rule editor. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Actors: Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Trigger: Any authenticated user chooses "Revoke inbound token" on Rule editor [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Side effects (conditional): Replay Position, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Confidence: inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

> Note: +18 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Main Flow

1. Any authenticated user chooses Revoke inbound token in the Rule editor. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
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

#### Postconditions

- The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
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
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Open Questions

- +18 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-AUT-19: Delete scheduled task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-19 [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Goal: An authenticated user deletes an item from the Scheduled tasks workspace after the system validates the request and the workspace state. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Actors: Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Trigger: Any authenticated user chooses "Delete" on Scheduled tasks workspace [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Side effects (conditional): Replay Position, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Confidence: inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

> Note: +18 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Main Flow

1. The authenticated user chooses Delete in the Scheduled tasks workspace. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with the message A valid workspace ID is required when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with the message A positive actor ID is required when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with the message A positive membership revision is required when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with the message Source identity and generation must be supplied together when only one of the source identity or source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with the message A valid source ID and positive generation are required when the source ID is not a valid identifier or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with the message A positive actor ID is required when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with the message A valid workspace and positive revisions are required when the workspace ID is invalid or any revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with the message Admin workspace access is read-only when an administrator attempts a change on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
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
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Open Questions

- +18 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-AUT-11: Save brief task edits

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-11 [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Goal: Allow any authenticated user to save a brief task edit only when the workspace is current, the response is successful, and the expected revision is within its limit. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Actors: Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Trigger: Any authenticated user chooses "Save" on Brief task editor [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Confidence: inferred [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Main Flow

1. Any authenticated user chooses Save in the Brief task editor. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the expected revision is within its value limit. [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-10: Expected revision must be between 1 and 9007199254740991 [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Brief task editor [automations/brief-task-editor.tsx:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L316-L319)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)



### UC-AUT-12: Save

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-12 [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Goal: The system validates the request. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Actors: Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Trigger: Any authenticated user chooses "Save" on Topic watch editor [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Confidence: inferred [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Main Flow

1. Any authenticated user chooses Save in the topic watch editor. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
2. The system checks whether the workspace has changed since the save began. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the workspace has changed before it handles the server's reply. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the expected revision is within the allowed limit. [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-10: Expected revision must be between 1 and 9007199254740991 [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Topic watch editor [automations/topic-watch-editor.tsx:349-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/topic-watch-editor.tsx#L349-L394)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)



### UC-AUT-13: Edit automation settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-13 [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Goal: The system validates the request. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Actors: Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Trigger: Any authenticated user chooses "Edit" on Automation settings [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Confidence: inferred [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Main Flow

1. Any authenticated user chooses Edit on the Automation settings screen. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the expected revision has a value and stays within its upper limit. [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-10: Expected revision must be between 1 and 9007199254740991 [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)



### UC-AUT-14: Move down a rule in the rule editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-14 [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Goal: Let an authenticated user move a rule down in the rule editor, with the request checked for workspace staleness and revision limits. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Actors: Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Trigger: Any authenticated user chooses "Move down" on Rule editor [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Confidence: inferred [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

#### Main Flow

1. Any authenticated user chooses Move down in the Rule editor. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the expected revision stays within its value limit. [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-10: Expected revision must be between 1 and 9007199254740991 [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)



### UC-AUT-15: Preview automation rule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-15 [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Goal: Let a user preview how an automation rule would behave on a sample before relying on it. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Actors: Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Trigger: Any authenticated user chooses "Preview" on Rule editor [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Confidence: inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

> Note: +2 more in the rule catalogue [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Main Flow

1. The authenticated user chooses Preview on the Rule editor screen. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that exactly one of a stored automation or an inline definition is provided. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system checks that the sample has at most 16 characters, that at least 1 action is present, and that the conditions are within the allowed maximum length. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If both or neither of a stored automation and an inline definition are provided, the system rejects the request with the message "provide exactly one of automation_id or definition". [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- If the workspace ID is not a valid identifier, the system rejects the request with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system rejects the request with the message "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the system rejects the request with the message "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity or source generation is supplied, the system rejects the request with the message "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is invalid or the source generation is not a positive whole number, the system rejects the request with the message "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive whole number, the system rejects the request with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or either revision is not a positive whole number, the system rejects the request with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)

#### Business Rules

- BR-AUT-02: Actions may contain at least 1 items [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
- BR-AUT-03: Conditions must be at most MAX_CONDITIONS characters long [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)
- BR-AUT-20: Sample must be at most 16 characters long [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396)
- BR-AUT-28: Rejected with "provide exactly one of automation_id or definition" when whether an automation identifier is provided does not match whether a definition is provided [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)



### UC-AUT-16: Create a blank task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-16 [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Goal: Give any authenticated user a way to start a new scheduled task from an empty template in the Scheduled tasks workspace. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Actors: Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Trigger: Any authenticated user chooses "Blank task" on Scheduled tasks workspace [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Confidence: inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

> Note: +2 more in the rule catalogue [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Main Flow

1. The user chooses Blank task in the Scheduled tasks workspace. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system confirms that exactly one source is provided, either an existing automation or an inline definition. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system checks the request: the sample must be at most 16 characters long, actions must contain at least 1 item, and conditions must not exceed the maximum allowed length. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If both or neither of an existing automation and an inline definition are provided, the system rejects the request with "provide exactly one of automation_id or definition". [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- If the workspace ID is not valid, the system rejects the request with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity and source generation is supplied, the system rejects the request with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not valid or the source generation is not a positive whole number, the system rejects the request with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is not valid or either revision is not a positive whole number, the system rejects the request with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)

#### Business Rules

- BR-AUT-02: Actions may contain at least 1 items [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
- BR-AUT-03: Conditions must be at most MAX_CONDITIONS characters long [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)
- BR-AUT-20: Sample must be at most 16 characters long [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396)
- BR-AUT-28: Rejected with "provide exactly one of automation_id or definition" when whether an automation identifier is provided does not match whether a definition is provided [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)



### UC-AUT-05: Decide action

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-05 [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Goal: An authenticated user decides an action from the Action row. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Actors: Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Trigger: Any authenticated user starts "Decide action" on Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Confidence: inferred [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Main Flow

1. Any authenticated user starts the decide action from the Action row. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-18: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-AUT-19: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)



### UC-AUT-09: Issue or rotate inbound token

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-09 [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Goal: Give a signed-in user a new inbound token for an automation rule in the Rule editor, replacing the earlier credential where one exists. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Actors: Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Trigger: Any authenticated user chooses "Issue / rotate inbound token" on Rule editor [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Side effects (conditional): Replay Position, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Confidence: inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

> Note: +19 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Main Flow

1. Any authenticated user chooses Issue / rotate inbound token in the Rule editor. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the Automation Webhook Credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system stops with the message 'A valid workspace ID is required' when the workspace ID is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system stops with the message 'A positive actor ID is required' when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system stops with the message 'A positive membership revision is required' when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system stops with the message 'Source identity and generation must be supplied together' when only one of the source identity or generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system stops with the message 'A valid source ID and positive generation are required' when the source ID is not valid or the generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system stops with the message 'A positive actor ID is required' when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system stops with the message 'A valid workspace and positive revisions are required' when the workspace ID is not valid or any revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system stops with the message 'Admin workspace access is read-only' when an admin attempts a write on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the Automation Webhook Credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-21: Webhook alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2332: Rejected with "Inbound token is invalid" when the raw value is missing or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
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
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-508: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Open Questions

- +19 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-AUT-10: Create blank task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-10 [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Goal: The system creates/updates AutomationWebhookCredential. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Actors: Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Trigger: Any authenticated user chooses "Blank task" on Scheduled tasks workspace [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Side effects (conditional): Replay Position, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Confidence: inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

> Note: +19 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Main Flow

1. Any authenticated user chooses Blank task in the Scheduled tasks workspace. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with the message "A valid workspace ID is required" when the workspace ID is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with the message "A positive actor ID is required" when the actor ID is not a positive number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with the message "A positive membership revision is required" when the membership revision is not a positive number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with the message "Source identity and generation must be supplied together" when only one of the source identity or generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with the message "A valid source ID and positive generation are required" when the source ID or generation is not valid. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with the message "A positive actor ID is required" when the user ID is not a positive number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with the message "A valid workspace and positive revisions are required" when the workspace ID is invalid or any revision is not a positive number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with the message "Admin workspace access is read-only" when an administrator tries to change a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-21: Webhook alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2332: Rejected with "Inbound token is invalid" when the raw value is missing or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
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
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-508: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Open Questions

- +19 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-AUT-20: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-20 [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Goal: An authenticated user views the past runs of an automation from the automation settings screen. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Actors: Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Trigger: Any authenticated user chooses "Run history" on Automation settings [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Confidence: inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Main Flow

1. Any authenticated user opens Automation settings and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUT-21: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-21 [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Goal: The system checks that the request does not break this rule: response.ok. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Actors: Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Trigger: Any authenticated user chooses "Run history" on Scheduled tasks workspace [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Confidence: inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Main Flow

1. Any authenticated user opens Scheduled tasks workspace and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUT-22: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-22 [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Goal: not stated [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Actors: Any authenticated user [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Trigger: Any authenticated user starts "View/Search Automation" on Automation settings [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Confidence: inferred [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

> Note: +2 more in the rule catalogue [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

#### Preconditions

- Requires account, workspace read. [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

#### Main Flow

1. Any authenticated user starts "View/Search Automation" on Automation settings. [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation Schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Business Rules

- BR-AUT-25: Trigger type must be at most 32 characters long [automations/routes.py:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L139-L139)
- BR-AUT-88: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing; states are None, snapshot [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)



### UC-AUT-23: get capabilities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-23 [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Goal: not stated [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Actors: Any authenticated user [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Trigger: Any authenticated user starts "get capabilities" on Rule editor [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Confidence: inferred [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

> Note: +1 more in the rule catalogue [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

#### Preconditions

- Requires account, workspace read. [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

#### Main Flow

1. Any authenticated user starts "get capabilities" on Rule editor. [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62)
- If the condition is not met, the system shows "WEBHOOK_PROFILES must contain at most 32 aliases". [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45)
- If the condition is not met, the system shows "WEBHOOK_PROFILES contains an invalid alias". [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70)
- If the condition is not met, the system shows "MCP endpoint URL is invalid". [core/mcp_endpoint.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L17-L18)
- If the condition is not met, the system shows "MCP endpoint port must be between 1 and 65535". [core/mcp_endpoint.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L40-L41)
- If the condition is not met, the system shows "MCP deployment policy keys must contain only an origin". [core/mcp_endpoint.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L60-L61)

#### Business Rules

- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1545: Rejected with "Workspace owner required" [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1914: Rejected with "Webhook CIDRs must be bounded private or loopback networks" [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86)
- BR-GEN-21: Webhook alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2268: Rejected with "WEBHOOK_PROFILES must contain at most 32 aliases" when the value is not an object or has more than 32 entries [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45)
- BR-GEN-2275: Rejected with "MCP endpoint URL is invalid" when the value is not a text string, is empty, or any of the further listed checks is met [core/mcp_endpoint.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L17-L18)
- BR-GEN-2455: Rejected with "MCP deployment policy keys must contain only an origin" [core/mcp_endpoint.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L60-L61)
- BR-GEN-2587: Rejected with "MCP endpoint port must be between 1 and 65535" when the port is zero for the approve, deny or capabilities operation [core/mcp_endpoint.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L40-L41)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-928: Rejected with "WEBHOOK_PROFILES contains an invalid alias" when the alias, URL, CIDR list or enabled flag has an invalid shape [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

#### Open Questions

- +1 more in the rule catalogue [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)



### UC-AUT-25: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-25 [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Goal: not stated [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Actors: Any authenticated user [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Trigger: Any authenticated user chooses "Export as Markdown" on Task schedule line [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Confidence: inferred [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

> Note: +3 more in the rule catalogue [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Preconditions

- Requires account, workspace read. [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Main Flow

1. Any authenticated user opens Task schedule line and chooses "Export as Markdown". [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation Schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Business Rules

- BR-AUT-45: Rejected when the current version record is missing, while the state is None [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-AUT-88: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing; states are None, snapshot [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Task schedule line [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Open Questions

- +3 more in the rule catalogue [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)



### UC-AUT-24: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-24 [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Goal: not stated [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Actors: Any authenticated user [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Trigger: Any authenticated user chooses "Open thread" on Scheduled tasks workspace [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Confidence: inferred [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

> Note: +2 more in the rule catalogue [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

#### Preconditions

- Requires account, workspace read. [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

#### Main Flow

1. Any authenticated user opens Scheduled tasks workspace and chooses "['Open thread', 'Run history']". [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Business Rules

- BR-AUT-45: Rejected when the current version record is missing, while the state is None [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-333: Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GEN-334: Items shown must be between 1 and 100 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Automation Rules and Scheduled Tasks](fn-tests--cap-10e20e47) [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)



## Screens

| Screen | Route |
|---|---|
| Action row  | — |
| Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252) | — |
| Brief task editor [automations/brief-task-editor.tsx:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L316-L319) | — |
| Notification bell trigger  | — |
| Notification items select  | — |
| Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) | — |
| Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507) | — |
| Task schedule line  | — |

## Data

- Automation Rule [automations/models.py:28-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L28-L73)
- Automation Rule Version [automations/models.py:76-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L76-L97)
- Automation Schedule [automations/models.py:162-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L162-L179)
- AutomationWebhookCredential 
- Notification [notifications/models.py:25-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/models.py#L25-L74)
- Replay Position [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Automation Rules and Scheduled Tasks](fn-rules--cap-10e20e47) [automations/tools.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L83-L83) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-7 | Which business capability do the labels of cap-10e20e47 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-17 | `receive_inbound_webhook` [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) |
| UC-AUT-01 | `NotificationBell` [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) |
| UC-AUT-02 | `NotificationItems` [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) |
| UC-AUT-18 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-AUT-19 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-AUT-06 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-07 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-08 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUT-11 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-12 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-13 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-14 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUT-03 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUT-04 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUT-15 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUT-16 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUT-05 | `decideAction` [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-AUT-09 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-AUT-10 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-AUT-20 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUT-21 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUT-22 | — [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUT-23 | — [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUT-25 | — [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUT-24 | — [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |
