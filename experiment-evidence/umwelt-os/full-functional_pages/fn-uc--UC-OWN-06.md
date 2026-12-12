# UC-OWN-06: List workspace invitations

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-06 [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Goal: The system calculates size (min(max(limit, 1), 100)). [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Actors: External client [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Trigger: GET /api/v1/workspaces/{workspace_id}/invitations [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Confidence: inferred [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)

## Preconditions

- Requires account. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)

## Main Flow

1. The external client sends a request to list the invitations of a given workspace. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
2. The request's limit is validated so that it is at most 100, at most 50, or at most 200, as the applicable rule requires. [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
3. The system checks that the acting user ID is a positive integer and rejects the request with "A positive actor ID is required" otherwise. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system resolves the workspace for the acting user and rejects the request with "Workspace not found" when no visible workspace exists. [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
5. The system checks that the request does not break this rule: Workspace owner required. [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)
6. The page size is set to the requested limit, raised to at least 1 and capped at 100. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)

## Business Rules

- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-333: Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GEN-335: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-OWN-83: Rejected with "Workspace not found" when the scope is missing [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) [workspaces/public.py:865-866](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L865-L866)
- BR-OWN-99: The condition of this rule could not be worded in business terms. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387) [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)

## Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)

## Traceability

| Item | Code |
|---|---|
| S1 | `invitation_list` [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| S2 | — [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38) [automations/routes.py:607-607](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L607-L607) [timeline/routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L39-L39) [relationships/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L127-L127) [relationships/routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L36-L36) [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) [dashboard/routes.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L424-L424) |
| S3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S4 | `_owner_management_read` [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) |
| S5 | `_owner_management_read` [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371) |
| S6 | `list_invitations` [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387) |
| E1 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E4 | `_owner_management_read` [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) |
| E5 | `_owner_management_read` [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371) |
| UC-OWN-06 | `invitation_list` [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
