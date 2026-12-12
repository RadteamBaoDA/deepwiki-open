# UC-CONN-01: Translate selected content into a chosen language

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONN-01 [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Goal: An authenticated user gets a translated version of selected content in the language they choose, with the translation tracked as a batch job in their workspace. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Actors: Any authenticated user [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Trigger: Any authenticated user chooses "Translate to {language}" on Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Side effects (conditional): Translation Batch [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Confidence: inferred [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

> Note: +6 more in the rule catalogue [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
> Note: flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Preconditions

- TranslationResult cache entry status is one of: pending. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Requires workspace read. [settings/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L131-L131) [translations/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L79-L79)

## Main Flow

1. The user chooses Translate to {language} from the translate option on the brief text screen. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
2. The system checks that workspace context is available and that a session digest is present. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system reads the translation settings record. [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246)
4. The system works out the scope key for the translation. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
5. The system reads the content translation job. [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296)
6. The system moves the content translation job to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
7. The system works out when the found item expires. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
8. The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
9. The system queues the translation request for background processing. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
10. The system reads the content translation job and its translation batch items. [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593)
11. The system marks the cached translation result as failed, moving it from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the workspace identifier is not valid, the request stops with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace identifier or the membership or configuration revisions are not valid positive values, the request stops with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the access fence supplied is not a detached access fence, the request stops with the message "A detached access fence is required". [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- If no user is signed in, the request stops with the message "Authentication required". [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300)
- If the condition is not met, the system shows "Workspace not found". [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- If the workspace cannot be found, the request stops with the message "Workspace not found". [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- If the same item is listed more than once in the batch, the request stops with the message "Duplicate item references". [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- If a live event item in the batch has no inline source, the request stops with the message "live_event items require source". [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- If the acting user ID is not a positive number, the request stops with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

## Postconditions

- The system moves the content translation job to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
- The system queues the translation request for background processing. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
- The system marks the cached translation result as failed, moving it from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Business Rules

- BR-CONN-01: Translation content must be at most 200000 characters long [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94)
- BR-CONN-02: Translation excerpt must be at most 20000 characters long [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601) [translations/schemas.py:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L93-L93)
- BR-CONN-03: Translation Batch items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-CONN-04: Translation Batch items may contain between 1 and 25 items [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51)
- BR-CONN-10: Translation title must be at most 2000 characters long [translations/schemas.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L92-L92)
- BR-CONN-12: Rejected with "Translation queue is full" when the pending nonterminal count plus the new work is greater than the maximum nonterminal items per workspace, in the pending state [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298)
- BR-CONN-13: Rejected with "Too many translation batches" when the recent batch count is at least the maximum batches allowed per minute [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288)
- BR-CONN-17: Rejected with "live_event items require source" when any item is a live event resource with no source during translation [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65)
- BR-CONN-21: Rejected with "Batch not found" when the batch is missing, in state None [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584)
- BR-CONN-29: Rejected with "Duplicate item references" when the refs contain duplicate entries [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
- BR-CONN-34: Rejected with "Authentication required" when the scope is not a workspace context [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108)
- BR-CONN-54: The condition of this rule could not be worded in business terms. [translations/public.py:426-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L426-L436)
- BR-CONN-60: Rejected when the input is not valid [translations/public.py:442-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L442-L445)
- BR-CONN-61: Content translation job can change from any state to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- BR-CONN-67: TranslationResult cache entry can change from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)
- BR-CONN-68: Requests to translate content, including translation to {language}, are subject to a calculation rule for which no calculation logic is specified. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
- BR-CONN-71: For the Translate to {language} operation, no calculation is defined. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-124: Rejected with "Workspace context is unavailable" [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Screens

- Brief text translate [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Test Scenarios

- [Test Scenarios: On-demand content translation](fn-tests--cap-6ca3832b) [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Open Questions

- +6 more in the rule catalogue [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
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
| E2 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E8 | `_prepare_access` [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) |
| E9 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E10 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E11 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E12 | `TranslationBatchRequest._distinct` [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) |
| E13 | `TranslationBatchRequest._live_event_has_source` [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) |
| E14 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E15 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| UC-CONN-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |

> Coverage: the analysed code path for this use case is incomplete.
