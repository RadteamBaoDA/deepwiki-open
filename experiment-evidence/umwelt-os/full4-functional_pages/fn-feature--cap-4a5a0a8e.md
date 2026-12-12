# AI Model and Privacy Settings

## What It Is For

Owners configure AI model roles and privacy consent through settings controls that read and update these choices. The settings area owns the AI provider and model-role setup, along with consent for each destination.

```mermaid
flowchart LR
  u1["Retrieve workspace model settings"]
  a1("User with workspace read access")
  u2["View privacy settings"]
  u3["Update workspace model settings"]
  a2("User with workspace write access")
  u4["Update privacy settings"]
  u5["Use AI settings state for model test re…"]
  a3("User with workspace read and workspace…")
  u6["Test visualization router settings"]
  u7["Create workflow"]
  a4("User not determined")
  u8["set active"]
  u9["Update workflow"]
  u10["View / search Drive workflow operation"]
  a1 --> u1
  a1 --> u2
  a2 --> u3
  a2 --> u4
  a3 --> u5
  a3 --> u6
  a4 --> u7
  a4 --> u8
  a4 --> u9
  a4 --> u10
```

[settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350)

## Who Uses It

- owner_admin_viewer_role
- User with owner access
- User with owner write access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-MOD-06 | Retrieve workspace model settings | The system validates the request. | GET /api/v1/settings/models | below [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-07 | View privacy settings | The system validates the request. | GET /api/v1/settings/privacy | [Open](fn-uc--UC-MOD-07) [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-04 | Update workspace model settings | The system validates the request. | PATCH /api/v1/settings/models | [Open](fn-uc--UC-MOD-04) [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-05 | Update privacy settings | The system validates the request. | PATCH /api/v1/settings/privacy | [Open](fn-uc--UC-MOD-05) [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-08 | Use AI settings state for model test results |  | User with workspace read and workspace write access starts "Use AI settings state for model test results" on Budgets & timeouts | below [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) |
| UC-MOD-09 | Test visualization router settings |  | User with workspace read and workspace write access starts "Test visualization router settings" on Models page | below [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) |
| UC-MOD-01 | Create workflow |  | User (not determined) starts "Create workflow" on Drive workflow operation | below [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) |
| UC-MOD-02 | set active | The system calls POST /api/v1/workflows/{workflow_id}/{action}. | User (not determined) starts "set active" on Drive workflow operation | below [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) |
| UC-MOD-03 | Update workflow | Change the details of an existing workflow. | User (not determined) starts "Update workflow" on Drive workflow operation | below [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) |
| UC-MOD-10 | find workflows |  | User (not determined) starts "find workflows" on Drive workflow operation | below [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) |

### UC-MOD-06: Retrieve workspace model settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-06 | The system validates the request. | User with workspace read access | GET /api/v1/settings/models | inferred [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant s1 as System
  a1->>s1: Retrieve workspace model settings
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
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
  s1-->>a1: A valid workspace ID is required
  end
  Note over s1: 8 more exceptions: see table
```

[settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)

#### Preconditions

- Requires workspace read. [settings/routes.py:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L305-L305)

#### Main Flow

1. A user with workspace read access requests the workspace model settings. [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)
2. The system checks that the supplied identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
6. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | Explicit owner scope is required |  | [BR-MOD-15](fn-rules--cap-4a5a0a8e) |
| E9 | Rejected with "Explicit configured feature flag is required" when the configured multi-workspace feature flag is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | Explicit configured feature flag is required |  | [BR-MOD-17](fn-rules--cap-4a5a0a8e) |
| E10 | Rejected with "Multi-workspace execution is disabled" when the actor is not account 1 and multi-workspace execution is not enabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | Multi-workspace execution is disabled |  | [BR-MOD-06](fn-rules--cap-4a5a0a8e) |
| E11 | Rejected with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision of the access scope differs from that of the stored execution configuration [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | Cache scope does not match execution configuration |  | [BR-MOD-16](fn-rules--cap-4a5a0a8e) |
| E12 | If Models id is invalid, the system shows "Duplicate model id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) | Duplicate model id |  | [BR-GEN-259](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-259](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-397](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MOD-06](fn-rules--cap-4a5a0a8e), [BR-MOD-15](fn-rules--cap-4a5a0a8e), [BR-MOD-16](fn-rules--cap-4a5a0a8e), [BR-MOD-17](fn-rules--cap-4a5a0a8e), [BR-OTH-08](fn-rules--cap-d0941e68) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305)



### UC-MOD-08: Use AI settings state for model test results

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-08 | Allow a signed-in workspace user to record and review AI model test results from the Budgets & timeouts settings screen while keeping the workspace scope, membership, and authentication checks in force. | User with workspace read and workspace write access | User with workspace read and workspace write access starts "Use AI settings state for model test results" on Budgets & timeouts | inferred [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read and workspace…
  participant u1 as UI Budgets timeouts
  participant s1 as System
  a1->>u1: Use AI settings state for model test re…
  u1->>s1: Use AI settings state for model test re…
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  Note over s1: 10 more exceptions: see table
```

[settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)

#### Preconditions

- Requires workspace read, workspace write. [model_gateway/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L100-L100) [settings/routes.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L203-L203)

#### Main Flow

1. User with workspace read and workspace write access opens Budgets & timeouts and chooses "['Cancel changes', 'use ai settings state']". [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)
2. The system checks that the workspace session is available and rejects the request if it is not. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system requires a session digest before it continues the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E8 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E9 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E10 | Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | Explicit owner scope is required |  | [BR-MOD-15](fn-rules--cap-4a5a0a8e) |
| E11 | Rejected with "Explicit configured feature flag is required" when the configured multi-workspace feature flag is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | Explicit configured feature flag is required |  | [BR-MOD-17](fn-rules--cap-4a5a0a8e) |
| E12 | Rejected with "Multi-workspace execution is disabled" when the actor is not account 1 and multi-workspace execution is not enabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | Multi-workspace execution is disabled |  | [BR-MOD-06](fn-rules--cap-4a5a0a8e) |
| E13 | Rejected with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision of the access scope differs from that of the stored execution configuration [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | Cache scope does not match execution configuration |  | [BR-MOD-16](fn-rules--cap-4a5a0a8e) |
| E14 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MOD-01](fn-rules--cap-4a5a0a8e), [BR-MOD-05](fn-rules--cap-4a5a0a8e), [BR-MOD-06](fn-rules--cap-4a5a0a8e), [BR-MOD-15](fn-rules--cap-4a5a0a8e), [BR-MOD-16](fn-rules--cap-4a5a0a8e), [BR-MOD-17](fn-rules--cap-4a5a0a8e), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)



### UC-MOD-09: Test visualization router settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-09 | Verify whether the workspace's visualization router can be used for remote routing so that the Models page reflects a valid, consented configuration. | User with workspace read and workspace write access | User with workspace read and workspace write access starts "Test visualization router settings" on Models page | inferred [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) |

> Note: flow may be incomplete [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

```mermaid
sequenceDiagram
  participant a1 as User with workspace read and workspace…
  participant u1 as UI Models page
  participant s1 as System
  a1->>u1: Test visualization router settings
  u1->>s1: Test visualization router settings
  s1->>s1: checks
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  Note over s1: 20 more exceptions: see table
```

[settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L203-L203) [settings/routes.py:530-530](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L530-L530)

#### Main Flow

1. A user with workspace read and workspace write access starts the visualization router state test from the Models page. [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)
2. The system checks that a session digest is present, that a credential is supplied, that the router is not internal, and that consent is given for remote routing. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286)
3. The system calculates whether remote visualization routing is allowed for the workspace. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E8 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E9 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E10 | Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | Explicit owner scope is required |  | [BR-MOD-15](fn-rules--cap-4a5a0a8e) |
| E11 | Rejected with "Explicit configured feature flag is required" when the configured multi-workspace feature flag is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | Explicit configured feature flag is required |  | [BR-MOD-17](fn-rules--cap-4a5a0a8e) |
| E12 | Rejected with "Multi-workspace execution is disabled" when the actor is not account 1 and multi-workspace execution is not enabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | Multi-workspace execution is disabled |  | [BR-MOD-06](fn-rules--cap-4a5a0a8e) |
| E13 | Rejected with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision of the access scope differs from that of the stored execution configuration [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | Cache scope does not match execution configuration |  | [BR-MOD-16](fn-rules--cap-4a5a0a8e) |
| E14 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E15 | Rejected when no API key is available either in the request or as the stored OpenRouter key (code credential_required) [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) | credential required |  | [BR-MOD-08](fn-rules--cap-4a5a0a8e) |
| E16 | Rejected with "Model gateway is not configured" when the base URL is missing or no API key is provided [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030) | Model gateway is not configured |  | [BR-OTH-282](fn-rules--cap-d0941e68) |
| E17 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E18 | Rejected when the visualization router is of the internal kind (code internal_router) [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681) | internal router |  | [BR-MOD-12](fn-rules--cap-4a5a0a8e) |
| E19 | Rejected when the visualization router does not allow remote use (code consent_required) [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683) | consent required |  | [BR-MOD-11](fn-rules--cap-4a5a0a8e) |
| E20 | Rejected when the typesafe router has no typesafe key (code credential_required) [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564) | credential required |  | [BR-MOD-14](fn-rules--cap-4a5a0a8e) |
| E21 | Rejected with "Web search endpoint is invalid" when the endpoint's scheme is not allowed (only 'https', or 'http' when HTTP is allowed), or the endpoint has no host, or the endpoint carries user information [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251) | Web search endpoint is invalid |  | [BR-OTH-227](fn-rules--cap-d0941e68) |
| E22 | Rejected with "Web search endpoint is invalid" (condition: ipaddress.ip_address(host) raises ValueError) [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257) | Web search endpoint is invalid |  | [BR-OTH-95](fn-rules--cap-d0941e68) |
| E23 | Rejected with "Web search endpoint host is not allowed by deployment policy" when the origin's host, with the port included unless it is the default for the scheme, is not in the deployment's allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265) | Web search endpoint host is not allowed by deployment policy |  | [BR-OTH-48](fn-rules--cap-d0941e68) |
| E24 | Rejected with "Visualization router settings changed; test again" when the current visualization router revision differs from the resolved revision [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) | Visualization router settings changed; test again |  | [BR-MOD-07](fn-rules--cap-4a5a0a8e) |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-24](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-393](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-MOD-02](fn-rules--cap-4a5a0a8e), [BR-MOD-03](fn-rules--cap-4a5a0a8e), [BR-MOD-06](fn-rules--cap-4a5a0a8e), [BR-MOD-07](fn-rules--cap-4a5a0a8e), [BR-MOD-08](fn-rules--cap-4a5a0a8e), [BR-MOD-11](fn-rules--cap-4a5a0a8e), [BR-MOD-12](fn-rules--cap-4a5a0a8e), [BR-MOD-13](fn-rules--cap-4a5a0a8e), [BR-MOD-14](fn-rules--cap-4a5a0a8e), [BR-MOD-15](fn-rules--cap-4a5a0a8e), [BR-MOD-16](fn-rules--cap-4a5a0a8e), [BR-MOD-17](fn-rules--cap-4a5a0a8e), [BR-MOD-18](fn-rules--cap-4a5a0a8e), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-227](fn-rules--cap-d0941e68), [BR-OTH-282](fn-rules--cap-d0941e68), [BR-OTH-48](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-95](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)

#### Open Questions

- flow may be incomplete [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MOD-01: Create workflow

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-01 | Create a new workflow in the external workflow automation service and confirm that it was assigned an identifier. | User (not determined) | User (not determined) starts "Create workflow" on Drive workflow operation | inferred [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive workflow operation
  participant s1 as System
  participant x1 as POST /api/v1/workflows
  a1->>u1: Create workflow
  u1->>s1: Create workflow
  s1->>x1: POST /api/v1/workflows
  s1->>s1: checks identifier
  s1-->>u1: result
  break rejected
  s1-->>u1: n8n workflow create response omitted it…
  end
```

[connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)

#### Main Flow

1. A user starts the create workflow action from the Drive workflow operation screen. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
2. The system sends a request to the external workflow automation service to create the workflow. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)
3. The system checks that the request does not break this rule: n8n workflow create response omitted its ID. [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "n8n workflow create response omitted its ID" when the returned workflow identifier is not a non-empty string [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362) | n8n workflow create response omitted its ID |  | [BR-MOD-09](fn-rules--cap-4a5a0a8e) |


#### Postconditions

- The system sends a request to the external workflow automation service to create the workflow. [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)

#### Business Rules

[BR-MOD-09](fn-rules--cap-4a5a0a8e) [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358)



### UC-MOD-02: set active

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-02 | The system calls POST /api/v1/workflows/{workflow_id}/{action}. | User (not determined) | User (not determined) starts "set active" on Drive workflow operation | inferred [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive workflow operation
  participant s1 as System
  participant x1 as POST /api/v1/workflows/ workflow_id / a…
  a1->>u1: set active
  u1->>s1: set active
  s1->>x1: POST /api/v1/workflows/ workflow_id / a…
  s1-->>u1: result
```

[connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Main Flow

1. User (not determined) starts "set active" on Drive workflow operation. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)
2. The system calls POST /api/v1/workflows/{workflow_id}/{action}. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Postconditions

- The system calls POST /api/v1/workflows/{workflow_id}/{action}. [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382)



### UC-MOD-03: Update workflow

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-03 | Change the details of an existing workflow. | User (not determined) | User (not determined) starts "Update workflow" on Drive workflow operation | inferred [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive workflow operation
  participant s1 as System
  participant x1 as PUT /api/v1/workflows/ workflow_id
  a1->>u1: Update workflow
  u1->>s1: Update workflow
  s1->>x1: PUT /api/v1/workflows/ workflow_id
  s1-->>u1: result
```

[connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Main Flow

1. A user starts the update workflow operation from the workflow screen. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)
2. The system sends the updated workflow details to the external workflow service. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Postconditions

- The system sends the updated workflow details to the external workflow service. [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371)



### UC-MOD-10: find workflows

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MOD-10 | not stated | User (not determined) | User (not determined) starts "find workflows" on Drive workflow operation | inferred [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive workflow operation
  participant s1 as System
  participant x1 as GET /api/v1/workflows
  participant x2 as GET /api/v1/workflows/ workflow_id
  a1->>u1: find workflows
  u1->>s1: find workflows
  s1->>x1: GET /api/v1/workflows
  s1->>s1: checks workflows
  s1->>s1: checks page
  s1->>x2: GET /api/v1/workflows/ workflow_id
  s1->>s1: checks payload
  s1-->>u1: result
  break rejected
  s1-->>u1: n8n workflow lookup returned an invalid…
  end
  break rejected
  s1-->>u1: n8n workflow lookup exceeded its pagina…
  end
  break rejected
  s1-->>u1: n8n workflow response is invalid
  end
```

[connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)

#### Main Flow

1. User (not determined) starts "find workflows" on Drive workflow operation. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
2. The system calls GET /api/v1/workflows. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320)
3. The system checks that the request does not break this rule: n8n workflow lookup returned an invalid list. [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325)
4. The system checks that the request does not break this rule: n8n workflow lookup exceeded its pagination bound. [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335)
5. The system calls GET /api/v1/workflows/{workflow_id}. [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
6. The system checks that the request does not break this rule: n8n workflow response is invalid. [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "n8n workflow lookup returned an invalid list". [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325) | n8n workflow lookup returned an invalid list |  | [BR-GEN-2767](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "n8n workflow lookup exceeded its pagination bound". [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335) | n8n workflow lookup exceeded its pagination bound |  | [BR-GEN-3032](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "n8n workflow response is invalid". [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) | n8n workflow response is invalid |  | [BR-GEN-2601](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2601](fn-rules--cap-gen), [BR-GEN-2767](fn-rules--cap-gen), [BR-GEN-3032](fn-rules--cap-gen) [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325)

#### Test Scenarios

- [Test Scenarios: AI Model and Privacy Settings](fn-tests--cap-4a5a0a8e) [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)



## Screens

| Screen | Route |
|---|---|
| Models page [models/page.tsx:5-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/models/page.tsx#L5-L12) | — |
| Drive workflow operation  | — |

## Data

- ModelTestResultRecord 

## Rules

The business rules of this feature are listed in [Business Rules: AI Model and Privacy Settings](fn-rules--cap-4a5a0a8e): 17 validation, 1 calculation [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286).

## Traceability

| Use case | Code |
|---|---|
| UC-MOD-06 | `read_models` [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) |
| UC-MOD-07 | `read_privacy` [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) |
| UC-MOD-04 | `patch_models` [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) |
| UC-MOD-05 | `patch_privacy` [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) |
| UC-MOD-08 | `useAiSettingsState` [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) [settings/ai-settings.tsx:580-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L580-L581) |
| UC-MOD-09 | `useVizRouterState` [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) [settings/viz-router-card.tsx:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L527-L527) [settings/viz-router-card.tsx:503-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L503-L508) |
| UC-MOD-01 | `N8nApi.create_workflow` [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) |
| UC-MOD-02 | `N8nApi.set_active` [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) |
| UC-MOD-03 | `N8nApi.update_workflow` [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) |
| UC-MOD-10 | — [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) |
