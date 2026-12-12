# Owner-scoped selective memory and privacy management

## What It Is For

Owners can view, create, edit, accept or reject, and forget memories and memory candidates from one memory list. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) - Create a memory from the memory list, with its origin and replay state checked before it is saved. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

```mermaid
flowchart LR
  u1["Delete a memory"]
  a1("User with account write and default wor…")
  e1[("Memory")]
  e2[("MemoryCandidate")]
  e3[("ReplayHead , ReplayRecord")]
  u2["Retrieve a memory by identifier"]
  a2("User with default workspace read access")
  u3["Invalidate a memory"]
  u4["POST /api/v1/memories/ memory_id /super…"]
  e4[("Memory")]
  u5["Get memory privacy settings"]
  e5[("MemoryPrivacyRecord")]
  u6["Save MCP connection"]
  a3("User not determined")
  e6[("McpConnection")]
  e7[("McpCapability , McpCapabilityGrant , Mc…")]
  u7["Update memory"]
  u8["create mcp connection McpConnection"]
  a4("Visitor")
  u9["Discover external tool capabilities for…"]
  e8[("McpCapabilityGrant , McpDiscovery")]
  u10["Create memory"]
  u11["Accept memory candidate"]
  e9[("Memory , MemoryCandidate")]
  u12["Reject memory candidate"]
  a1 --> u1
  u1 -->|"U"| e1
  u1 -->|"U"| e2
  u1 -->|"U"| e3
  a2 --> u2
  a1 --> u3
  u3 -->|"U"| e1
  u3 -->|"U"| e3
  a1 --> u4
  u4 -->|"U"| e4
  u4 -->|"U"| e3
  a2 --> u5
  u5 -->|"C"| e5
  u5 -->|"U"| e3
  a3 --> u6
  u6 -->|"C"| e6
  u6 -.->|"R"| e7
  u6 -->|"U"| e3
  a1 --> u7
  u7 -->|"U"| e1
  u7 -->|"U"| e3
  a4 --> u8
  u8 -->|"C"| e6
  u8 -->|"U"| e3
  a3 --> u9
  u9 -.->|"R"| e6
  u9 -.->|"R"| e8
  a1 --> u10
  u10 -->|"C"| e1
  u10 -->|"U"| e3
  a1 --> u11
  u11 -->|"U"| e9
  u11 -->|"U"| e3
  a3 --> u12
```

[memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

> 5 more use cases are listed in the table below.

## Who Uses It

- Signed-in user

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-MEM-04 | Delete a memory |  | DELETE /api/v1/memories/{memory_id} | [Open](fn-uc--UC-MEM-04) [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-08 | Retrieve a memory by identifier | The system checks that the request does not break this rule: Memory not found. | GET /api/v1/memories/{memory_id} | below [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-09 | Invalidate a memory |  | POST /api/v1/memories/{memory_id}/invalidate | [Open](fn-uc--UC-MEM-09) [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-14 | POST /api/v1/memories/{memory_id}/supersede Memory | The system creates/updates Memory. | POST /api/v1/memories/{memory_id}/supersede | [Open](fn-uc--UC-MEM-14) [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-07 | Get memory privacy settings |  | User with default workspace read access starts "Get memory privacy settings" on the screen | below [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEM-13 | Save MCP connection |  | User (not determined) submits Settings mcp page | [Open](fn-uc--UC-MEM-13) [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-MEM-15 | Update memory | The system updates Memory. | User with account write and default workspace write access chooses "Save" on Memory list | below [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | create mcp connection mcp connection | The system creates mcp connection. | Visitor starts "create mcp connection mcp connection" on Settings mcp page | below [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-MEM-05 | Discover external tool capabilities for an MCP connection | The system reads mcp capability grant, mcp discovery. | User (not determined) starts "Discover external tool capabilities for an MCP connection" on Settings mcp page | [Open](fn-uc--UC-MEM-05) [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-MEM-03 | Create memory |  | User with account write and default workspace write access chooses "Cancel" on Memory list | below [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | Accept memory candidate | The system creates/updates Memory. | User with account write and default workspace write access chooses "Save" on Memory list | below [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-11 | Reject memory candidate | The system verifies response. | User (not determined) chooses "Save" on Memory list | below [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-06 | forget memory |  | User with account write and default workspace write access chooses "Save" on Memory list | [Open](fn-uc--UC-MEM-06) [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-10 | Purge selected memory data |  | User with account write and default workspace write access chooses "Delete selected data" on Memory privacy settings | [Open](fn-uc--UC-MEM-10) [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-12 | Replace MCP capability grants | The system creates/updates mcp capability grant. | User (not determined) starts "Replace MCP capability grants" on Settings mcp page | below [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
| UC-MEM-16 | Save memory privacy settings |  | User with account write and default workspace write access chooses "Save memory settings" on Memory privacy settings | below [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEM-17 | list memories |  | User with default workspace read access starts "list memories" on Memory list | below [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |

### UC-MEM-08: Retrieve a memory by identifier

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-08 | The system checks that the request does not break this rule: Memory not found. | User with default workspace read access | GET /api/v1/memories/{memory_id} | inferred [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |

> Note: +11 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  a1->>s1: Retrieve a memory by identifier
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1->>s1: checks flag
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 21 more exceptions: see table
```

[memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L134-L134) [memory/routes.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L136-L136)

#### Main Flow

1. The user with default workspace read access requests a memory by its identifier. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
2. The system checks that the memory identifier matches the required format, and that any due date and time includes the required offset. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
5. The system checks that the request does not break this rule: Memory not found. [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E15 | Rejected with "Memory provenance is not verifiable" when the memory provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E16 | Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the memory provenance contains fields beyond the allowed conversation, message, source, document, document version, chunk and origin references [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Memory source provenance is not verifiable" when a source identifier is supplied but cannot be verified as a valid source identifier [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document nor the chat evidence is verifiable [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Memory export cannot verify copied-content provenance" when the copied-content provenance contains keys outside the export allowlist and the memory is not manual [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203) | Memory export cannot verify copied-content provenance |  | [BR-MEM-109](fn-rules--cap-76e1076d) |
| E20 | Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message, or source reference present in the export cannot be matched to the parsed record, or the origin is present but is not a string equal to 'agent' or 'model' [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244) | Memory export cannot verify copied-content provenance |  | [BR-MEM-90](fn-rules--cap-76e1076d) |
| E21 | Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance has no document version or no chunk identifier [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314) | invariant violated: prov.version_id and prov.chunk_id must not be None |  | [BR-MEM-108](fn-rules--cap-76e1076d) |
| E22 | Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335) | Memory document evidence was removed or is being purged |  | [BR-MEM-92](fn-rules--cap-76e1076d) |
| E23 | Rejected with "invariant violated: source must not be None" when the source cannot be found [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398) | invariant violated: source must not be None |  | [BR-MEM-126](fn-rules--cap-76e1076d) |
| E24 | Rejected with "Memory export cannot verify copied-content provenance" when the memory has no document evidence, no chat evidence, and no manual entry to verify its copied-content provenance [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448) | Memory export cannot verify copied-content provenance |  | [BR-MEM-91](fn-rules--cap-76e1076d) |
| E25 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-77](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-OWN-11](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Open Questions

- +11 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)



### UC-MEM-07: Get memory privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-07 | Give a workspace user read access to the memory privacy configuration for their workspace, with access checks and error handling applied. | User with default workspace read access | User with default workspace read access starts "Get memory privacy settings" on the screen | inferred [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |

- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

> Note: +4 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  participant d1 as Data MemoryPrivacyRecord
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>s1: Get memory privacy settings
  s1->>s1: checks
  s1->>d1: creates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L320-L320) [memory/routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L322-L322)

#### Main Flow

1. The User with default workspace read access starts the request to get the memory privacy configuration. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
2. The system checks the request's workspace, user, and access inputs before continuing. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates a Memory Privacy Setting record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
4. The system calculates the target excess, final sequence, and floor values. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E18 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E21 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E22 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E23 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E24 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |
| E25 | Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the replay event byte limit in UTF-8 bytes [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) | Replay event exceeds its byte limit |  | [BR-GEN-2050](fn-rules--cap-gen) |


#### Postconditions

- The system creates a Memory Privacy Setting record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
- The system may create, delete, or update replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-64](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Open Questions

- +4 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)



### UC-MEM-15: Update memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-15 | The system updates Memory. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Save" on Memory list | inferred [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |

- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

> Note: +24 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
> Note: flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Memory list
  participant s1 as System
  participant d1 as Data Memory
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Save
  u1->>s1: Update memory
  s1->>s1: checks
  s1->>d1: updates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L163-L163) [memory/routes.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L165-L165)

#### Main Flow

1. The user with account write and default workspace write access chooses Save on the Memory list. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
2. The system checks that the request does not break this rule: Memory not found or not active. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the memory record. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
4. The system calculates the excess, final sequence, and floor targets. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Memory provenance is not verifiable" when the memory provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the memory provenance contains fields beyond the allowed conversation, message, source, document, document version, chunk and origin references [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Memory source provenance is not verifiable" when a source identifier is supplied but cannot be verified as a valid source identifier [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document nor the chat evidence is verifiable [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |
| E20 | Rejected with "Memory evidence changed while it was being updated" when the memory's evidence provenance changed after it was loaded for update [memory/_service.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L372-L373) | Memory evidence changed while it was being updated |  | [BR-MEM-70](fn-rules--cap-76e1076d) |
| E21 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E23 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |


#### Postconditions

- The system updates the memory record. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-06](fn-rules--cap-76e1076d), [BR-MEM-10](fn-rules--cap-76e1076d), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-70](fn-rules--cap-76e1076d), [BR-MEM-78](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Open Questions

- +24 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-02: create mcp connection mcp connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-02 | The system creates mcp connection. | Visitor | Visitor starts "create mcp connection mcp connection" on Settings mcp page | inferred [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

> Note: +12 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpConnection
  participant d2 as Data connection
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>u1: create mcp connection McpConnection
  u1->>s1: create mcp connection McpConnection
  s1->>s1: checks
  s1->>d1: creates
  Note over d2: status set from request
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Bearer authentication requires a creden…
  end
  break rejected
  s1-->>u1: Specify exactly one endpoint or deploym…
  end
  break rejected
  s1-->>u1: stdio profiles cannot use bearer authen…
  end
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Main Flow

1. Visitor starts "create mcp connection mcp connection" on Settings mcp page. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
2. The system checks that the request does not break this rule: Bearer authentication requires a credential; Plain HTTP MCP endpoints cannot use bearer authentication; Specify exactly one endpoint or deployment profile. [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
3. The system creates mcp connection. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
4. The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Bearer authentication requires a credential" when the authentication method is bearer and the credential operation is remove [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) | Bearer authentication requires a credential |  | [BR-MEM-121](fn-rules--cap-76e1076d) |
| E3 | Rejected with "Specify exactly one endpoint or deployment profile" when neither or both of an endpoint and a deployment profile are specified [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71) | Specify exactly one endpoint or deployment profile |  | [BR-MEM-39](fn-rules--cap-76e1076d) |
| E4 | Rejected with "stdio profiles cannot use bearer authentication or supplied credentials" when the connection uses the stdio transport and either the authentication method is anything other than "none" or the credential update action is "replace" [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79) | stdio profiles cannot use bearer authentication or supplied credentials |  | [BR-MEM-125](fn-rules--cap-76e1076d) |
| E5 | Rejected with "HTTP requires endpoint and stdio requires deployment profile" when the transport being streamable HTTP does not match whether an endpoint is supplied [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73) | HTTP requires endpoint and stdio requires deployment profile |  | [BR-MEM-40](fn-rules--cap-76e1076d) |
| E6 | Rejected with "Unauthenticated connections cannot set a bearer credential" when the authentication method is "none" and the credential update action is "replace" [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85) | Unauthenticated connections cannot set a bearer credential |  | [BR-MEM-122](fn-rules--cap-76e1076d) |
| E7 | Rejected with "MCP stdio deployment profile is unavailable" when the deployment profile is missing or not enabled [tools/mcp_profiles.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_profiles.py#L155-L156) [tools/mcp_management_routes.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L114-L114) | 503: MCP stdio deployment profile is unavailable |  | [BR-GEN-3146](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E12 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E15 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E16 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E17 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E18 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E19 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E21 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E23 | If the condition is not met, the system shows "MCP connection input is invalid". [tools/mcp_repository.py:236-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L236-L237) [tools/mcp_management_routes.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L147-L147) | 422: MCP connection input is invalid |  | [BR-MEM-55](fn-rules--cap-76e1076d), [BR-MEM-97](fn-rules--cap-76e1076d), [BR-MEM-89](fn-rules--cap-76e1076d), [BR-MEM-85](fn-rules--cap-76e1076d), [BR-MEM-59](fn-rules--cap-76e1076d), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen) |
| E24 | Rejected with "MCP connection not found" when the MCP connection is not found [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) | MCP connection not found |  | [BR-GEN-3371](fn-rules--cap-gen) |
| E25 | Rejected with "Connection revision conflict" when the stored connection revision differs from the expected revision [tools/mcp_repository.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L273-L274)  | 409: MCP connection catalog is full or busy; update an existing connection or retry |  | [BR-GEN-3396](fn-rules--cap-gen) |


#### Postconditions

- The system creates mcp connection. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
- The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3146](fn-rules--cap-gen), [BR-GEN-3371](fn-rules--cap-gen), [BR-GEN-3396](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4435](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-01](fn-rules--cap-76e1076d), [BR-MEM-100](fn-rules--cap-76e1076d), [BR-MEM-101](fn-rules--cap-76e1076d), [BR-MEM-119](fn-rules--cap-76e1076d), [BR-MEM-120](fn-rules--cap-76e1076d), [BR-MEM-121](fn-rules--cap-76e1076d), [BR-MEM-122](fn-rules--cap-76e1076d), [BR-MEM-125](fn-rules--cap-76e1076d), [BR-MEM-142](fn-rules--cap-76e1076d), [BR-MEM-17](fn-rules--cap-76e1076d), [BR-MEM-21](fn-rules--cap-76e1076d), [BR-MEM-22](fn-rules--cap-76e1076d), [BR-MEM-37](fn-rules--cap-76e1076d), [BR-MEM-39](fn-rules--cap-76e1076d), [BR-MEM-40](fn-rules--cap-76e1076d), [BR-MEM-54](fn-rules--cap-76e1076d), [BR-MEM-55](fn-rules--cap-76e1076d), [BR-MEM-59](fn-rules--cap-76e1076d), [BR-MEM-65](fn-rules--cap-76e1076d), [BR-MEM-73](fn-rules--cap-76e1076d), [BR-MEM-83](fn-rules--cap-76e1076d), [BR-MEM-85](fn-rules--cap-76e1076d), [BR-MEM-89](fn-rules--cap-76e1076d), [BR-MEM-97](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Open Questions

- +12 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)



### UC-MEM-03: Create memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-03 | Allow an authorized user to create a memory from the Memory list, with its provenance and replay state verified before it is saved. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Cancel" on Memory list | inferred [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |

- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

> Note: +23 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
> Note: flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Memory list
  participant s1 as System
  participant d1 as Data Memory
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Cancel
  u1->>s1: Create memory
  s1->>s1: checks
  Note over d1: status: any -> active
  s1->>d1: creates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L110-L110) [memory/routes.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L112-L112)

#### Main Flow

1. On the Memory list, the user with account write and default workspace write access chooses Cancel. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
2. The system checks the request before any change is made. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The memory moves to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
4. The system creates the memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
5. The system calculates the excess items in the final sequence, rounding down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Memory provenance is not verifiable" when the memory provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the memory provenance contains fields beyond the allowed conversation, message, source, document, document version, chunk and origin references [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Memory source provenance is not verifiable" when a source identifier is supplied but cannot be verified as a valid source identifier [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document nor the chat evidence is verifiable [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |
| E20 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E22 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E25 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |


#### Postconditions

- The memory moves to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- The system creates the memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-03](fn-rules--cap-76e1076d), [BR-MEM-08](fn-rules--cap-76e1076d), [BR-MEM-09](fn-rules--cap-76e1076d), [BR-MEM-106](fn-rules--cap-76e1076d), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-134](fn-rules--cap-76e1076d), [BR-MEM-27](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Open Questions

- +23 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-01: Accept memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-01 | The system creates/updates Memory. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Save" on Memory list | inferred [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |

- Side effects: Memory [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

> Note: +26 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
> Note: flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Memory list
  participant s1 as System
  participant d1 as Data Memory , MemoryCandidate
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Save
  u1->>s1: Accept memory candidate
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:397-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L397-L397) [memory/routes.py:399-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L399-L399)

#### Main Flow

1. The User with account write and default workspace write access chooses Save on the Memory list to accept a memory candidate. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
2. The system checks that the request does not break this rule: Candidate not found or not pending. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates/updates Memory. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
4. The system calculates the target excess, final sequence, and floor for the replay. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Memory provenance is not verifiable" when the memory provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the memory provenance contains fields beyond the allowed conversation, message, source, document, document version, chunk and origin references [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Memory source provenance is not verifiable" when a source identifier is supplied but cannot be verified as a valid source identifier [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document nor the chat evidence is verifiable [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |
| E20 | Rejected with "Candidate evidence changed while it was being accepted" when the candidate's evidence provenance differs from the provenance expected at acceptance [memory/_service.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1208-L1209) | Candidate evidence changed while it was being accepted |  | [BR-MEM-49](fn-rules--cap-76e1076d) |
| E21 | Rejected with "Candidate evidence is removed or unavailable" when the verified candidate read returns nothing [memory/_service.py:1210-1216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1210-L1216) | Candidate evidence is removed or unavailable |  | [BR-MEM-46](fn-rules--cap-76e1076d) |
| E22 | Rejected with "Memory export cannot verify copied-content provenance" when the copied-content provenance contains keys outside the export allowlist and the memory is not manual [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203) | Memory export cannot verify copied-content provenance |  | [BR-MEM-109](fn-rules--cap-76e1076d) |
| E23 | Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message, or source reference present in the export cannot be matched to the parsed record, or the origin is present but is not a string equal to 'agent' or 'model' [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244) | Memory export cannot verify copied-content provenance |  | [BR-MEM-90](fn-rules--cap-76e1076d) |
| E24 | Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the provenance has no document version or no chunk identifier [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314) | invariant violated: prov.version_id and prov.chunk_id must not be None |  | [BR-MEM-108](fn-rules--cap-76e1076d) |
| E25 | Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335) | Memory document evidence was removed or is being purged |  | [BR-MEM-92](fn-rules--cap-76e1076d) |


#### Postconditions

- The system creates/updates Memory. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
- The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-105](fn-rules--cap-76e1076d), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-46](fn-rules--cap-76e1076d), [BR-MEM-49](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-76](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Open Questions

- +26 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-11: Reject memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-11 | The system verifies response. | User (not determined) | User (not determined) chooses "Save" on Memory list | inferred [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Memory list
  participant s1 as System
  participant x1 as POST /api/v1/memories/candidates/ id /r…
  a1->>u1: Save
  u1->>s1: Reject memory candidate
  s1->>x1: POST /api/v1/memories/candidates/ id /r…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Main Flow

1. The user chooses Save on the Memory list screen to reject a memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
2. The system sends a request to reject the selected memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to reject the selected memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)



### UC-MEM-12: Replace MCP capability grants

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-12 | The system creates/updates mcp capability grant. | User (not determined) | User (not determined) starts "Replace MCP capability grants" on Settings mcp page | inferred [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

> Note: +10 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpCapabilityGrant
  participant d2 as Data ReplayHead , ReplayRecord
  participant d3 as Data McpCapability , McpConnection , Mc…
  a1->>u1: Replace MCP capability grants
  u1->>s1: Replace MCP capability grants
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
  s1->>d3: reads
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
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Main Flow

1. A user starts replacing the MCP grants from the MCP settings page. [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
2. The system checks that a valid workspace ID is provided and that the MCP connection or discovery has not changed, asking the user to reload and retry if it has, and rejects the request if the MCP grant selection is invalid. [tools/mcp_schemas.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L240-L240) [tools/mcp_schemas.py:242-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L242-L242)
3. The system creates or updates the MCP capability grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
4. The system calculates the excess grants, the final sequence, and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
6. The system reads the external tool capabilities, the MCP connection, and the MCP discovery. [tools/mcp_repository.py:1166-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1166-L1175) [tools/mcp_repository.py:1075-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1075-L1085)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Grant expiry must be in the future" when the normalized expiry time is at or before the current UTC time [tools/mcp_schemas.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L213-L214) | Grant expiry must be in the future |  | [BR-MEM-79](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Grant expiry must include a timezone" when the grant expiry has no timezone information [tools/mcp_schemas.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L210-L211) | Grant expiry must include a timezone |  | [BR-MEM-131](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Grant destination scope exceeds its aggregate size limit" when the combined UTF-8 byte length of the grant's destinations exceeds 1_024 bytes [tools/mcp_schemas.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L232-L233) | Grant destination scope exceeds its aggregate size limit |  | [BR-MEM-130](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Collection grants must be reviewed as read-only" when the grant purpose is collection and the risk is not read-only [tools/mcp_schemas.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L222-L223) | Collection grants must be reviewed as read-only |  | [BR-MEM-123](fn-rules--cap-76e1076d) |
| E20 | Rejected with "Grant destinations must be nonempty strings of at most 255 characters" when any destination is empty or longer than 255 characters [tools/mcp_schemas.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L228-L231) | Grant destinations must be nonempty strings of at most 255 characters |  | [BR-MEM-44](fn-rules--cap-76e1076d) |
| E21 | Rejected with "Grant scopes must not contain duplicates" when the grant's source scopes or destination scopes contain a duplicate value [tools/mcp_schemas.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L224-L227) | Grant scopes must not contain duplicates |  | [BR-MEM-74](fn-rules--cap-76e1076d) |
| E22 | Rejected with "Grant purpose and destinations must be explicit" when the grant purpose is neither chat nor collection, or no destinations are given [tools/mcp_schemas.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L220-L221) | Grant purpose and destinations must be explicit |  | [BR-MEM-124](fn-rules--cap-76e1076d) |
| E23 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E24 | Rejected with "MCP connection not found" when the MCP connection is not found [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) | MCP connection not found |  | [BR-GEN-3371](fn-rules--cap-gen) |
| E25 | If the MCP connection revision no longer matches the expected revision, the system stops with the message "MCP connection or discovery changed; reload and retry". [tools/mcp_repository.py:615-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L615-L616) [tools/mcp_management_routes.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L406-L406) | 409: MCP connection or discovery changed; reload and retry |  | [BR-MEM-52](fn-rules--cap-76e1076d), [BR-MEM-57](fn-rules--cap-76e1076d), [BR-MEM-38](fn-rules--cap-76e1076d), [BR-MEM-71](fn-rules--cap-76e1076d) |


#### Postconditions

- The system creates or updates the MCP capability grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-132](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-1951](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3146](fn-rules--cap-gen), [BR-GEN-3371](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4399](fn-rules--cap-gen), [BR-GEN-4435](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-113](fn-rules--cap-76e1076d), [BR-MEM-123](fn-rules--cap-76e1076d), [BR-MEM-124](fn-rules--cap-76e1076d), [BR-MEM-13](fn-rules--cap-76e1076d), [BR-MEM-130](fn-rules--cap-76e1076d), [BR-MEM-131](fn-rules--cap-76e1076d), [BR-MEM-132](fn-rules--cap-76e1076d), [BR-MEM-145](fn-rules--cap-76e1076d), [BR-MEM-148](fn-rules--cap-76e1076d), [BR-MEM-15](fn-rules--cap-76e1076d), [BR-MEM-150](fn-rules--cap-76e1076d), [BR-MEM-151](fn-rules--cap-76e1076d), [BR-MEM-18](fn-rules--cap-76e1076d), [BR-MEM-32](fn-rules--cap-76e1076d), [BR-MEM-33](fn-rules--cap-76e1076d), [BR-MEM-34](fn-rules--cap-76e1076d), [BR-MEM-36](fn-rules--cap-76e1076d), [BR-MEM-38](fn-rules--cap-76e1076d), [BR-MEM-44](fn-rules--cap-76e1076d), [BR-MEM-52](fn-rules--cap-76e1076d), [BR-MEM-57](fn-rules--cap-76e1076d), [BR-MEM-71](fn-rules--cap-76e1076d), [BR-MEM-74](fn-rules--cap-76e1076d), [BR-MEM-75](fn-rules--cap-76e1076d), [BR-MEM-79](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [tools/mcp_schemas.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L183-L183)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Open Questions

- +10 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)



### UC-MEM-16: Save memory privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-16 | Let an authorized user save memory privacy settings for a workspace so that memory handling follows the chosen privacy configuration. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Save memory settings" on Memory privacy settings | inferred [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |

- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

> Note: +3 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Memory privacy settings
  participant s1 as System
  participant d1 as Data MemoryPrivacyRecord
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Save memory settings
  u1->>s1: Save memory privacy settings
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:341-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L341-L341) [memory/routes.py:343-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L343-L343)

#### Main Flow

1. The user with account write and default workspace write access opens the Memory privacy settings screen, chooses Save memory settings, and updates the memory privacy configuration in the Memory Privacy Setting. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the Memory Privacy Setting. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
4. The system calculates the target values for excess, final sequence, and floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E18 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E21 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E22 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E23 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E24 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |
| E25 | Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the replay event byte limit in UTF-8 bytes [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) | Replay event exceeds its byte limit |  | [BR-GEN-2050](fn-rules--cap-gen) |


#### Postconditions

- The system creates or updates the Memory Privacy Setting. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
- The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Open Questions

- +3 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)



### UC-MEM-17: list memories

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-17 | not stated | User with default workspace read access | User with default workspace read access starts "list memories" on Memory list | inferred [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |

> Note: +15 more in the rule catalogue [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant u1 as UI Memory list
  participant s1 as System
  a1->>u1: list memories
  u1->>s1: list memories
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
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

[knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L71-L71) [memory/routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L73-L73)

#### Main Flow

1. User with default workspace read access starts "list memories" on Memory list. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "Cursor must be unpadded". [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) | Cursor must be unpadded |  | [BR-GEN-808](fn-rules--cap-gen) |
| E18 | If the condition is not met, the system shows "Cursor is not canonical URL-safe base64". [core/pagination.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L25-L26) | Cursor is not canonical URL-safe base64 |  | [BR-OTH-66](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the system shows "Cursor must contain a timestamp and UUID". [core/pagination.py:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L28-L33) | Cursor must contain a timestamp and UUID |  | [BR-OTH-191](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the system shows "Cursor timestamp must include a timezone". [core/pagination.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L36-L37) | Cursor timestamp must include a timezone |  | [BR-OTH-237](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the system shows "Cursor binding does not match". [memory/_common.py:131-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L131-L139) | Cursor binding does not match |  | [BR-MEM-47](fn-rules--cap-76e1076d) |
| E22 | If the condition is not met, the system shows "Memory provenance is not verifiable". [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E23 | If the condition is not met, the system shows "Memory provenance contains unsupported copied fields". [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E24 | If the condition is not met, the system shows "Memory source provenance is not verifiable". [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E25 | If the condition is not met, the system shows "Memory copied-content evidence is not verifiable". [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |

- Internal checks: BR-MEM-80 [memory/_common.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L128)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-12](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-47](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-80](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Open Questions

- +15 more in the rule catalogue [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)



## Screens

| Screen | Route |
|---|---|
| Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257) | — |
| Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |

### Memory privacy settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Memory privacy settings</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Delete data</div><div style="font-size:12px;opacity:.7">Choose what the assistant remembers and how long chats are kept.</div><div style="font-size:12px;opacity:.7">Deleting permanently erases these records. This cannot be undone.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Store conversation history</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Let the assistant suggest memories</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Auto-accept memory suggestions</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete forgotten memories</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete rejected suggestions</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete conversation history</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save memory settings</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete selected data</span></div></div></div>

[settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) [settings/memory-privacy.tsx:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L110-L116)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Store conversation history | checkbox | — | — |
| Let the assistant suggest memories | checkbox | — | — |
| Auto-accept memory suggestions | checkbox | — | — |
| Delete forgotten memories | checkbox | — | — |
| Delete rejected suggestions | checkbox | — | — |
| Delete conversation history | checkbox | — | — |
| Save memory settings | button (primary) | — | UC-MEM-16 |
| Delete selected data | button | `purgeForgotten \|\| purgeRejected \|\| purgeHistory` | [UC-MEM-10](fn-uc--UC-MEM-10) |

### Memory list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Memory list</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Add memory</div><div style="font-weight:700;margin:4px 0">Edit memory</div><div style="font-weight:700;margin:4px 0">Selective memory</div><div style="font-size:12px;opacity:.7">Facts, preferences, and instructions you want your assistant to remember.</div><div style="font-size:12px;opacity:.7">Memories guide answers but are never cited as source evidence.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Content *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Content must be between 1 and MAX_MEMORY_CONTENT_LENGTH characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Rationale</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Rationale must be at most MAX_REASON_LENGTH characters long</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">New memory</span></div></div></div>

[knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257) [knowledge/memory-list.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L39-L39)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Type | select | — | — |
| Content * | text | BR-MEM-08 | — |
| Rationale | text | BR-MEM-27 | — |
| Cancel | button (primary) | — | UC-MEM-03 |
| Save | button | `create.isPending \|\| !content.trim()` | [UC-MEM-06](fn-uc--UC-MEM-06) |
| New memory | button | — | — |

## Data

```mermaid
erDiagram
  e1["McpCapability"] {
    UUID id
    UUID discovery_id
    str kind
    str remote_key
    dictstr descriptor
    str descriptor_hash
  }
  e2["McpCapabilityGrant"] {
    UUID id
    UUID connection_id
    UUID capability_id
    str descriptor_hash
    int reviewed_connection_revision
    str reviewed_profile_hash
    int grant_revision
    str purpose
  }
  e3["McpDiscovery"] {
    UUID workspace_id
    UUID id
    UUID connection_id
    int connection_revision
    str negotiated_protocol
    dictstr server_info
    str schema_set_hash
    str deployment_profile_hash
  }
  e4["Memory"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    str content
    str memory_type
    dictstr provenance
    float confidence
    str status "state"
  }
  e5["MemoryCandidate"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    str content
    str memory_type
    dictstr provenance
    float confidence
    str status "state"
  }
  e6["MemoryPrivacyRecord"] {
    UUID workspace_id
    int owner_id
    bool store_conversation_history
    bool store_agent_memory
  }
  e7["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
```

[tools/models.py:286-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L286-L310) [tools/models.py:313-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L313-L368)

## Rules

The business rules of this feature are listed in [Business Rules: Owner-scoped selective memory and privacy management](fn-rules--cap-76e1076d): 133 validation, 9 state, 2 calculation, 8 integrity [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) [memory/schemas.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L123-L123).

## Traceability

| Use case | Code |
|---|---|
| UC-MEM-04 | `delete_memory` [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-08 | `get_memory` [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-09 | `invalidate_memory` [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-14 | `supersede_memory` [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-07 | `getMemoryPrivacyConfig` [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEM-13 | `saveMcpConnection` [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-MEM-15 | `updateMemory` [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | `createMcpConnection` [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-MEM-05 | `discoverMcpConnection` [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-MEM-03 | `createMemory` [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | `acceptMemoryCandidate` [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-11 | `rejectMemoryCandidate` [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-06 | `forgetMemory` [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-10 | `purgeMemoryData` [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-12 | `replaceMcpGrants` [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
| UC-MEM-16 | `updateMemoryPrivacyConfig` [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEM-17 | — [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |
