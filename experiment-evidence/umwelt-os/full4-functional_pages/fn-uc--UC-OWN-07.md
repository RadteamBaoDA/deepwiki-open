# UC-OWN-07: Deny a pending agent action approval

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-07 | The system updates Agent Action Approval. | User with account write and default workspace write access | POST /api/v1/approvals/{approval_id}/deny | inferred [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |

- Side effects: agent tool call, Agent Run, Agent Action Effect [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)
- Side effects (conditional): replay head, ReplayRecord [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)

> Note: +22 more in the rule catalogue [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)
> Note: flow may be incomplete [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant s1 as System
  participant d1 as Data AgentActivityLink , AuthSession ,…
  participant d2 as Data AgentApproval
  participant d3 as Data AgentRun , AgentToolCall
  participant d4 as Data
  a1->>s1: Deny a pending agent action approval
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: updates
  Note over d2: status: pending -> cancelled
  s1->>d3: updates
  Note over d4: status: any -> queued
  opt may writes ReplayHead , Replay…
  s1->>d4: writes
  end
  s1->>d4: reads
  Note over d2: status: any -> expired
  s1->>d4: creates
  Note over d4: status set from request
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: invariant violated unexpected type for…
  end
  Note over s1: 21 more exceptions: see table
```

[agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)

## Preconditions

- Agent Action Approval status is one of: pending. [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)
- Requires account write, default workspace write. [agents/routes.py:413-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L413-L413) [agents/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L414-L414)

## Main Flow

1. The user with account write and default workspace write access submits a denial for an agent action approval. [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)
2. The system checks that the expected argument hash matches the required format and that the approval identifier matches the required format. [agents/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L136-L136) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a positive actor ID, a valid workspace with a membership role, and a positive membership revision are provided. [agents/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L136-L136) [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system reads Shared Agent Activity Link, Login session, DocumentChunk, Account owner. [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system updates the agent action approval record. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884)
6. The system moves the agent action approval from pending to cancelled. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884)
7. The system updates the agent run and its tool calls to reflect the denial. [agents/approvals.py:822-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L822-L831) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887)
8. The system moves the agent run to queued. [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887)
9. The system calculates the floor of the excess for the final sequence. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
10. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
11. The system reads the agent action effects and the agent run. [agents/approvals.py:533-540](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L533-L540) [agents/approvals.py:551-558](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L551-L558)
12. The system moves the agent action approval to expired. [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619)
13. The system creates an agent action effect record. [agents/approvals.py:653-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L653-L666)
14. The state of Agent Action Approval, Agent Run changes. [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E8 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E9 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E10 | Rejected with "An explicit Agents workspace scope is required" when the agents workspace scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E12 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the configured multi-workspace feature flag is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E13 | Rejected with "Approval not found" when no approval is found for the workspace and the acting owner [agents/routes.py:340-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L340-L341) | Approval not found |  | [BR-OWN-51](fn-rules--cap-9056fbe1) |
| E14 | Rejected with "Approval action changed; reload before deciding" when an expected argument hash is provided and differs from the candidate's argument hash [agents/routes.py:342-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L342-L345) | Approval action changed; reload before deciding |  | [BR-OWN-109](fn-rules--cap-9056fbe1) |
| E15 | If the condition is not met, the system shows "Configured webhook profile is unavailable". [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45) [agents/routes.py:349-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L349-L349) | 503: Configured webhook profile is unavailable |  | [BR-GEN-2748](fn-rules--cap-gen), [BR-GEN-978](fn-rules--cap-gen), [BR-OTH-192](fn-rules--cap-d0941e68), [BR-OTH-277](fn-rules--cap-d0941e68), [BR-OTH-231](fn-rules--cap-d0941e68), [BR-OTH-236](fn-rules--cap-d0941e68), [BR-OTH-45](fn-rules--cap-d0941e68), [BR-OTH-249](fn-rules--cap-d0941e68), [BR-OTH-119](fn-rules--cap-d0941e68), [BR-OTH-161](fn-rules--cap-d0941e68), [BR-GEN-2224](fn-rules--cap-gen) |
| E16 | Rejected with "Tool permissions must be nonempty strings within the supported bound" when the permissions list has more than 32 entries or any entry is not a non-empty string [tools/schemas.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L162-L163) | Tool permissions must be nonempty strings within the supported bound |  | [BR-GEN-2024](fn-rules--cap-gen) |
| E17 | Rejected with "Owner session expired" when the owner's account session cannot be revalidated for the given auth session (roles: owner) [agents/approvals.py:703-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L703-L706) | Owner session expired |  | [BR-OWN-84](fn-rules--cap-9056fbe1) |
| E18 | Rejected with "Approval not found" when the approval is not found, is not owned by the requesting owner, or belongs to a different authentication session [agents/approvals.py:473-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L473-L478) | Approval not found |  | [BR-OWN-50](fn-rules--cap-9056fbe1) |
| E19 | Rejected with "Approval not found" when the approval has no recorded arguments, or no live agent run is linked to its run for the owner and authentication session [agents/approvals.py:481-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L481-L487) | Approval not found |  | [BR-OWN-52](fn-rules--cap-9056fbe1) |
| E20 | Rejected with "Invalid source evidence fence" when the source generations are not a record or hold more than 100 entries, or the records are not a list or hold more than 100 entries [_public/runs.py:621-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L621-L627) | Invalid source evidence fence |  | [BR-OWN-88](fn-rules--cap-9056fbe1) |
| E21 | Rejected with "Invalid source generation" when the source generation map contains any source identifier that is not text or any generation that is not a whole number of at least 1 [_public/runs.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L630-L631) | Invalid source generation |  | [BR-OWN-92](fn-rules--cap-9056fbe1) |
| E22 | Rejected with "Invalid result fence" when a result fence entry is not an object containing exactly the document, document version, source, source generation and chunk identifiers [_public/runs.py:635-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L635-L642) | Invalid result fence |  | [BR-OWN-90](fn-rules--cap-9056fbe1) |
| E23 | Rejected with "Approval not found" when the owner's account session cannot be revalidated or the run has no live agent link for the owner's session [agents/approvals.py:862-873](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L862-L873) | Approval not found |  | [BR-OWN-101](fn-rules--cap-9056fbe1) |
| E24 | Rejected with "Agent run is no longer active" when the run or the approval is missing, cancellation has been requested for the run, its evidence has been revoked, or the run status is "cancelled" [agents/approvals.py:874-881](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L874-L881) | Agent run is no longer active |  | [BR-OWN-122](fn-rules--cap-9056fbe1) |
| E25 | Rejected with "Approval is no longer awaiting a decision" when the approval status is not "pending" or the agent run status is not "waiting_approval" [agents/approvals.py:882-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L882-L883) | Approval is no longer awaiting a decision |  | [BR-OWN-146](fn-rules--cap-9056fbe1) |


## Postconditions

- The system updates the agent action approval record. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884)
- The system moves the agent action approval from pending to cancelled. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884)
- The system updates the agent run and its tool calls to reflect the denial. [agents/approvals.py:822-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L822-L831) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887)
- The system moves the agent run to queued. [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
- The system moves the agent action approval to expired. [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619)
- The system creates an agent action effect record. [agents/approvals.py:653-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L653-L666)
- The state of Agent Action Approval, Agent Run changes. [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789)

## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-20](fn-rules--cap-gen), [BR-GEN-2024](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2224](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2748](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-405](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-633](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GEN-978](fn-rules--cap-gen), [BR-OTH-119](fn-rules--cap-d0941e68), [BR-OTH-161](fn-rules--cap-d0941e68), [BR-OTH-192](fn-rules--cap-d0941e68), [BR-OTH-231](fn-rules--cap-d0941e68), [BR-OTH-236](fn-rules--cap-d0941e68), [BR-OTH-249](fn-rules--cap-d0941e68), [BR-OTH-277](fn-rules--cap-d0941e68), [BR-OTH-45](fn-rules--cap-d0941e68), [BR-OWN-08](fn-rules--cap-9056fbe1), [BR-OWN-101](fn-rules--cap-9056fbe1), [BR-OWN-109](fn-rules--cap-9056fbe1), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-120](fn-rules--cap-9056fbe1), [BR-OWN-121](fn-rules--cap-9056fbe1), [BR-OWN-122](fn-rules--cap-9056fbe1), [BR-OWN-124](fn-rules--cap-9056fbe1), [BR-OWN-143](fn-rules--cap-9056fbe1), [BR-OWN-146](fn-rules--cap-9056fbe1), [BR-OWN-149](fn-rules--cap-9056fbe1), [BR-OWN-150](fn-rules--cap-9056fbe1), [BR-OWN-151](fn-rules--cap-9056fbe1), [BR-OWN-153](fn-rules--cap-9056fbe1), [BR-OWN-154](fn-rules--cap-9056fbe1), [BR-OWN-160](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-OWN-50](fn-rules--cap-9056fbe1), [BR-OWN-51](fn-rules--cap-9056fbe1), [BR-OWN-52](fn-rules--cap-9056fbe1), [BR-OWN-73](fn-rules--cap-9056fbe1), [BR-OWN-83](fn-rules--cap-9056fbe1), [BR-OWN-84](fn-rules--cap-9056fbe1), [BR-OWN-88](fn-rules--cap-9056fbe1), [BR-OWN-90](fn-rules--cap-9056fbe1), [BR-OWN-91](fn-rules--cap-9056fbe1), [BR-OWN-92](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

## Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)

## Open Questions

- +22 more in the rule catalogue [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)
- flow may be incomplete [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408)

## Traceability

| Item | Code |
|---|---|
| S1 | `deny_action` [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| S2 | — [agents/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L136-L136) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | — [agents/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L136-L136) [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) [tools/schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L127-L127) [tools/schemas.py:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L134-L134) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S4 | `revalidate_account_session` [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:428-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L428-L442) [search/public.py:1167-1190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1167-L1190) |
| S5 | `_cancel_stale_action` [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) |
| S6 | `_cancel_stale_action` [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) |
| S7 | `_resume_denied` [agents/approvals.py:822-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L822-L831) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887) |
| S8 | `_cancel_stale_action` [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887) |
| S9 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S10 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| S11 | `_lock_decision_rows` [agents/approvals.py:533-540](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L533-L540) [agents/approvals.py:551-558](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L551-L558) |
| S12 | `_close_decision_as_denied` [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) |
| S13 | `_reserve_approved_effect` [agents/approvals.py:653-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L653-L666) |
| S14 | `_reserve_approved_effect` [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) [agents/approvals.py:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L795-L795) |
| E1 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E4 | `_flag` [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E10 | `admit` [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) |
| E11 | `admit` [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) |
| E12 | `admit` [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) |
| E13 | `_resolve_approval_request` [agents/routes.py:340-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L340-L341) |
| E14 | `_resolve_approval_request` [agents/routes.py:342-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L342-L345) |
| E15 | `load_webhook_profiles` [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45) [agents/routes.py:349-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L349-L349) [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70) [core/mcp_endpoint.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L17-L18) [core/mcp_endpoint.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L22-L23) [core/mcp_endpoint.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L24-L25) [core/mcp_endpoint.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L26-L34) [core/mcp_endpoint.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L35-L36) [core/mcp_endpoint.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L40-L41) [core/mcp_endpoint.py:51-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L51-L55) [core/mcp_endpoint.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L56-L57) [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86) |
| E16 | — [tools/schemas.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L162-L163) |
| E17 | `decision` [agents/approvals.py:703-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L703-L706) |
| E18 | `_load_decision_candidate` [agents/approvals.py:473-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L473-L478) |
| E19 | `_load_decision_candidate` [agents/approvals.py:481-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L481-L487) |
| E20 | `_restore_fences` [_public/runs.py:621-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L621-L627) |
| E21 | `_restore_fences` [_public/runs.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L630-L631) |
| E22 | `_restore_fences` [_public/runs.py:635-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L635-L642) |
| E23 | `_cancel_stale_action` [agents/approvals.py:862-873](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L862-L873) |
| E24 | `_cancel_stale_action` [agents/approvals.py:874-881](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L874-L881) |
| E25 | `_cancel_stale_action` [agents/approvals.py:882-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L882-L883) |
| UC-OWN-07 | `deny_action` [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |

> Coverage: the analysed code path for this use case is incomplete.
