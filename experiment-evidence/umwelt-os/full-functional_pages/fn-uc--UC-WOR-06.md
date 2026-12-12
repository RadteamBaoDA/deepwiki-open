# UC-WOR-06: Retrieve country intelligence index scores

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-WOR-06 [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Goal: Give an external client the country intelligence index for requested countries after the request and workspace scope are validated. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Actors: External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Trigger: GET /api/v1/intelligence/cii [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Confidence: inferred [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

## Preconditions

- Requires workspace observer read. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

## Main Flow

1. The external client requests the country intelligence index for a set of countries. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
2. The system validates that the requested countries list does not exceed 31 items. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
3. The system checks that the request contains at most 31 requested countries. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
4. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
6. The system checks that the workspace is valid and that the membership and configuration revisions are positive. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace is invalid or a revision is not positive, the request fails with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is missing or not positive, the request fails with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is missing or not positive, the request fails with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54)

## Business Rules

- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2862: Rejected with "Workspace owner required" when the caller's scope role is not owner or admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-WOR-01: Countries may contain at most 31 items [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
- BR-WOR-04: Requested countries may contain at most 31 items [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)

## Test Scenarios

- [Test Scenarios: External Data Collection and News Intelligence](fn-tests--cap-563ad85c) [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

## Traceability

| Item | Code |
|---|---|
| S1 | — [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| S2 | — [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) |
| S3 | — [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) |
| S4 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| S5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| S6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E1 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E2 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E3 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `_owner_access` [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54) |
| UC-WOR-06 | `read_cii_availability` [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
