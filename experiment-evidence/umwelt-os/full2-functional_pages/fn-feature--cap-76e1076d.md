# Selective memory management and memory lifecycle

## What It Is For

Selective memory management lets owners decide which assistant memories the product keeps, and it gives them control over how those memories change over time. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) Owners can add a memory directly from the Memory list, and the system checks the request and records the change. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) These proposals appear as memory candidates, and an owner can accept one so that it is saved as an assistant memory, with the related records updated. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) An owner who does not want a candidate kept can reject it from the Memory list. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) Memory text must fall within a set length limit, and confidence values are capped. [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37) [memory/schemas.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L123-L123) An owner can update it. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) When a memory becomes outdated, it can be replaced by a corrected version, and the original is then marked as superseded. [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) A memory can also be marked as invalidated, with a recorded reason, so that it is no longer treated as valid knowledge. [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) Confidence limits apply at these stages too, including when a memory is superseded. [memory/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L71-L71) [memory/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L51-L51) Forgetting a memory removes it from retained storage, and any related memory candidate is superseded so it does not resurface. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) Owners can permanently erase records through the privacy controls, which give them a final say over what is remembered. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) Export of memories is also governed by confidence limits. [memory/schemas.py:208-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L208-L208) An external client can read a single memory only after the request passes checks on its identifier, workspace and scope. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) Similarly, a user's memory privacy configuration for a workspace is returned only after the request passes its access and validity checks. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

## Who Uses It

- browser.owner_principal
- External client

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MEM-04 | [Forget an assistant memory](fn-uc--UC-MEM-04) | command | External client [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-08 | Retrieve a memory | command | External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-09 | [Invalidate assistant memory](fn-uc--UC-MEM-09) | command | External client [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-14 | [Supersede an assistant memory](fn-uc--UC-MEM-14) | command | External client [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-07 | Get memory privacy configuration | command | Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEM-13 | [Save MCP connection settings](fn-uc--UC-MEM-13) | command | Any authenticated user [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-MEM-15 | Update Assistant memory | command | Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | Create an MCP connection | command | Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-MEM-05 | [Discover MCP connection tools](fn-uc--UC-MEM-05) | command | Any authenticated user [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-MEM-03 | Create Assistant memory | command | Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | Accept memory candidate | command | Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-11 | Reject memory candidate | command | Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-06 | [Forget an assistant memory](fn-uc--UC-MEM-06) | command | Any authenticated user [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-10 | [Purge selected memory data](fn-uc--UC-MEM-10) | command | Any authenticated user [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-12 | Replace MCP grants | command | Any authenticated user [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
| UC-MEM-16 | Save memory privacy settings | command | Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEM-17 | list memories | query | Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |

### UC-MEM-08: Retrieve a memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-08 [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Goal: Give an external client read access to one stored memory only after the request passes identifier, workspace and scope checks. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Actors: External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Trigger: GET /api/v1/memories/{memory_id} [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Confidence: inferred [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

> Note: +22 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L134-L134) [memory/routes.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L136-L136)

#### Main Flow

1. The external client requests a single memory through the memory retrieval endpoint. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
2. The system checks that the identifier matches the required format, that the due-at value matches the required format, and that a due instant offset is supplied. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system checks that a valid workspace ID is present. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks the type of the multi-workspace flag and reports 'invariant violated: unexpected type for flag' if it is unexpected. [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
5. The system checks that the request does not break this rule: Memory not found. [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-65: Rejected with "Memory not found" when the requested memory cannot be found, with state None [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216) [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manually created and a supplied conversation ID, message ID, source ID or origin fails to parse (states: copied, failed) [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the submitted memory contains fields beyond the export provenance fields and it is not a manual memory, in the copied state [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the reference count is not exactly 1, or the document or source does not match, in state unavailable (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copy evidence is required and neither document verification nor chat verification is present (state copied) [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw payload contains fields beyond the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Open Questions

- +22 more in the rule catalogue [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)



### UC-MEM-07: Get memory privacy configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-07 [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Goal: Return a user's memory privacy configuration for a workspace only after the request passes its access and validity guards. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Actors: Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Trigger: Any authenticated user starts "Get memory privacy configuration" on the screen [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Confidence: inferred [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

> Note: +20 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L320-L320) [memory/routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L322-L322)

#### Main Flow

1. Any authenticated user starts the get memory privacy config action for the Memory Privacy Setting. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
2. The system checks the request and its identities before any data is read or written. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates a Memory Privacy Setting record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
4. The system calculates the target as excess, final sequence, and floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- A positive membership revision is required. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- Source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- An explicit &lt;label&gt; scope is required. [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- Admin workspace access is read-only. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates a Memory Privacy Setting record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
- The system may create, delete, or update replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-55: Rejected with "invariant violated: fence must not be None" when the fence is None; state is None [core/publication.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L73-L74) [memory/_service.py:697-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L697-L698)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Open Questions

- +20 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)



### UC-MEM-15: Update Assistant memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-15 [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Goal: The system updates Assistant memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Actors: Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Confidence: inferred [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

> Note: +40 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
> Note: flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L163-L163) [memory/routes.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L165-L165)

#### Main Flow

1. Any authenticated user chooses Save on the memory list to update an assistant memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
2. The system checks that the request does not break this rule: Memory not found or not active. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the assistant memory. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
4. The system calculates the excess, the final sequence and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with the message 'A valid workspace ID is required' when the workspace identifier is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with the message 'A positive actor ID is required' when the acting user identifier is not a positive number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with the message 'A positive membership revision is required' when the membership revision is not a positive number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with the message 'Source identity and generation must be supplied together' when only one of the two is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with the message 'A valid source ID and positive generation are required' when the source ID or generation is invalid. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with the message 'A positive actor ID is required' when the user identifier is not a positive number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The system rejects the request with the message 'A valid workspace and membership role are required' when the workspace or role is invalid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with the message 'A valid workspace and positive revisions are required' when the workspace or any revision is invalid. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The system rejects the request with the message 'An explicit &lt;label&gt; scope is required' when the request does not carry an explicit scope for the owning domain. [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with the message 'Admin workspace access is read-only' when an administrator attempts a change on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system updates the assistant memory. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
- The system may create, delete or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-06: Assistant memory confidence has a value limit [memory/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L51-L51)
- BR-MEM-10: Content must be at least 1 characters long [memory/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L49-L49)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-61: Rejected with "Memory evidence changed while it was being updated" when the item's provenance differs from the hinted provenance during a memory update [memory/_service.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L372-L373)
- BR-MEM-66: Rejected with "Memory not found or not active" when the memory cannot be found, with state None or active [memory/routes.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L185-L186)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manually created and a supplied conversation ID, message ID, source ID or origin fails to parse (states: copied, failed) [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the submitted memory contains fields beyond the export provenance fields and it is not a manual memory, in the copied state [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the reference count is not exactly 1, or the document or source does not match, in state unavailable (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copy evidence is required and neither document verification nor chat verification is present (state copied) [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw payload contains fields beyond the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Open Questions

- +40 more in the rule catalogue [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-02: Create an MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-02 [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Goal: An authenticated user registers a valid MCP connection to an endpoint or deployment profile from the Settings MCP page, with its credential handling and workspace checks enforced. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Actors: Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Trigger: Any authenticated user starts "Create an MCP connection" on Settings mcp page [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Confidence: inferred [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

> Note: +32 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Main Flow

1. Any authenticated user starts creating an MCP connection from the Settings MCP page. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
2. The system checks that bearer authentication has a credential, that plain HTTP MCP endpoints do not use bearer authentication, and that exactly one endpoint or deployment profile is specified. [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
3. The system creates the MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
4. The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
5. The system calculates the excess target as the final sequence, rounded down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If bearer authentication is selected and the credential is removed, the system reports that bearer authentication requires a credential. [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- If both or neither of an endpoint and a deployment profile are specified, the system reports that exactly one endpoint or deployment profile must be specified. [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- If a stdio profile uses bearer authentication or a supplied credential, the system reports that stdio profiles cannot use bearer authentication or supplied credentials. [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- If an HTTP connection lacks an endpoint or a stdio connection lacks a deployment profile, the system reports that HTTP requires endpoint and stdio requires deployment profile. [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- If an unauthenticated connection tries to set a bearer credential, the system reports that unauthenticated connections cannot set a bearer credential. [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- If the workspace ID is not valid, the system reports that a valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not positive, the system reports that a positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not positive, the system reports that a positive membership revision is required. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the source identity and generation are not supplied together, the system reports that source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not valid or the generation is not positive, the system reports that a valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not positive, the system reports that a positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)

#### Postconditions

- The system creates the MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
- The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-01: Connection draft auth method must match the required format [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60)
- BR-MEM-100: Rejected with "Plain HTTP MCP endpoints cannot use bearer authentication" (only when `self.endpoint is not None`) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
- BR-MEM-101: Rejected with "Bearer authentication requires a credential" [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- BR-MEM-102: Rejected with "Unauthenticated connections cannot set a bearer credential" [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- BR-MEM-105: Rejected with "stdio profiles cannot use bearer authentication or supplied credentials" [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- BR-MEM-122: connection can change from any state to needs_review. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- BR-MEM-17: Connection draft endpoint must be at most 2048 characters long [tools/mcp_schemas.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L58-L58)
- BR-MEM-21: Connection draft name must be between 1 and 120 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-MEM-22: Connection draft name must be between 1 and 120 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-MEM-37: Connection draft timeout seconds has a value limit [tools/mcp_schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L64-L64)
- BR-MEM-38: Rejected with "Specify exactly one endpoint or deployment profile" when the endpoint and the deployment profile identifier are both absent or both present [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- BR-MEM-39: Rejected with "HTTP requires endpoint and stdio requires deployment profile" when whether the transport is streamable HTTP differs from whether an endpoint is provided [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- BR-MEM-51: Rejected with "Bearer authentication requires a configured credential" when the draft's auth method is bearer and the row's encrypted credential is None (states: None) [tools/mcp_repository.py:325-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L325-L326)
- BR-MEM-52: Rejected with "stdio connections cannot retain an existing bearer credential" when the MCP connection being saved or created uses the stdio transport, already has a connection ID, has a stored encrypted credential, and the operation is not a removal [tools/mcp_repository.py:283-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L283-L289)
- BR-MEM-56: Rejected with "MCP stdio deployment profile is unavailable" when identity retrieval for a stdio-transport MCP connection reports the MCP server as unavailable (only when `payload.transport.value == "stdio"`) [tools/mcp_management_routes.py:114-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L114-L117)
- BR-MEM-71: Rejected with "MCP credential envelope context does not match" [tools/mcp_credentials.py:68-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L68-L76)
- BR-MEM-73: Rejected with "MCP credential encryption key is not configured" when no key is provided for the MCP connection [tools/mcp_credentials.py:16-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L16-L17)
- BR-MEM-81: Rejected with "MCP credential is empty or outside the supported bounds" when no value is provided, the value exceeds 8192 bytes when UTF-8 encoded, or the credential revision is below 1 [tools/mcp_credentials.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L33-L34)
- BR-MEM-99: Rejected with "MCP connection input is invalid" [tools/mcp_management_routes.py:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L147-L149)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Open Questions

- +32 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)



### UC-MEM-03: Create Assistant memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-03 [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Goal: A signed-in user creates an Assistant memory from the Memory list, with the system validating the request and recording the change. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Actors: Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Trigger: Any authenticated user chooses "Cancel" on Memory list [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Confidence: inferred [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

> Note: +39 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
> Note: flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L110-L110) [memory/routes.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L112-L112)

#### Main Flow

1. Any authenticated user chooses Cancel on the Memory list screen to start creating an Assistant memory. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
2. The system checks the memory request before making any change. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system moves the Assistant memory to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
4. The system creates the Assistant memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
5. The system calculates the excess target using the final sequence, rounded down to the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the workspace ID is not a valid identifier, the system rejects the request with 'A valid workspace ID is required'. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system rejects the request with 'A positive actor ID is required'. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the system rejects the request with 'A positive membership revision is required'. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity and source generation is supplied, the system rejects the request with 'Source identity and generation must be supplied together'. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid identifier or the source generation is not a positive whole number, the system rejects the request with 'A valid source ID and positive generation are required'. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive whole number, the system rejects the request with 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or the membership or configuration revision is not a positive whole number, the system rejects the request with 'A valid workspace and positive revisions are required'. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If an admin workspace access scope is used while the workspace is locked, the system rejects the request with 'Admin workspace access is read-only'. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system moves the Assistant memory to the active state. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- The system creates the Assistant memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
- The system may create, delete or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-03: Assistant memory confidence has a value limit [memory/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L40-L40)
- BR-MEM-08: Content must be between 1 and MAX_MEMORY_CONTENT_LENGTH characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-09: Content must be between 1 and MAX_MEMORY_CONTENT_LENGTH characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-114: Assistant memory can change from any state to active. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- BR-MEM-27: Rationale must be at most MAX_REASON_LENGTH characters long [memory/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L41-L41)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manually created and a supplied conversation ID, message ID, source ID or origin fails to parse (states: copied, failed) [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-86: Rejected with "Memory evidence is removed or unavailable" when the projection is None, with the state None or unavailable [memory/_service.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L308-L309) [memory/_service.py:573-574](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L573-L574)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the submitted memory contains fields beyond the export provenance fields and it is not a manual memory, in the copied state [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the reference count is not exactly 1, or the document or source does not match, in state unavailable (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copy evidence is required and neither document verification nor chat verification is present (state copied) [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw payload contains fields beyond the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Open Questions

- +39 more in the rule catalogue [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-01: Accept memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-01 [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Goal: A signed-in user accepts a proposed memory so it is saved as assistant memory with the related replay records updated. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Actors: Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects: Assistant memory [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Confidence: inferred [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

> Note: +38 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
> Note: flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:397-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L397-L397) [memory/routes.py:399-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L399-L399)

#### Main Flow

1. The user chooses Save on the Memory list to accept a memory candidate. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
2. The system checks the memory candidate before it is saved. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the assistant memory and the memory candidate. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
4. The system calculates the excess, the final sequence and the floor for the memory records. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete or update the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with "A valid workspace ID is required" when the workspace identifier is invalid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with "A positive actor ID is required" when the actor identifier is not a positive number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with "A positive membership revision is required" when the membership revision is not a positive number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with "Source identity and generation must be supplied together" when only one of the two is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with "A valid source ID and positive generation are required" when the source identifier or generation is invalid. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with "A positive actor ID is required" when the user identifier is not a positive number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The system rejects the request with "A valid workspace and membership role are required" when the workspace or the membership role is invalid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with "A valid workspace and positive revisions are required" when the workspace or any revision is invalid. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with "Admin workspace access is read-only" when an administrator attempts a change on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the assistant memory and the memory candidate. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
- The system may create, delete or update the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manually created and a supplied conversation ID, message ID, source ID or origin fails to parse (states: copied, failed) [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the submitted memory contains fields beyond the export provenance fields and it is not a manual memory, in the copied state [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the reference count is not exactly 1, or the document or source does not match, in state unavailable (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copy evidence is required and neither document verification nor chat verification is present (state copied) [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw payload contains fields beyond the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Open Questions

- +38 more in the rule catalogue [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-11: Reject memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-11 [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Goal: An authenticated user rejects a memory candidate from the memory list so that it is not kept. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Actors: Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Confidence: inferred [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Main Flow

1. The authenticated user chooses Save on the memory list to reject a memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
2. The app sends a request to reject the selected memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app checks whether the response reports success before it returns the content. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The app sends a request to reject the selected memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)



### UC-MEM-12: Replace MCP grants

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-12 [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Goal: The system creates/updates mcp capability grant. [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Actors: Any authenticated user [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Trigger: Any authenticated user starts "Replace MCP grants" on Settings mcp page [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Confidence: inferred [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

> Note: +32 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Main Flow

1. Any authenticated user starts replacing MCP grants from the Settings MCP page. [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
2. The system checks that a valid workspace is identified and that the MCP connection or discovery has not changed; if it has, the user is asked to reload and retry, and the system checks that the MCP grant selection is valid. [tools/mcp_schemas.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L240-L240) [tools/mcp_schemas.py:242-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L242-L242)
3. The system creates or updates the MCP capability grant records for the selected grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
4. The system calculates the excess grants, the final sequence and the floor for the change. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, update or delete the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
6. The system reads the MCP capabilities, the MCP connection and the tool server discovery data. [tools/mcp_repository.py:1166-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1166-L1175) [tools/mcp_repository.py:1075-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1075-L1085)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the workspace ID is not a valid identifier, the request fails with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor is not a valid positive user identifier, the request fails with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a valid positive number, the request fails with "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity and source generation is supplied, the request fails with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid identifier or the source generation is not a positive whole number, the request fails with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user is not a valid positive user identifier, the request fails with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace is not valid or the membership or configuration revision is not a valid positive number, the request fails with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the caller has read-only admin access to a locked workspace, the request fails with "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the MCP capability grant records for the selected grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
- The system may create, update or delete the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-132: Discovery deployment profile hash must match the required format [tools/mcp_schemas.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L183-L183)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1723: Rejected with "MCP runtime supports at most 100 connections" when the number of ids is greater than 100 [tools/mcp_repository.py:1176-1177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1176-L1177)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3675: Kind must pass its custom check [tools/models.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L292-L292)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-103: Rejected with "Collection grants must be reviewed as read-only" when the purpose is collection and the risk is not read-only [tools/mcp_schemas.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L222-L223)
- BR-MEM-104: Rejected with "Grant purpose and destinations must be explicit" when the purpose is neither chat nor collection, or no destinations are given [tools/mcp_schemas.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L220-L221)
- BR-MEM-110: Rejected with "Grant destination scope exceeds its aggregate size limit" when the combined UTF-8 byte length of the destinations on the MCP capability grant being replaced is greater than 1_024 [tools/mcp_schemas.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L232-L233)
- BR-MEM-111: Rejected with "Grant expiry must include a timezone" when the supplied datetime lacks timezone information or a UTC offset [tools/mcp_schemas.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L210-L211)
- BR-MEM-112: Rejected with "MCP grant selection is invalid" when a value error is raised while replacing the MCP grants [tools/mcp_management_routes.py:410-411](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L410-L411)
- BR-MEM-125: Capability count has a value limit [tools/models.py:246-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L246-L246)
- BR-MEM-128: Descriptor must be at most 65536 [tools/models.py:296-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L296-L296)
- BR-MEM-13: Grant choice descriptor hash must match the required format [tools/mcp_schemas.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L194-L194)
- BR-MEM-130: Purpose must pass its custom check [tools/models.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L321-L321)
- BR-MEM-131: Risk must pass its custom check [tools/models.py:323-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L323-L323)
- BR-MEM-15: Grant choice destinations may contain at most 8 items [tools/mcp_schemas.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L198-L198)
- BR-MEM-18: Grant selection expected connection revision must be at least 1 [tools/mcp_schemas.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L240-L240)
- BR-MEM-32: Reviewed profile hash must match the required format [tools/mcp_schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L253-L253)
- BR-MEM-33: Discovery persist schema set hash must match the required format [tools/mcp_schemas.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L146-L146) [tools/models.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L249-L249)
- BR-MEM-34: Grant selection selections may contain at most 200 items [tools/mcp_schemas.py:242-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L242-L242)
- BR-MEM-36: Grant choice source ids may contain at most 100 items [tools/mcp_schemas.py:197-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L197-L197)
- BR-MEM-42: Rejected with "Grant destinations must be nonempty strings of at most 255 characters" when any destination is empty or longer than 255 characters [tools/mcp_schemas.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L228-L231)
- BR-MEM-46: Rejected with "Connection revision changed" when the connection revision differs from the expected revision [tools/mcp_repository.py:615-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L615-L616)
- BR-MEM-49: Rejected with "Discovery is stale or belongs to another connection" when the discovery is missing, and the state is None or stale [tools/mcp_repository.py:627-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L627-L628)
- BR-MEM-63: Rejected with "Grant scopes must not contain duplicates" when the grant's source identifiers or destinations contain duplicate values [tools/mcp_schemas.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L224-L227)
- BR-MEM-64: Rejected with "Capability selections must be unique" when the selections contain duplicate capability identifiers [tools/mcp_repository.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L630-L631)
- BR-MEM-67: Rejected with "Grant expiry must be in the future" when the normalized time is at or before the current UTC time [tools/mcp_schemas.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L213-L214)
- BR-MEM-93: Rejected with "MCP connection or discovery changed; reload and retry" when the repository raises an MCP conflict during replacement of the MCP grants [tools/mcp_management_routes.py:406-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L406-L409)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Open Questions

- +32 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)



### UC-MEM-16: Save memory privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-16 [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Goal: Let any authenticated user save memory privacy settings for their workspace from the Memory privacy settings screen. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Actors: Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Trigger: Any authenticated user chooses "Save memory settings" on Memory privacy settings [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Confidence: inferred [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

> Note: +19 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:341-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L341-L341) [memory/routes.py:343-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L343-L343)

#### Main Flow

1. Any authenticated user chooses Save memory settings on the Memory privacy settings screen to update the memory privacy configuration. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
2. The system checks the submitted memory settings. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the Memory Privacy Setting. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
4. The system calculates the target from the excess, the final sequence, and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the workspace ID is not valid, the system stops with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system stops with the message "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the system stops with the message "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity or source generation is supplied, the system stops with the message "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not valid or the source generation is not a positive whole number, the system stops with the message "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive whole number, the system stops with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is not valid or either revision is not a positive whole number, the system stops with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the admin workspace access is read-only while locked and the scope is an admin workspace read context, the system stops with the message "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the Memory Privacy Setting. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: Rejected when the final total is negative, or the final total exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative, or that value exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus one, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the span from the floor sequence to the head sequence inclusive, or the event count is nonzero and the first event does not match the floor sequence or the last event does not match the head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the maximum replay event size in bytes when UTF-8 encoded [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when the requested operation is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Open Questions

- +19 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)



### UC-MEM-17: list memories

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-17 [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Goal: not stated [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Actors: Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Trigger: Any authenticated user starts "list memories" on Memory list [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Confidence: inferred [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

> Note: +24 more in the rule catalogue [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L71-L71) [memory/routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L73-L73)

#### Main Flow

1. Any authenticated user starts "list memories" on Memory list. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-802: Rejected with "Cursor must be unpadded" when the cursor contains an equals sign [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) [documents/_versions.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L247-L248)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-12: Cursor must be between 1 and 512 characters long [memory/_common.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L127)
- BR-MEM-44: Rejected with "Cursor binding does not match" when the cursor does not match the encoded position, or the envelope binding or version does not match [memory/_common.py:131-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L131-L139)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-68: The condition of this rule could not be worded in business terms. [memory/_common.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L128)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when the memory is not manually created and a supplied conversation ID, message ID, source ID or origin fails to parse (states: copied, failed) [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the memory's provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the memory's provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the memory's provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the submitted memory contains fields beyond the export provenance fields and it is not a manual memory, in the copied state [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the reference count is not exactly 1, or the document or source does not match, in state unavailable (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copy evidence is required and neither document verification nor chat verification is present (state copied) [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the raw payload contains fields beyond the allowed copied fields (state copied) [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Open Questions

- +24 more in the rule catalogue [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)



## Screens

| Screen | Route |
|---|---|
| Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257) | — |
| Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |

## Data

- mcp capability [tools/models.py:286-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L286-L310)
- mcp capability grant [tools/models.py:313-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L313-L368)
- mcp connection 
- Tool server discovery [tools/models.py:237-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L237-L283)
- Assistant memory [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- Memory Candidate [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- Memory Privacy Setting [memory/models.py:209-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L209-L244)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Selective memory management and memory lifecycle](fn-rules--cap-76e1076d) [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) [memory/schemas.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L123-L123).

## Traceability

| Use case | Code |
|---|---|
| UC-MEM-04 | `delete_memory` [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-08 | `get_memory` [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-09 | `invalidate_memory` [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-14 | `supersede_memory` [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-07 | `getMemoryPrivacyConfig` [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEM-13 | `saveMcpConnection` [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-MEM-15 | `updateMemory` [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | `createMcpConnection` [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-MEM-05 | `discoverMcpConnection` [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-MEM-03 | `createMemory` [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | `acceptMemoryCandidate` [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-11 | `rejectMemoryCandidate` [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-06 | `forgetMemory` [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-10 | `purgeMemoryData` [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-12 | `replaceMcpGrants` [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
| UC-MEM-16 | `updateMemoryPrivacyConfig` [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEM-17 | — [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |
