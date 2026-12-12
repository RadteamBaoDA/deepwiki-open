# UC-CONN-01: Translate workspace content into a chosen language

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-01 | The system creates Translation Batch. | User with workspace read access | User with workspace read access chooses "Translate to {language}" on Brief text translate | inferred [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |

- Side effects (conditional): Translation Batch [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

> Note: flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Brief text translate
  participant s1 as System
  participant d1 as Data TranslationSettingsRecord
  participant d2 as Data ContentTranslation
  participant d3 as Data TranslationBatch
  participant d4 as Data
  participant x1 as translate_content
  a1->>u1: Translate to language
  u1->>s1: Translate workspace content into a chos…
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: reads
  Note over d2: status: any -> pending
  s1->>d3: creates
  s1->>x1: translate_content
  s1->>d4: reads
  Note over d4: status: pending -> failed
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break rejected
  s1-->>u1: Workspace context is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 18 more exceptions: see table
```

[dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Preconditions

- TranslationResult cache entry status is one of: pending. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
- Requires workspace read. [settings/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L131-L131) [translations/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L79-L79)

## Main Flow

1. The user with workspace read access chooses Translate to {language} on the Brief text translate screen. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)
2. The system checks that a workspace session, workspace context, and session digest are available. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
3. The system reads the translation settings record for the workspace. [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246)
4. The system calculates the scope key for the translation request. [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295)
5. The system reads the existing content translation for the requested content. [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296)
6. The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
7. The system calculates the expiry time for the found content translation. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
8. The system creates a translation batch for the request. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
9. The system publishes a translation job message for the new batch. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
10. The system reads the content translation and its translation batch items to report progress. [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593)
11. TranslationResult cache entry changes from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected with "Workspace context is unavailable" when the workspace context value is empty, so "Workspace context is unavailable" applies [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) | Workspace context is unavailable |  | [BR-OWN-138](fn-rules--cap-9056fbe1) |
| E3 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E9 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E10 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E13 | Rejected with "Duplicate item references" when the batch items contain duplicate resource type and resource ID references [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) | Duplicate item references |  | [BR-CONN-31](fn-rules--cap-6ca3832b) |
| E14 | Rejected with "live_event items require source" when any live-event item has no inline source [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) | live_event items require source |  | [BR-CONN-18](fn-rules--cap-6ca3832b) |
| E15 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E16 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E17 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the caller's scope is not a workspace context [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) | Authentication required |  | [BR-CONN-36](fn-rules--cap-6ca3832b) |
| E19 | Rejected with "Too many translation batches" when the actor's translation batches created in the last minute are at least the per-minute batch limit [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) | Too many translation batches |  | [BR-CONN-14](fn-rules--cap-6ca3832b) |
| E20 | Rejected with "Translation queue is full" when the number of pending translations in the workspace, treating a missing count as zero, plus the new work exceeds the workspace's limit on non-terminal translations [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) | Translation queue is full |  | [BR-CONN-13](fn-rules--cap-6ca3832b) |
| E21 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E22 | Rejected with "Batch not found" when no matching translation batch exists for the actor's workspace and user [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584) | Batch not found |  | [BR-CONN-22](fn-rules--cap-6ca3832b) |


## Postconditions

- The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- The system creates a translation batch for the request. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
- The system publishes a translation job message for the new batch. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
- TranslationResult cache entry changes from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-CONN-01](fn-rules--cap-6ca3832b), [BR-CONN-02](fn-rules--cap-6ca3832b), [BR-CONN-03](fn-rules--cap-6ca3832b), [BR-CONN-04](fn-rules--cap-6ca3832b), [BR-CONN-10](fn-rules--cap-6ca3832b), [BR-CONN-13](fn-rules--cap-6ca3832b), [BR-CONN-14](fn-rules--cap-6ca3832b), [BR-CONN-18](fn-rules--cap-6ca3832b), [BR-CONN-22](fn-rules--cap-6ca3832b), [BR-CONN-31](fn-rules--cap-6ca3832b), [BR-CONN-36](fn-rules--cap-6ca3832b), [BR-CONN-55](fn-rules--cap-6ca3832b), [BR-CONN-61](fn-rules--cap-6ca3832b), [BR-CONN-62](fn-rules--cap-6ca3832b), [BR-CONN-68](fn-rules--cap-6ca3832b), [BR-CONN-69](fn-rules--cap-6ca3832b), [BR-CONN-72](fn-rules--cap-6ca3832b), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-138](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94)

## Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Open Questions

- flow may be incomplete [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68)

## Traceability

| Item | Code |
|---|---|
| S1 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| S2 | `useWorkspaceSession` [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [translations/schemas.py:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L93-L93) [translations/schemas.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L92-L92) |
| S3 | `read_translation_settings_projection` [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246) |
| S4 | `useContentTranslation` [translations/use-content-translation.ts:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L295-L295) |
| S5 | `_enforce_translation_limits` [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296) |
| S6 | `_reset_for_retry` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| S7 | `_reset_for_retry` [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374) |
| S8 | `request_translations` [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541) |
| S9 | `create_batch` [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73) |
| S10 | `read_batch` [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593) |
| S11 | `settleStalePending` [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238) |
| E1 | `useWorkspaceSession` [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) |
| E2 | `useWorkspace` [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) |
| E3 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E9 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E10 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E11 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E12 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E13 | `TranslationBatchRequest._distinct` [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) |
| E14 | `TranslationBatchRequest._live_event_has_source` [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) |
| E15 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E16 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E17 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E18 | `_member` [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) |
| E19 | `_enforce_translation_limits` [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) |
| E20 | `_enforce_translation_limits` [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) |
| E21 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E22 | `read_batch` [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584) |
| UC-CONN-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |

> Coverage: the analysed code path for this use case is incomplete.
