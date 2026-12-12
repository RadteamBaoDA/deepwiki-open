# UC-MODU-01: Translate brief text into a chosen language

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MODU-01 [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Goal: Let a workspace user translate brief text into a chosen language as a tracked translation batch. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Actors: Any authenticated user [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Trigger: Any authenticated user chooses "Translate to {language}" on Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Side effects (conditional): Translation Batch [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Confidence: inferred [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

> Note: flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Preconditions

- TranslationResult cache entry status is one of: pending. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Requires workspace read. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Main Flow

1. Any authenticated user chooses Translate to {language} on the brief text screen. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
2. The system checks that the request does not break this rule: Workspace context is unavailable; is stale(); Account id must be at least 1; A session digest is required; Items may contain at most 25 items; Items may contain at least 1 items. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system reads the translation settings record. [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246)
4. The system builds a scope key from the workspace, the translation type, the settings revision and the target language. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
5. The system reads the existing content translation job. [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296)
6. The system moves the content translation job to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
7. The system sets the expiry of the found job to 30 days from now. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
8. The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
9. The system publishes a translation work request for the translation queue. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
10. The system moves the translation result cache entry from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Duplicate item references". [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- If the condition is not met, the system shows "live_event items require source". [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108)
- If the condition is not met, the system shows "Too many translation batches". [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288)
- If the condition is not met, the system shows "Translation queue is full". [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

## Postconditions

- The system moves the content translation job to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
- The system publishes a translation work request for the translation queue. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
- The system moves the translation result cache entry from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3233: Rejected with "Workspace context is unavailable" [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MODU-03: Items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-MODU-04: Items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-MODU-16: Rejected with "Translation queue is full" when the pending count, treated as zero when absent, plus the new work is greater than the maximum number of non-terminal items per workspace, so the state is pending [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298)
- BR-MODU-17: Rejected with "Too many translation batches" when the number of recent batches, treated as zero when absent, is at least the maximum batches per minute [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288)
- BR-MODU-21: Rejected with "live_event items require source" when any item is a live event that has no source [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- BR-MODU-36: Rejected with "Duplicate item references" when the references contain duplicates [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- BR-MODU-48: Rejected with "Authentication required" when the scope is not a workspace context [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108)
- BR-MODU-67: Rejected when translation is not enabled in the settings [translations/public.py:426-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L426-L436)
- BR-MODU-73: Rejected when the input is not valid [translations/public.py:442-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L442-L445)
- BR-MODU-75: Content Translation Job can change from any state to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- BR-MODU-80: TranslationResult cache entry can change from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)
- BR-MODU-82: The calculation applies to the translation operations Translate to {language} and Translate. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
- BR-MODU-84: A calculation applies to the Translate to {language} operation. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)

## Screens

- Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Open Questions

- flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Traceability

| Item | Code |
|---|---|
| S1 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| S2 | `useWorkspace` [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) |
| S3 | `read_translation_settings_projection` [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246) |
| S4 | `useContentTranslation` [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295) |
| S5 | `_enforce_translation_limits` [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296) |
| S6 | `_reset_for_retry` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| S7 | `_reset_for_retry` [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374) |
| S8 | `request_translations` [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541) |
| S9 | `create_batch` [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73) |
| S10 | `settleStalePending` [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238) |
| E1 | `useWorkspace` [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) |
| E2 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `TranslationBatchRequest._distinct` [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) |
| E6 | `TranslationBatchRequest._live_event_has_source` [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E10 | `_member` [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) |
| E11 | `_enforce_translation_limits` [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) |
| E12 | `_enforce_translation_limits` [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) |
| E13 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| UC-MODU-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |

> Coverage: the analysed code path for this use case is incomplete.
