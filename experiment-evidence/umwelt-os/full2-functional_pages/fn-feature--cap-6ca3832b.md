# On-demand content translation

## What It Is For

On-demand content translation gives people in a workspace a translated version of the content they select, in the language they choose. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) Workspace owners configure translation settings for their workspace, and users can then request translations as needed. Users can start a translation directly from a daily brief or a news story by using a translate action, so they do not need to leave the material they are reading. Users can also request translation for a batch of selected items at once, which helps when several briefs or stories need to be read in the same language. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) Each batch can contain between 1 and 25 items, which keeps requests at a manageable size. [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) Every translation is tracked as a batch job in the user's workspace, giving owners a visible record of what has been requested. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) Content for translation can be up to 200,000 characters long, and a translation excerpt can be up to 20,000 characters long. [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601) Each translation item also carries a revision reference of 1 to 128 characters. [translations/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L35-L35) Taken together, these controls let teams read multilingual briefs and news stories on demand while keeping requests bounded and translation records short-lived. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-CONN-04 | Delete content translation jobs and translation batches | command | Timer [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-CONN-01 | [Translate selected content into a chosen language](fn-uc--UC-CONN-01) | command | Any authenticated user [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-CONN-06 | Remove provider credential | command | Any authenticated user [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) |
| UC-CONN-11 | [Save translation settings](fn-uc--UC-CONN-11) | command | Any authenticated user [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-CONN-15 | update source status | command | Any authenticated user [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) |
| UC-CONN-03 | Disconnect GitHub OAuth | command | Any authenticated user [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) |
| UC-CONN-05 | Refresh GitHub OAuth authorization | command | Any authenticated user [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) |
| UC-CONN-14 | Start GitHub OAuth authorization | command | Any authenticated user [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) |
| UC-CONN-02 | Acknowledge GitHub reconnect | command | Any authenticated user [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) |
| UC-CONN-07 | Reset GitHub sync for a connector | command | Any authenticated user [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) |
| UC-CONN-12 | [Remove saved provider credential](fn-uc--UC-CONN-12) | command | Any authenticated user [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-13 | [Save and test a configured fetch](fn-uc--UC-CONN-13) | command | Any authenticated user [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-08 | Remove saved provider credential | command | Any authenticated user [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-09 | Save and test connector fetch | command | Any authenticated user [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-10 | Save onboarding step progress | command | Any authenticated user [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-CONN-16 | [Translate content](fn-uc--UC-CONN-16) | command | Any authenticated user [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-CONN-17 | get git hub peers | query | Any authenticated user [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) |

### UC-CONN-04: Delete content translation jobs and translation batches

#### Summary

- Id: UC-CONN-04 [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Goal: Delete content translation jobs and translation batches automatically every night. [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Actors: Timer [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Trigger: nightly [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Side effects: Translation Batch [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Confidence: confirmed [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)

#### Main Flow

1. The system runs the scheduled job (['DAY hour=3 minute=17', 'nightly']). [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
2. The system deletes the content translation jobs and translation batches. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Postconditions

- The system deletes the content translation jobs and translation batches. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)



### UC-CONN-06: Remove provider credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-06 [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
- Goal: The system checks a condition that the request must meet. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
- Actors: Any authenticated user [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
- Trigger: Any authenticated user starts "Remove provider credential" on Connector editor [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
- Confidence: inferred [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)

#### Main Flow

1. Any authenticated user starts removing the provider credential from the Connector editor. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
2. The system sends a delete request for the connector's provider credential, including the expected revision. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a delete request for the connector's provider credential, including the expected revision. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)



### UC-CONN-15: update source status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-15 [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
- Goal: The system checks that the request does not break this rule: At least one non-null field is required. [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
- Actors: Any authenticated user [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
- Trigger: Any authenticated user starts "update source status" on Connector editor [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
- Confidence: inferred [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)

#### Preconditions

- Requires workspace write. [sources/routes.py:193-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L193-L193)

#### Main Flow

1. Any authenticated user starts "update source status" on Connector editor. [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
2. The system checks whether the workspace has changed since the request began while it reads the response body. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45)
5. The system checks that the update includes at least one field with a non-null value before it applies the change. [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)
- If the condition is not met, the system shows "At least one non-null field is required". [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208)

#### Business Rules

- BR-CONN-05: Data Source name must be at least 1 characters long [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45)
- BR-CONN-36: Rejected with "At least one non-null field is required" [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208)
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

- Connector editor [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)



### UC-CONN-03: Disconnect GitHub OAuth

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-03 [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
- Goal: Allow any authenticated user to disconnect their GitHub OAuth connection from the connector editor. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
- Actors: Any authenticated user [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
- Trigger: Any authenticated user starts "Disconnect GitHub OAuth" on Connector editor [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
- Confidence: inferred [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)

#### Main Flow

1. The user starts the disconnect GitHub OAuth action from the connector editor. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
2. The system sends a disconnect request for the connector's GitHub authorization. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a disconnect request for the connector's GitHub authorization. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)



### UC-CONN-05: Refresh GitHub OAuth authorization

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-05 [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
- Goal: The system checks a condition that the request must meet. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
- Actors: Any authenticated user [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
- Trigger: Any authenticated user starts "Refresh GitHub OAuth authorization" on Connector editor [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
- Confidence: inferred [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)

#### Main Flow

1. Any authenticated user starts the GitHub OAuth refresh from the connector editor. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
2. The system sends a request to refresh the GitHub OAuth authorization for the selected connector. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success and, if it does not, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a request to refresh the GitHub OAuth authorization for the selected connector. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)



### UC-CONN-14: Start GitHub OAuth authorization

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-14 [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
- Goal: Let an authenticated user start GitHub OAuth authorization for a connector from the connector editor. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
- Actors: Any authenticated user [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
- Trigger: Any authenticated user starts "Start GitHub OAuth authorization" on Connector editor [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
- Confidence: inferred [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)

#### Main Flow

1. An authenticated user starts GitHub OAuth authorization from the connector editor. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
2. The system sends a request to start GitHub OAuth authorization for the selected connector. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a request to start GitHub OAuth authorization for the selected connector. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)



### UC-CONN-02: Acknowledge GitHub reconnect

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-02 [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
- Goal: Let an authenticated user confirm a GitHub reconnect for a connector from the connector editor. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
- Actors: Any authenticated user [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
- Trigger: Any authenticated user starts "Acknowledge GitHub reconnect" on Connector editor [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
- Confidence: inferred [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)

#### Main Flow

1. An authenticated user starts the acknowledge GitHub reconnect action from the connector editor. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
2. The system sends the GitHub reconnect acknowledgement for the selected connector. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a successful result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the GitHub reconnect acknowledgement for the selected connector. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)



### UC-CONN-07: Reset GitHub sync for a connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-07 [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
- Goal: Let any authenticated user reset a connector's GitHub sync from the connector editor so that the sync starts over. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
- Actors: Any authenticated user [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
- Trigger: Any authenticated user starts "Reset GitHub sync for a connector" on Connector editor [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
- Confidence: inferred [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)

#### Main Flow

1. Any authenticated user starts the reset of the GitHub sync from the Connector editor screen. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
2. The system sends a request to reset the GitHub sync for the selected connector. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a request to reset the GitHub sync for the selected connector. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)



### UC-CONN-08: Remove saved provider credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-08 [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Goal: Any authenticated user removes a saved provider credential from a connector so that it is no longer stored for collection. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Actors: Any authenticated user [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Trigger: Any authenticated user chooses "Remove saved provider credential" on Editor footer actions [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Confidence: inferred [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Main Flow

1. Any authenticated user chooses Remove saved provider credential from the editor footer actions. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
2. The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Editor footer actions [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)



### UC-CONN-09: Save and test connector fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-09 [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Goal: The system checks a condition that the request must meet. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Actors: Any authenticated user [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Trigger: Any authenticated user chooses "Save and test fetch" on Configured editor [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
- Confidence: inferred [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Main Flow

1. Any authenticated user chooses Save and test fetch in the configured editor. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
2. The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Configured editor [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)



### UC-CONN-10: Save onboarding step progress

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-10 [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Goal: The system creates/updates OnboardingStateRecord. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Actors: Any authenticated user [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Trigger: Any authenticated user submits Onboarding page [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Confidence: inferred [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

> Note: +5 more in the rule catalogue [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

#### Preconditions

- Requires account write. [settings/onboarding_routes.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L37-L37)

#### Main Flow

1. The signed-in user submits the save onboarding step action from the Onboarding page. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
2. The system requires a valid session digest before it processes the submitted step. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the user's login session and related shared document records. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates or updates the user's onboarding state record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
5. The system moves the onboarding state to the newly submitted current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)
6. The system calculates the completion time and configuration revision for the onboarding record. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97) [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request unless the actor is a positive user identifier and the multi-workspace feature flag is an explicit boolean value. [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- The system rejects the request unless the multi-workspace gate is supplied as an explicit boolean value. [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- If the condition is not met, the system shows "Discover actor and workspace owner before account admission". [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- The actor's exact session must belong to the initial account set; the system rejects the request if more than two session references are supplied, any reference is malformed or outside the account set, or the actor's session is missing. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- "Invalid email identifier" is returned when the email is longer than 320 characters, does not contain exactly one @ symbol, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- "A positive actor ID is required" is returned when the actor identifier is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- "A positive membership revision is required" is returned when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- "Authentication required" is returned when the acting user's account cannot be found. [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- "Authentication required" is returned when the account cannot be found. [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- "Onboarding state singleton could not be initialized" is returned when the onboarding state record cannot be created or loaded. [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73)
- If the condition is not met, the system shows "Onboarding progress changed; reload before saving". [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75)
- If the condition is not met, the system shows "Completed onboarding cannot be reopened". [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77)

#### Postconditions

- The system creates or updates the user's onboarding state record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
- The system moves the onboarding state to the newly submitted current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)

#### Business Rules

- BR-CONN-39: Rejected with "Complete onboarding steps in order" when the onboarding state record is in the complete state and the requested current step is more than one position after the stored current step in the onboarding order [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80)
- BR-CONN-46: Rejected with "Onboarding state singleton could not be initialized" when the onboarding step state record is missing or its state is None [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73)
- BR-CONN-48: Rejected with "Completed onboarding cannot be reopened" when the row's completion time is set (not None) and the update's current step is not 'complete'; states None, complete, completed [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77)
- BR-CONN-50: Rejected with "Onboarding progress changed; reload before saving" when the row's configuration revision differs from the update's expected revision, with the state saving [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75)
- BR-CONN-57: Rejected with "Complete the earlier onboarding steps before finishing" when the update moves the onboarding step to 'complete' and either the stored step is not 'indexing' or no data choice is stored [settings/onboarding.py:91-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L91-L94)
- BR-CONN-58: Rejected with "Choose sample data or personal import before indexing" when the update moves the onboarding step to 'indexing' while the stored step is 'sample_or_import' and no data choice is stored [settings/onboarding.py:85-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L85-L90)
- BR-CONN-59: Rejected with "Choose sample data or personal import on its onboarding step" when the update sets a data choice that is not none and differs from the stored data choice [settings/onboarding.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L83-L84)
- BR-CONN-64: OnboardingStateRecord can change from any state to update.current_step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)
- BR-CONN-70: For the listed operations, the calculation applies when the state is complete or completed, and the onboarding step is saved with the current UTC time. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-903: Rejected with "Authentication required" when no account is present, with state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-917: Rejected with "Positive actor and explicit configured feature flag are required" [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Onboarding page [settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

#### Open Questions

- +5 more in the rule catalogue [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)



### UC-CONN-17: get git hub peers

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CONN-17 [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
- Goal: not stated [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
- Actors: Any authenticated user [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
- Trigger: Any authenticated user starts "get git hub peers" on Connector editor [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
- Confidence: inferred [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)

#### Main Flow

1. Any authenticated user starts "get git hub peers" on Connector editor. [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
2. The system calls GET /api/v1/connectors/${id}/github/peers. [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Connector editor [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)

#### Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)



## Screens

| Screen | Route |
|---|---|
| Brief text translate  | — |
| Connector editor  | — |
| Onboarding page [settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577) | — |
| Translate  | — |
| Translation settings screen [settings/translation-settings.tsx:18-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L18-L107) | — |

## Data

- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- ConnectorWorldCredential 
- Content translation job [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)
- OnboardingStateRecord 
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- Translation Batch [translations/models.py:116-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L116-L145)
- Translation Batch Item [translations/models.py:148-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L148-L183)
- TranslationSettingsRecord 

## Rules

The business rules of this feature are listed in [Business Rules: On-demand content translation](fn-rules--cap-6ca3832b) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601).

## Traceability

| Use case | Code |
|---|---|
| UC-CONN-04 | `expire_translations` [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-CONN-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-CONN-06 | `removeProviderCredential` [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) |
| UC-CONN-11 | `saveTranslationSettings` [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-CONN-15 | `updateSourceStatus` [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) |
| UC-CONN-03 | `disconnectGitHubOAuth` [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) |
| UC-CONN-05 | `refreshGitHubOAuth` [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) |
| UC-CONN-14 | `startGitHubOAuth` [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) |
| UC-CONN-02 | `acknowledgeGitHubReconnect` [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) |
| UC-CONN-07 | `resetGitHubSync` [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) |
| UC-CONN-12 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-13 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-08 | `saveNativeRestCredential` [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-09 | `saveNativeRestCredential` [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-10 | `saveOnboardingStep` [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-CONN-16 | `useStoryListPresentation.translateStory` [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-CONN-17 | — [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) |
