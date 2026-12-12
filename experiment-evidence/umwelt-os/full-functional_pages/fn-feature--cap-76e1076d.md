# Personal Memory and Event Management

## What It Is For

Memory candidates are proposed items worth remembering, and each one can be accepted or rejected before it enters the knowledge base. [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) An episodic memory can be invalidated with a stated reason so that it is no longer relied on. [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) It can instead be superseded by new content, with the original marked as replaced and workspace access checks kept in force throughout. [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) External clients can read one retained memory by its identifier, but only after the request passes format, workspace, and access checks. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) Memory content must be between 1 and 200,000 characters, which keeps entries substantive and bounded. [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37) For events, external clients can record a new event in the personal knowledge base, and malformed input is rejected before anything is stored. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) They can retrieve a bounded list of events, a single event by identifier, and the supporting evidence recorded for a specific event. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) Existing events can be corrected through a validated, audited update, and removed from the record once their identifier and revision are validated. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)

## Who Uses It

- browser.owner_principal
- umwelt_app

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MEM-05 | Delete an event | command | External client [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |
| UC-MEM-06 | Delete a memory | command | External client [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-14 | Retrieve the daily brief delivery schedule | command | External client [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-MEM-11 | Retrieve the event list for an external client | command | External client [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |
| UC-MEM-08 | Retrieve an event | command | External client [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |
| UC-MEM-12 | Retrieve evidence for an event | command | External client [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |
| UC-MEM-09 | Get a retained memory by its identifier | command | External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-20 | Update an event | command | External client [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |
| UC-MEM-04 | Record a manual event from an external client | command | External client [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| UC-MEM-10 | [Invalidate an episodic memory](fn-uc--UC-MEM-10) | command | External client [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-17 | [Supersede an episodic memory for an external client](fn-uc--UC-MEM-17) | command | External client [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-16 | Update daily brief schedule | command | External client [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-MEM-18 | Update agent profile | command | Any authenticated user [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MEM-19 | Update episodic memory | command | Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | Cancel agent run | command | Any authenticated user [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MEM-03 | Cancel episodic memory creation | command | Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | Accept memory candidate | command | Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-15 | Reject memory candidate | command | Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-07 | Forget a memory | command | Any authenticated user [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-13 | [Purge selected memory data](fn-uc--UC-MEM-13) | command | Any authenticated user [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-21 | list memories | query | Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) |
| UC-MEM-22 | list memory candidates | query | Any authenticated user [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |

### UC-MEM-05: Delete an event

#### Summary

- Id: UC-MEM-05 [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Goal: Let an external client remove an event from the record after its identifier and revision are validated. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Actors: External client [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Trigger: DELETE /api/v1/events/{event_id} [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
- Confidence: confirmed [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)

#### Preconditions

- Requires workspace write. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)

#### Main Flow

1. The external client sends a request to delete an event identified by its event ID. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
2. The system checks that the event ID matches the required format and that the expected revision is at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
3. The system checks that the request does not break this rule: Event not found. [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Event not found". [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-183: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-57: Rejected with "Event not found" when the event is not deleted while in the deleted state [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)



### UC-MEM-06: Delete a memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-06 [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Goal: An external client removes a stored memory so it is no longer retained in the knowledge base. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Actors: External client [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Trigger: DELETE /api/v1/memories/{memory_id} [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Confidence: inferred [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

#### Main Flow

1. The external client sends a request to delete a specific memory by its identifier. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
2. The system checks that the memory identifier matches the required format and that any due date is in the required format, including the explicit offset requirement. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
4. The system checks that the memory exists and is available to delete. [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the memory cannot be found, the request stops and the client receives the message "Memory not found". [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216)
- If Due instant (ISO 8601 with Z or offset) is invalid, the system shows "dueInstantOffsetRequired". [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-150: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-53: Rejected with "Memory not found" when the memory record is missing, with the state None [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216) [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)



### UC-MEM-14: Retrieve the daily brief delivery schedule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-14 [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Goal: Give an external client the daily brief delivery schedule for a workspace after the request and the caller's identity have been validated. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Actors: External client [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Trigger: GET /api/v1/briefs/schedule [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Confidence: inferred [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

> Note: +1 more in the rule catalogue [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

#### Main Flow

1. The external client sends a request to retrieve the daily brief delivery schedule. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
2. The system validates the request input, requiring the hour to stay within its value limit and the timezone to be a valid IANA timezone that is at least 1 and at most 64 characters long, is also described as at most 100 characters long, and passes its custom check. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks the request against the hour value limit and the timezone custom check. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system checks that a valid workspace ID is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
6. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)

#### Alternative and Exception Flows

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
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-643: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-645: Time zone must be between 1 and 64 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-24: Time zone must be between 1 and 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-MEM-15: Hour has a value limit [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)
- BR-MEM-29: Time zone must pass its custom check [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

#### Open Questions

- +1 more in the rule catalogue [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)



### UC-MEM-11: Retrieve the event list for an external client

#### Summary

- Id: UC-MEM-11 [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Goal: An external client obtains a bounded list of events after its request is validated. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Actors: External client [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Trigger: GET /api/v1/events [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
- Confidence: confirmed [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)

#### Main Flow

1. The external client requests the event list. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
2. The system checks that the Id matches the required format, that Limit must be at most 100, that Limit must be at most 50, and that Limit must be at most 200. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-333: Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GEN-334: Items shown must be between 1 and 100 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)



### UC-MEM-08: Retrieve an event

#### Summary

- Id: UC-MEM-08 [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Goal: An external client retrieves a single event by its identifier. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Actors: External client [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Trigger: GET /api/v1/events/{event_id} [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
- Confidence: confirmed [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)

#### Main Flow

1. The external client sends a request to get an event by its event identifier. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
2. The system checks that the event identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the requested event exists. [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Alternative and Exception Flows

- If no event matches the identifier, the system responds that the event was not found. [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-40: Rejected with "Event not found" when the requested event is missing [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)



### UC-MEM-12: Retrieve evidence for an event

#### Summary

- Id: UC-MEM-12 [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Goal: An external client retrieves the supporting evidence recorded for a specific event. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Actors: External client [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Trigger: GET /api/v1/events/{event_id}/evidence [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
- Confidence: confirmed [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)

#### Main Flow

1. The external client requests the evidence for an event by calling the events evidence endpoint with the event identifier. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
2. The system checks whether evidence exists for the requested event. [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Alternative and Exception Flows

- If no evidence is found for the event, the system returns a not-found response with the message "Event not found". [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Business Rules

- BR-MEM-41: Rejected with "Event not found" when no evidence is found for the event during an event evidence retrieval request [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)



### UC-MEM-09: Get a retained memory by its identifier

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-09 [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Goal: Let an external client read one retained memory by its identifier, but only after the request passes format, workspace, and access checks. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Actors: External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Trigger: GET /api/v1/memories/{memory_id} [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Confidence: inferred [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

> Note: +22 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Main Flow

1. The external client sends a request to read a memory using its memory identifier. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
2. The system validates the input, requiring that the identifier match the required format, that the due time match the required format, and that a due instant offset be present. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system checks that a valid workspace ID is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the configured multi-workspace flag has the expected type, and fails with the message "invariant violated: unexpected type for flag" if it does not. [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
5. The system checks that the memory exists, and returns the message "Memory not found" if it does not. [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)

#### Alternative and Exception Flows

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
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-150: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-36: Rejected with "Memory transcript evidence is removed or unavailable" when the chat is not verified while the request is in the unavailable state [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-37: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier is None or the message identifier is None (state None) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-39: Rejected with "Memory document provenance is incomplete" when the document identifier, version identifier or chunk identifier is None; states None [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-45: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-53: Rejected with "Memory not found" when the memory record is missing, with the state None [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216) [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)
- BR-MEM-58: Rejected with "Memory source evidence is removed or unavailable" when the eligibility check fails while the state is unavailable [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-60: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manual and a present conversation ID, message ID, source ID or origin failed to parse, with state copied or failed [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-62: Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual provenance; copied state [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-63: Rejected with "Memory document evidence was removed or is being purged" when the memory's provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-64: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not marked as manual [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-65: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not marked as manual [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-66: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not marked as manual [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-67: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-75: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance version ID is None, or the provenance chunk ID is None; states None [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-76: Rejected with "Memory export cannot verify copied-content provenance" when the raw input contains keys beyond the export provenance keys and the memory is not manual, in state copied [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-78: Rejected with "Memory document evidence is removed or unavailable" when the number of references is not exactly one, or the document or source does not match, in the unavailable state [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-79: Rejected with "Memory copied-content evidence is not verifiable" [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-80: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw submitted fields include keys outside the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-MEM-85: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-88: Rejected with "Memory source provenance is not verifiable" when the source value is not None and the source ID is None; states=None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Open Questions

- +22 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)



### UC-MEM-20: Update an event

#### Summary

- Id: UC-MEM-20 [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Goal: An external client corrects the details of an existing event through a validated, audited update. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Actors: External client [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Trigger: PATCH /api/v1/events/{event_id} [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
- Confidence: confirmed [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)

#### Preconditions

- Requires workspace write. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)

#### Main Flow

1. The external client submits a partial update to an event, identified by its event ID. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
2. The system checks the request: the occurrence timezone must be a valid IANA zone, participant entity and role pairs must be unique, the reason cannot be blank, the score must be finite and between 0 and 1, and the metadata must pass its custom check. [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335) [timeline/schemas.py:347-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L347-L353)
3. The system looks up the event and checks whether a result was found. [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Alternative and Exception Flows

- If no event matches the given event ID, the system returns "Event not found". [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Business Rules

- BR-GEN-396: Metadata (JSON object) must pass its custom check [documents/schemas.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L699-L699) [timeline/schemas.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L324-L324)
- BR-MEM-02: Score must be finite and between 0 and 1 [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-MEM-16: Score must be finite and between 0 and 1 [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-MEM-19: Occurrence_timezone must be a valid IANA zone [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)
- BR-MEM-22: Participant entity and role pairs must be unique [timeline/schemas.py:347-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L347-L353)
- BR-MEM-27: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)
- BR-MEM-83: Rejected with "Event not found" when the event update by event ID returns a missing result [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)



### UC-MEM-04: Record a manual event from an external client

#### Summary

- Id: UC-MEM-04 [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Goal: Allow an external client to record a validated event in the personal knowledge base, rejecting malformed input before it is stored. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Actors: External client [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Trigger: POST /api/v1/events [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
- Confidence: confirmed [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)

#### Preconditions

- Requires workspace write. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)

#### Main Flow

1. The external client submits a request to record a new event. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
2. The system checks the submitted values against the input rules, including the required identifier format, the valid IANA occurrence timezone, the registered provider source type, and a non-blank type filter. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155)
3. The system checks that the score is finite and between 0 and 1. [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181)
4. The system checks that the value is a JSON number. [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
5. The system checks that the result and value text is not blank. [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
6. The system checks that the occurrence timezone is at most 64 characters long and that the type is at least 1 character long. [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155) [timeline/schemas.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L143-L143)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "score must be finite and between 0 and 1". [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181)
- If the condition is not met, the system shows "score must be a JSON number". [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
- If the condition is not met, the system shows "text cannot be blank". [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
- If Type is invalid, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- If occurrencetimezone is invalid, the system shows "occurrence_timezone must be a valid IANA zone". [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)

#### Business Rules

- BR-CONN-05: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-19: Occurrence_timezone must be a valid IANA zone [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335)
- BR-MEM-20: Occurrence timezone must be at most 64 characters long [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155)
- BR-MEM-30: Type must be between 1 and 64 characters long [timeline/schemas.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L143-L143)
- BR-MEM-46: Rejected with "score must be a JSON number" when the value is a boolean or is not an integer or floating-point number [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
- BR-MEM-61: Rejected with "score must be finite and between 0 and 1" when the score is not a finite number, or the score is outside the range 0 to 1 inclusive [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181) [timeline/extraction.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L77-L78)
- BR-MEM-82: Rejected with "text cannot be blank" when the event creation result is an empty string while the value is present [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)



### UC-MEM-16: Update daily brief schedule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-16 [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Goal: Let an external client change the delivery schedule for a workspace's daily brief. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Actors: External client [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Trigger: PUT /api/v1/briefs/schedule [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Side effects (conditional): Replay Position, ReplayRecord [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Confidence: inferred [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

> Note: +18 more in the rule catalogue [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

#### Main Flow

1. The external client sends a request to update the daily brief schedule. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
2. The system validates the schedule input: the hour must be within its value limit, and the timezone must be a valid IANA timezone that is at least 1 character long, at most 64 characters long, at most 100 characters long, and passes its custom check. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks that the request does not break this rule: Hour has a value limit; Timezone must pass its custom check; A valid workspace ID is required; A valid workspace owner is required; Connector state must be at most 48 characters long; Generation must be at least 1; Replay batch exceeds its event limit; Floor sequence must be at least 1; Sequence must be at least 0. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system creates or updates the brief schedule record with the new settings. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
5. The system calculates the excess replay events, the final sequence, and the replay floor from the old sequence plus the batch size and the replay limits. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay position and replay record when the replay window needs to advance. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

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
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Postconditions

- The system creates or updates the brief schedule record with the new settings. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
- The system may create, delete, or update the replay position and replay record when the replay window needs to advance. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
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
- BR-GEN-643: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-645: Time zone must be between 1 and 64 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-24: Time zone must be between 1 and 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-MEM-15: Hour has a value limit [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)
- BR-MEM-29: Time zone must pass its custom check [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

#### Open Questions

- +18 more in the rule catalogue [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)



### UC-MEM-18: Update agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-18 [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Goal: An authenticated user saves an agent profile on the agent settings workspace, and the system validates the request and records the change. [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Actors: Any authenticated user [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Trigger: Any authenticated user chooses "Save profile" on Agent settings workspace [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Side effects (conditional): Replay Position, ReplayRecord [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Confidence: inferred [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

> Note: +22 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
> Note: flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

#### Preconditions

- Requires account write, default workspace write. [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

#### Main Flow

1. The authenticated user chooses Save profile on the agent settings workspace to update the agent profile. [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
2. The system checks that the request does not break this rule: is stale(); response.ok; Allowed tools may contain at most 32 items; Expected revision must be at least 0; Gateway identity must match the required format; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the module lifecycle record. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)
4. The system creates the agent profile. [agents/specialists.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L369-L369)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update replay positions and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the multi-workspace flag is not a boolean, the request fails with the message 'invariant violated: unexpected type for flag'. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- If the workspace ID is not a valid UUID, the request fails with the message 'A valid workspace ID is required'. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive integer, the request fails with the message 'A positive actor ID is required'. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive integer, the request fails with the message 'A positive membership revision is required'. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of source identity and source generation is supplied, the request fails with the message 'Source identity and generation must be supplied together'. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid UUID or the source generation is not a positive integer, the request fails with the message 'A valid source ID and positive generation are required'. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive integer, the request fails with the message 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If no explicit Agents workspace scope is provided, the request fails with the message 'An explicit Agents workspace scope is required'. [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- If the condition is not met, the system shows "Workspace owner required". [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49)
- If the configured multi-workspace feature flag is not a boolean, the request fails with the message 'The configured multi-workspace feature flag must be a boolean'. [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51)
- If a module ID appears more than once, the registration fails with the message 'Duplicate module id'. [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- If a module has dependencies that are not registered, the registration fails with the message 'Module {module id} has missing dependencies'. [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)

#### Postconditions

- The system creates the agent profile. [agents/specialists.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L369-L369)
- The system may create, delete, or update replay positions and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1537: Rejected with "An explicit Agents workspace scope is required" when the request scope is not a workspace context or an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3151: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace setting is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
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
- BR-MEM-01: Allowed tools may contain at most 32 items [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396)
- BR-MEM-13: Expected revision must be between 1 and 9007199254740991 [agents/schemas.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L83-L83)
- BR-MEM-31: Rejected with "This profile cannot request external actions" when the chosen items include 'webhook.send' and the profile ID is not 'supervisor' or 'research' [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340)
- BR-MEM-51: Rejected with "Agent prompt exceeds the size limit" when the UTF-8 encoded length of the prompt exceeds 32_000 bytes [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329)
- BR-MEM-52: Rejected with "Selected tool contract is no longer available" when the chosen items for update agent profile repeat a name, or any chosen item does not match the stored contract for its name [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335)
- BR-MEM-72: Rejected with "Agent profile changed; reload before saving" when the expected revision in the update agent profile patch differs from the current revision, while the state is saving [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327)
- BR-MEM-90: Rejected with "This profile cannot use task or goal tools" when any chosen tool name is one of the internal profile tools and the profile ID is not one of the internal write profiles [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

#### Open Questions

- +22 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-19: Update episodic memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-19 [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Goal: The system updates Episodic memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Actors: Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Side effects (conditional): Replay Position, ReplayRecord [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Confidence: inferred [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

> Note: +40 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
> Note: flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Preconditions

- Requires account write, default workspace write. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Main Flow

1. Any authenticated user chooses Save on the Memory list to update an episodic memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
2. The system checks that the request does not break this rule: is stale(); Confidence has a value limit; Content must be at least 1 characters long; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0; Memory not found or not active. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the episodic memory record. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
4. The system calculates the excess, final sequence, and floor values from the old sequence plus the batch size and the replay limits. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay position and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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

- The system updates the episodic memory record. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
- The system may create, delete, or update the replay position and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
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
- BR-MEM-07: Confidence has a value limit [memory/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L51-L51)
- BR-MEM-10: Content must be between 1 and 200000 characters long [memory/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L49-L49)
- BR-MEM-36: Rejected with "Memory transcript evidence is removed or unavailable" when the chat is not verified while the request is in the unavailable state [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-37: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier is None or the message identifier is None (state None) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-39: Rejected with "Memory document provenance is incomplete" when the document identifier, version identifier or chunk identifier is None; states None [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-45: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-49: Rejected with "Memory evidence changed while it was being updated" when the item's provenance differs from the hinted provenance during an update to an Episodic memory [memory/_service.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L372-L373)
- BR-MEM-54: Rejected with "Memory not found or not active" when the episodic memory record is missing, with the state None or active [memory/routes.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L185-L186)
- BR-MEM-58: Rejected with "Memory source evidence is removed or unavailable" when the eligibility check fails while the state is unavailable [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-60: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manual and a present conversation ID, message ID, source ID or origin failed to parse, with state copied or failed [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-62: Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual provenance; copied state [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-63: Rejected with "Memory document evidence was removed or is being purged" when the memory's provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-64: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not marked as manual [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-65: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not marked as manual [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-66: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not marked as manual [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-67: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-75: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance version ID is None, or the provenance chunk ID is None; states None [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-76: Rejected with "Memory export cannot verify copied-content provenance" when the raw input contains keys beyond the export provenance keys and the memory is not manual, in state copied [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-78: Rejected with "Memory document evidence is removed or unavailable" when the number of references is not exactly one, or the document or source does not match, in the unavailable state [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-79: Rejected with "Memory copied-content evidence is not verifiable" [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-80: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw submitted fields include keys outside the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-MEM-85: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-88: Rejected with "Memory source provenance is not verifiable" when the source value is not None and the source ID is None; states=None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Open Questions

- +40 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-02: Cancel agent run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-02 [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Goal: Stop an agent run the user has chosen to discard from the agent settings workspace. [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Actors: Any authenticated user [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Trigger: Any authenticated user chooses "Discard changes" on Agent settings workspace [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Confidence: inferred [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)

#### Preconditions

- Requires account write, default workspace write. [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)

#### Main Flow

1. Any authenticated user opens Agent settings workspace and chooses "Discard changes". [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success, and if it does not, it reports the failure and stops. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)



### UC-MEM-03: Cancel episodic memory creation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-03 [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Goal: Let any authenticated user cancel creating an episodic memory from the memory list so that nothing is saved. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Actors: Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Trigger: Any authenticated user chooses "Cancel" on Memory list [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Side effects (conditional): Replay Position, ReplayRecord [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Confidence: inferred [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

> Note: +39 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
> Note: flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Preconditions

- Requires account write, default workspace write. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Main Flow

1. Any authenticated user chooses Cancel on the Memory list while creating an Episodic memory. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
2. The system checks that the request does not break this rule: is stale(); response.ok; Confidence has a value limit; Content must be at most MAX_MEMORY_CONTENT_LENGTH characters long; Content must be at least 1 characters long; Reason must be at most MAX_REASON_LENGTH characters long; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The Episodic memory moves to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
4. The system creates the Episodic memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the Replay Position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with "A valid workspace ID is required" when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with "Source identity and generation must be supplied together" when only one of the source identity or the source generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with "A valid source ID and positive generation are required" when the source ID is not a valid identifier or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with "A positive actor ID is required" when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with "A valid workspace and positive revisions are required" when the workspace ID is invalid or any revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with "Admin workspace access is read-only" when an admin scope attempts a change on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The Episodic memory moves to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- The system creates the Episodic memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
- The system may create, delete, or update the Replay Position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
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
- BR-MEM-04: Confidence has a value limit [memory/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L40-L40)
- BR-MEM-08: Content must be between 1 and 200000 characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-09: Content must be between 1 and 200000 characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-24: Reason must be between 1 and 300 characters long [memory/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L41-L41)
- BR-MEM-36: Rejected with "Memory transcript evidence is removed or unavailable" when the chat is not verified while the request is in the unavailable state [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-37: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier is None or the message identifier is None (state None) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-39: Rejected with "Memory document provenance is incomplete" when the document identifier, version identifier or chunk identifier is None; states None [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-45: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-58: Rejected with "Memory source evidence is removed or unavailable" when the eligibility check fails while the state is unavailable [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-60: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manual and a present conversation ID, message ID, source ID or origin failed to parse, with state copied or failed [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-62: Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual provenance; copied state [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-63: Rejected with "Memory document evidence was removed or is being purged" when the memory's provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-64: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not marked as manual [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-65: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not marked as manual [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-66: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not marked as manual [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-67: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-73: Rejected with "Memory evidence is removed or unavailable" when the projected memory is missing, and the state is None or unavailable [memory/_service.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L308-L309) [memory/_service.py:573-574](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L573-L574)
- BR-MEM-75: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance version ID is None, or the provenance chunk ID is None; states None [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-76: Rejected with "Memory export cannot verify copied-content provenance" when the raw input contains keys beyond the export provenance keys and the memory is not manual, in state copied [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-78: Rejected with "Memory document evidence is removed or unavailable" when the number of references is not exactly one, or the document or source does not match, in the unavailable state [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-79: Rejected with "Memory copied-content evidence is not verifiable" [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-80: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw submitted fields include keys outside the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-MEM-85: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-88: Rejected with "Memory source provenance is not verifiable" when the source value is not None and the source ID is None; states=None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-91: Episodic memory can change from any state to active. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Open Questions

- +39 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-01: Accept memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-01 [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Goal: An authenticated user accepts a memory candidate so that it is recorded as an Episodic memory in the workspace. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Actors: Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Trigger: Any authenticated user starts "Accept memory candidate" on the screen [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects (conditional): Replay Position, ReplayRecord [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Confidence: inferred [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

> Note: +38 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
> Note: flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Preconditions

- Requires account write, default workspace write. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Main Flow

1. Any authenticated user starts accepting a memory candidate as an Episodic memory. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates the Episodic memory. [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the Replay Position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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

#### Postconditions

- The system creates the Episodic memory. [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
- The system may create, delete, or update the Replay Position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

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
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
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
- BR-MEM-36: Rejected with "Memory transcript evidence is removed or unavailable" when the chat is not verified while the request is in the unavailable state [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-37: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier is None or the message identifier is None (state None) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-39: Rejected with "Memory document provenance is incomplete" when the document identifier, version identifier or chunk identifier is None; states None [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-45: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-58: Rejected with "Memory source evidence is removed or unavailable" when the eligibility check fails while the state is unavailable [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-60: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manual and a present conversation ID, message ID, source ID or origin failed to parse, with state copied or failed [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-62: Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual provenance; copied state [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-63: Rejected with "Memory document evidence was removed or is being purged" when the memory's provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-64: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not marked as manual [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-65: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not marked as manual [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-66: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not marked as manual [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-67: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-75: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance version ID is None, or the provenance chunk ID is None; states None [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-76: Rejected with "Memory export cannot verify copied-content provenance" when the raw input contains keys beyond the export provenance keys and the memory is not manual, in state copied [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-78: Rejected with "Memory document evidence is removed or unavailable" when the number of references is not exactly one, or the document or source does not match, in the unavailable state [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-79: Rejected with "Memory copied-content evidence is not verifiable" [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-80: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw submitted fields include keys outside the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-MEM-85: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-88: Rejected with "Memory source provenance is not verifiable" when the source value is not None and the source ID is None; states=None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Open Questions

- +38 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-15: Reject memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-15 [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Goal: Let an authenticated user decline a proposed memory so that it is not kept in the knowledge base. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Actors: Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Trigger: Any authenticated user starts "Reject memory candidate" on the screen [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Confidence: inferred [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Main Flow

1. Any authenticated user starts rejecting a memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
2. The system sends a rejection request for the memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a rejection request for the memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)



### UC-MEM-07: Forget a memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-07 [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Goal: Allow any authenticated user to remove a memory so that it is no longer retained. [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Actors: Any authenticated user [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Trigger: Any authenticated user starts "Forget a memory" on the screen [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Confidence: inferred [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

#### Preconditions

- Requires account write, default workspace write. [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

#### Main Flow

1. Any authenticated user starts the forget memory action. [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)



### UC-MEM-21: list memories

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-21 [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)
- Goal: not stated [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)
- Actors: Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)
- Trigger: Any authenticated user starts "list memories" on the screen [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)
- Confidence: inferred [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)

#### Preconditions

- Requires account, default workspace read. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)

#### Main Flow

1. Any authenticated user starts "list memories" on the screen. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795)



### UC-MEM-22: list memory candidates

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-22 [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Goal: not stated [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Actors: Any authenticated user [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Trigger: Any authenticated user starts "list memory candidates" on the screen [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Confidence: inferred [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

> Note: +24 more in the rule catalogue [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Preconditions

- Requires account, default workspace read. [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Main Flow

1. Any authenticated user starts "list memory candidates" on the screen. [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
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

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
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
- BR-GEN-797: Rejected with "Cursor must be unpadded" when the cursor contains '=' [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) [documents/_versions.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L247-L248)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-12: Cursor must be between 1 and 512 characters long [memory/_common.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L127)
- BR-MEM-35: Rejected with "Cursor binding does not match" when the pagination cursor does not match its encoded position, or the envelope binding or version does not match [memory/_common.py:131-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L131-L139)
- BR-MEM-36: Rejected with "Memory transcript evidence is removed or unavailable" when the chat is not verified while the request is in the unavailable state [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-37: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier is None or the message identifier is None (state None) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-39: Rejected with "Memory document provenance is incomplete" when the document identifier, version identifier or chunk identifier is None; states None [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-45: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-55: Rejected when the cursor is empty or longer than 2048 characters, or it contains an equals sign [memory/_common.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L128)
- BR-MEM-58: Rejected with "Memory source evidence is removed or unavailable" when the eligibility check fails while the state is unavailable [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-60: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manual and a present conversation ID, message ID, source ID or origin failed to parse, with state copied or failed [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-62: Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual provenance; copied state [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-63: Rejected with "Memory document evidence was removed or is being purged" when the memory's provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-64: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not marked as manual [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-65: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not marked as manual [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-66: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not marked as manual [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-67: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-75: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance version ID is None, or the provenance chunk ID is None; states None [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-76: Rejected with "Memory export cannot verify copied-content provenance" when the raw input contains keys beyond the export provenance keys and the memory is not manual, in state copied [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-78: Rejected with "Memory document evidence is removed or unavailable" when the number of references is not exactly one, or the document or source does not match, in the unavailable state [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-79: Rejected with "Memory copied-content evidence is not verifiable" [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-80: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw submitted fields include keys outside the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-MEM-85: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-88: Rejected with "Memory source provenance is not verifiable" when the source value is not None and the source ID is None; states=None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Event Management](fn-tests--cap-76e1076d) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Open Questions

- +24 more in the rule catalogue [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)



## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257) | — |

## Data

- Agent Profile [agents/models.py:381-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L381-L387)
- BriefScheduleRow 
- Episodic memory [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- ModuleLifecycleRecord 
- Replay Position [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Personal Memory and Event Management](fn-rules--cap-76e1076d) [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396).

## Traceability

| Use case | Code |
|---|---|
| UC-MEM-05 | `delete_event` [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |
| UC-MEM-06 | `delete_memory` [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-14 | `read_brief_schedule` [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-MEM-11 | `list_events` [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |
| UC-MEM-08 | `get_event` [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |
| UC-MEM-12 | `list_evidence` [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |
| UC-MEM-09 | `get_memory` [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-20 | `update_event` [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |
| UC-MEM-04 | `create_event` [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| UC-MEM-10 | `invalidate_memory` [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-17 | `supersede_memory` [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-16 | `save_brief_schedule` [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-MEM-18 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MEM-19 | `updateMemory` [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | `cancelAgentRun` [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MEM-03 | `createMemory` [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | `acceptMemoryCandidate` [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-15 | `rejectMemoryCandidate` [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-07 | `forgetMemory` [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-13 | `purgeMemoryData` [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-21 | — [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) |
| UC-MEM-22 | — [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |
