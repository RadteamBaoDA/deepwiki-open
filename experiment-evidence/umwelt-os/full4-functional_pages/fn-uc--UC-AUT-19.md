# UC-AUT-19: Save provider settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-19 | The system creates/deletes Live Map Credential, Live Map Terms Agreement. | User with workspace write access | User with workspace write access chooses "Save provider settings" on Live map config | inferred [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |

- Side effects: Live Map Terms Agreement [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)
- Side effects (conditional): Workspace [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)

> Note: +25 more in the rule catalogue [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Live map config
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data Workspace
  participant d3 as Data LiveMapCredential , LiveMapTerms
  participant d4 as Data
  a1->>u1: Save provider settings
  u1->>s1: Save provider settings
  s1->>s1: checks
  s1->>d1: reads
  opt may update Workspace
  s1->>d2: updates
  end
  s1->>d3: writes
  Note over d4: status set from request
  s1->>d4: updates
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

[dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)

## Preconditions

- Live Map Terms Agreement review_state is one of: pending. [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)
- Requires workspace write. [dashboard/live_config_routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L77-L77)

## Main Flow

1. The user with workspace write access chooses Save provider settings on the Live map config screen to put the Live Map Credential. [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)
2. The system checks that the credential is valid, that a session digest is present, and whether the live map settings have changed. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system may update the workspace. [workspaces/public.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L87-L88)
5. The system creates or deletes the Live Map Credential and the Live Map Terms Agreement. [dashboard/live_credentials.py:418-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L418-L425) [dashboard/live_credentials.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L365-L365)
6. The system moves the Live Map Terms Agreement from pending to approved, or keeps it pending. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)
7. The system calculates the row revision. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
8. The system updates the Live Map Credential. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "At least one setting is required" when no settings fields are changed in the request [dashboard/live_credentials.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L320-L321) | At least one setting is required |  | [BR-AUT-116](fn-rules--cap-5fb87755) |
| E6 | Rejected with "Invalid provider terms selection" when the provider terms selection repeats an accepted or revoked term, lists a term as both accepted and revoked, or includes a term that is not in the live terms catalog [dashboard/live_credentials.py:325-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L325-L331) | Invalid provider terms selection |  | [BR-AUT-73](fn-rules--cap-5fb87755) |
| E7 | Rejected with "Declared use is required" when provider terms are accepted while no declared use is given [dashboard/live_credentials.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L332-L333) | Declared use is required |  | [BR-AUT-57](fn-rules--cap-5fb87755) |
| E8 | Rejected when the selected provider's eligibility is personal and the declared use is not personal, or the eligibility is noncommercial and the declared use is commercial (code provider_terms_ineligible) [dashboard/live_credentials.py:336-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L336-L339) | conflict error |  | [BR-AUT-146](fn-rules--cap-5fb87755) |
| E9 | Rejected when terms review is confirmed while the caller is not an operator or lacks a non-blank terms evidence reference (code operator_review_required) [dashboard/live_credentials.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L340-L343) | forbidden error |  | [BR-AUT-179](fn-rules--cap-5fb87755) |
| E10 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [workspaces/public.py:68-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L68-L69) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E13 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E14 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E15 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E16 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E17 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E18 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E19 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E20 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E21 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E22 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E23 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E24 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |


## Postconditions

- The system may update the workspace. [workspaces/public.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L87-L88)
- The system creates or deletes the Live Map Credential and the Live Map Terms Agreement. [dashboard/live_credentials.py:418-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L418-L425) [dashboard/live_credentials.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L365-L365)
- The system moves the Live Map Terms Agreement from pending to approved, or keeps it pending. [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392)
- The system updates the Live Map Credential. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)

## Business Rules

[BR-AUT-116](fn-rules--cap-5fb87755), [BR-AUT-146](fn-rules--cap-5fb87755), [BR-AUT-159](fn-rules--cap-5fb87755), [BR-AUT-160](fn-rules--cap-5fb87755), [BR-AUT-179](fn-rules--cap-5fb87755), [BR-AUT-19](fn-rules--cap-5fb87755), [BR-AUT-195](fn-rules--cap-5fb87755), [BR-AUT-198](fn-rules--cap-5fb87755), [BR-AUT-199](fn-rules--cap-5fb87755), [BR-AUT-209](fn-rules--cap-5fb87755), [BR-AUT-32](fn-rules--cap-5fb87755), [BR-AUT-57](fn-rules--cap-5fb87755), [BR-AUT-68](fn-rules--cap-5fb87755), [BR-AUT-73](fn-rules--cap-5fb87755), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1404](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1482](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1809](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2327](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2697](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3187](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3703](fn-rules--cap-gen), [BR-GEN-3754](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3855](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [dashboard/live_credentials.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L320-L321) [dashboard/live_credentials.py:336-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L336-L339)

## Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)

## Open Questions

- +25 more in the rule catalogue [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75)

## Traceability

| Item | Code |
|---|---|
| S1 | `useLiveConfigMutations.put` [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [dashboard/live_credentials.py:120-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L120-L130) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [dashboard/live_config_routes.py:103-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L103-L104) |
| S3 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `bump_configuration_revision` [workspaces/public.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L87-L88) |
| S5 | `save_live_credentials` [dashboard/live_credentials.py:418-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L418-L425) [dashboard/live_credentials.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L365-L365) [dashboard/live_credentials.py:370-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L370-L373) |
| S6 | `_apply_terms_changes` [dashboard/live_credentials.py:381-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L381-L386) [dashboard/live_credentials.py:388-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L388-L392) |
| S7 | `save_live_credentials` [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) |
| S8 | `save_live_credentials` [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `_validated_terms_selection` [dashboard/live_credentials.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L320-L321) |
| E6 | `_validated_terms_selection` [dashboard/live_credentials.py:325-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L325-L331) |
| E7 | `_validated_terms_selection` [dashboard/live_credentials.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L332-L333) |
| E8 | `_validated_terms_selection` [dashboard/live_credentials.py:336-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L336-L339) |
| E9 | `_validated_terms_selection` [dashboard/live_credentials.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L340-L343) |
| E10 | `bump_configuration_revision` [workspaces/public.py:68-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L68-L69) |
| E11 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E12 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E13 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E14 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E15 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E16 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E17 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E18 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E19 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E20 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E21 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E22 | `lock_account_admission` [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) |
| E23 | `lock_account_admission` [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) |
| E24 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E25 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| UC-AUT-19 | `useLiveConfigMutations.put` [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) |
