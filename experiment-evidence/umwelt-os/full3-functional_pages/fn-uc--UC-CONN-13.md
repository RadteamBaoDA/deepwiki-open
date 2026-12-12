# UC-CONN-13: Save and test fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONN-13 [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)
- Goal: Save a connector source's fetch settings and test the fetch, after confirming that the source and connector configuration are still current. [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)
- Actors: Any authenticated user [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)
- Trigger: Any authenticated user chooses "Save and test fetch" on Configured editor [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)
- Confidence: inferred [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)

## Main Flow

1. Any authenticated user chooses Save and test fetch in the Configured editor. [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)
2. The system requires a session digest on the request before it continues. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system reads the sign-in session and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system checks whether the source exists and returns "Source not found" when it does not. [connectors/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L198-L199)
5. The system checks whether the source generation has changed since the expected generation in the payload, and if it has, the user must reload before sampling. [connectors/routes.py:204-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L204-L210)
6. The system checks whether the connector configuration revision has changed from the expected revision in the payload. [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216)
7. The system creates or updates the connector credential. [connectors/routes.py:244-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L244-L245) [connectors/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L247-L248)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- The system returns "A valid workspace ID is required" when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system returns "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The system returns "A valid workspace and membership role are required" when the workspace or the membership role is invalid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system returns "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- The system refuses the request when the actor session does not belong to the initial account set, including when more than two sessions are present, a session reference is invalid, or the actor session is missing. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Source not found". [connectors/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L198-L199)
- If the condition is not met, the system shows "Alpha Vantage source generation changed". [connectors/routes.py:204-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L204-L210)
- If the condition is not met, the system shows "Connector configuration revision changed". [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216)
- If the condition is not met, the system shows "Provider credential encryption is unavailable". [connectors/routes.py:218-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L218-L219)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1394, BR-GEN-1451, BR-GEN-1756, BR-GEN-2113, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3225, BR-GEN-828, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

## Postconditions

- The system creates or updates the connector credential. [connectors/routes.py:244-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L244-L245) [connectors/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L247-L248)

## Business Rules

- BR-CONN-23: Rejected with "Alpha Vantage source generation changed" when the connector is missing, is not an alpha_vantage provider, the source is not active, or the source generation differs from the expected generation [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335)
- BR-CONN-35: Rejected with "Provider credential encryption is unavailable" when the encryption key is empty [connectors/routes.py:218-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L218-L219)
- BR-CONN-41: Rejected with "Source generation changed; reload before sampling" when the expected source generation differs from the current source generation [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335)
- BR-CONN-43: Rejected with "Connector configuration revision changed" when the source's provisioning row is missing or its desired connector revision differs from the expected connector revision [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2988: Rejected with "Source not found" when the source does not exist [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Screens

- Configured editor [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)

## Test Scenarios

- [Test Scenarios: On-demand content translation and settings](fn-tests--cap-6ca3832b) [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975)

## Traceability

| Item | Code |
|---|---|
| S1 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| S2 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S3 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `save_world_provider_credential` [connectors/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L198-L199) |
| S5 | — [connectors/routes.py:204-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L204-L210) |
| S6 | `save_world_provider_credential` [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216) |
| S7 | `save_world_provider_credential` [connectors/routes.py:244-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L244-L245) [connectors/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L247-L248) |
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `_owner_access` [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108) |
| E8 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E9 | `save_world_provider_credential` [connectors/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L198-L199) |
| E10 | — [connectors/routes.py:204-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L204-L210) |
| E11 | `save_world_provider_credential` [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216) |
| E12 | `save_world_provider_credential` [connectors/routes.py:218-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L218-L219) |
| UC-CONN-13 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
