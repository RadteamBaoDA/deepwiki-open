# UC-OWN-08: Read live map events for a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-08 | The system reads Account owner. | User with workspace observer read access | GET /api/v1/live-map/events | inferred [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

> Note: +17 more in the rule catalogue [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data Owner
  a1->>s1: Read live map events for a workspace
  s1->>s1: validates the request
  s1->>s1: checks actor user id
  s1->>s1: checks workspace owner user id
  s1->>d1: reads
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
  Note over s1: 21 more exceptions: see table
```

[dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Preconditions

- Requires workspace observer read. [dashboard/live_map_routes.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L318-L318)

## Main Flow

1. User with workspace observer read access calls GET /api/v1/live-map/events. [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
2. The request inputs are checked against the required formats and length limits, including a source generation of at least 1 and the source generation value limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
6. The system confirms that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
7. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Workspace not found" when the workspace is not an administrative read context and either is not a workspace context or its role is not owner [dashboard/live_map_routes.py:326-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L326-L329) | Workspace not found |  | [BR-OWN-94](fn-rules--cap-9056fbe1) |
| E8 | Rejected when the provider is not one of the live map providers (code provider_invalid) [dashboard/live_map_routes.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L330-L331) | http exception |  | [BR-OWN-113](fn-rules--cap-9056fbe1) |
| E9 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E15 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace not found" when the acting user's membership role is neither owner nor member, its revision is not positive, or its owner link is inconsistent with that role [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) | Workspace not found |  | [BR-GEN-957](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace membership changed" when the acting user's membership role differs from the role in the scope [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) | Workspace membership changed |  | [BR-GEN-956](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace membership changed" when the acting user's membership revision differs from the membership revision in the scope [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) | Workspace membership changed |  | [BR-GEN-954](fn-rules--cap-gen) |
| E23 | Rejected when the caller is not a read-only admin workspace context and is either not a workspace context or its role is not owner [dashboard/live_credentials.py:237-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L237-L240) | forbidden error |  | [BR-GEN-2697](fn-rules--cap-gen) |
| E24 | Rejected with "Credential encryption unavailable" (condition: key ring raises ValueError, TypeError or UnicodeEncodeError) [dashboard/live_credentials.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L137-L138) | Credential encryption unavailable |  | [BR-GEN-1809](fn-rules--cap-gen) |
| E25 | Rejected with "Invalid binding" when the decrypted secret envelope does not match the requested workspace and revision, or its values are not a set of text fields from the allowed Live Map credential set [dashboard/live_credentials.py:156-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L156-L163) | Invalid binding |  | [BR-GEN-1482](fn-rules--cap-gen) |


## Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1404](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1482](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1809](fn-rules--cap-gen), [BR-GEN-2327](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2697](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3187](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3703](fn-rules--cap-gen), [BR-GEN-3754](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3855](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-478](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OWN-03](fn-rules--cap-9056fbe1), [BR-OWN-05](fn-rules--cap-9056fbe1), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-113](fn-rules--cap-9056fbe1), [BR-OWN-139](fn-rules--cap-9056fbe1), [BR-OWN-20](fn-rules--cap-9056fbe1), [BR-OWN-21](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-OWN-49](fn-rules--cap-9056fbe1), [BR-OWN-56](fn-rules--cap-9056fbe1), [BR-OWN-72](fn-rules--cap-9056fbe1), [BR-OWN-74](fn-rules--cap-9056fbe1), [BR-OWN-94](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

## Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Open Questions

- +17 more in the rule catalogue [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Traceability

| Item | Code |
|---|---|
| S1 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22) [documents/_provider_fields.py:361-361](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_provider_fields.py#L361-L361) [providers/filings.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/filings.py#L38-L38) [dashboard/live_map_routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L322-L322) [dashboard/live_map_routes.py:319-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L319-L319) [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320) [dashboard/live_map_routes.py:314-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L314-L314) [dashboard/live_map_routes.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L321-L321) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) |
| S3 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| S4 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| S5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| S6 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S7 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E2 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E3 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `events` [dashboard/live_map_routes.py:326-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L326-L329) |
| E8 | `events` [dashboard/live_map_routes.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L330-L331) |
| E9 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E10 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E13 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E14 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E15 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E16 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E17 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E18 | `_check_access` [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) |
| E19 | `_check_access` [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) |
| E20 | `_check_access` [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) |
| E21 | `_check_access` [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) |
| E22 | `_check_access` [workspaces/access.py:226-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L226-L227) |
| E23 | `read_live_credentials` [dashboard/live_credentials.py:237-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L237-L240) |
| E24 | `_cipher` [dashboard/live_credentials.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L137-L138) |
| E25 | `_open_secrets` [dashboard/live_credentials.py:156-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L156-L163) |
| UC-OWN-08 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
