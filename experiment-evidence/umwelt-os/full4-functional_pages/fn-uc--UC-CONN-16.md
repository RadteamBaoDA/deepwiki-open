# UC-CONN-16: Request content translation batch

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-16 | The system creates Translation Batch. | User with workspace read access | User with workspace read access chooses "Translate" on Translate | inferred [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |

- Side effects (conditional): Translation Batch [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)

> Note: flow may be incomplete [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Translate
  participant s1 as System
  participant d1 as Data ContentTranslation , TranslationSe…
  participant d2 as Data ContentTranslation
  participant d3 as Data TranslationBatch
  participant d4 as Data
  participant x1 as translate_content
  a1->>u1: Translate
  u1->>s1: Request content translation batch
  s1->>s1: checks
  s1->>d1: reads
  Note over d2: status: any -> pending
  s1->>d3: creates
  s1->>x1: translate_content
  s1->>d4: reads
  Note over d4: status: pending -> failed
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Duplicate item references
  end
  break rejected
  s1-->>u1: live_event items require source
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 9 more exceptions: see table
```

[news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)

## Preconditions

- TranslationResult cache entry status is one of: pending. [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)
- Requires workspace read. [translations/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L79-L79)

## Main Flow

1. The user with workspace read access opens the Translate screen and chooses Translate. [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)
2. The system checks that no item reference is duplicated, that every live event item includes its source, and that a session digest is provided. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58)
3. The system reads the content translation records and the workspace translation settings. [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246) [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296)
4. The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
5. The system calculates when the found item expires. [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374)
6. The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
7. The system publishes the translation request to the background queue. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
8. The system reads the content translation records and the translation batch items. [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593)
9. TranslationResult cache entry changes from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Duplicate item references" when the batch items contain duplicate resource type and resource ID references [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) | Duplicate item references |  | [BR-CONN-31](fn-rules--cap-6ca3832b) |
| E3 | Rejected with "live_event items require source" when any live-event item has no inline source [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) | live_event items require source |  | [BR-CONN-18](fn-rules--cap-6ca3832b) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the caller's scope is not a workspace context [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) | Authentication required |  | [BR-CONN-36](fn-rules--cap-6ca3832b) |
| E8 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E10 | Rejected with "Too many translation batches" when the actor's translation batches created in the last minute are at least the per-minute batch limit [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) | Too many translation batches |  | [BR-CONN-14](fn-rules--cap-6ca3832b) |
| E11 | Rejected with "Translation queue is full" when the number of pending translations in the workspace, treating a missing count as zero, plus the new work exceeds the workspace's limit on non-terminal translations [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) | Translation queue is full |  | [BR-CONN-13](fn-rules--cap-6ca3832b) |
| E12 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E13 | Rejected with "Batch not found" when no matching translation batch exists for the actor's workspace and user [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584) | Batch not found |  | [BR-CONN-22](fn-rules--cap-6ca3832b) |


## Postconditions

- The system moves the content translation to pending. [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371)
- The system creates a translation batch. [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541)
- The system publishes the translation request to the background queue. [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73)
- TranslationResult cache entry changes from pending to failed. [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238)

## Business Rules

[BR-CONN-01](fn-rules--cap-6ca3832b), [BR-CONN-02](fn-rules--cap-6ca3832b), [BR-CONN-03](fn-rules--cap-6ca3832b), [BR-CONN-04](fn-rules--cap-6ca3832b), [BR-CONN-10](fn-rules--cap-6ca3832b), [BR-CONN-13](fn-rules--cap-6ca3832b), [BR-CONN-14](fn-rules--cap-6ca3832b), [BR-CONN-18](fn-rules--cap-6ca3832b), [BR-CONN-22](fn-rules--cap-6ca3832b), [BR-CONN-31](fn-rules--cap-6ca3832b), [BR-CONN-36](fn-rules--cap-6ca3832b), [BR-CONN-55](fn-rules--cap-6ca3832b), [BR-CONN-61](fn-rules--cap-6ca3832b), [BR-CONN-62](fn-rules--cap-6ca3832b), [BR-CONN-68](fn-rules--cap-6ca3832b), [BR-CONN-69](fn-rules--cap-6ca3832b), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601)

## Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)

## Open Questions

- flow may be incomplete [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152)

## Traceability

| Item | Code |
|---|---|
| S1 | `StoryTranslateControl` [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [translations/schemas.py:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L93-L93) [translations/schemas.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L92-L92) |
| S3 | `read_translation_settings_projection` [_settings/preferences.py:240-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L240-L246) [translations/public.py:289-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L289-L296) |
| S4 | `_reset_for_retry` [translations/public.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L371-L371) |
| S5 | `_reset_for_retry` [translations/public.py:374-374](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L374-L374) |
| S6 | `request_translations` [translations/public.py:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L541-L541) |
| S7 | `create_batch` [translations/routes.py:67-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/routes.py#L67-L73) |
| S8 | `read_batch` [translations/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L592-L593) |
| S9 | `settleStalePending` [translations/use-content-translation.ts:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/use-content-translation.ts#L238-L238) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `TranslationBatchRequest._distinct` [translations/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L57-L58) |
| E3 | `TranslationBatchRequest._live_event_has_source` [translations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L64-L65) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `_member` [translations/public.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L107-L108) |
| E8 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E9 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E10 | `_enforce_translation_limits` [translations/public.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L287-L288) |
| E11 | `_enforce_translation_limits` [translations/public.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L297-L298) |
| E12 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E13 | `read_batch` [translations/public.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/public.py#L583-L584) |
| UC-CONN-16 | `useStoryListPresentation.translateStory` [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |

> Coverage: the analysed code path for this use case is incomplete.
