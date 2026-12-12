# UC-MEM-04: Forget an assistant memory

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MEM-04 [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Goal: An external client removes a stored assistant memory so that it is no longer retained, and any related memory candidate is superseded. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Actors: External client [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Trigger: DELETE /api/v1/memories/{memory_id} [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Side effects: Memory Candidate [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Side effects (conditional): replay head, ReplayRecord [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- Confidence: inferred [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

> Note: +40 more in the rule catalogue [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
> Note: flow may be incomplete [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

## Preconditions

- Requires account write, default workspace write. [memory/routes.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L194-L194) [memory/routes.py:196-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L196-L196)

## Main Flow

1. The External client sends a request to delete an assistant memory by its memory ID. [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
2. The system checks that the ID matches the required format, that the due at value matches the required format, and that the due instant includes a required offset. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)
3. The system updates the Assistant memory record. [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461)
4. The Assistant memory moves to the forgotten state. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459)
5. The system updates the Memory Candidate record. [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481)
6. The Memory Candidate moves to the superseded state. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
7. The system checks for an invariant violation with an unexpected type for a flag, and reports "Memory not found" when no matching memory exists. [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
8. The system calculates the excess, the final sequence, and the floor for the target. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
9. The system may create, delete, or update replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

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
- The configured multi-workspace feature flag must be a boolean. [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

## Postconditions

- The system updates the Assistant memory record. [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461)
- The Assistant memory moves to the forgotten state. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459)
- The system updates the Memory Candidate record. [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481)
- The Memory Candidate moves to the superseded state. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- The system may create, delete, or update replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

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
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any attribute of the draft differs from the corresponding value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to the listed operations and sets the state to deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a broad set of operations and screens, but no calculation logic is specified. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest event value is present and negative, or the total event count is greater than the maximum instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-MEM-106: Rejected with "invariant violated: source must not be None" when the source is missing [memory/_export.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_export.py#L397-L398)
- BR-MEM-109: Rejected with "Memory source provenance is not verifiable" when a source value is present while the source id is None [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176)
- BR-MEM-115: Assistant memory can change from any state to forgotten. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525)
- BR-MEM-121: Memory Candidate can change from any state to superseded. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- BR-MEM-45: Rejected with "Memory transcript evidence is removed or unavailable" (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L266-L267)
- BR-MEM-47: Rejected with "Memory conversation provenance is incomplete" when the conversation identifier or the message identifier is missing (state None) (only when `conversation_value is not None or message_value is not None`) [memory/_privacy_cleanup.py:255-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L255-L256)
- BR-MEM-50: Rejected with "Memory document provenance is incomplete" when the document ID, version ID, or chunk ID is None (states: None) (only when `has_document_identity`) [memory/_privacy_cleanup.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L182-L183)
- BR-MEM-58: Rejected with "Memory provenance is not verifiable" when the provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288)
- BR-MEM-59: Rejected with "Memory evidence changed while it was being forgotten" when the item's provenance differs from the hinted provenance while the memory is being forgotten [memory/_service.py:455-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L455-L456)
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

## Test Scenarios

- [Test Scenarios: Selective memory management and memory lifecycle](fn-tests--cap-76e1076d) [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

## Open Questions

- +40 more in the rule catalogue [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)
- flow may be incomplete [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191)

## Traceability

| Item | Code |
|---|---|
| S1 | — [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |
| S3 | `forget_memory` [memory/_service.py:459-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L461) |
| S4 | `forget_memory` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) |
| S5 | `forget_memory` [memory/_service.py:467-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L467-L481) |
| S6 | `forget_memory` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
| S7 | — [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [memory/routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L312-L313) [memory/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L215-L216) |
| S8 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S9 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E12 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E13 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E14 | `admit_scope` [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) |
| E15 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| UC-MEM-04 | `delete_memory` [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) |

> Coverage: the analysed code path for this use case is incomplete.
