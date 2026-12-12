# UC-CON-06: Delete conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-06 | The system deletes Conversation. | User (not determined) | User (not determined) chooses "Delete conversation" on Delete conversation dialog | inferred [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |

- Side effects (conditional): agent tool call, BrowserPageEvidence, BrowserReadJob, ChatTemplate [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

> Note: flow may be incomplete [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Delete conversation dialog
  participant s1 as System
  participant d1 as Data Conversation
  participant d2 as Data AgentActivityLink , Owner
  participant d3 as Data AgentApproval , AgentEffect
  participant d4 as Data
  a1->>u1: Delete conversation
  u1->>s1: Delete conversation
  s1->>s1: checks
  s1->>d1: deletes
  s1->>d2: reads
  Note over d3: status set from request
  opt may update AgentToolCall
  s1->>d4: updates
  end
  s1->>d4: reads
  opt may writes BrowserPageEvidence…
  s1->>d4: writes
  end
  s1->>d1: deletes
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 12 more exceptions: see table
```

[chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Preconditions

- Agent Action Approval status is one of: approved, pending. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Agent Action Effect state is one of: in_flight, reserved. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Main Flow

1. The User (not determined) chooses Delete conversation in the Delete conversation dialog. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
2. The system checks whether the conversation is not found. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system deletes the Conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
4. The system reads Shared Agent Activity Link, Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:454-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L454-L461)
5. The state of Agent Action Approval, Agent Action Effect changes. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
6. The system may update agent tool call records. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
7. The system reads Browser Read Jobs. [tools/public.py:734-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L734-L738)
8. The system may delete or update Browser Page Evidence, Browser Read Jobs, and chat templates. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
9. The system deletes the Conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E9 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E10 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E11 | Rejected with "An explicit Agents workspace scope is required" when the agents workspace scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E13 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the configured multi-workspace feature flag is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E14 | Rejected with "An explicit workspace scope is required" when the workspace scope is neither a workspace context nor an internal job scope [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718) | An explicit workspace scope is required |  | [BR-CON-21](fn-rules--cap-2cba8aae) |
| E15 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [tools/public.py:719-720](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L719-L720) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E16 | Rejected with "Conversation not found" when the conversation was not deleted [chat/routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L583-L584) | Conversation not found |  | [BR-CON-25](fn-rules--cap-2cba8aae) |


## Postconditions

- The system deletes the Conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
- The state of Agent Action Approval, Agent Action Effect changes. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
- The system may update agent tool call records. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
- The system may delete or update Browser Page Evidence, Browser Read Jobs, and chat templates. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
- The system deletes the Conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Business Rules

[BR-CON-21](fn-rules--cap-2cba8aae), [BR-CON-25](fn-rules--cap-2cba8aae), [BR-CON-39](fn-rules--cap-2cba8aae), [BR-CON-40](fn-rules--cap-2cba8aae), [BR-CON-41](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1275](fn-rules--cap-gen), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4404](fn-rules--cap-gen), [BR-GEN-4412](fn-rules--cap-gen), [BR-GEN-667](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718) [chat/routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L583-L584)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Open Questions

- flow may be incomplete [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129) [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [chat/routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L583-L584) |
| S3 | `delete_conversation` [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:454-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L454-L461) |
| S5 | `_redact_run_effects_and_approvals` [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) |
| S6 | `purge_agent_runs` [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167) |
| S7 | `purge_browser_results_in_uow` [tools/public.py:734-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L734-L738) |
| S8 | `purge_browser_results_in_uow` [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757) [_public/conversations.py:103-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L103-L109) |
| S9 | `delete_conversation_in_scope` [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `crawl.append` [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) |
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E7 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E11 | `admit` [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) |
| E12 | `admit` [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) |
| E13 | `admit` [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) |
| E14 | `purge_browser_results_in_uow` [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718) |
| E15 | `purge_browser_results_in_uow` [tools/public.py:719-720](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L719-L720) |
| E16 | `delete_conversation` [chat/routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L583-L584) |
| UC-CON-06 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |

> Coverage: the analysed code path for this use case is incomplete.
