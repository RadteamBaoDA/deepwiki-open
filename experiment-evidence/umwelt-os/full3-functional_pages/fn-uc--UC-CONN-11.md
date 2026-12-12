# UC-CONN-11: Save translation settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONN-11 [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Goal: An authenticated user saves the workspace translation settings so that content is translated into the chosen target language. [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Actors: Any authenticated user [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Trigger: Any authenticated user chooses "Save translation settings" on Translation settings screen [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Side effects (conditional): Content translation [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Confidence: inferred [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)

## Preconditions

- Content translation status is one of: pending. [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
- Requires workspace write. [settings/routes.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L143-L143)

## Main Flow

1. Any authenticated user chooses Save translation settings on the translation settings screen. [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system requires a session digest on the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system reads the sign-in session and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
7. The system creates or updates the workspace translation settings. [_settings/preferences.py:266-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L266-L270) [_settings/preferences.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L285-L285)
8. The system may update the content translation. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)
9. The system moves the content translation from pending to blocked. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Workspace owner required". [translations/public.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L136-L137)
- If the actor session does not belong to the initial account set, the system rejects the request with the message Exact actor session must belong to the initial account set. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the translation settings cannot be initialized, the system fails with the message Translation settings could not be initialized. [_settings/preferences.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L279-L280)
- If the condition is not met, the system shows "Translation settings changed; reload before saving". [_settings/preferences.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L281-L282)
- If the authentication context is missing or does not match the account, the system rejects the request with the message Authentication required. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- Internal checks: BR-CONN-34, BR-GEN-1199, BR-GEN-1292, BR-GEN-1394, BR-GEN-1451, BR-GEN-1756, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2457, BR-GEN-2907, BR-GEN-2910, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3225, BR-GEN-828, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915 [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

## Postconditions

- The system creates or updates the workspace translation settings. [_settings/preferences.py:266-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L266-L270) [_settings/preferences.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L285-L285)
- The system may update the content translation. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)
- The system moves the content translation from pending to blocked. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)

## Business Rules

- BR-CONN-32: Rejected when the translation settings save makes no change [provisioning/_workflow_drive.py:158-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_workflow_drive.py#L158-L160) [translations/public.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L152-L153)
- BR-CONN-34: Rejected with "Authentication required" when the scope is not a workspace scope [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108)
- BR-CONN-40: Rejected with "Workspace owner required" when the member's role differs from "owner" [translations/public.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L136-L137)
- BR-CONN-47: Rejected with "Translation settings could not be initialized" when no translation settings record exists for the workspace [_settings/preferences.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L279-L280)
- BR-CONN-49: Rejected with "Translation settings changed; reload before saving" when the stored translation settings configuration revision differs from the expected revision [_settings/preferences.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L281-L282)
- BR-CONN-63: Content translation can change from pending to blocked. [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168)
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
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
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

- Translation settings screen [settings/translation-settings.tsx:18-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L18-L107)

## Test Scenarios

- [Test Scenarios: On-demand content translation and settings](fn-tests--cap-6ca3832b) [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21)

## Traceability

| Item | Code |
|---|---|
| S1 | `saveTranslationSettings` [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `apiRequest` [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) |
| S5 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S6 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `save_translation_settings_cas` [_settings/preferences.py:266-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L266-L270) [_settings/preferences.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L285-L285) |
| S8 | `save_translation_settings` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
| S9 | `save_translation_settings` [translations/public.py:154-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L154-L168) |
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `save_translation_settings` [translations/public.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L136-L137) |
| E3 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E4 | `save_translation_settings_cas` [_settings/preferences.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L279-L280) |
| E5 | `save_translation_settings_cas` [_settings/preferences.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L281-L282) |
| E6 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| UC-CONN-11 | `saveTranslationSettings` [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
