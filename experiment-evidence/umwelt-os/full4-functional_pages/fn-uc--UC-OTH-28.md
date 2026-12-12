# UC-OTH-28: Record hourly maintenance summary

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-28 | The system creates/updates Maintenance Summary. | Timer | hourly | inferred [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |

- Side effects (conditional): BrowserPageEvidence, automation run [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data BrowserPageEvidence , _AutomationR…
  participant d3 as Data MaintenanceSummary
  a1->>s1: Record hourly maintenance summary
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  opt may delete BrowserPageEvidence…
  s1->>d2: deletes
  end
  s1->>d3: writes
  s1-->>a1: result
  break key error
  s1-->>a1: key error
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
  Note over s1: 16 more exceptions: see table
```

[observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)

## Main Flow

1. The hourly timer starts the maintenance job. [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
2. The system checks that the revision is at least 1 and within its value limit. [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354)
3. The system confirms that a session digest is present. [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
4. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system may delete browser page evidence and automation run records. [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977)
6. The system creates or updates the maintenance summary. [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152)
7. The system calculates when the summary is next eligible to run. [observability/maintenance.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L151-L151)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the key is not among the allowed keys [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) | key error |  | [BR-OTH-103](fn-rules--cap-d0941e68) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E13 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace not found" when the acting user's membership role is neither owner nor member, its revision is not positive, or its owner link is inconsistent with that role [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) | Workspace not found |  | [BR-GEN-957](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace membership changed" when the acting user's membership role differs from the role in the scope [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) | Workspace membership changed |  | [BR-GEN-956](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace membership changed" when the acting user's membership revision differs from the membership revision in the scope [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) | Workspace membership changed |  | [BR-GEN-954](fn-rules--cap-gen) |
| E18 | Rejected with "Workspace not found" when actor_user_id is not 1, or actor_account.id is not 1, or owner_account is None, or workspace.owner_user_id differs from discovered_owner_id, or owner_membership is None, or owner_membership.role is not "owner", or owner_membership.owner_user_id differs from discovered_owner_id (only when `isinstance(scope, AdminWorkspaceReadContext)`) [workspaces/access.py:167-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L167-L176) | Workspace not found |  | [BR-GEN-958](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace access fence changed" when the owner membership revision differs from the scope membership revision or the workspace configuration revision differs from the scope configuration revision (only when `isinstance(scope, AdminWorkspaceReadContext)`) [workspaces/access.py:177-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L177-L181) | Workspace access fence changed |  | [BR-GEN-3027](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace not found" when actor_membership.role is not "owner", or actor_user_id differs from discovered_owner_id, or actor_account.default_workspace_id differs from workspace.id (only when `isinstance(scope, InternalJobScope)`) [workspaces/access.py:218-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L218-L223) | Workspace not found |  | [BR-GEN-955](fn-rules--cap-gen) |


## Postconditions

- The system may delete browser page evidence and automation run records. [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977)
- The system creates or updates the maintenance summary. [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152)

## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-4404](fn-rules--cap-gen), [BR-GEN-4412](fn-rules--cap-gen), [BR-GEN-537](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-667](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-MCP-08](fn-rules--cap-a5615052), [BR-OTH-103](fn-rules--cap-d0941e68), [BR-OTH-329](fn-rules--cap-d0941e68), [BR-OTH-87](fn-rules--cap-d0941e68), [BR-REP-384](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)

## Traceability

| Item | Code |
|---|---|
| S1 | — [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| S2 | — [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41) [news/topics.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L295-L295) [agents/models.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L438-L438) [agents/models.py:393-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L393-L393) [goals/models.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L51-L51) [news/topics.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L91-L91) [tasks/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L43-L43) |
| S3 | `read_cursor` [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [observability/maintenance.py:78-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L78-L80) [core/worker_cursors.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L86-L87) [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129) [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `purge_expired_browser_evidence` [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977) |
| S6 | `run_retention_maintenance` [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152) |
| S7 | `run_retention_maintenance` [observability/maintenance.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L151-L151) |
| E1 | `read_cursor` [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E10 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E11 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E12 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E13 | `_check_access` [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) |
| E14 | `_check_access` [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) |
| E15 | `_check_access` [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) |
| E16 | `_check_access` [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) |
| E17 | `_check_access` [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) |
| E18 | `_check_access` [workspaces/access.py:167-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L167-L176) |
| E19 | `_check_access` [workspaces/access.py:177-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L177-L181) |
| E20 | `_check_access` [workspaces/access.py:218-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L218-L223) |
| UC-OTH-28 | `run_retention_maintenance` [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
