# Timeline Event Management

## What It Is For

An external client can record a manually entered timeline event, but only after its details pass validation. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) Clients can list timeline events while respecting the identifier format and result limits set for each request, which keeps large timelines manageable. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) A single event can be fetched directly by its identifier, so a client does not need to browse the full list to find one entry. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) Each event can be traced to the supporting evidence recorded for it, so readers can see which material justifies an entry. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) Evidence for event participants is bounded, and a participant proposal must include at least one and no more than the allowed maximum number of evidence items. [timeline/extraction.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L27-L27) Proposed events carry a confidence value, and that value is held within a defined limit, with any score required to be a finite number between 0 and 1. [timeline/extraction.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L77-L77) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) Together these controls aim to make the timeline a validated, evidence-backed record that business users can rely on. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600)

## Who Uses It

- browser.owner_principal

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUT-06 | Delete a timeline event | command | External client [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |
| UC-AUT-09 | List timeline events for external clients | command | External client [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |
| UC-AUT-07 | Retrieve an event | command | External client [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |
| UC-AUT-10 | Retrieve evidence for a timeline event | command | External client [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |
| UC-AUT-08 | Read a story for an external client | command | External client [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) |
| UC-AUT-11 | Retrieve workspace trend data | command | External client [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) |
| UC-AUT-21 | List workspaces for an external client | command | External client [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |
| UC-AUT-18 | Correct an existing event | command | External client [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |
| UC-AUT-20 | [Update workspace name](fn-uc--UC-AUT-20) | command | External client [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| UC-AUT-04 | Record a manual timeline event | command | External client [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| UC-AUT-17 | [Set agent browser access grant for a connector source](fn-uc--UC-AUT-17) | command | External client [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
| UC-AUT-12 | [Submit live map terms review](fn-uc--UC-AUT-12) | command | External client [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| UC-AUT-01 | Grant workspace share | command | Any authenticated user [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |
| UC-AUT-05 | Remove tracked topic | command | Any authenticated user [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |
| UC-AUT-14 | Edit tracked topic | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-15 | Save identity | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-16 | Update onboarding topic | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-02 | Add topic | command | Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-03 | Add confirmed alias | command | Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-13 | Update document content | command | Any authenticated user [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |
| UC-AUT-19 | [Save live map provider settings](fn-uc--UC-AUT-19) | command | Any authenticated user [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |
| UC-AUT-22 | get topic | query | Any authenticated user [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |

### UC-AUT-06: Delete a timeline event

#### Summary

- Id: UC-AUT-06 [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Goal: The system checks that the request does not break this rule: Event not found. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Actors: External client [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Trigger: DELETE /api/v1/events/{event_id} [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Confidence: confirmed [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)

#### Preconditions

- Requires workspace write. [timeline/routes.py:193-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L193-L193)

#### Main Flow

1. The external client sends a request to delete a timeline event by its identifier. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
2. The system checks that the event identifier has the required format and that the expected revision is at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
3. The system checks that the request does not break this rule: Event not found. [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Event not found". [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Business Rules

- BR-AUT-114: Rejected with "Event not found" when the event has not been deleted while the state is deleted [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)
- BR-GEN-178: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)



### UC-AUT-09: List timeline events for external clients

#### Summary

- Id: UC-AUT-09 [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Goal: Give an external client a list of timeline events that respects the request's identifier format and limit rules. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Actors: External client [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Trigger: GET /api/v1/events [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Confidence: confirmed [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L36-L36)

#### Main Flow

1. An external client requests the timeline event list. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
2. The system checks that the identifier has the required format and that the limit is at most 100, at most 50, and at most 200. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-321: Limit must be at least 1 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)



### UC-AUT-07: Retrieve an event

#### Summary

- Id: UC-AUT-07 [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Goal: An external client can fetch a single event by its identifier from the events API. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Actors: External client [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Trigger: GET /api/v1/events/{event_id} [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Confidence: confirmed [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L63-L63)

#### Main Flow

1. The external client sends a request to get one event by its event identifier. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
2. The system checks that the event identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the requested event exists and returns it when it does. [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Alternative and Exception Flows

- If no event is found for the given identifier, the system reports that the event was not found. [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Business Rules

- BR-AUT-74: Rejected with "Event not found" when the event is missing [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)



### UC-AUT-10: Retrieve evidence for a timeline event

#### Summary

- Id: UC-AUT-10 [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Goal: An external client retrieves the supporting evidence recorded for a timeline event. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Actors: External client [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Trigger: GET /api/v1/events/{event_id}/evidence [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Confidence: confirmed [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L80-L80)

#### Main Flow

1. The external client requests the evidence for a timeline event through the events evidence endpoint. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
2. The system checks whether any evidence exists for the requested event. [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Alternative and Exception Flows

- If no evidence is found for the requested event, the system responds with the message "Event not found". [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Business Rules

- BR-AUT-81: Rejected with "Event not found" when the evidence for the requested event is missing; the state is None [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)



### UC-AUT-08: Read a story for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-08 [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
- Goal: Return one story with its evidence to an external client only when the request is valid, the story exists, and the caller is allowed to read it. [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
- Actors: External client [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
- Trigger: GET /api/v1/stories/{story_id} [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
- Confidence: inferred [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)

> Note: +9 more in the rule catalogue [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)

#### Preconditions

- Requires workspace observer read. [news/routes.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L146-L146)

#### Main Flow

1. The external client requests one story by its story identifier. [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
2. The system checks that the story dates include a timezone, and returns "Story dates must include a timezone" if they do not. [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36)
3. The system checks that the source identifiers in the request are unique, so that the cursor scope is canonical. [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28)
4. The system checks that the source identifiers supplied with the request are unique. [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20) [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19)
5. The system confirms that the story exists, and returns "Story not found" if it does not. [news/routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L164-L165)
6. The system reads the workspace share record for the story. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718)
7. The system checks that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Story dates must include a timezone". [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36)
- If the condition is not met, the system shows "source_ids must be unique". [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)

#### Business Rules

- BR-AUT-106: Rejected with "Evidence page size must be between 1 and 100" [stories/_read.py:268-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L268-L269)
- BR-AUT-13: Evidence page size must be between 1 and 100 [stories/_read.py:268-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L268-L268)
- BR-AUT-133: Rejected when the parts value is not a dictionary, its field set differs, or the version, domain, sort, workspace, actor, revisions, story, source IDs, or after checks fail [stories/_cursors.py:122-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L122-L145)
- BR-AUT-160: Rejected with "invariant violated: story row must not be None" when no story row was found [stories/_read.py:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L340-L340)
- BR-AUT-167: Rejected with "Story not found" when the value is missing [news/routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L164-L165)
- BR-AUT-61: Rejected when the as-of timestamp's UTC offset is None; states=None [stories/_cursors.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L147-L148)
- BR-AUT-66: Rejected when the current record is missing, its document version differs from the item's document version, its source differs from the item's source, or its source is not among the permitted sources [stories/_read.py:232-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L232-L238)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1813: Rejected with "source_ids must be unique" when the values contain duplicate entries [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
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
- BR-GEN-3185: Rejected with "Story dates must include a timezone" when a supplied timestamp has no timezone offset [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-491: Task q must be at most 300 characters long [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19) [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157)
- BR-GEN-591: Source_ids must be unique [dashboard/models.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L110-L110) [news/schemas.py:23-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L23-L29)
- BR-GEN-593: Source ids may contain at most 100 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OTH-138: Rejected with "A PublicationFence is required" when the fence is not a publication fence [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)

#### Open Questions

- +9 more in the rule catalogue [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)



### UC-AUT-11: Retrieve workspace trend data

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-11 [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
- Goal: Give an external client access to workspace trend results only after its identity, workspace ownership, and revision checks pass. [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
- Actors: External client [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
- Trigger: GET /api/v1/trends [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
- Confidence: inferred [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)

> Note: +1 more in the rule catalogue [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)

#### Preconditions

- Requires workspace observer read. [news/routes.py:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L175-L175)

#### Main Flow

1. The external client sends a request to read trends. [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
2. The system checks that each source identifier in the request is unique. [news/schemas.py:137-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L137-L137) [news/schemas.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L143-L144)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system confirms that the workspace is valid and that the membership and configuration revisions are positive. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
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
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-591: Source_ids must be unique [dashboard/models.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L110-L110) [news/schemas.py:23-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L23-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)

#### Open Questions

- +1 more in the rule catalogue [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)



### UC-AUT-21: List workspaces for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-21 [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Goal: An external client retrieves the list of workspaces it can access. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Actors: External client [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Trigger: GET /api/v1/workspaces [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Confidence: inferred [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Preconditions

- Requires account. [workspaces/routes.py:188-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L188-L188)

#### Main Flow

1. The external client sends a request to the workspace listing endpoint to retrieve the workspaces available to it. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUT-18: Correct an existing event

#### Summary

- Id: UC-AUT-18 [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Goal: The system checks that the request does not break this rule: Event not found. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Actors: External client [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Trigger: PATCH /api/v1/events/{event_id} [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Confidence: confirmed [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)

#### Preconditions

- Requires workspace write. [timeline/routes.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L167-L167)

#### Main Flow

1. An external client submits a correction to an existing event. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
2. The system checks that the occurrence timezone is a valid IANA zone, that each participant and role pair is unique, that the reason is not blank, and that the score is a finite number between 0 and 1. [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335) [timeline/schemas.py:347-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L347-L353)
3. The system looks up the event and checks whether it exists. [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Alternative and Exception Flows

- If the event cannot be found, the request is refused with the message "Event not found". [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Business Rules

- BR-AUT-03: Score must be finite and between 0 and 1 [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-AUT-144: Rejected with "Event not found" when the result is missing [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)
- BR-AUT-20: Score must be finite and between 0 and 1 [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-AUT-30: Occurrence_timezone must be a valid IANA zone [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)
- BR-AUT-34: Participant entity and role pairs must be unique [timeline/schemas.py:347-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L347-L353)
- BR-AUT-36: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)
- BR-GEN-387: Metadata (JSON object) must pass its custom check [documents/schemas.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L699-L699) [timeline/schemas.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L324-L324)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)



### UC-AUT-04: Record a manual timeline event

#### Summary

- Id: UC-AUT-04 [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Goal: Allow an external client to record a manually entered timeline event after its details pass validation. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Actors: External client [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Trigger: POST /api/v1/events [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Confidence: confirmed [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)

#### Preconditions

- Requires workspace write. [timeline/routes.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L143-L143)

#### Main Flow

1. An external client submits a new timeline event. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
2. The system checks that the identifier has the required format, the occurrence timezone is at most 64 characters long and is a valid IANA zone, the type is at least 1 character long, the data source type matches the registered provider, and any type filter is not blank. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155)
3. The system checks that the score is finite and between 0 and 1. [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181)
4. The system checks that the score is a JSON number. [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
5. The system checks that the result and value text is not blank. [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
6. The system checks the incoming request. [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155) [timeline/schemas.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L143-L143)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "score must be finite and between 0 and 1". [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181)
- If the condition is not met, the system shows "score must be a JSON number". [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
- If the condition is not met, the system shows "text cannot be blank". [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
- If Event proposal occurrence timezone is invalid, the system shows "occurrence_timezone must be a valid IANA zone". [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)
- If Data Source type is invalid, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)

#### Business Rules

- BR-AUT-120: Rejected with "score must be finite and between 0 and 1" when the score is not a finite number or lies outside the range 0 to 1 [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181) [timeline/extraction.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L77-L78)
- BR-AUT-143: Rejected with "text cannot be blank" when the result is an empty string while the value is not null [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
- BR-AUT-30: Occurrence_timezone must be a valid IANA zone [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)
- BR-AUT-31: Event occurrence timezone must be at most 64 characters long [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155)
- BR-AUT-47: Event type must be at least 1 characters long [timeline/schemas.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L143-L143)
- BR-AUT-86: Rejected with "score must be a JSON number" when the submitted value is a boolean or is not a number [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)



### UC-AUT-01: Grant workspace share

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-01 [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Goal: The system creates WorkspaceShare. [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Actors: Any authenticated user [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Trigger: Any authenticated user starts "Grant workspace share" on Shared briefs [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Side effects (conditional): WorkspaceShare [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Confidence: inferred [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

> Note: +1 more in the rule catalogue [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
> Note: flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

#### Main Flow

1. Any authenticated user starts the grant of a workspace share from the Shared briefs screen. [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request is valid before reading any data. [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238)
5. The system reads the login session and the shared document that the share applies to. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
6. The system creates WorkspaceShare. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)
7. The system checks whether an error occurred and reports it to the user if so. [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Actor must be included in the initial account lock set". [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- If the CSRF token does not match the session, the system rejects the request with "CSRF token is invalid". [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- If the email identifier is longer than 320 characters, does not contain exactly one @ sign, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- If the workspace does not exist, the system rejects the request with "Workspace not found". [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- If no expected workspace revision is supplied, the system rejects the request with "Workspace revision is required". [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- If the expected workspace revision differs from the current revision, the system rejects the request with "Workspace revision changed". [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If the resource revision in the projection differs from the revision in the payload, the system returns a conflict error reporting that the resource revision changed. [workspaces/public.py:965-966](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L965-L966)
- If the condition is not met, the request is rejected (evidence not shared error). [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

#### Postconditions

- The system creates WorkspaceShare. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)

#### Business Rules

- BR-AUT-135: Rejected when the resource revision in the projection differs from the resource revision in the payload (code resource_revision_changed) [workspaces/public.py:965-966](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L965-L966)
- BR-AUT-14: Share upsert expected revision must be at least 1 [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237)
- BR-AUT-39: Share upsert resource revision must be at least 1 [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238)
- BR-AUT-63: Rejected with "Resource not found" when the documents for the shared resource cannot be locked for this WorkspaceShare grant (only when `kind == "document"`) [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825)
- BR-AUT-72: The condition of this rule could not be worded in business terms. [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1182: Rejected with "CSRF token is invalid" when the CSRF hash is supplied and does not match the authenticated session's CSRF hash [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- BR-GEN-1405: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1406: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3060: Rejected with "Member not found" [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-918: Rejected with "Actor must be included in the initial account lock set" when the acting user is present but is not among the permitted user IDs [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-GEN-997: Rejected with "Authentication required" [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Shared briefs [dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

#### Open Questions

- +1 more in the rule catalogue [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUT-05: Remove tracked topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-05 [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Goal: The system checks a condition that the request must meet. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Actors: Any authenticated user [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Trigger: Any authenticated user chooses "Remove topic" on Remove tracked topic? [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Confidence: inferred [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1232-1232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1232-L1232) [news/topics.py:1233-1233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1233-L1233)

#### Main Flow

1. Any authenticated user chooses to remove a tracked topic on the Remove tracked topic? screen. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure and, if it does, returns that error to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-16: Expected revision must be between 1 and 9007199254740991 [news/topics.py:1229-1229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1229-L1229)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)



### UC-AUT-14: Edit tracked topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-14 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: Let an authenticated user change a tracked news topic's settings, with the system rejecting invalid or empty updates. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user chooses "Edit" on Remove tracked topic? [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. The user chooses Edit on the Remove tracked topic? screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the edit request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that the keywords are not null, since an empty list is needed to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks that the topic name is not null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that the request does not break this rule: At least one topic field must be updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system checks the request and applies the topic update. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the keywords are null, the system rejects the update with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the topic name is null, the system rejects the update with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If the condition is not met, the system shows "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If the entity IDs are null, the system rejects the update with the message "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-AUT-07: Topic description must be at most 2000 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-AUT-09: Topic entity ids may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-AUT-158: Rejected with "At least one topic field must be updated" [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-AUT-165: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is missing [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-AUT-166: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-AUT-168: Rejected with "Topic name cannot be null" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-AUT-17: Topic expected revision has a value limit [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-AUT-23: Topic keywords may contain at most MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-AUT-25: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-28: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-AUT-50: Topic weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-15: Save identity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-15 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: An authenticated user saves an identity change only after the submitted values pass validation. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user chooses "Save identity" on Confirm alias removal [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. The authenticated user chooses Save identity on the Confirm alias removal screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the submitted request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that keywords are not null, since an empty list is the only way to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks that the topic name is not null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that at least one topic field is being updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system checks the request. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the keywords value is null, the system rejects the update with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the topic name value is null, the system rejects the update with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If the update contains only the expected revision, the system rejects the update with the message "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If the entity IDs value is null, the system rejects the update with the message "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-AUT-07: Topic description must be at most 2000 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-AUT-09: Topic entity ids may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-AUT-158: Rejected with "At least one topic field must be updated" [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-AUT-165: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is missing [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-AUT-166: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-AUT-168: Rejected with "Topic name cannot be null" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-AUT-17: Topic expected revision has a value limit [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-AUT-23: Topic keywords may contain at most MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-AUT-25: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-28: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-AUT-50: Topic weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Confirm alias removal [knowledge/entity-detail-view.tsx:712-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L712-L729)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-16: Update onboarding topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-16 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: The system validates the request. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user starts "Update onboarding topic" on Onboarding topics [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. An authenticated user toggles a topic on the Onboarding topics screen to start the update. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the topic update request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that any provided keywords are not null, since an empty list is needed to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks that any provided topic name is not null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that at least one topic field is being updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system processes the topic update request. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the keywords value is null, the system rejects the update with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the topic name value is null, the system rejects the update with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If no topic field is changed, the system rejects the update with the message "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If the entity IDs value is null, the system rejects the update with the message "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-AUT-07: Topic description must be at most 2000 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-AUT-09: Topic entity ids may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-AUT-158: Rejected with "At least one topic field must be updated" [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-AUT-165: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is missing [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-AUT-166: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-AUT-168: Rejected with "Topic name cannot be null" when the value is missing when removing a tracked topic, confirming alias removal, or updating an onboarding topic [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-AUT-17: Topic expected revision has a value limit [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-AUT-23: Topic keywords may contain at most MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-AUT-25: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-28: Topic name must be between 1 and 200 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-AUT-50: Topic weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Onboarding topics [settings/onboarding-topics.tsx:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-topics.tsx#L27-L27)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-02: Add topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-02 [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Goal: Let an authenticated user add a validated topic to their tracked news topics. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Actors: Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Trigger: Any authenticated user chooses "Add topic" on Remove tracked topic? [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Confidence: inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1157-1157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1157-L1157) [news/topics.py:1158-1158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1158-L1158)

#### Main Flow

1. Any authenticated user chooses Add topic on the Remove tracked topic? screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system checks the topic add request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system validates the request. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-06: Topic description must be at most 2000 characters long [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165)
- BR-AUT-08: Topic entity ids may contain at most MAX_ENTITIES items [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)
- BR-AUT-10: Topic entity ids must be unique [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
- BR-AUT-21: Keywords (any match) must be at most 50 [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [dashboard/gadget-editor.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L171-L171)
- BR-AUT-22: Topic keywords may contain at most 100 items [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [news/topics.py:166-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L166-L166)
- BR-AUT-24: Topic name must be between 1 and 200 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-AUT-27: Topic name must be between 1 and 200 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-AUT-49: Topic weight has a value limit [news/topics.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L169-L169)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-AUT-03: Add confirmed alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-03 [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Goal: An authenticated user adds a confirmed alias from the Confirm alias removal screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Actors: Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Trigger: Any authenticated user chooses "Add confirmed alias" on Confirm alias removal [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Confidence: inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1157-1157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1157-L1157) [news/topics.py:1158-1158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1158-L1158)

#### Main Flow

1. Any authenticated user chooses Add confirmed alias on the Confirm alias removal screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system sends a request to add the confirmed alias. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was successful and, if it was not, reports the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system sends the alias request to the server. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-06: Topic description must be at most 2000 characters long [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165)
- BR-AUT-08: Topic entity ids may contain at most MAX_ENTITIES items [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)
- BR-AUT-10: Topic entity ids must be unique [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
- BR-AUT-21: Keywords (any match) must be at most 50 [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [dashboard/gadget-editor.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L171-L171)
- BR-AUT-22: Topic keywords may contain at most 100 items [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [news/topics.py:166-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L166-L166)
- BR-AUT-24: Topic name must be between 1 and 200 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-AUT-27: Topic name must be between 1 and 200 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-AUT-49: Topic weight has a value limit [news/topics.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L169-L169)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Confirm alias removal [knowledge/entity-detail-view.tsx:712-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L712-L729)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-AUT-13: Update document content

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-13 [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Goal: The system updates Document. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Actors: Any authenticated user [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Trigger: Any authenticated user chooses "Save content" on Document detail [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Confidence: inferred [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

> Note: +11 more in the rule catalogue [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Preconditions

- Requires workspace write. [documents/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L579-L579)

#### Main Flow

1. An authenticated user chooses Save content on the Document detail screen. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The request must include a session digest. [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714) [documents/schemas.py:707-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L707-L707)
5. The system reads the Login session and Share document records. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
6. The system updates the Document with the saved content. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)
7. If the document is not found, the system responds with "Document not found". [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A detached access fence is required". [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- If the condition is not met, the system shows "Discover actor and workspace owner before account admission". [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)

#### Postconditions

- The system updates the Document with the saved content. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)

#### Business Rules

- BR-AUT-05: Chat message exceeds the export content bound [chat/schemas.py:637-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L637-L638) [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714)
- BR-AUT-18: Expected version must be at least 1 [documents/schemas.py:707-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L707-L707)
- BR-AUT-70: Rejected with "Document not found" when the document is None (states: None) [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when the actor account cannot be found [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Open Questions

- +11 more in the rule catalogue [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)



### UC-AUT-22: get topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUT-22 [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Goal: not stated [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Actors: Any authenticated user [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Trigger: Any authenticated user starts "get topic" on the screen [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Confidence: inferred [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)

#### Preconditions

- Requires account, owner workspace read. [news/topics.py:1181-1181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1181-L1181) [news/topics.py:1182-1182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1182-L1182)

#### Main Flow

1. Any authenticated user starts "get topic" on the screen. [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
2. The system validates the request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-AUT-48: Topic weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Timeline Event Management](fn-tests--cap-5fb87755) [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)



## Screens

| Screen | Route |
|---|---|
| Chat document preview [chat/chat-document-preview.tsx:69-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-document-preview.tsx#L69-L96) | — |
| Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326) | — |
| Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) | — |
| Shared briefs [dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108) | — |
| Live map config [dashboard/live-map-config.tsx:365-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L365-L413) | — |

## Data

- Agent Browser Access Grant [connectors/models.py:139-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L139-L169)
- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- Document [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)
- Live Map Credential [dashboard/live_credentials.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L44-L62)
- Live Map Terms Agreement [dashboard/live_credentials.py:65-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L65-L89)
- News observation [news/models.py:108-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/models.py#L108-L197)
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- Workspace 
- WorkspaceShare 

## Rules

The business rules of this feature are listed in [Business Rules: Timeline Event Management](fn-rules--cap-5fb87755) [timeline/extraction.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L27-L27) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600).

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-06 | `delete_event` [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |
| UC-AUT-09 | `list_events` [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |
| UC-AUT-07 | `get_event` [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |
| UC-AUT-10 | `list_evidence` [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |
| UC-AUT-08 | `get_story_route` [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) |
| UC-AUT-11 | `list_trends_route` [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) |
| UC-AUT-21 | `workspace_list` [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |
| UC-AUT-18 | `update_event` [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |
| UC-AUT-20 | `workspace_edit` [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| UC-AUT-04 | `create_event` [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| UC-AUT-17 | `update_agent_browser_grant` [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
| UC-AUT-12 | `review_live_terms` [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| UC-AUT-01 | `BriefShareButton.grant` [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |
| UC-AUT-05 | `deleteTopic` [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |
| UC-AUT-14 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-15 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-16 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-02 | `createTopic` [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-03 | `createTopic` [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-13 | `updateContent` [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |
| UC-AUT-19 | `useLiveConfigMutations.put` [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |
| UC-AUT-22 | — [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |
