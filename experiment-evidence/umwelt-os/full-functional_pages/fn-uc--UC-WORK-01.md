# UC-WORK-01: Grant workspace share

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-WORK-01 [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Goal: The system creates WorkspaceShare. [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Actors: Any authenticated user [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Trigger: Any authenticated user starts "Grant workspace share" on Shared briefs [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Side effects (conditional): WorkspaceShare [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
- Confidence: inferred [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

> Note: flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

## Main Flow

1. Any authenticated user starts granting a share from the Shared briefs screen. [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The request confirms that the expected revision and the resource revision are each at least 1. [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238)
5. The system reads Account Owner. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325)
6. The system creates the workspace share record. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)
7. The system checks that the request does not break this rule: error instanceof api error && error status === 409 && error code === 'brief_evidence_not_shared'. [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the acting user is not included in the initial account lock set, the request fails with the message "Actor must be included in the initial account lock set". [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the actor ID is not a positive integer, the request fails with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the request fails with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the workspace cannot be found, the request fails with the message "Workspace not found". [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- If no expected workspace revision is supplied, the request fails with the message "Workspace revision is required". [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- If the expected workspace revision differs from the current revision, the request fails with the message "Workspace revision changed". [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If the resource cannot be locked for the given identifier, the request fails with the message "Resource not found". [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825)
- If the condition is not met, the request is rejected (evidence not shared error). [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

## Postconditions

- The system creates the workspace share record. [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981)

## Business Rules

- BR-GEN-1383: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1384: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3086: Rejected with "Member not found" [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-WORK-02: Expected revision must be between 1 and 9007199254740991 [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237)
- BR-WORK-07: Resource revision must be at least 1 [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238)
- BR-WORK-08: Rejected with "Resource not found" when the document locks are not acquired for the shared resource under the given scope and multi-workspace mode [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825)
- BR-WORK-09: Rejected when an API error with status 409 and error code 'brief_evidence_not_shared' is returned [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45)

## Screens

- Shared briefs [dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108)

## Test Scenarios

- [Test Scenarios: Knowledge document search, retrieval and sharing](fn-tests--cap-aa2b95ab) [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

## Open Questions

- flow may be incomplete [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48)

## Traceability

| Item | Code |
|---|---|
| S1 | `BriefShareButton.grant` [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | — [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238) |
| S5 | `lock_account_lifecycle` [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) |
| S6 | `grant_share_in_uow` [workspaces/public.py:981-981](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L981-L981) |
| S7 | `BriefShareButton.grant` [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E7 | `lock_share_management` [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126) |
| E8 | `require_revision` [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) |
| E9 | `require_revision` [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) |
| E10 | `_owner_visible_projection` [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825) |
| E11 | `BriefShareButton.grant` [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45) |
| UC-WORK-01 | `BriefShareButton.grant` [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |

> Coverage: the analysed code path for this use case is incomplete.
