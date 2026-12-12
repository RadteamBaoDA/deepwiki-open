# Timeline event management

## What It Is For

The platform clusters ingested documents into news stories, topics, and trends, which is the feature's core purpose. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) [knowledge/api.ts:385-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L385-L385) Users can record an event manually once its type, title, scores, and occurrence timezone pass validation. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)

```mermaid
flowchart LR
  u1["Delete timeline event"]
  a1("User with workspace write access")
  u2["List workspace events for an observer"]
  a2("User with workspace observer read access")
  u3["Retrieve a single event"]
  u4["View event evidence"]
  u5["Retrieve a news story"]
  e1[("WorkspaceShare")]
  u6["View workspace trends for an observer"]
  u7["List accessible workspaces"]
  a3("Signed-in user")
  u8["Update an event"]
  u9["Update workspace name"]
  a4("User with account write access")
  e2[("Owner")]
  e3[("Workspace")]
  e4[("AuthSession , Owner")]
  u10["Create a manual timeline event"]
  u11["Grant agent browser access for a data s…"]
  e5[("AgentBrowserGrant")]
  u12["Record live map terms review"]
  a5("User with owner write access")
  a1 --> u1
  a2 --> u2
  a2 --> u3
  a2 --> u4
  a2 --> u5
  u5 -.->|"R"| e1
  a2 --> u6
  a3 --> u7
  a1 --> u8
  a4 --> u9
  u9 -.->|"R"| e2
  u9 -->|"U"| e3
  u9 -.->|"R"| e4
  a1 --> u10
  a3 --> u11
  u11 -->|"U"| e5
  u11 -.->|"R"| e4
  a5 --> u12
  u12 -->|"U"| e3
  u12 -.->|"R"| e4
```

[timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)

> 10 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUT-06 | Delete timeline event | The system checks that the request does not break this rule: Event not found. | DELETE /api/v1/events/{event_id} | below [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |
| UC-AUT-09 | List workspace events for an observer |  | GET /api/v1/events | below [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |
| UC-AUT-07 | Retrieve a single event | The system checks that the request does not break this rule: Event not found. | GET /api/v1/events/{event_id} | below [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |
| UC-AUT-10 | View event evidence | The system checks that the request does not break this rule: Event not found. | GET /api/v1/events/{event_id}/evidence | below [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |
| UC-AUT-08 | Retrieve a news story | The system validates the request. | GET /api/v1/stories/{story_id} | below [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) |
| UC-AUT-11 | View workspace trends for an observer |  | GET /api/v1/trends | below [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) |
| UC-AUT-21 | List accessible workspaces | Signed-in user calls GET /api/v1/workspaces. | GET /api/v1/workspaces | below [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |
| UC-AUT-18 | Update an event | The system checks that the request does not break this rule: Event not found. | PATCH /api/v1/events/{event_id} | below [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |
| UC-AUT-20 | Update workspace name | The system updates Workspace. | PATCH /api/v1/workspaces/{workspace_id} | [Open](fn-uc--UC-AUT-20) [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| UC-AUT-04 | Create a manual timeline event |  | POST /api/v1/events | below [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| UC-AUT-17 | Grant agent browser access for a data source | The system creates/updates Agent Browser Access Grant. | PUT /api/v1/connectors/sources/{source_id}/agent-browser-grant | [Open](fn-uc--UC-AUT-17) [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
| UC-AUT-12 | Record live map terms review | The system updates Workspace. | PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review | [Open](fn-uc--UC-AUT-12) [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| UC-AUT-01 | Grant workspace share | The system creates WorkspaceShare. | Signed-in user starts "Grant workspace share" on Shared briefs | below [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |
| UC-AUT-05 | Remove tracked topic |  | User with account write and workspace write access chooses "Remove topic" on Remove tracked topic? | below [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |
| UC-AUT-14 | Edit tracked news topic | The system validates the request. | User with account write and workspace write access chooses "Edit" on Remove tracked topic? | below [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-15 | Save identity | The system validates the request. | User with account write and workspace write access chooses "Save identity" on Confirm alias removal | below [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-16 | Update onboarding topic | The system validates the request. | User with account write and workspace write access starts "Update onboarding topic" on Onboarding topics | below [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-AUT-02 | Add topic | The system validates the request. | User with account write and workspace write access chooses "Add topic" on Remove tracked topic? | below [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-03 | Add confirmed alias |  | User with account write and workspace write access chooses "Add confirmed alias" on Confirm alias removal | below [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-AUT-13 | Update document content | The system updates Document. | User with workspace write access chooses "Save content" on Document detail | below [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |
| UC-AUT-19 | Save provider settings | The system creates/deletes Live Map Credential, Live Map Terms Agreement. | User with workspace write access chooses "Save provider settings" on Live map config | [Open](fn-uc--UC-AUT-19) [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |
| UC-AUT-22 | get topic |  | User with owner workspace read access starts "get topic" on the screen | below [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |

### UC-AUT-06: Delete timeline event

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-06 | The system checks that the request does not break this rule: Event not found. | User with workspace write access | DELETE /api/v1/events/{event_id} | confirmed [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Delete timeline event
  s1->>s1: validates the request
  s1->>s1: checks deleted
  s1-->>a1: result
  break rejected
  s1-->>a1: Event not found
  end
```

[timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)

#### Preconditions

- Requires workspace write. [timeline/routes.py:193-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L193-L193)

#### Main Flow

1. A user with workspace write access submits a request to delete a timeline event by its event identifier. [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)
2. The system checks that the event identifier has the required format and that the expected revision is at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
3. The system checks that the request does not break this rule: Event not found. [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Event not found" when the event was not deleted [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214) | Event not found |  | [BR-AUT-120](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-120](fn-rules--cap-5fb87755), [BR-GEN-178](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [timeline/routes.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L213-L214) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190)



### UC-AUT-09: List workspace events for an observer

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-09 | The system checks the entered data (Id must match the required format; Limit must be at most 100; Limit must be at most 50; Limit must be at most 200). | User with workspace observer read access | GET /api/v1/events | confirmed [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: List workspace events for an observer
  s1->>s1: validates the request
  s1-->>a1: result
```

[timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L36-L36)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/events. [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)
2. The system checks that the Id matches the required format and that Limit is at most 100, at most 50, and at most 200. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)

#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-321](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-OWN-11](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34)



### UC-AUT-07: Retrieve a single event

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-07 | The system checks that the request does not break this rule: Event not found. | User with workspace observer read access | GET /api/v1/events/{event_id} | confirmed [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Retrieve a single event
  s1->>s1: validates the request
  s1->>s1: checks event
  s1-->>a1: result
  break rejected
  s1-->>a1: Event not found
  end
```

[timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L63-L63)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/events/{event_id}. [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)
2. The system checks that the event identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Event not found. [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Event not found" when the event is missing [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74) | Event not found |  | [BR-AUT-76](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-76](fn-rules--cap-5fb87755), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [timeline/routes.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L73-L74) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62)



### UC-AUT-10: View event evidence

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-10 | The system checks that the request does not break this rule: Event not found. | User with workspace observer read access | GET /api/v1/events/{event_id}/evidence | confirmed [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: View event evidence
  s1->>s1: checks evidence
  s1-->>a1: result
  break rejected
  s1-->>a1: Event not found
  end
```

[timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L80-L80)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/events/{event_id}/evidence. [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)
2. The system checks that the request does not break this rule: Event not found. [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Event not found" when no evidence is found for this event [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91) | Event not found |  | [BR-AUT-83](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-83](fn-rules--cap-5fb87755) [timeline/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L90-L91)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79)



### UC-AUT-08: Retrieve a news story

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-08 | The system validates the request. | User with workspace observer read access | GET /api/v1/stories/{story_id} | inferred [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data WorkspaceShare
  a1->>s1: Retrieve a news story
  s1->>s1: checks value
  s1->>s1: checks values
  s1->>s1: validates the request
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Story dates must include a timezone
  end
  break rejected
  s1-->>a1: source_ids must be unique
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 13 more exceptions: see table
```

[news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)

#### Preconditions

- Requires workspace observer read. [news/routes.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L146-L146)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/stories/{story_id}. [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)
2. The system checks that the request does not break this rule: Story dates must include a timezone. [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36)
3. The system checks that the request does not break this rule: source_ids must be unique. [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28)
4. The system confirms that the source scope of the request is in canonical form, with each source listed once. [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20) [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19)
5. The system checks that the request does not break this rule: Story not found. [news/routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L164-L165)
6. The system reads the workspace share grants that apply to the requesting user's scope. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718)
7. The system checks that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Story dates must include a timezone" when a story date filter value is present and has no timezone offset [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36) | Story dates must include a timezone |  | [BR-GEN-3894](fn-rules--cap-gen) |
| E2 | Rejected with "source_ids must be unique" when the source IDs in the cursor scope contain a repeated ID [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28) | source_ids must be unique |  | [BR-GEN-2076](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E8 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E11 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E12 | Rejected with "Evidence page size must be between 1 and 100" when the evidence limit is below 1 or above 100 [stories/_read.py:268-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L268-L269) | Evidence page size must be between 1 and 100 |  | [BR-AUT-112](fn-rules--cap-5fb87755) |
| E13 | Rejected with "Owner scope has no share grants" when the caller's role is owner [workspaces/public.py:679-680](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L679-L680) | Owner scope has no share grants |  | [BR-GEN-3458](fn-rules--cap-gen) |
| E14 | Rejected with "invariant violated: story row must not be None" when no matching story record is found for the requested story [stories/_read.py:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L340-L340) | invariant violated: story row must not be None |  | [BR-AUT-177](fn-rules--cap-5fb87755) |
| E15 | Rejected with "Story not found" when the story is not found [news/routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L164-L165) | Story not found |  | [BR-AUT-185](fn-rules--cap-5fb87755) |
| E16 | Rejected with "A PublicationFence is required" when the publication fence is not a valid publication fence object [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25) | A PublicationFence is required |  | [BR-OTH-169](fn-rules--cap-d0941e68) |
| E17 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |

- Internal checks: BR-AUT-145, BR-AUT-62 [stories/_cursors.py:122-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L122-L145) [stories/_cursors.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L147-L148)

#### Business Rules

[BR-AUT-112](fn-rules--cap-5fb87755), [BR-AUT-13](fn-rules--cap-5fb87755), [BR-AUT-145](fn-rules--cap-5fb87755), [BR-AUT-177](fn-rules--cap-5fb87755), [BR-AUT-185](fn-rules--cap-5fb87755), [BR-AUT-62](fn-rules--cap-5fb87755), [BR-AUT-67](fn-rules--cap-5fb87755), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-2076](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3458](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3894](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-WOR-01](fn-rules--cap-eeecd959) [stories/_read.py:268-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L268-L269) [stories/_read.py:268-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L268-L268)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142)



### UC-AUT-11: View workspace trends for an observer

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-11 | The system checks that the request does not break this rule: A valid workspace and positive revisions are required. | User with workspace observer read access | GET /api/v1/trends | inferred [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: View workspace trends for an observer
  s1->>s1: validates the request
  s1->>s1: checks actor user id
  s1->>s1: checks workspace owner user id
  s1-->>a1: result
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 6 more exceptions: see table
```

[news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)

#### Preconditions

- Requires workspace observer read. [news/routes.py:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L175-L175)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/trends. [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)
2. The system checks that the source IDs in the request are unique. [news/schemas.py:137-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L137-L137) [news/schemas.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L143-L144)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E10 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172)



### UC-AUT-21: List accessible workspaces

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-21 | Signed-in user calls GET /api/v1/workspaces. | Signed-in user | GET /api/v1/workspaces | inferred [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |

#### Preconditions

- Requires account. [workspaces/routes.py:188-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L188-L188)

#### Main Flow

1. The signed-in user requests the list of workspaces available to them. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUT-18: Update an event

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-18 | The system checks that the request does not break this rule: Event not found. | User with workspace write access | PATCH /api/v1/events/{event_id} | confirmed [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Update an event
  s1->>s1: validates the request
  s1->>s1: checks result
  s1-->>a1: result
  break rejected
  s1-->>a1: Event not found
  end
```

[timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)

#### Preconditions

- Requires workspace write. [timeline/routes.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L167-L167)

#### Main Flow

1. A user with workspace write access submits corrections to an event, identified by its event ID. [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)
2. The system validates the correction: the occurrence timezone must be a valid IANA zone, participant entity and role pairs must be unique, the reason cannot be blank, and the score must be finite and between 0 and 1. [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335) [timeline/schemas.py:347-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L347-L353)
3. The system looks up the event and rejects the request as not found when no event result is returned. [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Event not found" when no event is found for the requested event ID [timeline/routes.py:184-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L184-L185) | Event not found |  | [BR-AUT-157](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-03](fn-rules--cap-5fb87755), [BR-AUT-157](fn-rules--cap-5fb87755), [BR-AUT-20](fn-rules--cap-5fb87755), [BR-AUT-30](fn-rules--cap-5fb87755), [BR-AUT-34](fn-rules--cap-5fb87755), [BR-AUT-36](fn-rules--cap-5fb87755), [BR-GEN-387](fn-rules--cap-gen) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163)



### UC-AUT-04: Create a manual timeline event

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-04 | Record a manually entered event in the timeline after its type, title, scores, and occurrence timezone pass validation. | User with workspace write access | POST /api/v1/events | confirmed [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Create a manual timeline event
  s1->>s1: validates the request
  s1->>s1: checks score
  s1->>s1: checks value
  s1-->>a1: result
  break rejected
  s1-->>a1: score must be finite and between 0 and 1
  end
  break rejected
  s1-->>a1: score must be a JSON number
  end
  break rejected
  s1-->>a1: text cannot be blank
  end
  break invalid occurrencetimezone
  s1-->>a1: occurrence_timezone must be a valid IAN…
  end
  Note over s1: 1 more exceptions: see table
```

[timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)

#### Preconditions

- Requires workspace write. [timeline/routes.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L143-L143)

#### Main Flow

1. User with workspace write access submits a request to create a manual timeline event. [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)
2. The system checks the submitted values against the validation rules: the ID must match the required format, the occurrence timezone must be at most 64 characters long, the type must be at least 1 character long, the occurrence timezone must be a valid IANA zone, the source type must match the registered provider, and the type filter cannot be blank. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155)
3. The system checks that the request does not break this rule: score must be finite and between 0 and 1. [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181)
4. The system checks that the request does not break this rule: score must be a JSON number. [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178)
5. The system checks that the request does not break this rule: text cannot be blank. [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168)
6. The system accepts the valid request and stores the new event in the timeline. [timeline/schemas.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L155-L155) [timeline/schemas.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L143-L143)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "score must be finite and between 0 and 1" when the score is not a finite number or lies outside the range 0 to 1 [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181) | score must be finite and between 0 and 1 |  | [BR-AUT-127](fn-rules--cap-5fb87755) |
| E2 | Rejected with "score must be a JSON number" when the score is a boolean or is not a JSON number [timeline/schemas.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L177-L178) | score must be a JSON number |  | [BR-AUT-88](fn-rules--cap-5fb87755) |
| E3 | Rejected with "text cannot be blank" when the normalized text becomes empty even though a value was provided [timeline/schemas.py:167-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L167-L168) | text cannot be blank |  | [BR-AUT-156](fn-rules--cap-5fb87755) |
| E4 | If Event proposal occurrence timezone is invalid, the system shows "occurrence_timezone must be a valid IANA zone". [timeline/extraction.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L105-L105) [timeline/schemas.py:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L328-L335) | occurrence_timezone must be a valid IANA zone |  | [BR-AUT-30](fn-rules--cap-5fb87755) |
| E5 | If Data Source type is invalid, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) | Source type does not match the registered provider |  | [BR-DAS2-06](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-AUT-127](fn-rules--cap-5fb87755), [BR-AUT-156](fn-rules--cap-5fb87755), [BR-AUT-30](fn-rules--cap-5fb87755), [BR-AUT-31](fn-rules--cap-5fb87755), [BR-AUT-47](fn-rules--cap-5fb87755), [BR-AUT-88](fn-rules--cap-5fb87755), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [timeline/schemas.py:180-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L180-L181) [timeline/extraction.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L77-L78)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140)



### UC-AUT-01: Grant workspace share

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-01 | The system creates WorkspaceShare. | Signed-in user | Signed-in user starts "Grant workspace share" on Shared briefs | inferred [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |

- Side effects (conditional): WorkspaceShare [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

> Note: flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Shared briefs
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data WorkspaceShare
  a1->>u1: Grant workspace share
  u1->>s1: Grant workspace share
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>d2: creates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Actor must be included in the initial a…
  end
  break rejected
  s1-->>u1: Authentication required
  end
  break rejected
  s1-->>u1: CSRF token is invalid
  end
  Note over s1: 14 more exceptions: see table
```

[dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

#### Main Flow

1. A signed-in user starts granting a workspace share from the Shared briefs screen. [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The app sends the share request to the server. [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238)
5. The system reads Login session, Account owner. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
6. The system creates the workspace share record. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)
7. The system checks whether the server reported that the brief evidence is not shared and, if so, rejects the request. [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Actor must be included in the initial account lock set" when the acting user is set and is not among the account IDs locked for the request [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) | Actor must be included in the initial account lock set |  | [BR-GEN-960](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from actor_user_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) | Authentication required |  | [BR-GEN-1069](fn-rules--cap-gen) |
| E4 | Rejected with "CSRF token is invalid" when a CSRF token is supplied and does not match the session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) | CSRF token is invalid |  | [BR-GEN-1308](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Authentication required" when the actor is missing [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace not found" when the actor is missing [workspaces/access.py:116-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L116-L117) | Workspace not found |  | [BR-GEN-950](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace owner required" when the actor's role is not owner, or the workspace owner is not the actor, or the actor's owner is not the actor [workspaces/access.py:118-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L118-L123) | Workspace owner required |  | [BR-GEN-951](fn-rules--cap-gen) |
| E12 | Rejected with "Member not found" when the target user is missing, is the acting user themselves, or does not hold the member role [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126) | Member not found |  | [BR-GEN-3736](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace revision is required" when no expected workspace revision is supplied [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) | Workspace revision is required |  | [BR-GEN-1567](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace revision changed" when the expected workspace revision differs from the actual workspace revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) | Workspace revision changed |  | [BR-GEN-1566](fn-rules--cap-gen) |
| E15 | Rejected with "Resource not found" when the resource projection is None, the projection is not available, or projection.workspace_id differs from scope.workspace_id [workspaces/public.py:843-848](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L843-L848) | Resource not found |  | [BR-AUT-147](fn-rules--cap-5fb87755) |
| E16 | Rejected when the resource revision differs from the revision in the payload (code resource_revision_changed) [workspaces/public.py:965-966](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L965-L966) | http exception |  | [BR-AUT-148](fn-rules--cap-5fb87755) |
| E17 | Rejected when the share request returns a 409 conflict stating that the brief evidence is not shared [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45) | evidence not shared error |  | [BR-AUT-74](fn-rules--cap-5fb87755) |
| E18 | Rejected with "Resource not found" when the document lock is not obtained for the requested resource (only when `kind == "document"`) [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825) | Resource not found |  | [BR-AUT-64](fn-rules--cap-5fb87755) |


#### Postconditions

- The system creates the workspace share record. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)

#### Business Rules

[BR-AUT-14](fn-rules--cap-5fb87755), [BR-AUT-147](fn-rules--cap-5fb87755), [BR-AUT-148](fn-rules--cap-5fb87755), [BR-AUT-39](fn-rules--cap-5fb87755), [BR-AUT-64](fn-rules--cap-5fb87755), [BR-AUT-74](fn-rules--cap-5fb87755), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1069](fn-rules--cap-gen), [BR-GEN-1308](fn-rules--cap-gen), [BR-GEN-1566](fn-rules--cap-gen), [BR-GEN-1567](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3736](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-950](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-GEN-960](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) [workspaces/public.py:843-848](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L843-L848)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

#### Open Questions

- flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUT-05: Remove tracked topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-05 | Let a user remove a tracked topic from the workspace, rejecting the removal if the workspace has changed or the server reports a failure. | User with account write and workspace write access | User with account write and workspace write access chooses "Remove topic" on Remove tracked topic? | inferred [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Remove tracked topic?
  participant s1 as System
  a1->>u1: Remove topic
  u1->>s1: Remove tracked topic
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1232-1232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1232-L1232) [news/topics.py:1233-1233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1233-L1233)

#### Main Flow

1. The user with account write and workspace write access chooses Remove topic on the screen asking Remove tracked topic? [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the request when the server reply does not indicate success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-AUT-16](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:1229-1229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1229-L1229) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)



### UC-AUT-14: Edit tracked news topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-14 | The system validates the request. | User with account write and workspace write access | User with account write and workspace write access chooses "Edit" on Remove tracked topic? | inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Remove tracked topic?
  participant s1 as System
  a1->>u1: Edit
  u1->>s1: Edit tracked news topic
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks value
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Keywords cannot be null use an empty li…
  end
  break rejected
  s1-->>u1: Topic name cannot be null
  end
  break rejected
  s1-->>u1: At least one topic field must be updated
  end
  Note over s1: 1 more exceptions: see table
```

[news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. The User with account write and workspace write access chooses Edit on the Remove tracked topic? screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the edit request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks the keywords value and rejects it with the message "Keywords cannot be null; use an empty list to clear them" if it is null. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks the topic name and rejects it with the message "Topic name cannot be null" if it is null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that at least one topic field is being updated and rejects a revision-only change with the message "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system validates the request. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Keywords cannot be null; use an empty list to clear them" when the keyword list is null [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235) | Keywords cannot be null; use an empty list to clear them |  | [BR-AUT-184](fn-rules--cap-5fb87755) |
| E3 | Rejected with "Topic name cannot be null" when the topic name is null [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221) | Topic name cannot be null |  | [BR-AUT-186](fn-rules--cap-5fb87755) |
| E4 | Rejected with "At least one topic field must be updated" when the update changes no topic field other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213) | At least one topic field must be updated |  | [BR-AUT-174](fn-rules--cap-5fb87755) |
| E5 | Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the entity identifier list is null [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243) | Entity IDs cannot be null; use an empty list to clear them |  | [BR-AUT-183](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-07](fn-rules--cap-5fb87755), [BR-AUT-09](fn-rules--cap-5fb87755), [BR-AUT-17](fn-rules--cap-5fb87755), [BR-AUT-174](fn-rules--cap-5fb87755), [BR-AUT-183](fn-rules--cap-5fb87755), [BR-AUT-184](fn-rules--cap-5fb87755), [BR-AUT-186](fn-rules--cap-5fb87755), [BR-AUT-23](fn-rules--cap-5fb87755), [BR-AUT-25](fn-rules--cap-5fb87755), [BR-AUT-28](fn-rules--cap-5fb87755), [BR-AUT-48](fn-rules--cap-5fb87755), [BR-AUT-50](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-15: Save identity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-15 | The system validates the request. | User with account write and workspace write access | User with account write and workspace write access chooses "Save identity" on Confirm alias removal | inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Confirm alias removal
  participant s1 as System
  a1->>u1: Save identity
  u1->>s1: Save identity
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks value
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Keywords cannot be null use an empty li…
  end
  break rejected
  s1-->>u1: Topic name cannot be null
  end
  break rejected
  s1-->>u1: At least one topic field must be updated
  end
  Note over s1: 1 more exceptions: see table
```

[news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. The user with account write and workspace write access saves the identity from the Confirm alias removal screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the incoming save request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system rejects a keyword value that is null with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system rejects a topic name that is null with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that the request does not break this rule: At least one topic field must be updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system processes the save request. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Keywords cannot be null; use an empty list to clear them" when the keyword list is null [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235) | Keywords cannot be null; use an empty list to clear them |  | [BR-AUT-184](fn-rules--cap-5fb87755) |
| E3 | Rejected with "Topic name cannot be null" when the topic name is null [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221) | Topic name cannot be null |  | [BR-AUT-186](fn-rules--cap-5fb87755) |
| E4 | Rejected with "At least one topic field must be updated" when the update changes no topic field other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213) | At least one topic field must be updated |  | [BR-AUT-174](fn-rules--cap-5fb87755) |
| E5 | Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the entity identifier list is null [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243) | Entity IDs cannot be null; use an empty list to clear them |  | [BR-AUT-183](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-07](fn-rules--cap-5fb87755), [BR-AUT-09](fn-rules--cap-5fb87755), [BR-AUT-17](fn-rules--cap-5fb87755), [BR-AUT-174](fn-rules--cap-5fb87755), [BR-AUT-183](fn-rules--cap-5fb87755), [BR-AUT-184](fn-rules--cap-5fb87755), [BR-AUT-186](fn-rules--cap-5fb87755), [BR-AUT-23](fn-rules--cap-5fb87755), [BR-AUT-25](fn-rules--cap-5fb87755), [BR-AUT-28](fn-rules--cap-5fb87755), [BR-AUT-48](fn-rules--cap-5fb87755), [BR-AUT-50](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-16: Update onboarding topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-16 | The system validates the request. | User with account write and workspace write access | User with account write and workspace write access starts "Update onboarding topic" on Onboarding topics | inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Onboarding topics
  participant s1 as System
  a1->>u1: Update onboarding topic
  u1->>s1: Update onboarding topic
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks value
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Keywords cannot be null use an empty li…
  end
  break rejected
  s1-->>u1: Topic name cannot be null
  end
  break rejected
  s1-->>u1: At least one topic field must be updated
  end
  Note over s1: 1 more exceptions: see table
```

[news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1204-1204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1204-L1204) [news/topics.py:1205-1205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1205-L1205)

#### Main Flow

1. A user with account write and workspace write access starts the toggle on the Onboarding topics screen to update a topic. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks the update request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system rejects the request if the keywords value is null, with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system rejects the request if the topic name value is null, with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system rejects the request if it does not change at least one topic field, with the message "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system checks the update request. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Keywords cannot be null; use an empty list to clear them" when the keyword list is null [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235) | Keywords cannot be null; use an empty list to clear them |  | [BR-AUT-184](fn-rules--cap-5fb87755) |
| E3 | Rejected with "Topic name cannot be null" when the topic name is null [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221) | Topic name cannot be null |  | [BR-AUT-186](fn-rules--cap-5fb87755) |
| E4 | Rejected with "At least one topic field must be updated" when the update changes no topic field other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213) | At least one topic field must be updated |  | [BR-AUT-174](fn-rules--cap-5fb87755) |
| E5 | Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the entity identifier list is null [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243) | Entity IDs cannot be null; use an empty list to clear them |  | [BR-AUT-183](fn-rules--cap-5fb87755) |


#### Business Rules

[BR-AUT-07](fn-rules--cap-5fb87755), [BR-AUT-09](fn-rules--cap-5fb87755), [BR-AUT-17](fn-rules--cap-5fb87755), [BR-AUT-174](fn-rules--cap-5fb87755), [BR-AUT-183](fn-rules--cap-5fb87755), [BR-AUT-184](fn-rules--cap-5fb87755), [BR-AUT-186](fn-rules--cap-5fb87755), [BR-AUT-23](fn-rules--cap-5fb87755), [BR-AUT-25](fn-rules--cap-5fb87755), [BR-AUT-28](fn-rules--cap-5fb87755), [BR-AUT-48](fn-rules--cap-5fb87755), [BR-AUT-50](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-AUT-02: Add topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-02 | The system validates the request. | User with account write and workspace write access | User with account write and workspace write access chooses "Add topic" on Remove tracked topic? | inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Remove tracked topic?
  participant s1 as System
  a1->>u1: Add topic
  u1->>s1: Add topic
  s1->>s1: validates the request
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1157-1157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1157-L1157) [news/topics.py:1158-1158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1158-L1158)

#### Main Flow

1. The User with account write and workspace write access chooses Add topic on the Remove tracked topic? screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system checks the topic creation request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was unsuccessful and, if so, rejects the request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system validates the request. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-AUT-06](fn-rules--cap-5fb87755), [BR-AUT-08](fn-rules--cap-5fb87755), [BR-AUT-10](fn-rules--cap-5fb87755), [BR-AUT-21](fn-rules--cap-5fb87755), [BR-AUT-22](fn-rules--cap-5fb87755), [BR-AUT-24](fn-rules--cap-5fb87755), [BR-AUT-27](fn-rules--cap-5fb87755), [BR-AUT-48](fn-rules--cap-5fb87755), [BR-AUT-49](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-AUT-03: Add confirmed alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-03 | Ensure a confirmed alias is added only while the workspace context is current and the request succeeds. | User with account write and workspace write access | User with account write and workspace write access chooses "Add confirmed alias" on Confirm alias removal | inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Confirm alias removal
  participant s1 as System
  a1->>u1: Add confirmed alias
  u1->>s1: Add confirmed alias
  s1->>s1: validates the request
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/topics.py:1157-1157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1157-L1157) [news/topics.py:1158-1158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1158-L1158)

#### Main Flow

1. A user with account write and workspace write access chooses Add confirmed alias on the Confirm alias removal screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system checks the submitted alias request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system checks the request against its stated input bounds. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-AUT-06](fn-rules--cap-5fb87755), [BR-AUT-08](fn-rules--cap-5fb87755), [BR-AUT-10](fn-rules--cap-5fb87755), [BR-AUT-21](fn-rules--cap-5fb87755), [BR-AUT-22](fn-rules--cap-5fb87755), [BR-AUT-24](fn-rules--cap-5fb87755), [BR-AUT-27](fn-rules--cap-5fb87755), [BR-AUT-48](fn-rules--cap-5fb87755), [BR-AUT-49](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-AUT-13: Update document content

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-13 | The system updates Document. | User with workspace write access | User with workspace write access chooses "Save content" on Document detail | inferred [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |

> Note: +7 more in the rule catalogue [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Document detail
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data Document
  a1->>u1: Save content
  u1->>s1: Update document content
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>d2: updates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Preconditions

- Requires workspace write. [documents/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L579-L579)

#### Main Flow

1. The user with workspace write access chooses Save content on the Document detail screen. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system requires a valid session digest before the save continues. [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714) [documents/schemas.py:707-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L707-L707)
5. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
6. The system updates the Document with the saved content. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)
7. The system checks that the Document exists and rejects the save if it is not found. [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [documents/routes.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L64-L65) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E15 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E16 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E17 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E23 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the acting user's membership role is neither owner nor member, its revision is not positive, or its owner link is inconsistent with that role [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) | Workspace not found |  | [BR-GEN-957](fn-rules--cap-gen) |


#### Postconditions

- The system updates the Document with the saved content. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)

#### Business Rules

[BR-AUT-05](fn-rules--cap-5fb87755), [BR-AUT-18](fn-rules--cap-5fb87755), [BR-AUT-72](fn-rules--cap-5fb87755), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [chat/schemas.py:637-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L637-L638) [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Open Questions

- +7 more in the rule catalogue [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)



### UC-AUT-22: get topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-22 | not stated | User with owner workspace read access | User with owner workspace read access starts "get topic" on the screen | inferred [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |

```mermaid
sequenceDiagram
  participant a1 as User with owner workspace read access
  participant s1 as System
  a1->>s1: get topic
  s1->>s1: validates the request
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
```

[news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)

#### Preconditions

- Requires account, owner workspace read. [news/topics.py:1181-1181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1181-L1181) [news/topics.py:1182-1182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1182-L1182)

#### Main Flow

1. User with owner workspace read access starts "get topic" on the screen. [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
2. The system validates the request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-AUT-48](fn-rules--cap-5fb87755), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)



## Screens

| Screen | Route |
|---|---|
| Chat document preview [chat/chat-document-preview.tsx:69-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-document-preview.tsx#L69-L96) | — |
| Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326) | — |
| Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) | — |
| Shared briefs [dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108) | — |
| Live map config [dashboard/live-map-config.tsx:365-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L365-L413) | — |

### Remove tracked topic?

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Remove tracked topic?</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Tracked topics</div><div style="font-size:12px;opacity:.7">Up to 50 comma-separated keywords; each may contain up to 100 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Keywords</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Importance</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Add topic</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more topics</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Remove topic</span></div></div></div>

[news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326) [news/topic-settings.tsx:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L211-L218)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Name | text | — | — |
| Description | text | — | — |
| Keywords | text | — | — |
| Importance | number | — | — |
| Add topic | button (primary) | `!isPending` | UC-AUT-02 |
| Edit | button | — | UC-AUT-14 |
| Delete | button | — | — |
| Load more topics | button | — | — |
| Cancel | button | — | — |
| Remove topic | button | — | UC-AUT-05 |

### Document detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Document detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Details</div><div style="font-weight:700;margin:4px 0">Version history</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Content</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Chat message exceeds the export content bound</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Metadata (JSON object)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Metadata (JSON object) must pass its custom check</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete document</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Inspect original file and provenance</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save content</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Use latest version number</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save details</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="font-size:11px;opacity:.7">+1 more</span></div></div></div>

[knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) [knowledge/document-detail.tsx:226-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L226-L232)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Content | textarea | BR-AUT-05 | — |
| Title * | text | BR-AUTH-19 | — |
| Metadata (JSON object) | textarea | BR-GEN-387 | — |
| Delete document | button (primary) | — | UC-AUTH-18 |
| Inspect original file and provenance | button | — | — |
| Save content | button | `!saveContent.isPending` | UC-AUT-13 |
| Use latest version number | button | — | — |
| Save details | button | `saveMetadata.isPending` | — |
| Retry | button | — | — |
| Load more versions | button | `versions.isFetchingNextPage` | — |

### Live map config

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Live map config</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Provider credentials</div><div style="font-size:12px;opacity:.7">Review each provider terms and select only those you accept before fetching its data.</div><div style="font-size:12px;opacity:.7">Keys are write-only. Leave a field blank to keep the saved key.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">OpenWeather key</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">NASA FIRMS key</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Credential is invalid</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">SEC contact email</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save provider settings</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Withdraw {provider} consent</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Accept selected terms</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[dashboard/live-map-config.tsx:365-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L365-L413) [dashboard/live-map-config.tsx:305-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L305-L313)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| OpenWeather key | text | — | — |
| NASA FIRMS key | text | BR-AUT-19 | — |
| SEC contact email | text | — | — |
| Save provider settings | button (primary) | — | [UC-AUT-19](fn-uc--UC-AUT-19) |
| Withdraw {provider} consent | button | `!workspace.isOwner \|\| revokeTerms.isPending \|\| acceptTerms.isPending \|\| save.isPending` | — |
| Accept selected terms | button | `!workspace.isOwner \|\| acceptTerms.isPending \|\| revokeTerms.isPending \|\| save.isPending \|\| termsSelected.length === 0` | — |
| Retry | button | — | — |

### Shared briefs

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Shared briefs</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Briefs shared with you</div></div></div>

[dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|

## Data

```mermaid
erDiagram
  e1["AgentBrowserGrant"] {
    UUID source_id
    int owner_id
    int source_generation
    int connector_revision
    int grant_revision
    str scope_hash
    str origin
    str path_prefix
  }
  e2["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e3["Document"] {
    UUID workspace_id
    UUID id
    UUID source_id
    str external_id
    str title
    str content_type
    str mime_type
    str extraction_status "state"
  }
  e4["LiveMapCredential"] {
    uuid workspace_id
    int owner_id
    int revision
    str encrypted_payload
  }
  e5["LiveMapTerms"] {
    uuid workspace_id
    str provider_id
    int owner_id
    str version
    str declared_use
    datetime acknowledged_at
    str review_state "state"
    int reviewer_user_id
  }
  e6["NewsObservation"] {
    UUID workspace_id
    UUID id
    UUID story_id
    UUID document_id
    UUID document_version_id
    UUID chunk_id
    UUID source_id
    int source_generation
  }
  e7["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e7 : "owner"
  %% {
  e2 }o--|| e7 : "owner"
  %% {
  e4 }o--|| e7 : "owner"
  %% {
  e5 }o--|| e7 : "owner"
  %% {
  e6 }o--|| e3 : "document"
  %% {
```

[connectors/models.py:139-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L139-L169) [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)

## Rules

The business rules of this feature are listed in [Business Rules: Timeline event management](fn-rules--cap-5fb87755): 196 validation, 8 state, 5 calculation, 7 integrity [timeline/extraction.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/extraction.py#L27-L27) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-5fb87755 describe?  | open |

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
