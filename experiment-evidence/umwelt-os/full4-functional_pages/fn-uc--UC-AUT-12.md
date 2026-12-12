# UC-AUT-12: Record live map terms review

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-12 | The system updates Workspace. | User with owner write access | PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review | inferred [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |

- Side effects (conditional): Workspace [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

```mermaid
sequenceDiagram
  participant a1 as User with owner write access
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data Workspace
  a1->>s1: Record live map terms review
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>d2: updates
  s1-->>a1: result
  break rejected
  s1-->>a1: Invalid review
  end
  break rejected
  s1-->>a1: Instance operator required
  end
  break rejected
  s1-->>a1: Workspace not found
  end
  break rejected
  s1-->>a1: Explicit boolean multi-workspace gate i…
  end
  Note over s1: 12 more exceptions: see table
```

[dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

## Preconditions

- Requires owner write. [dashboard/live_config_routes.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L165-L165)

## Main Flow

1. User with owner write access calls PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review. [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
2. The system checks the entered data (Source generation must be at least 1; Due at must match the required format; Terms version must match the required format; Source generation has a value limit; dueInstantOffsetRequired). [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
3. The system checks that the provider is in the review eligibility state and that the submitted evidence reference is not blank, and rejects the review as invalid otherwise. [dashboard/live_config_routes.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L175-L176)
4. The system requires that the request includes a session digest. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system checks that the request does not break this rule: Instance operator required. [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106)
6. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
7. The system updates the workspace. [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130)
8. The system checks that the request does not break this rule: Live terms acknowledgement changed. [dashboard/live_config_routes.py:189-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L189-L197)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Invalid review" when the provider is not in the live terms catalog, its eligibility is not review, or the evidence reference is blank [dashboard/live_config_routes.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L175-L176) | Invalid review |  | [BR-AUT-125](fn-rules--cap-5fb87755) |
| E2 | Rejected with "Instance operator required" when the authenticated account is not account 1 [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106) | Instance operator required |  | [BR-AUT-63](fn-rules--cap-5fb87755) |
| E3 | Rejected with "Workspace not found" when the owner ID is absent [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111) | Workspace not found |  | [BR-AUT-140](fn-rules--cap-5fb87755) |
| E4 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E5 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E6 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace not found" when the owner account is missing, the workspace's owner is not this owner, the owner membership is missing, the membership role is not owner, or the membership does not belong to this owner [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128) | Workspace not found |  | [BR-AUT-58](fn-rules--cap-5fb87755) |
| E14 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E15 | Rejected with "Live terms acknowledgement changed" when the live terms record is missing, its review state is not "pending", its version differs from the submitted version or the stored terms version, its declared use differs from the submitted declared use, or its acknowledgement time differs from the submitted acknowledgement time [dashboard/live_config_routes.py:189-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L189-L197) | Live terms acknowledgement changed |  | [BR-AUT-158](fn-rules--cap-5fb87755) |
| E16 | If Due instant (ISO 8601 with Z or offset) is invalid, the system shows "dueInstantOffsetRequired". [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) | dueInstantOffsetRequired |  | [BR-GOA-13](fn-rules--cap-3f0d8680) |


## Postconditions

- The system updates the workspace. [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130)

## Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-AUT-125](fn-rules--cap-5fb87755), [BR-AUT-140](fn-rules--cap-5fb87755), [BR-AUT-158](fn-rules--cap-5fb87755), [BR-AUT-209](fn-rules--cap-5fb87755), [BR-AUT-58](fn-rules--cap-5fb87755), [BR-AUT-63](fn-rules--cap-5fb87755), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

## Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

## Traceability

| Item | Code |
|---|---|
| S1 | — [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| S2 | — [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |
| S3 | `review_live_terms` [dashboard/live_config_routes.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L175-L176) |
| S4 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S5 | `bump_operator_review_revision` [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106) |
| S6 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `bump_operator_review_revision` [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130) |
| S8 | `review_live_terms` [dashboard/live_config_routes.py:189-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L189-L197) |
| E1 | `review_live_terms` [dashboard/live_config_routes.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L175-L176) |
| E2 | `bump_operator_review_revision` [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106) |
| E3 | `bump_operator_review_revision` [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111) |
| E4 | `lock_account_admission` [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231) |
| E5 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E6 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E7 | `lock_account_admission` [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E11 | `lock_account_admission` [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) |
| E12 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E13 | `bump_operator_review_revision` [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128) |
| E14 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E15 | `review_live_terms` [dashboard/live_config_routes.py:189-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L189-L197) |
| E16 | `handleSubmit` [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |
| UC-AUT-12 | `review_live_terms` [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
