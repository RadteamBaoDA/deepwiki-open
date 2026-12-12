# UC-ACC-16: Save onboarding step progress

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-16 [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Goal: Let any signed-in user record their onboarding progress one step at a time, with the saved position and revision kept consistent. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Actors: Any authenticated user [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Trigger: Any authenticated user submits Onboarding page [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
- Confidence: inferred [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

> Note: +3 more in the rule catalogue [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

## Preconditions

- Requires account write. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

## Main Flow

1. Any authenticated user submits a save of an onboarding step from the Onboarding page. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful before accepting it. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the account ID is at least 1 and that a session digest is supplied. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system reads Account Owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system creates or updates the onboarding progress record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
8. The system moves the onboarding progress to the submitted current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)
9. The system calculates row completed at, row configuration revision (datetime.now(UTC); row.configuration_revision + 1). [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97) [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Positive actor and explicit configured feature flag are required". [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- If the condition is not met, the system shows "Discover actor and workspace owner before account admission". [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- "Invalid email identifier" is returned when the address is longer than 320 characters, does not contain exactly one @, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- "A positive actor ID is required" is returned when the actor ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- "A positive membership revision is required" is returned when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- "Authentication required" is returned when no matching account is found. [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- "Onboarding state singleton could not be initialized" is returned when the onboarding progress record cannot be created. [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73)
- If the condition is not met, the system shows "Onboarding progress changed; reload before saving". [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75)
- If the condition is not met, the system shows "Completed onboarding cannot be reopened". [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77)
- If the condition is not met, the system shows "Complete onboarding steps in order". [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80)
- "Choose sample data or personal import on its onboarding step" is returned when the data choice is changed outside its onboarding step. [settings/onboarding.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L83-L84)

## Postconditions

- The system creates or updates the onboarding progress record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
- The system moves the onboarding progress to the submitted current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)

## Business Rules

- BR-ACC-20: Rejected with "Positive actor and explicit configured feature flag are required" when the actor user ID is not a positive integer or the multi-workspace setting is not a boolean [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- BR-ACC-50: Rejected with "Complete onboarding steps in order" when the update's current step is more than one position ahead of the row's current step in the step order, while the states are complete and update current step [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80)
- BR-ACC-54: Rejected with "Onboarding state singleton could not be initialized" when the onboarding step record cannot be found [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73)
- BR-ACC-56: Rejected with "Completed onboarding cannot be reopened" when the completed-at timestamp is not None and the submitted current step is not 'complete' (states None, complete, completed) [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77)
- BR-ACC-57: Rejected with "Onboarding progress changed; reload before saving" when the stored configuration revision differs from the expected revision in the update, in the saving state [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75)
- BR-ACC-62: Rejected with "Complete the earlier onboarding steps before finishing" when the update sets the current step to 'complete' and either the stored current step is not 'indexing' or the stored data choice is empty [settings/onboarding.py:91-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L91-L94)
- BR-ACC-63: Rejected with "Choose sample data or personal import before indexing" when the update sets the current step to 'indexing' while the stored current step is 'sample_or_import' and the stored data choice is empty [settings/onboarding.py:85-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L85-L90)
- BR-ACC-64: Rejected with "Choose sample data or personal import on its onboarding step" when the update provides a data choice that is present and differs from the stored data choice [settings/onboarding.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L83-L84)
- BR-ACC-72: OnboardingStateRecord can change from any state to update.current_step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)
- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1605: Rejected with "Exact actor session must belong to the initial account set" when more than 2 auth sessions are supplied, or any session reference is not an account session ref, or a reference's account ID is not among the allowed IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3126: Rejected with "Discover actor and workspace owner before account admission" [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3150: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace setting is not a boolean value [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-901: Rejected with "Authentication required" when the account is None, in state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Screens

- Onboarding page [settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577)

## Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

## Open Questions

- +3 more in the rule catalogue [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

## Traceability

| Item | Code |
|---|---|
| S1 | `saveOnboardingStep` [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `apiRequest` [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) |
| S5 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S6 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `save_onboarding_state` [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82) |
| S8 | `save_onboarding_state` [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95) |
| S9 | `save_onboarding_state` [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97) [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `require_preferences_account` [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229) |
| E3 | `lock_account_admission` [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231) |
| E4 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E5 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E6 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E10 | `require_preferences_account` [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244) |
| E11 | `save_onboarding_state` [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73) |
| E12 | `save_onboarding_state` [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75) |
| E13 | `save_onboarding_state` [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77) |
| E14 | `save_onboarding_state` [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80) |
| E15 | `save_onboarding_state` [settings/onboarding.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L83-L84) |
| UC-ACC-16 | `saveOnboardingStep` [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
