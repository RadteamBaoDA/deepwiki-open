# UC-CON-07: Delete chat template

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-07 | The system deletes/updates ChatTemplate, Conversation. | Visitor | DELETE /api/v1/chat/templates/{template_id} | inferred [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |

- Side effects: Conversation [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data ChatTemplate , Conversation
  a1->>s1: Delete chat template
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1->>d1: reads
  s1->>d2: writes
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Workspace not found
  end
  Note over s1: 2 more exceptions: see table
```

[chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55)

## Main Flow

1. A visitor submits a request to delete a chat template. [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55)
2. The system checks that the template identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
6. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system deletes/updates ChatTemplate, Conversation. [chat/templates.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L278-L279) [chat/templates.py:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L287-L287)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E5 | Rejected with "Built-in templates are read-only" when the template is a built-in read-only template [chat/templates.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L275-L276) | Built-in templates are read-only |  | [BR-CON-34](fn-rules--cap-2cba8aae) |
| E6 | Rejected with "Template not found" when the template with the given id is not found for the scope [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) | Template not found |  | [BR-CON-29](fn-rules--cap-2cba8aae) |


## Postconditions

- The system deletes/updates ChatTemplate, Conversation. [chat/templates.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L278-L279) [chat/templates.py:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L287-L287)

## Business Rules

[BR-CON-29](fn-rules--cap-2cba8aae), [BR-CON-34](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) [chat/templates.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L247-L248)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55)

## Traceability

| Item | Code |
|---|---|
| S1 | `delete_chat_template` [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| S5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `delete_template` [chat/templates.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L278-L279) [chat/templates.py:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L287-L287) |
| E1 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E4 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E5 | `delete_template` [chat/templates.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L275-L276) |
| E6 | `get_template` [chat/templates.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L198-L199) |
| UC-CON-07 | `delete_chat_template` [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
