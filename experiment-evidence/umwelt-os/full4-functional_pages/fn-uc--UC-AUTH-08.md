# UC-AUTH-08: POST /api/v1/agent-browser-jobs/invoke Login session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTH-08 | The system reads Account owner. | User with account write and workspace read and workspace write access | POST /api/v1/agent-browser-jobs/invoke | inferred [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

> Note: +12 more in the rule catalogue [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)
> Note: flow may be incomplete [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace r…
  participant s1 as System
  participant d1 as Data ModuleLifecycleRecord
  participant d2 as Data Owner
  a1->>s1: POST /api/v1/agent-browser-jobs/invoke…
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks declared length
  s1->>d1: reads
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Tool invocation exceeds the request siz…
  end
  break rejected
  s1-->>a1: Invalid tool invocation
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 21 more exceptions: see table
```

[tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)

## Preconditions

- Requires account, account write, workspace read, workspace write. [tools/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L80-L80) [tools/routes.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L97-L97)

## Main Flow

1. User with account write and workspace read and workspace write access calls ['POST /api/v1/agent-browser-jobs/invoke', 'POST /api/v1/tools/invoke']. [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)
2. The system checks the entered data (Id must match the required format; Source generation must be at least 1; Items may contain at most 100 items; Name must be at most 160 characters long; Name must be at least 1 characters long; Version must be at most 40 characters long; Version must be at least 1 characters long; Name must be at most 120 characters long; Name must be at most 200 characters long; Name is required; Items must be at most 32; Due at must match the required format; Items must be at most 500; Name must be at most 300 characters long; a dashboard cannot contain more than 100 placements; nameRequired; slack_version_invalid; Name must be at most 128 characters long; Source generation has a value limit; dueInstantOffsetRequired; calendar_page_too_large; Invalid workspace name). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system validates the request. [tools/routes.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L50-L50) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51)
4. The system checks that the request does not break this rule: Tool invocation exceeds the request size limit. [tools/routes.py:116-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L116-L119)
5. The system checks that the request does not break this rule: Tool invocation exceeds the request size limit. [tools/routes.py:122-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L122-L125)
6. The system checks that the request does not break this rule: Invalid tool invocation. [tools/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L131-L131)
7. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
8. The system reads ModuleLifecycleRecord. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)
9. The system validates the request. [tools/schemas.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L218-L218) [tools/schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L127-L127)
10. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Tool invocation exceeds the request size limit" when the accumulated tool invocation body size plus the incoming chunk is above 64_000 bytes [tools/routes.py:122-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L122-L125) | Tool invocation exceeds the request size limit |  | [BR-AUTH-40](fn-rules--cap-fc749882) |
| E2 | Rejected with "Invalid tool invocation" (condition: ToolInvocation.model_validate_json raises validation error) [tools/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L131-L131) | Invalid tool invocation |  | [BR-AUTH-89](fn-rules--cap-fc749882) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E8 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "Authentication required" when the caller's scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) | Authentication required |  | [BR-GEN-3444](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E15 | Rejected with "Explicit configured multi-workspace flag is required" when the type of the multi-workspace enabled setting is not bool [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) | Explicit configured multi-workspace flag is required |  | [BR-GEN-2217](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace owner required" when _scope.role is not "owner" [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84) | Workspace owner required |  | [BR-GEN-924](fn-rules--cap-gen) |
| E17 | Rejected with "Tool permissions must be nonempty strings within the supported bound" when the permissions list has more than 32 entries or any entry is not a non-empty string [tools/schemas.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L162-L163) | Tool permissions must be nonempty strings within the supported bound |  | [BR-GEN-2024](fn-rules--cap-gen) |
| E18 | Rejected with "Unknown tool or version" when the tool definition is missing or no handler is registered for the tool name [tools/registry.py:363-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L363-L366) | Unknown tool or version |  | [BR-AUTH-31](fn-rules--cap-fc749882) |
| E19 | Rejected with "Tool destination is not granted" when the destination is missing or not among the principal's granted destinations [tools/registry.py:391-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L391-L394) | Tool destination is not granted |  | [BR-AUTH-33](fn-rules--cap-fc749882) |
| E20 | Rejected with "Execution principal has no authorized scope" when the execution principal has no authorized scope [tools/registry.py:395-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L395-L400) | Execution principal has no authorized scope |  | [BR-AUTH-95](fn-rules--cap-fc749882) |
| E21 | Rejected with "Tool arguments do not match its registered schema" when the tool arguments do not match the registered input schema [tools/registry.py:209-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L209-L214) | Tool arguments do not match its registered schema |  | [BR-AUTH-90](fn-rules--cap-fc749882) |
| E22 | Rejected with "Schema or data exceeds the configured size limit" when the serialized size in bytes of the instance is greater than the configured instance size limit [tools/validator.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L70-L71) | Schema or data exceeds the configured size limit |  | [BR-AUTH-43](fn-rules--cap-fc749882) |
| E23 | Rejected with "Tool schema must be a JSON object" when the schema is not a JSON object [tools/validator.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L41-L42) | Tool schema must be a JSON object |  | [BR-AUTH-58](fn-rules--cap-fc749882) |
| E24 | Rejected with "Schema exceeds the configured size limit" when the serialized tool schema exceeds the configured schema size limit in UTF-8 bytes [tools/validator.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L44-L45) | Schema exceeds the configured size limit |  | [BR-AUTH-48](fn-rules--cap-fc749882) |
| E25 | Rejected with "Tool arguments exceed their size limit" when the serialized size in bytes of the tool arguments is greater than the tool's argument size limit [tools/registry.py:216-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L216-L224) | Tool arguments exceed their size limit |  | [BR-AUTH-44](fn-rules--cap-fc749882) |


## Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-AUTH-01](fn-rules--cap-fc749882), [BR-AUTH-02](fn-rules--cap-fc749882), [BR-AUTH-03](fn-rules--cap-fc749882), [BR-AUTH-07](fn-rules--cap-fc749882), [BR-AUTH-08](fn-rules--cap-fc749882), [BR-AUTH-09](fn-rules--cap-fc749882), [BR-AUTH-21](fn-rules--cap-fc749882), [BR-AUTH-30](fn-rules--cap-fc749882), [BR-AUTH-31](fn-rules--cap-fc749882), [BR-AUTH-33](fn-rules--cap-fc749882), [BR-AUTH-38](fn-rules--cap-fc749882), [BR-AUTH-40](fn-rules--cap-fc749882), [BR-AUTH-41](fn-rules--cap-fc749882), [BR-AUTH-43](fn-rules--cap-fc749882), [BR-AUTH-44](fn-rules--cap-fc749882), [BR-AUTH-48](fn-rules--cap-fc749882), [BR-AUTH-57](fn-rules--cap-fc749882), [BR-AUTH-58](fn-rules--cap-fc749882), [BR-AUTH-60](fn-rules--cap-fc749882), [BR-AUTH-72](fn-rules--cap-fc749882), [BR-AUTH-88](fn-rules--cap-fc749882), [BR-AUTH-89](fn-rules--cap-fc749882), [BR-AUTH-90](fn-rules--cap-fc749882), [BR-AUTH-94](fn-rules--cap-fc749882), [BR-AUTH-95](fn-rules--cap-fc749882), [BR-DASH-02](fn-rules--cap-863f9963), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-103](fn-rules--cap-gen), [BR-GEN-2024](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-281](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-405](fn-rules--cap-gen), [BR-GEN-406](fn-rules--cap-gen), [BR-GEN-4210](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-633](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-701](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-924](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-MCP-07](fn-rules--cap-a5615052), [BR-MCP-12](fn-rules--cap-a5615052), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

## Test Scenarios

- [Test Scenarios: Manage account sessions and workspace access](fn-tests--cap-fc749882) [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)

## Open Questions

- +12 more in the rule catalogue [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)
- flow may be incomplete [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188)

## Traceability

| Item | Code |
|---|---|
| S1 | `invoke_tool` [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [documents/schemas.py:631-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L631-L631) [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tools/routes.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L50-L50) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51) [news/topics.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L308-L308) [chat/models.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L424-L424) [chat/chat-context-bar.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L42-L42) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [dashboard/gadget-editor.tsx:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L167-L167) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [providers/livechart.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/livechart.py#L48-L49) [automations/rule-editor.tsx:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L202-L202) [sources/builtin-options.tsx:305-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-options.tsx#L305-L305) [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55) [knowledge/entity-detail-view.tsx:1109-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1109-L1109) [connectors/builtins.py:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L161-L161) [dashboard/layouts.py:9-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/layouts.py#L9-L9) [automations/tools.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L39-L39) [dashboard/gadget-editor.tsx:369-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L369-L373) [providers/workspace_apps.py:434-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L434-L435) [connectors/coin_catalog.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L54-L54) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [providers/google_api.py:848-849](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L848-L849) [sources/source-rename.tsx:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-rename.tsx#L86-L86) [sources/source-rename.tsx:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-rename.tsx#L31-L31) [workspaces/public.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L453-L453) |
| S3 | — [tools/routes.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L50-L50) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51) |
| S4 | `invoke_tool` [tools/routes.py:116-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L116-L119) |
| S5 | `invoke_tool` [tools/routes.py:122-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L122-L125) |
| S6 | `invoke_tool` [tools/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L131-L131) |
| S7 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S8 | `get_disabled_modules` [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) |
| S9 | — [tools/schemas.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L218-L218) [tools/schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L127-L127) [tools/schemas.py:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L134-L134) |
| S10 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `invoke_tool` [tools/routes.py:122-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L122-L125) |
| E2 | `invoke_tool` [tools/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L131-L131) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E7 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| E8 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E9 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E13 | `scope_actor` [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) |
| E14 | `require_settings_scope` [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) |
| E15 | `require_settings_scope` [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) |
| E16 | `list_tools` [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84) |
| E17 | — [tools/schemas.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/schemas.py#L162-L163) |
| E18 | `_invoke_tool` [tools/registry.py:363-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L363-L366) |
| E19 | `_invoke_tool` [tools/registry.py:391-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L391-L394) |
| E20 | `_invoke_tool` [tools/registry.py:395-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L395-L400) |
| E21 | `ToolRegistry._arguments_failure` [tools/registry.py:209-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L209-L214) |
| E22 | `validate_json_schema` [tools/validator.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L70-L71) |
| E23 | `_get_or_compile_validator` [tools/validator.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L41-L42) |
| E24 | `_get_or_compile_validator` [tools/validator.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/validator.py#L44-L45) |
| E25 | `ToolRegistry._arguments_failure` [tools/registry.py:216-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L216-L224) |
| UC-AUTH-08 | `invoke_tool` [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

> Coverage: the analysed code path for this use case is incomplete.
