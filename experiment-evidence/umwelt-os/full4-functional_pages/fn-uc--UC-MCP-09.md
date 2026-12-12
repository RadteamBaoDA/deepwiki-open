# UC-MCP-09: Update agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-09 | The system creates/updates Agent Profile. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Save profile" on Agent settings workspace | inferred [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |

- Side effects (conditional): replay head, ReplayRecord [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

> Note: +21 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
> Note: flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Agent settings workspace
  participant s1 as System
  participant d1 as Data ModuleLifecycleRecord , Source
  participant d2 as Data AgentProfile
  participant d3 as Data AgentProfileRevision
  participant d4 as Data
  a1->>u1: Save profile
  u1->>s1: Update agent profile
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: writes
  s1->>d3: reads
  opt may writes ReplayHead , Replay…
  s1->>d4: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: invariant violated unexpected type for…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Preconditions

- Requires account write, default workspace write. [agents/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L180-L180) [agents/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L181-L181)

## Main Flow

1. User with account write and default workspace write access opens Agent settings workspace and chooses "Save profile". [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the module lifecycle record and the data source needed for the profile. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) [sources/_tools.py:399-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L399-L405)
4. The system creates or updates the agent profile with the submitted settings. [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370)
5. The system reads Agent Profile Version. [agents/specialists.py:375-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L375-L376)
6. The system calculates the excess value, the final sequence, and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
7. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | Rejected with "An explicit Agents workspace scope is required" when the agents workspace scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E13 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the configured multi-workspace feature flag is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E14 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Agent profile not found" when the requested profile ID is not among the known agent profile titles [agents/specialists.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L302-L303) | Agent profile not found |  | [BR-GEN-3151](fn-rules--cap-gen) |
| E17 | Rejected with "Agent profile changed; reload before saving" when the expected revision in the update differs from the agent profile's current revision [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327) | Agent profile changed; reload before saving |  | [BR-MCP-28](fn-rules--cap-a5615052) |
| E18 | Rejected with "Agent prompt exceeds the size limit" when the agent prompt exceeds 32_000 UTF-8 bytes [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329) | Agent prompt exceeds the size limit |  | [BR-MCP-21](fn-rules--cap-a5615052) |
| E19 | Rejected with "Selected tool contract is no longer available" when the chosen tools repeat a tool name, or any chosen tool contract differs from the contract currently available [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335) | Selected tool contract is no longer available |  | [BR-MCP-23](fn-rules--cap-a5615052) |
| E20 | Rejected with "This profile cannot request external actions" [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340) | This profile cannot request external actions |  | [BR-MCP-13](fn-rules--cap-a5615052) |
| E21 | Rejected with "This profile cannot use task or goal tools" (condition: {item["name"] for item in chosen} & INTERNAL_PROFILE_TOOLS and profile_id not in INTERNAL_WRITE_PROFILES) [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344) | This profile cannot use task or goal tools |  | [BR-MCP-36](fn-rules--cap-a5615052) |
| E22 | Rejected with "Only the Supervisor profile may delegate" when the chosen tools include the handoff tool and the agent profile is not the supervisor [agents/specialists.py:345-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L345-L346) | Only the Supervisor profile may delegate |  | [BR-MCP-18](fn-rules--cap-a5615052) |
| E23 | Rejected with "This profile cannot use automation tools" (condition: {item["name"] for item in chosen} & AUTOMATION_PROFILE_TOOLS and profile_id != AUTOMATION_PROFILE_ID) [agents/specialists.py:347-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L347-L350) | This profile cannot use automation tools |  | [BR-MCP-35](fn-rules--cap-a5615052) |
| E24 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E25 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |

- Internal checks: BR-MCP-14, BR-MCP-16, BR-MCP-19, BR-MCP-25 [sources/_export.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L66-L67) [dashboard/_export.py:170-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L170-L171)

## Postconditions

- The system creates or updates the agent profile with the submitted settings. [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

[BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1752](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3151](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MCP-01](fn-rules--cap-a5615052), [BR-MCP-06](fn-rules--cap-a5615052), [BR-MCP-13](fn-rules--cap-a5615052), [BR-MCP-14](fn-rules--cap-a5615052), [BR-MCP-16](fn-rules--cap-a5615052), [BR-MCP-18](fn-rules--cap-a5615052), [BR-MCP-19](fn-rules--cap-a5615052), [BR-MCP-21](fn-rules--cap-a5615052), [BR-MCP-23](fn-rules--cap-a5615052), [BR-MCP-24](fn-rules--cap-a5615052), [BR-MCP-25](fn-rules--cap-a5615052), [BR-MCP-28](fn-rules--cap-a5615052), [BR-MCP-34](fn-rules--cap-a5615052), [BR-MCP-35](fn-rules--cap-a5615052), [BR-MCP-36](fn-rules--cap-a5615052), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668) [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)

## Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Open Questions

- +21 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/schemas.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L83-L83) [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S3 | `get_disabled_modules` [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) [sources/_tools.py:399-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L399-L405) |
| S4 | `update_profile_in_uow` [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370) |
| S5 | `update_profile_in_uow` [agents/specialists.py:375-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L375-L376) |
| S6 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S7 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `_flag` [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E11 | `admit` [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) |
| E12 | `admit` [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) |
| E13 | `admit` [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) |
| E14 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E15 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| E16 | `update_profile_in_uow` [agents/specialists.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L302-L303) |
| E17 | `update_profile_in_uow` [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327) |
| E18 | `update_profile_in_uow` [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329) |
| E19 | `update_profile_in_uow` [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335) |
| E20 | `update_profile_in_uow` [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340) |
| E21 | `update_profile_in_uow` [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344) |
| E22 | `update_profile_in_uow` [agents/specialists.py:345-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L345-L346) |
| E23 | `update_profile_in_uow` [agents/specialists.py:347-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L347-L350) |
| E24 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E25 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| UC-MCP-09 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |

> Coverage: the analysed code path for this use case is incomplete.
