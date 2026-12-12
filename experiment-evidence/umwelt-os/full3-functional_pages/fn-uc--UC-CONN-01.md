# UC-CONN-01: Translate content to a chosen language

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONN-01 [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Goal: Let a workspace user request translation of selected content into a chosen language and track the resulting batch. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Actors: Any authenticated user [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Trigger: Any authenticated user chooses "Translate to {language}" on Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Side effects (conditional): Translation Batch [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Confidence: inferred [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

> Note: flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Preconditions

- TranslationResult cache entry status is one of: pending. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Requires workspace read. [settings/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L131-L131) [translations/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L79-L79)

## Main Flow

1. Any authenticated user chooses Translate to {language} on the brief text. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
2. The system checks that workspace context is available and that a session digest is present. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system reads the workspace translation settings. [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246)
4. The system calculates the scope key for the translation request. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
5. The system reads the existing content translation. [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296)
6. The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
7. The system calculates when the found content translation expires. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
8. The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
9. The system publishes a translation request for background processing. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
10. The system reads the content translation and its translation batch items. [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593)
11. The system moves the translation result cache entry from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- If the condition is not met, the system shows "Duplicate item references". [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- If the condition is not met, the system shows "live_event items require source". [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Too many translation batches". [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288)
- If the condition is not met, the system shows "Translation queue is full". [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298)
- If the condition is not met, the system shows "Batch not found". [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584)
- Internal checks: BR-CONN-34, BR-GEN-1292, BR-GEN-1394, BR-GEN-1451, BR-GEN-2113, BR-GEN-2254, BR-GEN-2256, BR-GEN-2910, BR-GEN-3134, BR-GEN-3138, BR-GEN-912, BR-OWN-105, BR-OWN-61 [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

## Postconditions

- The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
- The system publishes a translation request for background processing. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
- The system moves the translation result cache entry from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Business Rules

- BR-CONN-01: Translation content must be at most 200000 characters long [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94)
- BR-CONN-02: Translation excerpt must be at most 20000 characters long [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601) [translations/schemas.py:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L93-L93)
- BR-CONN-03: Translation Batch items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-CONN-04: Translation Batch items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-CONN-10: Translation title must be at most 2000 characters long [translations/schemas.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L92-L92)
- BR-CONN-12: Rejected with "Translation queue is full" when the number of pending translations in the workspace plus the new work exceeds the maximum number of nonterminal translations per workspace [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298)
- BR-CONN-13: Rejected with "Too many translation batches" when the number of recent translation batches for the same workspace and user, treating a missing count as zero, is greater than or equal to the per-minute batch maximum [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288)
- BR-CONN-17: Rejected with "live_event items require source" when any item of resource type live event has no inline source [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- BR-CONN-21: Rejected with "Batch not found" when the translation batch cannot be found for the actor [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584)
- BR-CONN-29: Rejected with "Duplicate item references" when the item references contain duplicate resource type and resource ID pairs [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- BR-CONN-34: Rejected with "Authentication required" when the scope is not a workspace scope [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108)
- BR-CONN-54: Rejected when translation settings are not enabled [translations/public.py:426-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L426-L436)
- BR-CONN-60: Rejected (condition: valid) [translations/public.py:442-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L442-L445)
- BR-CONN-61: Content translation can change from any state to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- BR-CONN-67: TranslationResult cache entry can change from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)
- BR-CONN-68: This calculation rule applies to the Translate to {language} operation and the Translate operation. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
- BR-CONN-71: This calculation applies to the translate operation for a target language. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-124: Rejected with "Workspace context is unavailable" when the workspace context is unavailable [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Screens

- Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Test Scenarios

- [Test Scenarios: On-demand content translation and settings](fn-tests--cap-6ca3832b) [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Open Questions

- flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Traceability

| Item | Code |
|---|---|
| S1 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| S2 | `useWorkspace` [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [translations/schemas.py:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L93-L93) [translations/schemas.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L92-L92) |
| S3 | `read_translation_settings_projection` [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246) |
| S4 | `useContentTranslation` [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295) |
| S5 | `_enforce_translation_limits` [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296) |
| S6 | `_reset_for_retry` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| S7 | `_reset_for_retry` [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374) |
| S8 | `request_translations` [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541) |
| S9 | `create_batch` [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73) |
| S10 | `read_batch` [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593) |
| S11 | `settleStalePending` [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238) |
| E1 | `useWorkspace` [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) |
| E2 | `TranslationBatchRequest._distinct` [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) |
| E3 | `TranslationBatchRequest._live_event_has_source` [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `_enforce_translation_limits` [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) |
| E8 | `_enforce_translation_limits` [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) |
| E9 | `read_batch` [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584) |
| UC-CONN-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |

> Coverage: the analysed code path for this use case is incomplete.
