# UC-AUT-20: Update workspace name

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-20 | The system updates Workspace. | User with account write access | PATCH /api/v1/workspaces/{workspace_id} | inferred [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data Owner
  participant d3 as Data Workspace
  a1->>s1: Update workspace name
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks actor user id, ids
  s1->>d1: reads
  s1->>d2: reads
  s1->>d3: updates
  s1-->>a1: result
  break rejected
  s1-->>a1: Actor must be included in the initial a…
  end
  break rejected
  s1-->>a1: Authentication required
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 10 more exceptions: see table
```

[workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198)

## Preconditions

- Requires account write. [workspaces/routes.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L202-L202)

## Main Flow

1. A user with account write access submits a request to update the name of a workspace. [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198)
2. The system validates the request fields, including the workspace identifier format, a name of at least 1 character, and an expected revision of at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284)
3. The system checks that the request is well formed. [workspaces/schemas.py:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L153-L153) [workspaces/schemas.py:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L152-L152)
4. The system checks that the request does not break this rule: Actor must be included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
5. The system reads Login session, Account owner. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
6. The system checks that the request does not break this rule: Authentication required. [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
7. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
8. The system trims the submitted name and rejects it if it is empty or longer than 160 characters. [workspaces/public.py:453-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L454)
9. The system updates Workspace. [workspaces/public.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L456-L456)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Actor must be included in the initial account lock set" when the acting user is set and is not among the account IDs locked for the request [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) | Actor must be included in the initial account lock set |  | [BR-GEN-960](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from actor_user_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) | Authentication required |  | [BR-GEN-1069](fn-rules--cap-gen) |
| E3 | Rejected with "CSRF token is invalid" when a CSRF token is supplied and does not match the session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) | CSRF token is invalid |  | [BR-GEN-1308](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the actor is missing [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace not found" when the actor is missing [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) | Workspace not found |  | [BR-GEN-950](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when _owner.role is not "owner" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace revision is required" when no expected workspace revision is supplied [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) | Workspace revision is required |  | [BR-GEN-1567](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace revision changed" when the expected workspace revision differs from the actual workspace revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) | Workspace revision changed |  | [BR-GEN-1566](fn-rules--cap-gen) |
| E13 | Rejected with "Invalid workspace name" when the trimmed workspace name is empty or longer than 160 characters [workspaces/public.py:453-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L454) | Invalid workspace name |  | [BR-AUT-118](fn-rules--cap-5fb87755) |
| E14 | If Name is invalid, the system shows "nameRequired; Invalid workspace name". [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292) | nameRequired; Invalid workspace name |  | [BR-GEN-406](fn-rules--cap-gen), [BR-MCP-07](fn-rules--cap-a5615052) |


## Postconditions

- The system updates Workspace. [workspaces/public.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L456-L456)

## Business Rules

[BR-AUT-118](fn-rules--cap-5fb87755), [BR-AUT-15](fn-rules--cap-5fb87755), [BR-AUT-26](fn-rules--cap-5fb87755), [BR-AUT-29](fn-rules--cap-5fb87755), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1069](fn-rules--cap-gen), [BR-GEN-1308](fn-rules--cap-gen), [BR-GEN-1566](fn-rules--cap-gen), [BR-GEN-1567](fn-rules--cap-gen), [BR-GEN-178](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-406](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-950](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-GEN-960](fn-rules--cap-gen), [BR-MCP-07](fn-rules--cap-a5615052), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1) [workspaces/public.py:453-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L454) [workspaces/schemas.py:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L153-L153)

## Test Scenarios

- [Test Scenarios: Timeline event management](fn-tests--cap-5fb87755) [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198)

## Traceability

| Item | Code |
|---|---|
| S1 | `workspace_edit` [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42) [workspaces/schemas.py:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L152-L152) [chat/models.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L424-L424) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/gadget-editor.tsx:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L167-L167) [automations/rule-editor.tsx:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L202-L202) [sources/builtin-options.tsx:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-options.tsx#L305-L305) [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55) [knowledge/entity-detail-view.tsx:1109-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1109-L1109) [connectors/builtins.py:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L161-L161) [automations/tools.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L39-L39) [dashboard/gadget-editor.tsx:369-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L369-L373) [connectors/coin_catalog.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L54-L54) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348) [sources/source-rename.tsx:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-rename.tsx#L86-L86) [sources/source-rename.tsx:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-rename.tsx#L31-L31) [workspaces/public.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L453) |
| S3 | — [workspaces/schemas.py:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L153-L153) [workspaces/schemas.py:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L152-L152) |
| S4 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| S5 | `lock_account_lifecycle` [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333) |
| S6 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| S7 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S8 | `edit_workspace_in_uow` [workspaces/public.py:453-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L454) |
| S9 | `edit_workspace_in_uow` [workspaces/public.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L456-L456) |
| E1 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E2 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| E3 | `lock_account_lifecycle` [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `lock_account_lifecycle` [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) |
| E8 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E9 | `lock_owner_management` [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) |
| E10 | `lock_owner_management` [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) |
| E11 | `require_revision` [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) |
| E12 | `require_revision` [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) |
| E13 | `edit_workspace_in_uow` [workspaces/public.py:453-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L454) |
| E14 | — [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42) [chat/models.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L424-L424) [dashboard/gadget-editor.tsx:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L167-L167) [automations/rule-editor.tsx:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L202-L202) [sources/builtin-options.tsx:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-options.tsx#L305-L305) [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55) [knowledge/entity-detail-view.tsx:1109-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1109-L1109) [connectors/builtins.py:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L161-L161) [automations/tools.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L39-L39) [dashboard/gadget-editor.tsx:369-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L369-L373) [connectors/coin_catalog.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L54-L54) [sources/source-rename.tsx:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-rename.tsx#L86-L86) [workspaces/public.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L453) |
| UC-AUT-20 | `workspace_edit` [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
