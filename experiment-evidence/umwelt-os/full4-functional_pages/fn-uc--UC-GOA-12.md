# UC-GOA-12: Search or run a command

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-12 | The system validates the request. | Signed-in user | Signed-in user chooses "Search or run a command" on Command palette | inferred [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |

> Note: +8 more in the rule catalogue [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
> Note: flow may be incomplete [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Command palette
  participant s1 as System
  participant d1 as Data WorkspaceShare
  a1->>u1: Search or run a command
  u1->>s1: Search or run a command
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1->>s1: checks membership revision
  s1->>d1: reads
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

[search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Main Flow

1. The signed-in user opens the command palette and chooses to search or run a command. [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
2. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
5. The system processes the search or command request for the workspace. [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)
6. The system calculates the excerpt for the ranked chunk ID. [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012) [search/public.py:941-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L941-L941)
7. The system reads the workspace share records. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718)
8. The system checks that a session digest is included with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a workspace context [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) | invariant violated: unexpected type for workspace |  | [BR-GOA-97](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "Remote search requires current source-generation fences" when the destination is remote and no current source-generation fences are supplied [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051) | Remote search requires current source-generation fences |  | [BR-GOA-58](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "Workspace owner required" when the requester is a member and the search destination is not local or source generation fences are provided [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054) | Workspace owner required |  | [BR-GOA-87](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | Rejected with "invariant violated: unexpected type for scope" when the caller's scope is not a workspace context [search/public.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L140-L141) | invariant violated: unexpected type for scope |  | [BR-GEN-2706](fn-rules--cap-gen) |
| E15 | Rejected with "Owner scope has no share grants" when the caller's role is owner [workspaces/public.py:679-680](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L679-L680) | Owner scope has no share grants |  | [BR-GEN-3458](fn-rules--cap-gen) |
| E16 | Rejected with "Cursor does not match this query" when the cursor's scope does not match, its offset is negative or beyond the maximum, or it does not re-encode to the same cursor [core/pagination.py:147-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L147-L153) | Cursor does not match this query |  | [BR-GOA-64](fn-rules--cap-3f0d8680) |
| E17 | Rejected with "Saved endpoint is denied by deployment network policy" when the saved endpoint is denied by deployment network policy [search/public.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L775-L776) | Saved endpoint is denied by deployment network policy |  | [BR-GOA-57](fn-rules--cap-3f0d8680) |
| E18 | Rejected with "No permitted active embedding generation" when the embedding generation is missing, its dimensions or mapping is missing, or the policy does not allow embeddings [search/public.py:777-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L777-L783) | No permitted active embedding generation |  | [BR-GOA-65](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "Previous generation has no recorded embedding provider" when the generation is a previous generation and no embedding provider is recorded for it [search/public.py:792-793](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L792-L793) | Previous generation has no recorded embedding provider |  | [BR-GOA-101](fn-rules--cap-3f0d8680) |
| E20 | Rejected with "Previous generation has no recorded embedding provider" when the previous generation has no recorded embedding provider or no recorded dimensions [indexing/_common.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L371-L372) | Previous generation has no recorded embedding provider |  | [BR-GOA-66](fn-rules--cap-3f0d8680) |
| E21 | Rejected with "Invalid embedding response" when the embedding response is not a structured object, or its data is not a list holding exactly 1 entry [indexing/_common.py:259-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L259-L264) | Invalid embedding response |  | [BR-GOA-94](fn-rules--cap-3f0d8680) |
| E22 | Rejected with "Embedding response model identity is invalid" when the returned embedding model identity is present but is not a non-blank text value [indexing/_common.py:266-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L266-L269) | Embedding response model identity is invalid |  | [BR-GOA-105](fn-rules--cap-3f0d8680) |
| E23 | Rejected with "Invalid embedding response" when the response row is not an object or its embedding is not a list [indexing/_common.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L271-L272) | Invalid embedding response |  | [BR-GOA-95](fn-rules--cap-3f0d8680) |
| E24 | Rejected with "Embedding dimensions do not match the index generation" when the embedding vector length is not between 1 and the maximum vector dimensions or the expected index dimensions are set and differ from the vector length [indexing/_common.py:274-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L274-L278) | Embedding dimensions do not match the index generation |  | [BR-GOA-92](fn-rules--cap-3f0d8680) |
| E25 | Rejected with "Embedding contains invalid values" when an embedding value is a boolean or is not a number [indexing/_common.py:283-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L283-L284) | Embedding contains invalid values |  | [BR-GOA-71](fn-rules--cap-3f0d8680) |


## Business Rules

[BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2706](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3458](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4244](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GOA-08](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-102](fn-rules--cap-3f0d8680), [BR-GOA-104](fn-rules--cap-3f0d8680), [BR-GOA-105](fn-rules--cap-3f0d8680), [BR-GOA-122](fn-rules--cap-3f0d8680), [BR-GOA-145](fn-rules--cap-3f0d8680), [BR-GOA-16](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-GOA-35](fn-rules--cap-3f0d8680), [BR-GOA-36](fn-rules--cap-3f0d8680), [BR-GOA-56](fn-rules--cap-3f0d8680), [BR-GOA-57](fn-rules--cap-3f0d8680), [BR-GOA-58](fn-rules--cap-3f0d8680), [BR-GOA-60](fn-rules--cap-3f0d8680), [BR-GOA-64](fn-rules--cap-3f0d8680), [BR-GOA-65](fn-rules--cap-3f0d8680), [BR-GOA-66](fn-rules--cap-3f0d8680), [BR-GOA-71](fn-rules--cap-3f0d8680), [BR-GOA-72](fn-rules--cap-3f0d8680), [BR-GOA-85](fn-rules--cap-3f0d8680), [BR-GOA-86](fn-rules--cap-3f0d8680), [BR-GOA-87](fn-rules--cap-3f0d8680), [BR-GOA-89](fn-rules--cap-3f0d8680), [BR-GOA-90](fn-rules--cap-3f0d8680), [BR-GOA-92](fn-rules--cap-3f0d8680), [BR-GOA-94](fn-rules--cap-3f0d8680), [BR-GOA-95](fn-rules--cap-3f0d8680), [BR-GOA-97](fn-rules--cap-3f0d8680), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [search/public.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L140-L141)

## Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Open Questions

- +8 more in the rule catalogue [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- flow may be incomplete [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Traceability

| Item | Code |
|---|---|
| S1 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| S2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| S4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| S5 | — [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S6 | `_fuse_rankings` [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012) [search/public.py:941-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L941-L941) |
| S7 | `read_resource_grants` [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718) |
| S8 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E10 | `_member_fence` [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) |
| E11 | `search` [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051) |
| E12 | `search` [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054) |
| E13 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E14 | `_member_grants` [search/public.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L140-L141) |
| E15 | `granted_resource_ids` [workspaces/public.py:679-680](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L679-L680) |
| E16 | `decode_scoped_offset` [core/pagination.py:147-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L147-L153) |
| E17 | `_hybrid_vector_candidates` [search/public.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L775-L776) |
| E18 | `_hybrid_vector_candidates` [search/public.py:777-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L777-L783) |
| E19 | `_hybrid_vector_candidates` [search/public.py:792-793](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L792-L793) |
| E20 | `previous_generation_authority` [indexing/_common.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L371-L372) |
| E21 | `embedding_values` [indexing/_common.py:259-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L259-L264) |
| E22 | `embedding_values` [indexing/_common.py:266-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L266-L269) |
| E23 | `embedding_values` [indexing/_common.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L271-L272) |
| E24 | `embedding_values` [indexing/_common.py:274-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L274-L278) |
| E25 | `embedding_values` [indexing/_common.py:283-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L283-L284) |
| UC-GOA-12 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |

> Coverage: the analysed code path for this use case is incomplete.
