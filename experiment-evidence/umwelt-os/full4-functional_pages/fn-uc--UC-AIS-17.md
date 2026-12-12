# UC-AIS-17: Save retention settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-17 | The system creates/updates RetentionSettingsRecord. | owner | owner starts "Save retention settings" on Lifecycle settings | inferred [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) |

- Side effects: ModuleLifecycleRecord [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

> Note: +20 more in the rule catalogue [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
> Note: flow may be incomplete [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI Lifecycle settings
  participant s1 as System
  participant d1 as Data AuthSession , ModuleLifecycleRecor…
  participant d2 as Data RetentionSettingsRecord
  participant d3 as Data ModuleLifecycleRecord
  a1->>u1: Save retention settings
  u1->>s1: Save retention settings
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: writes
  s1->>d3: creates
  s1->>d3: reads
  s1->>d3: updates
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Preconditions

- Only owner can run this use case. [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Requires owner, workspace read, workspace write. [observability/routes.py:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L55-L55) [settings/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L103-L103)

## Main Flow

1. owner opens Lifecycle settings and chooses "['Save retention', 'toggle module', 'use lifecycle settings controller']". [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
2. The system checks that the workspace session is available and that a session digest is provided. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system reads Login session, ModuleLifecycleRecord, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates or updates the retention settings record. [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280)
5. The system calculates the row configuration revision. [settings/lifecycle.py:279-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L279-L279)
6. The system creates a module lifecycle record. [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178)
7. The system reads the module lifecycle record. [settings/lifecycle.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L179-L187)
8. The system updates the module lifecycle record. [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211)
9. The system calculates the row configuration revision. [settings/lifecycle.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L210-L210)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E9 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E10 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E11 | Rejected with "Authentication required" when the caller's scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) | Authentication required |  | [BR-GEN-3444](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E13 | Rejected with "Explicit configured multi-workspace flag is required" when the type of the multi-workspace enabled setting is not bool [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) | Explicit configured multi-workspace flag is required |  | [BR-GEN-2217](fn-rules--cap-gen) |
| E14 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E15 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E16 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E17 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E18 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E19 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E22 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |


## Postconditions

- The system creates or updates the retention settings record. [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280)
- The system creates a module lifecycle record. [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178)
- The system updates the module lifecycle record. [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211)

## Business Rules

[BR-AIS-01](fn-rules--cap-f165507e), [BR-AIS-12](fn-rules--cap-f165507e), [BR-AIS-13](fn-rules--cap-f165507e), [BR-AIS-26](fn-rules--cap-f165507e), [BR-AIS-31](fn-rules--cap-f165507e), [BR-AIS-49](fn-rules--cap-f165507e), [BR-AIS-64](fn-rules--cap-f165507e), [BR-AIS-65](fn-rules--cap-f165507e), [BR-AIS-66](fn-rules--cap-f165507e), [BR-AIS-67](fn-rules--cap-f165507e), [BR-AIS-75](fn-rules--cap-f165507e), [BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68)

## Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Open Questions

- +20 more in the rule catalogue [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- flow may be incomplete [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Traceability

| Item | Code |
|---|---|
| S1 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |
| S2 | `useWorkspaceSession` [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/schemas.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L104-L104) |
| S3 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) |
| S4 | `save_retention_settings` [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280) |
| S5 | `save_retention_settings` [settings/lifecycle.py:279-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L279-L279) |
| S6 | `save_module_lifecycle` [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178) |
| S7 | `save_module_lifecycle` [settings/lifecycle.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L179-L187) |
| S8 | `save_module_lifecycle` [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211) |
| S9 | `save_module_lifecycle` [settings/lifecycle.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L210-L210) |
| E1 | `useWorkspaceSession` [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) |
| E2 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E11 | `scope_actor` [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) |
| E12 | `require_settings_scope` [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) |
| E13 | `require_settings_scope` [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) |
| E14 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E15 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E16 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E17 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E18 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E19 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E20 | `lock_account_admission` [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) |
| E21 | `lock_account_admission` [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) |
| E22 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E23 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E24 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E25 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| UC-AIS-17 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |

> Coverage: the analysed code path for this use case is incomplete.
