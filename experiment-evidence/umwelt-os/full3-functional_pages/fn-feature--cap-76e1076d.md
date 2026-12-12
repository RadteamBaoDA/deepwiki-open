# Personal Memory and Knowledge Management

## What It Is For

The Personal Memory and Knowledge Management feature lets owners control what the assistant remembers about them and which of those memories count as valid knowledge. Owners can create, edit, accept, reject, invalidate, supersede, and forget assistant memories through dedicated memory interfaces and screens. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) When a memory is no longer valid, it can be invalidated with a recorded reason so it is no longer treated as trusted knowledge. [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) Anyone signed in can cancel the creation of a memory from the memory list, so nothing is saved. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) External clients can retrieve a single memory by its identifier, but only within the workspace that the memory belongs to. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) Any authenticated user can read the memory privacy configuration for their workspace. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) Users save a connection from the settings page so it can be reviewed and used. [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) A new connection must have a valid target and an authentication setup, and its authentication method must match the required format. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) Once a connection is registered, users can discover the capabilities it offers, so they know what it can do. [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) Discovery revisions must be at least 1. [tools/mcp_schemas.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L142-L142) Memory content must fall within a defined length range. [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37) Confidence values are capped for memory suggestions, episodic memories, supersessions, and exports. [memory/schemas.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L123-L123) [memory/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L40-L40)

## Who Uses It

- browser.owner_principal
- External client

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MEM-04 | [Forget an episodic memory](fn-uc--UC-MEM-04) | command | External client [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| UC-MEM-08 | Retrieve one stored memory | command | External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) |
| UC-MEM-09 | [Invalidate Episodic Memory](fn-uc--UC-MEM-09) | command | External client [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| UC-MEM-14 | [Supersede an episodic memory](fn-uc--UC-MEM-14) | command | External client [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| UC-MEM-07 | Read memory privacy configuration | command | Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEM-13 | [Save MCP connection](fn-uc--UC-MEM-13) | command | Any authenticated user [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-MEM-15 | Update episodic memory | command | Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) |
| UC-MEM-02 | Create an MCP connection | command | Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-MEM-05 | [Discover MCP connection capabilities](fn-uc--UC-MEM-05) | command | Any authenticated user [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-MEM-03 | Cancel episodic memory creation | command | Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) |
| UC-MEM-01 | Accept a memory suggestion | command | Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) |
| UC-MEM-11 | Reject memory candidate | command | Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) |
| UC-MEM-06 | [Forget episodic memory](fn-uc--UC-MEM-06) | command | Any authenticated user [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| UC-MEM-10 | [Purge selected episodic memory data](fn-uc--UC-MEM-10) | command | Any authenticated user [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) |
| UC-MEM-12 | Replace MCP capability grants | command | Any authenticated user [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
| UC-MEM-16 | Save memory privacy settings | command | Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEM-17 | list memories | query | Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) |

### UC-MEM-08: Retrieve one stored memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-08 [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Goal: Let an external client fetch a single memory by its identifier, within the workspace scope it belongs to. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Actors: External client [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Trigger: GET /api/v1/memories/{memory_id} [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
- Confidence: inferred [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L134-L134) [memory/routes.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L136-L136)

#### Main Flow

1. The external client sends a request to retrieve one memory by its memory identifier. [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)
2. The system checks that the memory identifier matches the required format, that the due date matches the required format, and that a due instant includes an explicit offset. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system checks that a valid workspace ID is supplied, and rejects the request with "A valid workspace ID is required" if it is not. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
5. The system looks up the requested memory and reports "Memory not found" if no such memory exists. [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)

#### Alternative and Exception Flows

- The request stops with an invariant violation error when the document version or chunk reference in the memory's provenance is missing. [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the condition is not met, the system shows "Memory not found". [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)
- The system rejects a due instant that lacks an explicit offset with the message dueInstantOffsetRequired. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source does not exist [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is supplied but no source identifier can be derived from it [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-65: Rejected with "Memory not found" when the memory is not found [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216) [memory/routes.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L153-L154)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" when the memory source evidence is not eligible (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message or source identifier is supplied but cannot be matched to the parsed record, or an origin is supplied that is not agent or model [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" when the provenance has no document evidence, no chat evidence, and is not manual [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the document provenance has no version ID or no chunk ID [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the row has provenance keys that cannot be verified for export and the row is not a manual memory [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the memory document evidence does not resolve to exactly one reference, or that reference points to a different document, or a given source is set and the reference points to a different source (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document check nor the chat check verifies it [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copied-content evidence is required and the provenance contains a field outside the supported copied fields [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131)



### UC-MEM-07: Read memory privacy configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-07 [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Goal: Allow any authenticated user to get the memory privacy configuration for their workspace. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Actors: Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Trigger: Any authenticated user starts "Read memory privacy configuration" on the screen [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Confidence: inferred [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L320-L320) [memory/routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L322-L322)

#### Main Flow

1. Any authenticated user starts a request to get the memory privacy configuration. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
2. The system performs the required checks on the request. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates the Memory Privacy Setting. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
4. The system calculates the excess, final sequence, and floor values. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the workspace ID is not a valid UUID, the system rejects the request with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the configured multi-workspace flag is not a boolean or the access fence is not valid, the system rejects the request with the message "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If a replay draft's principal does not match the admission, the system rejects the request with the message "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the multi-workspace flag is not a boolean, the system raises the error "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the condition is not met, the system shows "invariant violated: fence must not be None". (only when `rec is None`) [memory/_service.py:697-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L697-L698)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2480, BR-GEN-2907, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates the Memory Privacy Setting. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
- The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-55: Rejected with "invariant violated: fence must not be None" when the access fence is absent [core/publication.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L73-L74) [memory/_service.py:697-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L697-L698)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)



### UC-MEM-15: Update episodic memory

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-15 [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Goal: The system updates Episodic memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Actors: Any authenticated user [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
- Confidence: inferred [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

> Note: flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L163-L163) [memory/routes.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L165-L165)

#### Main Flow

1. The authenticated user chooses Save on the memory list to update an episodic memory. [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)
2. The system checks that the request does not break this rule: Memory not found or not active. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the episodic memory. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
4. The system calculates the excess, final sequence, and floor targets. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the memory evidence changed while it was being updated, the system stops with the conflict message "Memory evidence changed while it was being updated". [memory/_service.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L372-L373)
- If the configured multi-workspace flag or the original access fence is not valid, the system stops with the message "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the replay draft principal does not match the admission, the system stops with the message "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "invariant violated: prov.version_id and prov.chunk_id must not be None". [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the condition is not met, the system shows "Memory not found or not active". [memory/routes.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L185-L186)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system updates the episodic memory. [memory/_service.py:376-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L376-L386)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-06: Episodic memory confidence has a value limit [memory/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L51-L51)
- BR-MEM-10: Content must be at least 1 characters long [memory/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L49-L49)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source does not exist [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is supplied but no source identifier can be derived from it [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-61: Rejected with "Memory evidence changed while it was being updated" when the memory evidence provenance changed since it was loaded for update [memory/_service.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L372-L373)
- BR-MEM-66: Rejected with "Memory not found or not active" when the memory is not found or not active [memory/routes.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L185-L186)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" when the memory source evidence is not eligible (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message or source identifier is supplied but cannot be matched to the parsed record, or an origin is supplied that is not agent or model [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" when the provenance has no document evidence, no chat evidence, and is not manual [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the document provenance has no version ID or no chunk ID [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the row has provenance keys that cannot be verified for export and the row is not a manual memory [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the memory document evidence does not resolve to exactly one reference, or that reference points to a different document, or a given source is set and the reference points to a different source (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document check nor the chat check verifies it [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copied-content evidence is required and the provenance contains a field outside the supported copied fields [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)

#### Open Questions

- flow may be incomplete [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-02: Create an MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-02 [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Goal: Let an authenticated user register a new MCP connection with a valid target and authentication setup so it can be reviewed. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Actors: Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Trigger: Any authenticated user starts "Create an MCP connection" on Settings mcp page [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Confidence: inferred [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

> Note: +11 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Main Flow

1. Any authenticated user starts creating an MCP connection from the Settings MCP page. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
2. The system checks that bearer authentication includes a credential, that plain HTTP endpoints do not use bearer authentication, and that exactly one endpoint or deployment profile is specified. [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
3. The system creates the MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
4. The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
5. The system calculates the target for excess and the final sequence using floor rounding. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Bearer authentication requires a credential". [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- If the condition is not met, the system shows "Specify exactly one endpoint or deployment profile". [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- If the condition is not met, the system shows "stdio profiles cannot use bearer authentication or supplied credentials". [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- If the condition is not met, the system shows "HTTP requires endpoint and stdio requires deployment profile". [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- If the condition is not met, the system shows "Unauthenticated connections cannot set a bearer credential". [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "stdio connections cannot retain an existing bearer credential". [tools/mcp_repository.py:283-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L283-L289)
- If the condition is not met, the system shows "MCP credential is empty or outside the supported bounds". [tools/mcp_credentials.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L33-L34)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1568, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates the MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
- The state of connection changes. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-01: Connection draft auth method must match the required format [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60)
- BR-MEM-100: Rejected with "Plain HTTP MCP endpoints cannot use bearer authentication" when the MCP endpoint uses plain HTTP and the authentication method is not none (only when `self.endpoint is not None`) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
- BR-MEM-101: Rejected with "Bearer authentication requires a credential" when the authentication method is bearer and the credential update action is remove [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- BR-MEM-102: Rejected with "Unauthenticated connections cannot set a bearer credential" when the authentication method is none and the credential update action is replace [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- BR-MEM-105: Rejected with "stdio profiles cannot use bearer authentication or supplied credentials" when the transport is stdio and either an authentication method other than none is set or the credential update replaces credentials [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- BR-MEM-122: connection can change from any state to needs_review. [tools/mcp_repository.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L277-L277)
- BR-MEM-17: Connection draft endpoint must be at most 2048 characters long [tools/mcp_schemas.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L58-L58)
- BR-MEM-21: Connection draft name must be between 1 and 120 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-MEM-22: Connection draft name must be between 1 and 120 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-MEM-37: Connection draft timeout seconds has a value limit [tools/mcp_schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L64-L64)
- BR-MEM-38: Rejected with "Specify exactly one endpoint or deployment profile" when the endpoint and the deployment profile ID are both absent or both present [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- BR-MEM-39: Rejected with "HTTP requires endpoint and stdio requires deployment profile" when the transport is streamable HTTP without an endpoint, or the transport is not streamable HTTP and an endpoint is supplied [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- BR-MEM-51: Rejected with "Bearer authentication requires a configured credential" when the draft uses bearer authentication and the connection has no encrypted credential configured [tools/mcp_repository.py:325-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L325-L326)
- BR-MEM-52: Rejected with "stdio connections cannot retain an existing bearer credential" when the draft transport is stdio, an existing connection is being saved, the connection already retains an encrypted credential, and the credential update is not a removal [tools/mcp_repository.py:283-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L283-L289)
- BR-MEM-56: Rejected with "MCP stdio deployment profile is unavailable" (condition: get identity raises McpUnavailable for stdio transport) (only when `payload.transport.value == "stdio"`) [tools/mcp_management_routes.py:114-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L114-L117)
- BR-MEM-71: Rejected with "MCP credential envelope context does not match" when the envelope context does not match the expected context, or the credential value is missing, not a string, or empty [tools/mcp_credentials.py:68-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L68-L76)
- BR-MEM-73: Rejected with "MCP credential encryption key is not configured" when the encryption key is empty [tools/mcp_credentials.py:16-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L16-L17)
- BR-MEM-81: Rejected with "MCP credential is empty or outside the supported bounds" when the bearer credential is empty, exceeds 8192 bytes when UTF-8 encoded, or has a revision below 1 [tools/mcp_credentials.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L33-L34)
- BR-MEM-99: Rejected with "MCP connection input is invalid" (condition: test save connection insert and credential aad stay owner based raises ValueError) [tools/mcp_management_routes.py:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L147-L149)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Open Questions

- +11 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)



### UC-MEM-03: Cancel episodic memory creation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-03 [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Goal: Let any authenticated user cancel creating an episodic memory from the memory list so that nothing is saved. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Actors: Any authenticated user [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Trigger: Any authenticated user chooses "Cancel" on Memory list [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
- Confidence: inferred [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

> Note: flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L110-L110) [memory/routes.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L112-L112)

#### Main Flow

1. Any authenticated user chooses Cancel on the Memory list screen while creating an Episodic memory. [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)
2. The system checks the memory request before it continues. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The Episodic memory is set to active. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
4. The system creates the Episodic memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
5. The system calculates the excess of the final sequence, rounding down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If a replay draft's principal does not match the admission, the system stops with the message: "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "invariant violated: prov.version_id and prov.chunk_id must not be None". [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- If the condition is not met, the system shows "Memory evidence is removed or unavailable". [memory/_service.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L308-L309)
- If the multi-workspace flag is not a boolean, the system stops with the message: "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The Episodic memory is set to active. [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- The system creates the Episodic memory record. [memory/_service.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L295-L295)
- The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-03: Episodic memory confidence has a value limit [memory/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L40-L40)
- BR-MEM-08: Content must be between 1 and MAX_MEMORY_CONTENT_LENGTH characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-09: Content must be between 1 and MAX_MEMORY_CONTENT_LENGTH characters long [memory/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L37-L37)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source does not exist [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is supplied but no source identifier can be derived from it [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-114: Episodic memory can change from any state to active. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)
- BR-MEM-27: Rationale must be at most MAX_REASON_LENGTH characters long [memory/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L41-L41)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" when the memory source evidence is not eligible (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message or source identifier is supplied but cannot be matched to the parsed record, or an origin is supplied that is not agent or model [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" when the provenance has no document evidence, no chat evidence, and is not manual [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-86: Rejected with "Memory evidence is removed or unavailable" when the verified memory read returns no result [memory/_service.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L308-L309) [memory/_service.py:573-574](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L573-L574)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the document provenance has no version ID or no chunk ID [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the row has provenance keys that cannot be verified for export and the row is not a manual memory [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the memory document evidence does not resolve to exactly one reference, or that reference points to a different document, or a given source is set and the reference points to a different source (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document check nor the chat check verifies it [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copied-content evidence is required and the provenance contains a field outside the supported copied fields [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)

#### Open Questions

- flow may be incomplete [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-01: Accept a memory suggestion

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-01 [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Goal: Let any signed-in user accept a suggested memory so it is saved as episodic memory. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Actors: Any authenticated user [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects: Episodic memory [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
- Confidence: inferred [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

> Note: flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:397-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L397-L397) [memory/routes.py:399-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L399-L399)

#### Main Flow

1. Any authenticated user chooses Save on a memory suggestion in the Memory list to accept it as a memory candidate. [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)
2. The system checks the suggestion before any change is recorded. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the episodic memory and the Memory Suggestion record. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
4. The system calculates the excess, the final sequence, and the floor for the update. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, update, or delete the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the document provenance is missing its version or chunk reference, the system stops with an invariant violation, because both references must be present. [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the principal of a replay draft does not match the admission, the system stops with the message "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the episodic memory and the Memory Suggestion record. [memory/_service.py:1219-1219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1219-L1219) [memory/_service.py:1236-1236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1236-L1236)
- The system may create, update, or delete the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source does not exist [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is supplied but no source identifier can be derived from it [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" when the memory source evidence is not eligible (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message or source identifier is supplied but cannot be matched to the parsed record, or an origin is supplied that is not agent or model [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" when the provenance has no document evidence, no chat evidence, and is not manual [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the document provenance has no version ID or no chunk ID [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the row has provenance keys that cannot be verified for export and the row is not a manual memory [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the memory document evidence does not resolve to exactly one reference, or that reference points to a different document, or a given source is set and the reference points to a different source (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document check nor the chat check verifies it [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copied-content evidence is required and the provenance contains a field outside the supported copied fields [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)

#### Open Questions

- flow may be incomplete [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MEM-11: Reject memory candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-11 [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Goal: Any authenticated user rejects a suggested memory from the Memory list so that it is not saved. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Actors: Any authenticated user [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
- Confidence: inferred [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Main Flow

1. Any authenticated user chooses Save on the Memory list to reject a memory candidate. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
2. The system sends the rejection of the memory candidate to the server. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks the server's response for success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Postconditions

- The system sends the rejection of the memory candidate to the server. [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842)



### UC-MEM-12: Replace MCP capability grants

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-12 [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Goal: Replace a user's MCP capability grants atomically against the current MCP connection and discovery state. [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Actors: Any authenticated user [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Trigger: Any authenticated user starts "Replace MCP capability grants" on Settings mcp page [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
- Confidence: inferred [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

> Note: +10 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Main Flow

1. An authenticated user starts replacing MCP grants from the MCP settings page. [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)
2. The system checks that a valid workspace ID is provided, that the MCP connection or discovery has not changed, and that the MCP grant selection is valid, and asks the user to reload and retry if the connection or discovery has changed. [tools/mcp_schemas.py:240-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L240-L240) [tools/mcp_schemas.py:242-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L242-L242)
3. The system creates or updates the MCP capability grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
4. The system calculates the excess grants, the final sequence, and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
6. The system reads the MCP capabilities, the MCP connection, and the MCP discovery. [tools/mcp_repository.py:1166-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1166-L1175) [tools/mcp_repository.py:1075-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1075-L1085)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Grant expiry must be in the future". [tools/mcp_schemas.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L213-L214)
- If the condition is not met, the system shows "Grant expiry must include a timezone". [tools/mcp_schemas.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L210-L211)
- If the condition is not met, the system shows "Grant destination scope exceeds its aggregate size limit". [tools/mcp_schemas.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L232-L233)
- If the condition is not met, the system shows "Collection grants must be reviewed as read-only". [tools/mcp_schemas.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L222-L223)
- If the condition is not met, the system shows "Grant destinations must be nonempty strings of at most 255 characters". [tools/mcp_schemas.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L228-L231)
- If the condition is not met, the system shows "Grant scopes must not contain duplicates". [tools/mcp_schemas.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L224-L227)
- If the condition is not met, the system shows "Grant purpose and destinations must be explicit". [tools/mcp_schemas.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L220-L221)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1568, BR-GEN-1569, BR-GEN-1723, BR-GEN-2013, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the MCP capability grants. [tools/mcp_repository.py:663-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L663-L665) [tools/mcp_repository.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L685-L685)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-132: Discovery deployment profile hash must match the required format [tools/mcp_schemas.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L183-L183)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1723: Rejected with "MCP runtime supports at most 100 connections" when the number of matching MCP connections exceeds 100 [tools/mcp_repository.py:1176-1177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1176-L1177)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3675: Kind must pass its custom check [tools/models.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L292-L292)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-103: Rejected with "Collection grants must be reviewed as read-only" when the grant purpose is collection and the risk is not read-only [tools/mcp_schemas.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L222-L223)
- BR-MEM-104: Rejected with "Grant purpose and destinations must be explicit" when the grant purpose is neither chat nor collection, or no destinations are given [tools/mcp_schemas.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L220-L221)
- BR-MEM-110: Rejected with "Grant destination scope exceeds its aggregate size limit" when the combined UTF-8 byte length of the grant destinations exceeds 1_024 bytes [tools/mcp_schemas.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L232-L233)
- BR-MEM-111: Rejected with "Grant expiry must include a timezone" when the replacement grant expiry has no timezone or no UTC offset [tools/mcp_schemas.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L210-L211)
- BR-MEM-112: Rejected with "MCP grant selection is invalid" (condition: ValueError raised while replacing grants) [tools/mcp_management_routes.py:410-411](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L410-L411)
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
- BR-MEM-42: Rejected with "Grant destinations must be nonempty strings of at most 255 characters" when any grant destination is empty or longer than 255 characters [tools/mcp_schemas.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L228-L231)
- BR-MEM-46: Rejected with "Connection revision changed" when the connection revision differs from the expected revision [tools/mcp_repository.py:615-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L615-L616)
- BR-MEM-49: Rejected with "Discovery is stale or belongs to another connection" when no discovery exists for this connection at its current revision [tools/mcp_repository.py:627-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L627-L628)
- BR-MEM-63: Rejected with "Grant scopes must not contain duplicates" when the source IDs contain duplicates or the destinations contain duplicates [tools/mcp_schemas.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L224-L227)
- BR-MEM-64: Rejected with "Capability selections must be unique" when the selections contain duplicate capability IDs [tools/mcp_repository.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L630-L631)
- BR-MEM-67: Rejected with "Grant expiry must be in the future" when the normalized grant expiry is at or before the current UTC time [tools/mcp_schemas.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L213-L214)
- BR-MEM-93: Rejected with "MCP connection or discovery changed; reload and retry" (condition: repository.McpConflict raised during grant replacement) [tools/mcp_management_routes.py:406-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L406-L409)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)

#### Open Questions

- +10 more in the rule catalogue [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132)



### UC-MEM-16: Save memory privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-16 [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Goal: Let any authenticated user save their memory privacy settings so the chosen configuration is applied consistently. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Actors: Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Trigger: Any authenticated user chooses "Save memory settings" on Memory privacy settings [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Confidence: inferred [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Preconditions

- Requires account write, default workspace write. [memory/routes.py:341-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L341-L341) [memory/routes.py:343-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L343-L343)

#### Main Flow

1. The user chooses Save memory settings on the memory privacy settings screen. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
2. The system checks that the workspace is still current and that the save request is valid. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the memory privacy settings. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
4. The system calculates the excess, final sequence, and floor values. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, update, or delete the replay position and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the multi-workspace setting or the access fence is not of the required type, the system stops the save with the message "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If a replay draft's principal does not match the admitted principal, the system stops the save with the message "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the memory privacy settings. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
- The system may create, update, or delete the replay position and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)



### UC-MEM-17: list memories

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEM-17 [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Goal: not stated [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Actors: Any authenticated user [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Trigger: Any authenticated user starts "list memories" on Memory list [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
- Confidence: inferred [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)

#### Preconditions

- Requires account, default workspace read. [memory/routes.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L71-L71) [memory/routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L73-L73)

#### Main Flow

1. Any authenticated user starts "list memories" on Memory list. [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- If the condition is not met, the request is rejected (value error). [memory/_common.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L128)
- If the condition is not met, the system shows "Cursor binding does not match". [memory/_common.py:131-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L131-L139)
- If the condition is not met, the system shows "invariant violated: prov.version_id and prov.chunk_id must not be None". [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-802, BR-GEN-828, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-802: Rejected with "Cursor must be unpadded" when the cursor value contains "=" padding [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) [documents/_versions.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L247-L248)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source does not exist [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is supplied but no source identifier can be derived from it [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-12: Cursor must be between 1 and 512 characters long [memory/_common.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L127)
- BR-MEM-44: Rejected with "Cursor binding does not match" when the cursor is not canonical or its envelope is malformed, has the wrong version, a mismatched binding, or a non-string position [memory/_common.py:131-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L131-L139)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-68: Rejected when the cursor is empty or longer than 2048 characters, or it contains an equals sign [memory/_common.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_common.py#L127-L128)
- BR-MEM-70: Rejected with "Memory source evidence is removed or unavailable" when the memory source evidence is not eligible (only when `source_id is not None`) [memory/_privacy_cleanup.py:233-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L233-L234)
- BR-MEM-74: Rejected with "Memory export cannot verify copied-content provenance" when a conversation, message or source identifier is supplied but cannot be matched to the parsed record, or an origin is supplied that is not agent or model [memory/_export.py:231-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L231-L244)
- BR-MEM-75: Rejected with "Memory export cannot verify copied-content provenance" when the provenance has no document evidence, no chat evidence, and is not manual [memory/_export.py:447-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L447-L448)
- BR-MEM-76: Rejected with "Memory document evidence was removed or is being purged" when the provenance is not manual [memory/_export.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L334-L335)
- BR-MEM-77: Rejected with "Memory export cannot verify incomplete document provenance" when the provenance is not manual (only when `not prov.complete_doc`) [memory/_export.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L306-L307)
- BR-MEM-78: Rejected with "Memory export cannot verify partial conversation provenance" when the provenance is not manual (only when `prov.conversation_id is None or prov.message_id is None`) [memory/_export.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L264-L265)
- BR-MEM-79: Rejected with "Memory source evidence was removed or is being purged" when the provenance is not manual (only when `not eligible`) [memory/_export.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L388-L389)
- BR-MEM-80: Rejected with "Memory transcript evidence was removed or is not retained" when the memory's provenance is not marked as manual (only when `origin is None`) [memory/_export.py:274-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L274-L275)
- BR-MEM-88: Rejected with "invariant violated: prov.version_id and prov.chunk_id must not be None" when the document provenance has no version ID or no chunk ID [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- BR-MEM-89: Rejected with "Memory export cannot verify copied-content provenance" when the row has provenance keys that cannot be verified for export and the row is not a manual memory [memory/_export.py:202-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L202-L203)
- BR-MEM-92: Rejected with "Memory document evidence is removed or unavailable" when the memory document evidence does not resolve to exactly one reference, or that reference points to a different document, or a given source is set and the reference points to a different source (only when `has_document_identity`) [memory/_privacy_cleanup.py:196-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L196-L201)
- BR-MEM-95: Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document check nor the chat check verifies it [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309)
- BR-MEM-96: Rejected with "Memory provenance contains unsupported copied fields" when copied-content evidence is required and the provenance contains a field outside the supported copied fields [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

#### Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829)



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
- mcp discovery [tools/models.py:237-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L237-L283)
- Episodic memory [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- Memory Suggestion [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- Memory Privacy Setting [memory/models.py:209-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L209-L244)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Personal Memory and Knowledge Management](fn-rules--cap-76e1076d) [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) [memory/schemas.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L123-L123).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-6 | Which business capability do the labels of cap-76e1076d describe?  | open |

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
