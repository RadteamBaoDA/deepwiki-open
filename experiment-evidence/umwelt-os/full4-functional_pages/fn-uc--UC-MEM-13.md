# UC-MEM-13: Save MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-13 | Save an MCP connection for the workspace so its external tool capabilities can be discovered and reviewed. | User (not determined) | User (not determined) submits Settings mcp page | inferred [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)

> Note: +13 more in the rule catalogue [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpConnection
  participant d2 as Data connection
  participant d3 as Data ReplayHead , ReplayRecord
  participant d4 as Data
  a1->>u1: Save MCP connection
  u1->>s1: Save MCP connection
  s1->>s1: checks
  s1->>d1: creates
  Note over d2: status set from request
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1->>d4: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: MCP stdio deployment profile is unavail…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)

## Main Flow

1. The user submits the save MCP connection form on the MCP settings page. [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)
2. The system checks that the request does not break this rule: MCP stdio deployment profile is unavailable; Connection was saved but runtime refresh is unavailable; MCP connection changed; reload and retry. [tools/mcp_schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L94-L94) [tools/mcp_profiles.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_profiles.py#L155-L156)
3. The system creates the new MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
4. The system moves the connection to the needs review state. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
5. The system calculates the final sequence for the excess target, rounding down to the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
7. The system reads the external tool capabilities, capability grants, and discovery results for the connection. [tools/mcp_repository.py:1075-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1075-L1085) [tools/mcp_repository.py:1102-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1102-L1108)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "MCP stdio deployment profile is unavailable" when the deployment profile is missing or not enabled [tools/mcp_profiles.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_profiles.py#L155-L156) | MCP stdio deployment profile is unavailable |  | [BR-GEN-3146](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E14 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | Rejected with "Bearer authentication requires a credential" when the authentication method is bearer and the credential operation is remove [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) | Bearer authentication requires a credential |  | [BR-MEM-121](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Specify exactly one endpoint or deployment profile" when neither or both of an endpoint and a deployment profile are specified [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71) | Specify exactly one endpoint or deployment profile |  | [BR-MEM-39](fn-rules--cap-76e1076d) |
| E19 | Rejected with "stdio profiles cannot use bearer authentication or supplied credentials" when the connection uses the stdio transport and either the authentication method is anything other than "none" or the credential update action is "replace" [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79) | stdio profiles cannot use bearer authentication or supplied credentials |  | [BR-MEM-125](fn-rules--cap-76e1076d) |
| E20 | Rejected with "HTTP requires endpoint and stdio requires deployment profile" when the transport being streamable HTTP does not match whether an endpoint is supplied [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73) | HTTP requires endpoint and stdio requires deployment profile |  | [BR-MEM-40](fn-rules--cap-76e1076d) |
| E21 | Rejected with "Unauthenticated connections cannot set a bearer credential" when the authentication method is "none" and the credential update action is "replace" [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85) | Unauthenticated connections cannot set a bearer credential |  | [BR-MEM-122](fn-rules--cap-76e1076d) |
| E22 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E23 | If the deployment profile hash is supplied with the connection input, the system reports that the MCP connection input is invalid. [tools/mcp_repository.py:236-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L236-L237)  | 422: MCP connection input is invalid |  | [BR-MEM-55](fn-rules--cap-76e1076d), [BR-MEM-60](fn-rules--cap-76e1076d), [BR-MEM-97](fn-rules--cap-76e1076d), [BR-MEM-89](fn-rules--cap-76e1076d), [BR-MEM-85](fn-rules--cap-76e1076d), [BR-MEM-59](fn-rules--cap-76e1076d), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen) |
| E24 | Rejected with "MCP connection not found" when the MCP connection is not found [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) | MCP connection not found |  | [BR-GEN-3371](fn-rules--cap-gen) |
| E25 | Rejected with "Connection revision conflict" when the stored connection revision differs from the expected revision [tools/mcp_repository.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L273-L274) [tools/mcp_management_routes.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L228-L228) | 409: MCP connection changed; reload and retry |  | [BR-GEN-3396](fn-rules--cap-gen) |


## Postconditions

- The system creates the new MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
- The system moves the connection to the needs review state. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-132](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-1951](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3146](fn-rules--cap-gen), [BR-GEN-3371](fn-rules--cap-gen), [BR-GEN-3396](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4399](fn-rules--cap-gen), [BR-GEN-4435](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-01](fn-rules--cap-76e1076d), [BR-MEM-100](fn-rules--cap-76e1076d), [BR-MEM-101](fn-rules--cap-76e1076d), [BR-MEM-111](fn-rules--cap-76e1076d), [BR-MEM-118](fn-rules--cap-76e1076d), [BR-MEM-120](fn-rules--cap-76e1076d), [BR-MEM-121](fn-rules--cap-76e1076d), [BR-MEM-122](fn-rules--cap-76e1076d), [BR-MEM-125](fn-rules--cap-76e1076d), [BR-MEM-142](fn-rules--cap-76e1076d), [BR-MEM-145](fn-rules--cap-76e1076d), [BR-MEM-148](fn-rules--cap-76e1076d), [BR-MEM-150](fn-rules--cap-76e1076d), [BR-MEM-151](fn-rules--cap-76e1076d), [BR-MEM-17](fn-rules--cap-76e1076d), [BR-MEM-19](fn-rules--cap-76e1076d), [BR-MEM-21](fn-rules--cap-76e1076d), [BR-MEM-22](fn-rules--cap-76e1076d), [BR-MEM-32](fn-rules--cap-76e1076d), [BR-MEM-33](fn-rules--cap-76e1076d), [BR-MEM-37](fn-rules--cap-76e1076d), [BR-MEM-39](fn-rules--cap-76e1076d), [BR-MEM-40](fn-rules--cap-76e1076d), [BR-MEM-54](fn-rules--cap-76e1076d), [BR-MEM-55](fn-rules--cap-76e1076d), [BR-MEM-59](fn-rules--cap-76e1076d), [BR-MEM-60](fn-rules--cap-76e1076d), [BR-MEM-63](fn-rules--cap-76e1076d), [BR-MEM-73](fn-rules--cap-76e1076d), [BR-MEM-83](fn-rules--cap-76e1076d), [BR-MEM-85](fn-rules--cap-76e1076d), [BR-MEM-89](fn-rules--cap-76e1076d), [BR-MEM-97](fn-rules--cap-76e1076d), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [tools/mcp_schemas.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L183-L183)

## Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)

## Open Questions

- +13 more in the rule catalogue [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116)

## Traceability

| Item | Code |
|---|---|
| S1 | `saveMcpConnection` [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| S2 | — [tools/mcp_schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L94-L94) [tools/mcp_profiles.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_profiles.py#L155-L156) [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) [tools/mcp_schemas.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L58-L58) [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56) [tools/mcp_schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L64-L64) [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) [tools/mcp_schemas.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L183-L183) [tools/mcp_schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L253-L253) [tools/models.py:296-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L296-L296) [tools/models.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L292-L292) [tools/models.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L321-L321) [tools/models.py:323-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L323-L323) [tools/models.py:246-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L246-L246) [tools/models.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L249-L249) [tools/mcp_management_routes.py:218-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L218-L225) [tools/mcp_management_routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L228-L231) |
| S3 | `save_connection` [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270) |
| S4 | `save_connection` [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277) |
| S5 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S6 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| S7 | `get_current_selection` [tools/mcp_repository.py:1075-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1075-L1085) [tools/mcp_repository.py:1102-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1102-L1108) [tools/mcp_repository.py:1111-1130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1111-L1130) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `StdioProfileCatalog.get_identity` [tools/mcp_profiles.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_profiles.py#L155-L156) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E12 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E13 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E14 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E15 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E16 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| E17 | `ConnectionDraft.validate_target` [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) |
| E18 | `ConnectionDraft.validate_target` [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71) |
| E19 | `ConnectionDraft.validate_target` [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79) |
| E20 | `ConnectionDraft.validate_target` [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73) |
| E21 | `ConnectionDraft.validate_target` [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85) |
| E22 | `require_workspace_owner` [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) |
| E23 | `save_connection` [tools/mcp_repository.py:236-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L236-L237)  [tools/mcp_repository.py:283-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L283-L289) [tools/mcp_credentials.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L33-L34) [tools/mcp_credentials.py:16-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L16-L17)  [tools/mcp_credentials.py:68-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L68-L76) [tools/mcp_repository.py:325-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L325-L326) [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) |
| E24 | `get_connection` [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) |
| E25 | `save_connection` [tools/mcp_repository.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L273-L274) [tools/mcp_management_routes.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L228-L228) |
| UC-MEM-13 | `saveMcpConnection` [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
