# UC-GOA-13: Add selected context items to a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-GOA-13 [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- Goal: Let any authenticated user add chosen workspace context from the Context picker once the system has verified their identity, membership and workspace state. [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- Actors: Any authenticated user [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- Trigger: Any authenticated user chooses "Add selected" on Context picker [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- Confidence: inferred [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

> Note: +21 more in the rule catalogue [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
> Note: flow may be incomplete [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Main Flow

1. Any authenticated user chooses Add selected in the Context picker. [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
2. The system checks that the user ID is a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that a valid workspace and membership role are present. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that a positive membership revision is present. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
5. The system checks the incoming request. [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)
6. The system calculates the excerpt from the ranked chunk ID. [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012) [search/public.py:941-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L941-L941)
7. The system reads the workspace share. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718)
8. The system checks that a session digest is present in the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive whole number, the system rejects the action with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the action with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the workspace ID is not a valid identifier, the system rejects the action with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or any revision is not a positive whole number, the system rejects the action with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the workspace is not a valid workspace context, the system stops with the error "invariant violated: unexpected type for workspace". [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82)
- If more than 100 source generation fences are supplied, the system rejects the search with the message "Search source fence exceeds its supported bound". [search/public.py:1048-1049](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1048-L1049)
- If a remote search is requested without current source-generation fences, the system rejects it with the message "Remote search requires current source-generation fences". [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051)
- If the condition is not met, the system shows "Workspace owner required". [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054)
- If the acting user ID is not a positive whole number, the system rejects the action with the message "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If only one of source identity or source generation is supplied, the system rejects the action with the message "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

## Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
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
- BR-GEN-3520: The condition of this rule could not be worded in business terms. [documents/_translation.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_translation.py#L91-L91) [documents/routes.py:692-692](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L692-L692)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-08: Search Request cursor must be at most 256 characters long [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31)
- BR-GOA-100: Rejected with "Embedding response identity changed" when the returned model ID does not match the generation response model ID [search/public.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L736-L737)
- BR-GOA-104: Rejected with "Search source fence exceeds its supported bound" when the source generation fences list is not None and contains more than 100 entries [search/public.py:1048-1049](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1048-L1049)
- BR-GOA-117: Rejected with "Search results changed; retry" when the resource IDs from the grants differ from the requested IDs [search/routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L60-L61)
- BR-GOA-140: Global search, the command palette search or run action, and the Add selected action in the Context picker are covered by this calculation. [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012)
- BR-GOA-16: Embedding has a value limit [indexing/_common.py:274-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L274-L278)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GOA-24: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30)
- BR-GOA-35: Openlibrary_query_invalid [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) [providers/openlibrary.py:97-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/openlibrary.py#L97-L98)
- BR-GOA-36: Search Request query must be between 1 and 1000 characters long [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27)
- BR-GOA-53: Rejected when the requested chunk is not among the visible chunks and the requester has the member role [search/public.py:919-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L919-L921)
- BR-GOA-54: Rejected with "Saved endpoint is denied by deployment network policy" when the endpoint policy is denied, in the denied state [search/public.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L775-L776)
- BR-GOA-55: Rejected with "Remote search requires current source-generation fences" when the destination is not the local tool destination and no source generation fences exist [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051)
- BR-GOA-57: Rejected when the exception status code is not 503, and the state is status [_settings/execution.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/execution.py#L123-L124) [_settings/execution.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/execution.py#L94-L95)
- BR-GOA-61: Rejected with "Cursor does not match this query" when the search scope does not match the found results, the offset is negative or beyond the maximum offset, or the cursor does not encode the scoped offset [core/pagination.py:147-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L147-L153)
- BR-GOA-62: Rejected with "No permitted active embedding generation" when no embedding generation is available, the generation has no dimensions, no mapping exists, or the policy does not allow embeddings (states None, active) [search/public.py:777-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L777-L783)
- BR-GOA-63: Rejected with "Previous generation has no recorded embedding provider" when the generation has no provider identifier or no dimensions [indexing/_common.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L371-L372)
- BR-GOA-68: Rejected with "Embedding contains invalid values" when the submitted value is a boolean or is not a number [indexing/_common.py:283-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L283-L284)
- BR-GOA-69: Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a valid workspace context (only when `member_fence is not None`) [search/routes.py:192-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L192-L193) [search/routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L136-L137)
- BR-GOA-82: Rejected with "Embedding contains invalid values" when the numeric value is not finite [indexing/_common.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L286-L287)
- BR-GOA-83: Rejected when the caller has the member role and the current identifiers do not match the expected fences, or the read access fence differs from the admitted fence; roles member [search/public.py:984-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L984-L993)
- BR-GOA-84: Rejected with "Workspace owner required" when the caller has the member role and the destination is not the local destination, or source generation fences are present; states None or owner; roles member, owner, workspace owner [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054)
- BR-GOA-86: Rejected with "Embedding cannot be a zero vector" when the value is zero [indexing/_common.py:291-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L291-L292)
- BR-GOA-87: Rejected with "Invalid generation dimensions" [indexing/_common.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L227-L228)
- BR-GOA-90: Rejected with "Invalid embedding response" when the response is not a dictionary, or its data is not a list, or its data does not contain exactly one item [indexing/_common.py:259-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L259-L264)
- BR-GOA-91: Rejected with "invariant violated: unexpected type for scope" when the scope is not a workspace context [search/public.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L140-L141) [dashboard/routes.py:820-821](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L820-L821)
- BR-GOA-93: Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a workspace context [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82)
- BR-GOA-97: Rejected with "Previous generation has no recorded embedding provider" when a previous value exists and the generation provider ID is None, with the state None [search/public.py:792-793](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L792-L793)
- BR-GOA-98: The condition of this rule could not be worded in business terms. [search/public.py:794-796](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L794-L796)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-138: Rejected with "A PublicationFence is required" when the fence is not a publication fence [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Screens

- Context picker [chat/chat-context-bar.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L156-L156)

## Test Scenarios

- [Test Scenarios: Owner goal and task planning management](fn-tests--cap-3f0d8680) [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Open Questions

- +21 more in the rule catalogue [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)
- flow may be incomplete [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70)

## Traceability

| Item | Code |
|---|---|
| S1 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| S2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| S4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| S5 | — [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S6 | `_fuse_rankings` [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012) [search/public.py:941-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L941-L941) |
| S7 | `read_resource_grants` [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718) |
| S8 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E10 | `_member_fence` [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) |
| E11 | `search` [search/public.py:1048-1049](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1048-L1049) |
| E12 | `search` [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051) |
| E13 | `search` [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054) |
| E14 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E15 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| UC-GOA-13 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |

> Coverage: the analysed code path for this use case is incomplete.
