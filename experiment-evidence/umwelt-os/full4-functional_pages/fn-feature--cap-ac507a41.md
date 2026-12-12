# Manage dashboards, daily briefs and data sources

## What It Is For

It covers dashboards, daily briefs, and the data sources that feed them. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) - Users can generate a new daily brief on request, summarizing the knowledge held in their workspace. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

```mermaid
flowchart LR
  u1["Read a shared brief in a workspace"]
  a1("User with workspace observer read access")
  u2["Review live map terms"]
  a2("User with owner access")
  u3["Generate daily brief"]
  a3("User not determined")
  u4["Apply dashboard preset"]
  u5["Apply bulk gadget step"]
  u6["Add Gmail source"]
  u7["Preview bulk gadget step"]
  a4("User with workspace write access")
  u8["Add Gmail source"]
  u9["Connect an API to a workspace source li…"]
  u10["Continue source setup from the provider…"]
  u11["Add source to workspace"]
  u12["Add Gmail source"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a3 --> u4
  a3 --> u5
  a3 --> u6
  a4 --> u7
  a4 --> u8
  a4 --> u9
  a4 --> u10
  a4 --> u11
  a4 --> u12
```

[dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)

> 5 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-DAS2-12 | Read a shared brief in a workspace | The system validates the request. | GET /api/v1/briefs/{brief_id} | below [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) |
| UC-DAS2-09 | Review live map terms | The system checks the entered data (Terms version must match the required format). | GET /api/v1/live-map/terms-review | below [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| UC-DAS2-08 | Generate daily brief | Give the user a newly generated brief of their workspace knowledge on request. | POST /api/v1/briefs/generate | below [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) |
| UC-DAS2-01 | Apply dashboard preset | The system validates the request. | User (not determined) chooses "Apply preset" on Preset picker | below [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-02 | Apply bulk gadget step | The system validates the request. | User (not determined) chooses "Apply" on Bulk gadget step | below [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-03 | Add Gmail source | The system validates the request. | User (not determined) chooses "Add Gmail source" on Starter pack wizard | below [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |
| UC-DAS2-10 | Preview bulk gadget step | The system validates the request. | User with workspace write access chooses "Preview" on Bulk gadget step | below [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-11 | Add Gmail source | The system validates the request. | User with workspace write access chooses "Add Gmail source" on Starter pack wizard | below [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |
| UC-DAS2-04 | Connect an API to a workspace source list |  | User with workspace write access chooses "Connect an API" on Source list | below [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-05 | Continue source setup from the provider step |  | User with workspace write access chooses "Continue" on Provider step | below [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-06 | Add source to workspace |  | User with workspace write access chooses "Add source" on Datasource picker | below [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-07 | Add Gmail source | Register a Gmail mailbox as a workspace data source so that its data can be collected. | User with workspace write access chooses "Add Gmail source" on Starter pack wizard | below [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |
| UC-DAS2-13 | get brief slot owner |  | User with workspace observer read access starts "get brief slot owner" on Brief gadget | below [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) |
| UC-DAS2-16 | View/Search Run history |  | User with owner access chooses "Run history" on Run history | below [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) |
| UC-DAS2-15 | list dashboard presets |  | User (not determined) starts "list dashboard presets" on Preset picker | below [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) |
| UC-DAS2-17 | load |  | User (not determined) starts "load" on the screen | below [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) |
| UC-DAS2-14 | Run history |  | User with workspace observer read access chooses "Run history" on Disconnect dialog | below [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) |

### UC-DAS2-12: Read a shared brief in a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-12 | The system validates the request. | User with workspace observer read access | GET /api/v1/briefs/{brief_id} | inferred [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Read a shared brief in a workspace
  s1->>s1: validates the request
  s1->>s1: checks item
  s1->>s1: checks user id
  s1-->>a1: result
  break rejected
  s1-->>a1: Brief not found
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 3 more exceptions: see table
```

[dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:947-947](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L947-L947)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/briefs/{brief_id}. [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)
2. The system checks that the due instant matches the required format and rejects it with dueInstantOffsetRequired if it does not. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
3. The system checks that the request does not break this rule: Brief not found. [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958)
4. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system requires a session digest on the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Brief not found" when no brief can be read for the requested brief ID [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958) | Brief not found |  | [BR-DAS2-11](fn-rules--cap-ac507a41) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "A PublicationFence is required" when the publication fence is not a valid publication fence object [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25) | A PublicationFence is required |  | [BR-OTH-169](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E7 | If Due instant (ISO 8601 with Z or offset) is invalid, the system shows "dueInstantOffsetRequired". [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) | dueInstantOffsetRequired |  | [BR-GOA-13](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-DAS2-11](fn-rules--cap-ac507a41), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-WOR-01](fn-rules--cap-eeecd959) [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944)



### UC-DAS2-09: Review live map terms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-09 | The system checks the entered data (Terms version must match the required format). | User with owner access | GET /api/v1/live-map/terms-review | confirmed [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |

```mermaid
sequenceDiagram
  participant a1 as User with owner access
  participant s1 as System
  a1->>s1: Review live map terms
  s1->>s1: validates the request
  s1-->>a1: result
```

[dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)

#### Preconditions

- Requires owner. [dashboard/live_config_routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L131-L131)

#### Main Flow

1. User with owner access calls GET /api/v1/live-map/terms-review. [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)
2. The system checks that the terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

[BR-AUT-209](fn-rules--cap-5fb87755), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130)



### UC-DAS2-08: Generate daily brief

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-08 | Give the user a newly generated brief of their workspace knowledge on request. | User (not determined) | POST /api/v1/briefs/generate | confirmed [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) |

#### Main Flow

1. A user submits a request to generate a brief. [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS2-01: Apply dashboard preset

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-01 | The system validates the request. | User (not determined) | User (not determined) chooses "Apply preset" on Preset picker | inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Preset picker
  participant s1 as System
  a1->>u1: Apply preset
  u1->>s1: Apply dashboard preset
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: replace mode requires target, expected_…
  end
  break rejected
  s1-->>u1: append mode requires target and expecte…
  end
  break rejected
  s1-->>u1: create mode cannot include replacement…
  end
```

[dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. The user chooses Apply preset on the Preset picker screen. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system checks that append mode includes a target dashboard and an expected revision and does not include replace confirmation, and rejects the request otherwise. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system checks that the request does not break this rule: create mode cannot include replacement fields. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system checks that the request does not break this rule: replace mode requires target, expected_revision, and replace_confirmed. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system submits the preset apply request for processing. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the mode is replace and the target dashboard or expected revision is missing, or the replace confirmation is not given [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478) | replace mode requires target, expected_revision, and replace_confirmed |  | [BR-DAS2-18](fn-rules--cap-ac507a41) |
| E3 | Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the mode is append and the target dashboard or expected revision is missing, or the replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470) | append mode requires target and expected_revision, without replace_confirmed |  | [BR-DAS2-19](fn-rules--cap-ac507a41) |
| E4 | Rejected with "create mode cannot include replacement fields" when the mode is create and a target dashboard, expected revision, or replace confirmation is given (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461) | create mode cannot include replacement fields |  | [BR-DAS2-20](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-04](fn-rules--cap-ac507a41), [BR-DAS2-18](fn-rules--cap-ac507a41), [BR-DAS2-19](fn-rules--cap-ac507a41), [BR-DAS2-20](fn-rules--cap-ac507a41), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-02: Apply bulk gadget step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-02 | The system validates the request. | User (not determined) | User (not determined) chooses "Apply" on Bulk gadget step | inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Bulk gadget step
  participant s1 as System
  a1->>u1: Apply
  u1->>s1: Apply bulk gadget step
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: replace mode requires target, expected_…
  end
  break rejected
  s1-->>u1: append mode requires target and expecte…
  end
  break rejected
  s1-->>u1: create mode cannot include replacement…
  end
```

[dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. The user chooses Apply on the bulk gadget step. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. For append mode, the system checks that a target dashboard and an expected revision are given and that replace confirmation is not given, and it rejects the request otherwise. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. For create mode, the system checks that no target dashboard, expected revision, or replace confirmation is included, and it rejects the request otherwise. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. For replace mode, the system checks that a target dashboard, an expected revision, and replace confirmation are all given, and it rejects the request otherwise. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system validates the request. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the mode is replace and the target dashboard or expected revision is missing, or the replace confirmation is not given [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478) | replace mode requires target, expected_revision, and replace_confirmed |  | [BR-DAS2-18](fn-rules--cap-ac507a41) |
| E3 | Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the mode is append and the target dashboard or expected revision is missing, or the replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470) | append mode requires target and expected_revision, without replace_confirmed |  | [BR-DAS2-19](fn-rules--cap-ac507a41) |
| E4 | Rejected with "create mode cannot include replacement fields" when the mode is create and a target dashboard, expected revision, or replace confirmation is given (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461) | create mode cannot include replacement fields |  | [BR-DAS2-20](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-04](fn-rules--cap-ac507a41), [BR-DAS2-18](fn-rules--cap-ac507a41), [BR-DAS2-19](fn-rules--cap-ac507a41), [BR-DAS2-20](fn-rules--cap-ac507a41), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-03: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-03 | The system validates the request. | User (not determined) | User (not determined) chooses "Add Gmail source" on Starter pack wizard | inferred [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Starter pack wizard
  participant s1 as System
  a1->>u1: Add Gmail source
  u1->>s1: Add Gmail source
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1->>s1: checks self target dashboard id, self e…
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: replace mode requires target, expected_…
  end
  break rejected
  s1-->>u1: append mode requires target and expecte…
  end
  break rejected
  s1-->>u1: create mode cannot include replacement…
  end
```

[dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)

#### Main Flow

1. The user (not determined) chooses to add the Gmail source in the starter pack wizard. [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)
2. The system rejects an append request if the target dashboard or expected revision is missing, or if replacement is confirmed. [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470)
3. The system rejects a create request that includes a target dashboard, an expected revision, or a replacement confirmation. [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461)
4. The system rejects a replace request if the target dashboard, expected revision, or replacement confirmation is missing. [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)
5. The system checks the apply request, which defaults to create mode and requires an explicit target and current revision for replace and append. [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the mode is replace and the target dashboard or expected revision is missing, or the replace confirmation is not given [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478) | replace mode requires target, expected_revision, and replace_confirmed |  | [BR-DAS2-18](fn-rules--cap-ac507a41) |
| E3 | Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the mode is append and the target dashboard or expected revision is missing, or the replace confirmation is given (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470) | append mode requires target and expected_revision, without replace_confirmed |  | [BR-DAS2-19](fn-rules--cap-ac507a41) |
| E4 | Rejected with "create mode cannot include replacement fields" when the mode is create and a target dashboard, expected revision, or replace confirmation is given (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461) | create mode cannot include replacement fields |  | [BR-DAS2-20](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-04](fn-rules--cap-ac507a41), [BR-DAS2-18](fn-rules--cap-ac507a41), [BR-DAS2-19](fn-rules--cap-ac507a41), [BR-DAS2-20](fn-rules--cap-ac507a41), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634)



### UC-DAS2-10: Preview bulk gadget step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-10 | The system validates the request. | User with workspace write access | User with workspace write access chooses "Preview" on Bulk gadget step | inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Bulk gadget step
  participant s1 as System
  a1->>u1: Preview
  u1->>s1: Preview bulk gadget step
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks slot sources
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: slot slot_id must contain distinct sour…
  end
```

[dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. The User with workspace write access chooses Preview on the Bulk gadget step. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that each slot's source IDs contain no repeats and rejects the request if any slot lists the same source ID more than once. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system validates the request. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "slot {slot_id} must contain distinct source IDs" when a slot's source identifiers or the auto source identifiers contain repeated entries [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433) | slot {slot_id} must contain distinct source IDs |  | [BR-DAS2-12](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-01](fn-rules--cap-ac507a41), [BR-DAS2-12](fn-rules--cap-ac507a41), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-11: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-11 | The system validates the request. | User with workspace write access | User with workspace write access chooses "Add Gmail source" on Starter pack wizard | inferred [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Starter pack wizard
  participant s1 as System
  a1->>u1: Add Gmail source
  u1->>s1: Add Gmail source
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks slot sources
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: slot slot_id must contain distinct sour…
  end
```

[dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L677-L677)

#### Main Flow

1. The user with workspace write access chooses Add Gmail source in the Starter pack wizard. [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that each slot's source IDs are distinct and rejects the request if any slot contains repeated source IDs. [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)
5. The system submits the add-source request. [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "slot {slot_id} must contain distinct source IDs" when a slot's source identifiers or the auto source identifiers contain repeated entries [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433) | slot {slot_id} must contain distinct source IDs |  | [BR-DAS2-12](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-01](fn-rules--cap-ac507a41), [BR-DAS2-12](fn-rules--cap-ac507a41), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613)



### UC-DAS2-04: Connect an API to a workspace source list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-04 | The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. | User with workspace write access | User with workspace write access chooses "Connect an API" on Source list | inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Source list
  participant s1 as System
  a1->>u1: Connect an API
  u1->>s1: Connect an API to a workspace source li…
  s1->>s1: checks type
  s1->>s1: checks provider
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Source type does not match the register…
  end
  break rejected
  s1-->>u1: Provider is not registered
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 8 more exceptions: see table
```

[sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. A user with workspace write access chooses Connect an API from the Source list. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks that the request does not break this rule: Source type does not match the registered provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks that the request does not break this rule: Provider is not registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request when the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Source type does not match the registered provider" when an expected provider source type is set and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | Source type does not match the registered provider |  | [BR-DAS2-09](fn-rules--cap-ac507a41) |
| E3 | Rejected with "Provider is not registered" when a provider is set but no source type is registered for that provider [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | Provider is not registered |  | [BR-DAS2-17](fn-rules--cap-ac507a41) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E11 | Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not the instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | Local-service connectors are restricted to the instance operator |  | [BR-DAS2-15](fn-rules--cap-ac507a41) |
| E12 | Rejected when the provider is a built-in provider and a source for that provider already exists (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | http exception | This built-in source is already added. Resume it from the sources table instead.  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-DAS2-14](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-02](fn-rules--cap-ac507a41), [BR-DAS2-03](fn-rules--cap-ac507a41), [BR-DAS2-05](fn-rules--cap-ac507a41), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-DAS2-09](fn-rules--cap-ac507a41), [BR-DAS2-14](fn-rules--cap-ac507a41), [BR-DAS2-15](fn-rules--cap-ac507a41), [BR-DAS2-17](fn-rules--cap-ac507a41), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-20](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-05: Continue source setup from the provider step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-05 | The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. | User with workspace write access | User with workspace write access chooses "Continue" on Provider step | inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Provider step
  participant s1 as System
  a1->>u1: Continue
  u1->>s1: Continue source setup from the provider…
  s1->>s1: checks type
  s1->>s1: checks provider
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Source type does not match the register…
  end
  break rejected
  s1-->>u1: Provider is not registered
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 8 more exceptions: see table
```

[sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. The user with workspace write access selects Continue on the Provider step. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks that the request does not break this rule: Source type does not match the registered provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks that the request does not break this rule: Provider is not registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Source type does not match the registered provider" when an expected provider source type is set and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | Source type does not match the registered provider |  | [BR-DAS2-09](fn-rules--cap-ac507a41) |
| E3 | Rejected with "Provider is not registered" when a provider is set but no source type is registered for that provider [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | Provider is not registered |  | [BR-DAS2-17](fn-rules--cap-ac507a41) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E11 | Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not the instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | Local-service connectors are restricted to the instance operator |  | [BR-DAS2-15](fn-rules--cap-ac507a41) |
| E12 | Rejected when the provider is a built-in provider and a source for that provider already exists (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | http exception | This built-in source is already added. Resume it from the sources table instead.  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-DAS2-14](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-02](fn-rules--cap-ac507a41), [BR-DAS2-03](fn-rules--cap-ac507a41), [BR-DAS2-05](fn-rules--cap-ac507a41), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-DAS2-09](fn-rules--cap-ac507a41), [BR-DAS2-14](fn-rules--cap-ac507a41), [BR-DAS2-15](fn-rules--cap-ac507a41), [BR-DAS2-17](fn-rules--cap-ac507a41), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-20](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-06: Add source to workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-06 | The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. | User with workspace write access | User with workspace write access chooses "Add source" on Datasource picker | inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Datasource picker
  participant s1 as System
  a1->>u1: Add source
  u1->>s1: Add source to workspace
  s1->>s1: checks type
  s1->>s1: checks provider
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Source type does not match the register…
  end
  break rejected
  s1-->>u1: Provider is not registered
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 8 more exceptions: see table
```

[sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. The user with workspace write access chooses Add source on the Datasource picker. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks that the request does not break this rule: Source type does not match the registered provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks that the request does not break this rule: Provider is not registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system checks that the provider is registered and that the source type matches the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Source type does not match the registered provider" when an expected provider source type is set and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | Source type does not match the registered provider |  | [BR-DAS2-09](fn-rules--cap-ac507a41) |
| E3 | Rejected with "Provider is not registered" when a provider is set but no source type is registered for that provider [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | Provider is not registered |  | [BR-DAS2-17](fn-rules--cap-ac507a41) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E11 | Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not the instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | Local-service connectors are restricted to the instance operator |  | [BR-DAS2-15](fn-rules--cap-ac507a41) |
| E12 | Rejected when the provider is a built-in provider and a source for that provider already exists (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | http exception | This built-in source is already added. Resume it from the sources table instead.  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-DAS2-14](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-02](fn-rules--cap-ac507a41), [BR-DAS2-03](fn-rules--cap-ac507a41), [BR-DAS2-05](fn-rules--cap-ac507a41), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-DAS2-09](fn-rules--cap-ac507a41), [BR-DAS2-14](fn-rules--cap-ac507a41), [BR-DAS2-15](fn-rules--cap-ac507a41), [BR-DAS2-17](fn-rules--cap-ac507a41), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-20](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-07: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-07 | Register a Gmail mailbox as a workspace data source so that its data can be collected. | User with workspace write access | User with workspace write access chooses "Add Gmail source" on Starter pack wizard | inferred [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Starter pack wizard
  participant s1 as System
  a1->>u1: Add Gmail source
  u1->>s1: Add Gmail source
  s1->>s1: checks type
  s1->>s1: checks provider
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Source type does not match the register…
  end
  break rejected
  s1-->>u1: Provider is not registered
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 8 more exceptions: see table
```

[sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)

#### Preconditions

- Requires workspace write. [sources/routes.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L105-L105)

#### Main Flow

1. The user with workspace write access chooses to add a Gmail source in the Starter pack wizard. [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)
2. The system checks that the request does not break this rule: Source type does not match the registered provider. [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36)
3. The system checks that the request does not break this rule: Provider is not registered. [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
4. The system rejects the request if the provider is not registered or the source type does not match the registered provider. [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)
5. The system checks that the request does not break this rule: Local-service connectors are restricted to the instance operator. [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Source type does not match the registered provider" when an expected provider source type is set and the source type differs from it [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | Source type does not match the registered provider |  | [BR-DAS2-09](fn-rules--cap-ac507a41) |
| E3 | Rejected with "Provider is not registered" when a provider is set but no source type is registered for that provider [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | Provider is not registered |  | [BR-DAS2-17](fn-rules--cap-ac507a41) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E11 | Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local-service provider and the requesting user is not the instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | Local-service connectors are restricted to the instance operator |  | [BR-DAS2-15](fn-rules--cap-ac507a41) |
| E12 | Rejected when the provider is a built-in provider and a source for that provider already exists (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | http exception | This built-in source is already added. Resume it from the sources table instead.  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-DAS2-14](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-02](fn-rules--cap-ac507a41), [BR-DAS2-03](fn-rules--cap-ac507a41), [BR-DAS2-05](fn-rules--cap-ac507a41), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-DAS2-09](fn-rules--cap-ac507a41), [BR-DAS2-14](fn-rules--cap-ac507a41), [BR-DAS2-15](fn-rules--cap-ac507a41), [BR-DAS2-17](fn-rules--cap-ac507a41), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-20](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576)



### UC-DAS2-13: get brief slot owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-13 | not stated | User with workspace observer read access | User with workspace observer read access starts "get brief slot owner" on Brief gadget | inferred [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Brief gadget
  participant s1 as System
  a1->>u1: get brief slot owner
  u1->>s1: get brief slot owner
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 7 more exceptions: see table
```

[dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:914-914](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L914-L914)

#### Main Flow

1. User with workspace observer read access starts "get brief slot owner" on Brief gadget. [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54)



### UC-DAS2-16: View/Search Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-16 | not stated | User with owner access | User with owner access chooses "Run history" on Run history | inferred [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) |

```mermaid
sequenceDiagram
  participant a1 as User with owner access
  participant u1 as UI Run history
  participant s1 as System
  participant x1 as GET /api/v1/connectors/catalog
  a1->>u1: Run history
  u1->>s1: View/Search SourcePurgeOperation
  s1->>x1: GET /api/v1/connectors/catalog
  s1->>s1: checks is stale
  s1->>s1: checks exc status code
  s1->>s1: checks operation
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 8 more exceptions: see table
```

[sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)

#### Preconditions

- Requires owner. [sources/system_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L31-L31)

#### Main Flow

1. User with owner access opens Run history and chooses "Run history". [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)
2. The system calls GET /api/v1/connectors/catalog. [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: Operation not found. [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53)
5. The system checks that the request does not break this rule: Operation not found. [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "An explicit Source scope is required". [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21) | An explicit Source scope is required |  | [BR-GEN-1752](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "Workspace owner required". [sources/_scope.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L22-L23) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [sources/_scope.py:68-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L68-L69) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "Operation not found". [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) | Operation not found |  | [BR-DAS2-08](fn-rules--cap-ac507a41) |
| E12 | If the condition is not met, the system shows "Operation not found". [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58) | Operation not found |  | [BR-DAS2-13](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-08](fn-rules--cap-ac507a41), [BR-DAS2-13](fn-rules--cap-ac507a41), [BR-GEN-1752](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039)



### UC-DAS2-15: list dashboard presets

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-15 | not stated | User (not determined) | User (not determined) starts "list dashboard presets" on Preset picker | inferred [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Preset picker
  participant s1 as System
  a1->>u1: list dashboard presets
  u1->>s1: list dashboard presets
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)

#### Main Flow

1. User (not determined) starts "list dashboard presets" on Preset picker. [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536)



### UC-DAS2-17: load

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-17 | not stated | User (not determined) | User (not determined) starts "load" on the screen | inferred [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /api/v1/live-map/weather/ layer /1/…
  a1->>s1: load
  s1->>x1: GET /api/v1/live-map/weather/ layer /1/…
  s1->>s1: checks response ok
  s1->>s1: checks source, target
  s1-->>a1: result
  break rejected
  s1-->>a1: Weather tile $ response.status
  end
  break rejected
  s1-->>a1: Canvas unavailable
  end
```

[gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)

#### Main Flow

1. User (not determined) starts "load" on the screen. [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
2. The system calls GET /api/v1/live-map/weather/{layer}/1/{x}/{y}. [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)
3. The system checks that the request does not break this rule: Weather tile: ${response.status}. [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116)
4. The system checks that the request does not break this rule: Canvas unavailable. [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
5. The system recalculates source y. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Weather tile: ${response.status}". [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116) | Weather tile: ${response.status} |  | [BR-DAS2-07](fn-rules--cap-ac507a41) |
| E2 | If the condition is not met, the system shows "Canvas unavailable". [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32) | Canvas unavailable |  | [BR-GEN-793](fn-rules--cap-gen) |


#### Business Rules

[BR-DAS2-07](fn-rules--cap-ac507a41), [BR-GEN-4344](fn-rules--cap-gen), [BR-GEN-793](fn-rules--cap-gen) [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116) [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110)



### UC-DAS2-14: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS2-14 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Run history" on Disconnect dialog | inferred [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Disconnect dialog
  participant s1 as System
  a1->>u1: Run history
  u1->>s1: Run history
  s1->>s1: checks is stale
  s1->>s1: checks scope role
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Source impact includes private activity…
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)

#### Preconditions

- Requires workspace observer read. [sources/routes.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L168-L168)

#### Main Flow

1. User with workspace observer read access opens Disconnect dialog and chooses "Run history". [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: Source impact includes private activity counts. [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)
4. The system checks that the request does not break this rule: Source not found. [sources/routes.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L182-L183)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Source impact includes private activity counts". [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174) | Source impact includes private activity counts |  | [BR-DAS2-16](fn-rules--cap-ac507a41) |
| E3 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Source not found". [sources/routes.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L182-L183) | Source not found |  | [BR-DAS2-10](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-DAS2-10](fn-rules--cap-ac507a41), [BR-DAS2-16](fn-rules--cap-ac507a41), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/routes.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L182-L183) [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174)

#### Test Scenarios

- [Test Scenarios: Manage dashboards, daily briefs and data sources](fn-tests--cap-ac507a41) [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513)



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

### Upload

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Upload</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Upload a document</div><div style="font-weight:700;margin:4px 0">Upload progress</div><div style="font-size:12px;opacity:.7">Up to 25 MiB. Supported text formats: TXT, Markdown, JSON, CSV, PDF, DOCX.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">file</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Import type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Source</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">File</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Upload</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Remove attachment: {name}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Let it read</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep private</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Re-attach as shared</span></div></div></div>

[ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) [chat/chat-attachments.tsx:429-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-attachments.tsx#L429-L441)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| file | text | — | — |
| Import type | select | — | — |
| Source | select | — | — |
| File | text | — | — |
| Upload | button (primary) | — | UC-OTH-30 |
| Remove attachment: {name} | button | — | — |
| Let it read | button | — | — |
| Keep private | button | — | — |
| Re-attach as shared | button | `!disabled` | — |

### Gadget editor

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Gadget editor</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Map mode</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Change template</span></div></div></div>

[dashboard/gadget-editor.tsx:353-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L353-L357) [dashboard/gadget-editor.tsx:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L584-L584)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Name | text | — | — |
| Map mode | select | — | — |
| Cancel | button | `save.isPending` | — |
| Change template | button | — | — |

### Starter pack wizard

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Starter pack wizard</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">LinkedIn jobs (via Gmail)</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Template</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Add Gmail source</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry failed</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942) [sources/starter-pack-wizard.tsx:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L407-L407)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Template | select | — | — |
| Add Gmail source | button (primary) | — | UC-DAS2-07 |
| Retry failed | button | — | — |
| Retry | button | — | — |

### Preset picker

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Preset picker</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Dashboard name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>I confirm replacing current dashboard layout and gadgets</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Apply preset</span></div></div></div>

[dashboard/preset-picker.tsx:388-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L388-L427) [dashboard/preset-picker.tsx:223-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/preset-picker.tsx#L223-L229)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Dashboard name | text | — | — |
| I confirm replacing current dashboard layout and gadgets | checkbox | — | — |
| Cancel | button (primary) | — | UC-AUT2-05 |
| Apply preset | button | `!applyDisabled` | UC-DAS2-01 |

## Data

```mermaid
erDiagram
  e1["SourcePurgeOperation"] {
    UUID workspace_id
    int actor_user_id
    int membership_revision
    int configuration_revision
    UUID id
    UUID source_id
    int generation
    str memory_status "state"
  }
```

[sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## Rules

The business rules of this feature are listed in [Business Rules: Manage dashboards, daily briefs and data sources](fn-rules--cap-ac507a41): 20 validation, 7 state, 1 calculation, 1 integrity [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-10 | Which business capability do the labels of cap-ac507a41 describe?  | open |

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
