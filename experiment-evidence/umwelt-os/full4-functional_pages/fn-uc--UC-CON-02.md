# UC-CON-02: Cancel chat response

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-02 | The system deletes/updates ChatTemplate, Chat To-Do Item, response run, Stream Event. | User (not determined) | User (not determined) starts "Cancel chat response" on Chat session | inferred [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |

- Side effects: response run, Chat To-Do Item, ChatTemplate [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat session
  participant s1 as System
  participant d1 as Data ResponseRun
  participant d2 as Data Owner
  participant d3 as Data ChatTemplate , ChatTodo , Response…
  participant d4 as Data
  participant x1 as chat response response_id
  a1->>u1: Cancel chat response
  u1->>s1: Cancel chat response
  Note over d1: status: any -> cancelled
  s1->>s1: checks
  s1->>d2: reads
  s1->>d3: writes
  Note over d1: status: any -> cancelled
  s1->>d4: creates
  Note over d1: status: any -> cancelled
  s1->>d4: creates
  s1->>x1: chat response response_id
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Response run not found
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  Note over s1: 21 more exceptions: see table
```

[chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Main Flow

1. The user starts cancelling a response from the chat session screen. [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)
2. The response run moves to the cancelled state. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871)
3. The system checks that the response run and its conversation still exist. [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891)
4. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system deletes or updates the chat template, chat to-do items, response run, and stream events as needed. [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118)
6. The response run moves to the cancelled state. [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)
7. The system records a new stream event for the cancellation. [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200)
8. The response run moves to the cancelled state. [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211)
9. The system records a new stream event for the cancellation. [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227)
10. The system publishes the response update to the chat response channel so subscribers receive the cancellation. [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Response run not found" when the response run record is missing for the cancel request [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) | Response run not found |  | [BR-CON-31](fn-rules--cap-2cba8aae) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E7 | Rejected with "Response run not found" when the response run's workspace differs from the owner's default workspace, or its actor differs from the owner [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891) | Response run not found |  | [BR-CON-32](fn-rules--cap-2cba8aae) |
| E8 | Rejected with "Conversation not found" when the conversation is missing [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896) | Conversation not found |  | [BR-GEN-1280](fn-rules--cap-gen) |
| E9 | Rejected with "This temporary conversation has expired" when the conversation is ephemeral and either has no expiry time or its expiry time has passed [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) | This temporary conversation has expired |  | [BR-GEN-1282](fn-rules--cap-gen) |
| E10 | Rejected with "Response run not found" when the response run record is missing [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929) | Response run not found |  | [BR-CON-30](fn-rules--cap-2cba8aae) |
| E11 | Rejected with "History consent is unavailable" when the history consent scope is missing [_worker/base.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L330-L331) | History consent is unavailable |  | [BR-CON-33](fn-rules--cap-2cba8aae) |
| E12 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E14 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E15 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E16 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E17 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E18 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E19 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E20 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E22 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E23 | Rejected with "Memory export privacy state is invalid" when the stored conversation history setting is not a true/false value, or the last-updated time is not a date-time with a time zone [memory/_privacy_cleanup.py:343-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L343-L349) | Memory export privacy state is invalid |  | [BR-CON-37](fn-rules--cap-2cba8aae) |
| E24 | Rejected with "History consent fence is missing" when the expected history consent fence is not a record [_worker/base.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L339-L340) | History consent fence is missing |  | [BR-CON-26](fn-rules--cap-2cba8aae) |
| E25 | Rejected with "History consent changed after response admission" when the expected consent flags or update time are not in the required types, or the stored history consent setting, persisted state or update time no longer matches the expected values [_worker/base.py:345-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L345-L352) | History consent changed after response admission |  | [BR-CON-36](fn-rules--cap-2cba8aae) |


## Postconditions

- The response run moves to the cancelled state. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871)
- The system deletes or updates the chat template, chat to-do items, response run, and stream events as needed. [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118)
- The response run moves to the cancelled state. [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)
- The system records a new stream event for the cancellation. [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200)
- The response run moves to the cancelled state. [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211)
- The system records a new stream event for the cancellation. [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227)
- The system publishes the response update to the chat response channel so subscribers receive the cancellation. [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46)

## Business Rules

[BR-CON-26](fn-rules--cap-2cba8aae), [BR-CON-30](fn-rules--cap-2cba8aae), [BR-CON-31](fn-rules--cap-2cba8aae), [BR-CON-32](fn-rules--cap-2cba8aae), [BR-CON-33](fn-rules--cap-2cba8aae), [BR-CON-36](fn-rules--cap-2cba8aae), [BR-CON-37](fn-rules--cap-2cba8aae), [BR-CON-43](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1280](fn-rules--cap-gen), [BR-GEN-1282](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [_worker/base.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L339-L340) [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531)

## Traceability

| Item | Code |
|---|---|
| S1 | `cancelResponse` [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| S2 | `cancel_response` [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) |
| S3 | `cancel_response` [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891) [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `_privacy_cancel_locked` [_worker/settle.py:160-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L160-L166) [_worker/settle.py:110-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L110-L118) [_worker/settle.py:130-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L130-L134) [_worker/settle.py:136-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L136-L142) [_worker/settle.py:143-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L143-L143) [_worker/settle.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L145-L145) |
| S6 | `_privacy_cancel_locked` [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) |
| S7 | `_privacy_cancel_locked` [_worker/settle.py:192-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L192-L200) |
| S8 | `_cancel_response_locked` [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211) |
| S9 | `_cancel_response_locked` [_worker/settle.py:219-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L219-L227) |
| S10 | `publish_response_signal` [chat/signals.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L46-L46) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `cancel_response` [chat/routes.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L887-L888) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `cancel_response` [chat/routes.py:890-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L890-L891) |
| E8 | `cancel_response` [chat/routes.py:895-896](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L895-L896) |
| E9 | `_reject_expired_conversation` [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) |
| E10 | `cancel_response` [chat/routes.py:928-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L928-L929) |
| E11 | `_require_privacy_fence` [_worker/base.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L330-L331) |
| E12 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E13 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E14 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E15 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E16 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E17 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E18 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E19 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E20 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E21 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E22 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| E23 | `read_export_privacy` [memory/_privacy_cleanup.py:343-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L343-L349) |
| E24 | `_require_privacy_fence` [_worker/base.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L339-L340) |
| E25 | `_require_privacy_fence` [_worker/base.py:345-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/base.py#L345-L352) |
| UC-CON-02 | `cancelResponse` [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
