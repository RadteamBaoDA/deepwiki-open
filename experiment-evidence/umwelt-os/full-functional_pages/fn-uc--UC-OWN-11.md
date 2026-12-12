# UC-OWN-11: Record live map terms review

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-11 [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
- Goal: The system updates Workspace. [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
- Actors: External client [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
- Trigger: PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
- Side effects (conditional): Workspace [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
- Confidence: inferred [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

## Preconditions

- Requires owner write. [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

## Main Flow

1. An external client submits a live map terms review for a provider in a workspace. [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)
2. The request is validated so that the source generation is at least 1 and within its value limit, the due instant is in the required format, and the terms version is in the required format. [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
3. The system checks that the account identifier is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
4. The system checks that the request does not break this rule: Instance operator required. [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106)
5. The system checks that the request does not break this rule: Workspace not found. [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111)
6. The system reads Account Owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256)
7. The system checks that the request does not break this rule: Workspace not found. [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128)
8. The system updates the workspace and increments its configuration revision. [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator required". [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106)
- If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- If the condition is not met, the system shows "Discover actor and workspace owner before account admission". [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- If the actor's exact session is missing from the initial account set or more than 2 sessions are supplied, the request is refused because the exact actor session must belong to the initial account set. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the workspace cannot be found, the request is refused with "Workspace not found". [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128)
- If the caller is not an authenticated session or the account identifiers do not match the authenticated account, the request is refused with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the due instant is not in ISO 8601 format with a Z or an offset, the request fails with "dueInstantOffsetRequired". [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

## Postconditions

- The system updates the workspace and increments its configuration revision. [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130)

## Business Rules

- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-150: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-GEN-1605: Rejected with "Exact actor session must belong to the initial account set" when more than 2 auth sessions are supplied, or any session reference is not an account session ref, or a reference's account ID is not among the allowed IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-3126: Rejected with "Discover actor and workspace owner before account admission" [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3150: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace setting is not a boolean value [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-635: Terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-02: Citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MEMO-40: A calculation applies to each operation listed in its scope. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-OTH-291: A calculation applies to the Live Map credential put operation and to each operation listed in its scope. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-OWN-35: Rejected with "Workspace not found" [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128)
- BR-OWN-41: Rejected with "Instance operator required" when the authenticated account ID is not 1, with the instance operator as the role [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106)
- BR-OWN-72: Rejected with "Workspace not found" when the owner is missing (None) [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111)
- BR-REP-151: A calculation applies when the state is active for each operation listed in its scope. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

## Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159)

## Traceability

| Item | Code |
|---|---|
| S1 | — [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| S2 | — [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |
| S3 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S4 | `bump_operator_review_revision` [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106) |
| S5 | `bump_operator_review_revision` [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111) |
| S6 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) |
| S7 | `bump_operator_review_revision` [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128) |
| S8 | `bump_operator_review_revision` [workspaces/public.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L129-L130) |
| E1 | `bump_operator_review_revision` [workspaces/public.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L105-L106) |
| E2 | `bump_operator_review_revision` [workspaces/public.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L110-L111) |
| E3 | `lock_account_admission` [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231) |
| E4 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E5 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E6 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E7 | `bump_operator_review_revision` [workspaces/public.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L121-L128) |
| E8 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E9 | `handleSubmit` [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |
| UC-OWN-11 | `review_live_terms` [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
