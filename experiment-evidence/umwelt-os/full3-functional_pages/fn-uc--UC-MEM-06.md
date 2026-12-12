# UC-MEM-06: Forget episodic memory

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MEM-06 [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Goal: The system updates Episodic memory. [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Actors: Any authenticated user [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Trigger: Any authenticated user chooses "Save" on Memory list [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Side effects: Memory Suggestion [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Side effects (conditional): replay head, ReplayRecord [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
- Confidence: inferred [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

> Note: flow may be incomplete [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

## Preconditions

- Requires account write, default workspace write. [memory/routes.py:290-290](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L290-L290) [memory/routes.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L292-L292)

## Main Flow

1. Any authenticated user chooses Save on the Memory list to forget the Episodic memory. [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the Episodic memory. [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461)
4. The Episodic memory moves to the forgotten state. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459)
5. The system updates the Memory Suggestion. [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481)
6. The Memory Suggestion moves to the superseded state. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
7. The system calculates the excess items in the final sequence, rounded down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
8. The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Memory evidence changed while it was being forgotten". [memory/_service.py:455-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L455-L456)
- If the multi-workspace setting or the access fence is not valid, the system stops and reports that the actual configured flag and original access fence are required. [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the replay draft principal does not match the admission, the system stops and reports "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the document provenance is missing its version or chunk identifier, the system stops and reports an invariant violation that these must not be empty. [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-MEM-106, BR-MEM-109, BR-MEM-45, BR-MEM-47, BR-MEM-50, BR-MEM-58, BR-MEM-70, BR-MEM-74, BR-MEM-75, BR-MEM-76, BR-MEM-77, BR-MEM-78, BR-MEM-79, BR-MEM-80, BR-MEM-89, BR-MEM-92, BR-MEM-95, BR-MEM-96 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

## Postconditions

- The system updates the Episodic memory. [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461)
- The Episodic memory moves to the forgotten state. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459)
- The system updates the Memory Suggestion. [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481)
- The Memory Suggestion moves to the superseded state. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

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
- BR-GEN-3235: Rejected (condition: ) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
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
- BR-MEM-115: Episodic memory can change from any state to forgotten. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525)
- BR-MEM-121: Memory Suggestion can change from any state to superseded. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" when the memory transcript evidence is not verified (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the memory document provenance is incomplete, with the document, version, or chunk identifier missing (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance value is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-59: Rejected with "Memory evidence changed while it was being forgotten" when the memory evidence provenance changed since it was loaded for forgetting [memory/_service.py:455-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L455-L456)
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

## Screens

- Memory list [knowledge/memory-list.tsx:228-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/memory-list.tsx#L228-L257)

## Test Scenarios

- [Test Scenarios: Personal Memory and Knowledge Management](fn-tests--cap-76e1076d) [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

## Open Questions

- flow may be incomplete [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818)

## Traceability

| Item | Code |
|---|---|
| S1 | `forgetMemory` [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) [memory/routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L312-L313) |
| S3 | `forget_memory` [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461) |
| S4 | `forget_memory` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) |
| S5 | `forget_memory` [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481) |
| S6 | `forget_memory` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
| S7 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S8 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `forget_memory` [memory/_service.py:455-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L455-L456) |
| E3 | `_validate_replay_fence` [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) |
| E4 | `commit_with_replay` [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) |
| E5 | `_verify_export_document_evidence` [memory/_export.py:311-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L311-L314) |
| E6 | `_flag` [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) |
| UC-MEM-06 | `forgetMemory` [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) |

> Coverage: the analysed code path for this use case is incomplete.
