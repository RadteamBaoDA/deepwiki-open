# UC-GOA-05: GET /api/v1/context/current Daily Brief Source Evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-05 | The system reads Notification, Task. | User with workspace observer read access | GET /api/v1/context/current | inferred [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |

> Note: +11 more in the rule catalogue [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)
> Note: flow may be incomplete [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data Goal , NewsObservation , Topic
  participant d2 as Data Notification , Task
  a1->>s1: GET /api/v1/context/current Daily Brief…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: timezone must be a valid IANA timezone
  end
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  Note over s1: 21 more exceptions: see table
```

[dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)

## Preconditions

- Requires workspace observer read. [dashboard/routes.py:756-756](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L756-L756)

## Main Flow

1. User with workspace observer read access calls GET /api/v1/context/current. [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)
2. The system checks the entered data (Items may contain at most 100 items; Items must be at most 32; Items must be at most 500; a dashboard cannot contain more than 100 placements; calendar_page_too_large). [documents/schemas.py:631-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L631-L631) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401)
3. The system checks that the request does not break this rule: timezone must be a valid IANA timezone; A valid workspace ID is required; A valid workspace owner is required; source_ids must be unique; Story cursor timestamps must include a timezone; Cursor source IDs must be unique; instant filters must include a timezone offset. [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system recalculates day relation. [dashboard/context.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/context.py#L51-L51)
5. The system reads Goal, News observation, Topic. [stories/_member.py:131-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L131-L135) [news/topics.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L619-L619)
6. The system recalculates complete, progress, score. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [news/relevance.py:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/relevance.py#L357-L357)
7. The system reads Notification, Task. [tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) [notifications/public.py:351-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/public.py#L351-L360)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "timezone must be a valid IANA timezone" (condition: ZoneInfo(value) raises ZoneInfoNotFoundError or ValueError) [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29)  | 422: timezone must be a valid IANA timezone |  | [BR-GOA-121](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "Admin workspace access is read-only" when the workspace is locked and the caller holds admin read-only access to it [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E16 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | Rejected with "invalid observation time window" when the observation window's start is at or after its end, or the window is longer than 3660 days [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106) | invalid observation time window |  | [BR-GEN-3513](fn-rules--cap-gen) |
| E18 | Rejected with "One or more sources are unavailable" when the scope snapshot for the source is None [observations/_reads.py:157-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/_reads.py#L157-L158) | One or more sources are unavailable |  | [BR-GOA-108](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E20 | Rejected with "Story dates must include a timezone" when a story date filter value is present and has no timezone offset [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36) | Story dates must include a timezone |  | [BR-GEN-3894](fn-rules--cap-gen) |
| E21 | Rejected with "source_ids must be unique" when the source IDs in the cursor scope contain a repeated ID [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28) | source_ids must be unique |  | [BR-GEN-2076](fn-rules--cap-gen) |
| E22 | Rejected with "date_from must be earlier than date_to" when both a start date and an end date are given and the start date is not earlier than the end date [stories/_read.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L62-L63) | date_from must be earlier than date_to |  | [BR-GOA-62](fn-rules--cap-3f0d8680) |
| E23 | Rejected with "Story cursor timestamps must include a timezone" when a story cursor timestamp does not include a timezone [news/schemas.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L326-L327) | Story cursor timestamps must include a timezone |  | [BR-GOA-119](fn-rules--cap-3f0d8680) |
| E24 | Rejected with "Cursor source IDs must be unique" when the resolved source snapshot in the cursor contains a repeated source ID [news/schemas.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L318-L319) | Cursor source IDs must be unique |  | [BR-GOA-81](fn-rules--cap-3f0d8680) |
| E25 | Rejected with "Workspace owner required" when a topic or entity filter is set by a caller who is not the owner or workspace owner [stories/_member.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L115-L116) | Workspace owner required |  | [BR-GOA-63](fn-rules--cap-3f0d8680) |

- Internal checks: BR-GOA-103, BR-GOA-117 [stories/_cursors.py:44-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L44-L54) [stories/_cursors.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L40-L41)

## Business Rules

[BR-DASH-02](fn-rules--cap-863f9963), [BR-GEN-103](fn-rules--cap-gen), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2076](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-281](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-325](fn-rules--cap-gen), [BR-GEN-3513](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3894](fn-rules--cap-gen), [BR-GEN-4210](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-594](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-01](fn-rules--cap-3f0d8680), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-GOA-06](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-103](fn-rules--cap-3f0d8680), [BR-GOA-108](fn-rules--cap-3f0d8680), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-115](fn-rules--cap-3f0d8680), [BR-GOA-117](fn-rules--cap-3f0d8680), [BR-GOA-118](fn-rules--cap-3f0d8680), [BR-GOA-119](fn-rules--cap-3f0d8680), [BR-GOA-120](fn-rules--cap-3f0d8680), [BR-GOA-121](fn-rules--cap-3f0d8680), [BR-GOA-126](fn-rules--cap-3f0d8680), [BR-GOA-127](fn-rules--cap-3f0d8680), [BR-GOA-134](fn-rules--cap-3f0d8680), [BR-GOA-135](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-147](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-22](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-32](fn-rules--cap-3f0d8680), [BR-GOA-37](fn-rules--cap-3f0d8680), [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-51](fn-rules--cap-3f0d8680), [BR-GOA-59](fn-rules--cap-3f0d8680), [BR-GOA-62](fn-rules--cap-3f0d8680), [BR-GOA-63](fn-rules--cap-3f0d8680), [BR-GOA-73](fn-rules--cap-3f0d8680), [BR-GOA-79](fn-rules--cap-3f0d8680), [BR-GOA-81](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-GOA-91](fn-rules--cap-3f0d8680), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-REL-08](fn-rules--cap-5762cd69) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273)

## Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)

## Open Questions

- +11 more in the rule catalogue [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)
- flow may be incomplete [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754)

## Traceability

| Item | Code |
|---|---|
| S1 | — [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |
| S2 | — [documents/schemas.py:631-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L631-L631) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) [news/topics.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L308-L308) [chat/chat-context-bar.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L42-L42) [providers/livechart.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/livechart.py#L48-L49) [dashboard/layouts.py:9-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/layouts.py#L9-L9) [providers/google_api.py:848-849](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L848-L849) |
| S3 | `validate_timezone` [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20) [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14) [news/schemas.py:23-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L23-L29) [news/schemas.py:324-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L324-L328) [news/schemas.py:311-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L311-L311) [news/schemas.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L316-L320) [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/topics.py:331-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L331-L331) [news/schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L292-L292) [news/schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L285-L285) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168) [tasks/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L159-L159) [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) |
| S4 | `relation_to_today` [dashboard/context.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/context.py#L51-L51) |
| S5 | `_member_list_stories` [stories/_member.py:131-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L131-L135) [news/topics.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L619-L619) [news/topics.py:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L673-L673) [goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) |
| S6 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [news/relevance.py:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/relevance.py#L357-L357) [news/relevance.py:366-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/relevance.py#L366-L369) |
| S7 | `list_tasks` [tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) [notifications/public.py:351-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/public.py#L351-L360) |
| E1 | `validate_timezone` [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29)  |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E4 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E13 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E14 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E15 | `admit_scope` [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) |
| E16 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| E17 | `ObservationQuery.validate_window` [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106) |
| E18 | `_current_source_scopes` [observations/_reads.py:157-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/_reads.py#L157-L158) |
| E19 | `crawl.append` [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) |
| E20 | `StoryFilter.dates_are_aware` [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36) |
| E21 | `StoryFilter.unique_source_ids` [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28) |
| E22 | `list_stories` [stories/_read.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L62-L63) |
| E23 | `StoryCursor.cursor_dates_are_aware` [news/schemas.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L326-L327) |
| E24 | `StoryCursor.cursor_sources_are_unique` [news/schemas.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L318-L319) |
| E25 | `_member_list_stories` [stories/_member.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L115-L116) |
| UC-GOA-05 | `current_context` [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |

> Coverage: the analysed code path for this use case is incomplete.
