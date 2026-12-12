# UC-AIS-17: Save retention settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AIS-17 [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Goal: The system creates/updates RetentionSettingsRecord. [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Actors: owner [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Trigger: owner starts "Save retention settings" on Lifecycle settings [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Side effects: ModuleLifecycleRecord [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Confidence: inferred [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

> Note: +23 more in the rule catalogue [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
> Note: flow may be incomplete [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Preconditions

- Only owner can run this use case. [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- Requires owner, workspace read, workspace write. [observability/routes.py:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L55-L55) [settings/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L103-L103)

## Main Flow

1. owner opens Lifecycle settings and chooses "['Save retention', 'toggle module', 'use lifecycle settings controller']". [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
2. The system checks that a session digest is present. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the login session, the module lifecycle records, and the shared documents. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates or updates the retention settings. [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280)
5. The system calculates the row configuration revision. [settings/lifecycle.py:279-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L279-L279)
6. The system creates a module lifecycle record. [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178)
7. The system reads the module lifecycle record. [settings/lifecycle.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L179-L187)
8. The system updates the module lifecycle record. [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211)
9. The system calculates the row configuration revision. [settings/lifecycle.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L210-L210)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- A positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- Source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- Authentication required. [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- If the condition is not met, the system shows "Workspace owner required". [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192)
- Explicit configured multi-workspace flag is required. [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

## Postconditions

- The system creates or updates the retention settings. [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280)
- The system creates a module lifecycle record. [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178)
- The system updates the module lifecycle record. [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211)

## Business Rules

- BR-AIS-01: Retain agent traces (days) must be at most 3650 [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68)
- BR-AIS-12: Module id must be between 1 and 128 characters long [settings/schemas.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L104-L104)
- BR-AIS-13: Module id must be between 1 and 128 characters long [settings/schemas.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L104-L104)
- BR-AIS-26: Rejected with "Enable dependencies first" when the lifecycle settings are in state blocked (only when `update.enabled`) [settings/lifecycle.py:205-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L205-L206)
- BR-AIS-30: Rejected with "Unknown module" when the descriptor is absent, with the state None [settings/lifecycle.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L166-L167)
- BR-AIS-44: Rejected with "This module is not available in this build" when the descriptor is not enabled [settings/lifecycle.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L172-L173)
- BR-AIS-56: Rejected with "Retention settings singleton could not be initialized" when the retention settings record for lifecycle settings is missing or its state is None [settings/lifecycle.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L274-L275)
- BR-AIS-57: Rejected with "Module settings changed; reload before saving" when the row's configuration revision differs from the update's expected revision, with the state saving [settings/lifecycle.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L190-L191)
- BR-AIS-58: Rejected with "Retention settings changed; reload before saving" when the row's configuration revision differs from the update's expected revision, with the state saving [settings/lifecycle.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L276-L277)
- BR-AIS-64: Rejected with "Instance modules cannot be changed through workspace settings" when the module in the update is one of the instance modules [settings/lifecycle.py:168-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L168-L171)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when the actor account cannot be found [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Screens

- Lifecycle settings [settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38)

## Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Open Questions

- +23 more in the rule catalogue [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)
- flow may be incomplete [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150)

## Traceability

| Item | Code |
|---|---|
| S1 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/schemas.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L104-L104) |
| S3 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) |
| S4 | `save_retention_settings` [settings/lifecycle.py:260-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L260-L264) [settings/lifecycle.py:278-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L278-L280) |
| S5 | `save_retention_settings` [settings/lifecycle.py:279-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L279-L279) |
| S6 | `save_module_lifecycle` [settings/lifecycle.py:174-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L174-L178) |
| S7 | `save_module_lifecycle` [settings/lifecycle.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L179-L187) |
| S8 | `save_module_lifecycle` [settings/lifecycle.py:209-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L209-L211) |
| S9 | `save_module_lifecycle` [settings/lifecycle.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L210-L210) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E10 | `scope_actor` [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) |
| E11 | `require_settings_scope` [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) |
| E12 | `require_settings_scope` [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) |
| E13 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E14 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E15 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| UC-AIS-17 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |

> Coverage: the analysed code path for this use case is incomplete.
