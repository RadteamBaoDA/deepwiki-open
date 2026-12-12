# UC-OWN-02: Collect web job for Source Observation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-02 | The system creates Source Observation. | Signed-in user | Signed-in user starts "Collect web job for Source Observation" on Process ingestion event | inferred [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |

- Side effects (conditional): replay head, ReplayRecord [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)

> Note: +34 more in the rule catalogue [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Process ingestion event
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data SourceObservation
  participant d3 as Data ReplayHead , ReplayRecord
  participant x1 as POST /crawl
  a1->>u1: Collect web job for Source Observation
  u1->>s1: Collect web job for Source Observation
  s1->>s1: checks
  s1->>d1: reads
  s1->>x1: POST /crawl
  s1->>d2: creates
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: Browser collector is not configured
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
  Note over s1: 21 more exceptions: see table
```

[_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)

## Main Flow

1. The signed-in user starts a collect web job from the Process ingestion event screen. [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)
2. The system checks that the request does not break this rule: Browser collector is not configured; A session digest is required; Crawl original claim is no longer active; Browser collector returned HTTP {response.status_code}. [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
3. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system sends a crawl request to the browser collector. [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)
5. The system creates a new Source Observation record from the collected result. [_worker/collect.py:340-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L340-L344)
6. The system calculates the final sequence position for excess items and rounds it down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
7. The system may create, delete, or update the replay head and replay record for the job. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Browser collector is not configured" when the configured browser collector token is empty [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242) | Browser collector is not configured |  | [BR-GEN-2919](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E10 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E13 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E14 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E17 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E18 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace not found" when the acting user's membership role is neither owner nor member, its revision is not positive, or its owner link is inconsistent with that role [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) | Workspace not found |  | [BR-GEN-957](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace membership changed" when the acting user's membership role differs from the role in the scope [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) | Workspace membership changed |  | [BR-GEN-956](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace membership changed" when the acting user's membership revision differs from the membership revision in the scope [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) | Workspace membership changed |  | [BR-GEN-954](fn-rules--cap-gen) |
| E22 | Rejected with "Original worker admission changed" when an original worker admission access fence is recorded and the current access fence differs from it [_worker/lock.py:340-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L340-L341) | Original worker admission changed |  | [BR-OWN-61](fn-rules--cap-9056fbe1) |
| E23 | Rejected with "Only one module may declare the outbox scope runtime" when more than 1 module declares the outbox scope runtime [events/registry.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L183-L184) | Only one module may declare the outbox scope runtime |  | [BR-OWN-76](fn-rules--cap-9056fbe1) |
| E24 | Rejected with "Event type {spec.event_type} has more than one consumer" when the event type already has a route registered [events/registry.py:187-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L187-L188) | Event type {spec.event_type} has more than one consumer |  | [BR-OWN-131](fn-rules--cap-9056fbe1) |
| E25 | Rejected with "Module {descriptor.id} handles {spec.event_type} but does not declare it in consumed_events" when the event type a consumer handles is not declared in the consumed events of its module [events/registry.py:189-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L189-L192) | Module {descriptor.id} handles {spec.event_type} but does not declare it in consumed_events |  | [BR-OWN-129](fn-rules--cap-9056fbe1) |


## Postconditions

- The system sends a crawl request to the browser collector. [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)
- The system creates a new Source Observation record from the collected result. [_worker/collect.py:340-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L340-L344)
- The system may create, delete, or update the replay head and replay record for the job. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2919](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-100](fn-rules--cap-9056fbe1), [BR-OWN-102](fn-rules--cap-9056fbe1), [BR-OWN-104](fn-rules--cap-9056fbe1), [BR-OWN-106](fn-rules--cap-9056fbe1), [BR-OWN-107](fn-rules--cap-9056fbe1), [BR-OWN-114](fn-rules--cap-9056fbe1), [BR-OWN-118](fn-rules--cap-9056fbe1), [BR-OWN-119](fn-rules--cap-9056fbe1), [BR-OWN-123](fn-rules--cap-9056fbe1), [BR-OWN-125](fn-rules--cap-9056fbe1), [BR-OWN-129](fn-rules--cap-9056fbe1), [BR-OWN-130](fn-rules--cap-9056fbe1), [BR-OWN-131](fn-rules--cap-9056fbe1), [BR-OWN-136](fn-rules--cap-9056fbe1), [BR-OWN-140](fn-rules--cap-9056fbe1), [BR-OWN-141](fn-rules--cap-9056fbe1), [BR-OWN-142](fn-rules--cap-9056fbe1), [BR-OWN-144](fn-rules--cap-9056fbe1), [BR-OWN-148](fn-rules--cap-9056fbe1), [BR-OWN-59](fn-rules--cap-9056fbe1), [BR-OWN-61](fn-rules--cap-9056fbe1), [BR-OWN-75](fn-rules--cap-9056fbe1), [BR-OWN-76](fn-rules--cap-9056fbe1), [BR-OWN-79](fn-rules--cap-9056fbe1), [BR-OWN-89](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)

## Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)

## Open Questions

- +34 more in the rule catalogue [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281)

## Traceability

| Item | Code |
|---|---|
| S1 | `_collect_web_job` [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| S2 | `_collect_web_job` [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [_worker/collect.py:251-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L251-L263) [_worker/collect.py:282-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L282-L286) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S3 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `_collect_web_job` [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| S5 | `_collect_web_job` [_worker/collect.py:340-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L340-L344) |
| S6 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S7 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `_collect_web_job` [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E4 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E12 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E13 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E14 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E15 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E16 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E17 | `_check_access` [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) |
| E18 | `_check_access` [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) |
| E19 | `_check_access` [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) |
| E20 | `_check_access` [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) |
| E21 | `_check_access` [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) |
| E22 | `_admit_worker_delivery` [_worker/lock.py:340-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L340-L341) |
| E23 | `build_event_registry` [events/registry.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L183-L184) |
| E24 | `build_event_registry` [events/registry.py:187-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L187-L188) |
| E25 | `build_event_registry` [events/registry.py:189-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/registry.py#L189-L192) |
| UC-OWN-02 | `_collect_web_job` [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
