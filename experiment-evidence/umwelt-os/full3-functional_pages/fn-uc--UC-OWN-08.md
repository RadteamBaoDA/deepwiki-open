# UC-OWN-08: Serve live map events to an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-08 [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
- Goal: Let an external client read live map events for a workspace only after the identity, workspace, session, and map terms checks pass. [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
- Actors: External client [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
- Trigger: GET /api/v1/live-map/events [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
- Confidence: inferred [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

> Note: +2 more in the rule catalogue [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Preconditions

- Requires workspace observer read. [dashboard/live_map_routes.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L318-L318)

## Main Flow

1. An external client requests the live map events feed. [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)
2. The system checks the entered data (Id must match the required format; Source generation must be at least 1; Provider must be at most 64 characters long; Provider must be at least 1 characters long; Provider must be at most 120 characters long; Cik must be at most 10 characters long; Cik must match the required format; Country must be at most 3 characters long; Owner must be at most 39 characters long; Provider must be at most 32 characters long; Repo must be at most 100 characters long; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system confirms that a valid workspace and positive membership and configuration revisions are provided. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
6. The system confirms that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
7. The system reads the user account record. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [dashboard/live_map_routes.py:326-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L326-L329)
- The request fails with an HTTP error when the requested provider is not one of the supported live map providers. [dashboard/live_map_routes.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L330-L331)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Credential encryption unavailable". [dashboard/live_credentials.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L137-L138)
- If the condition is not met, the system shows "Stored map credentials unavailable". [dashboard/live_credentials.py:165-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L165-L173)
- If the condition is not met, the system shows "Live map terms not accepted". [dashboard/live_credentials.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L205-L208)
- If the condition is not met, the request is rejected (http exception). [dashboard/live_map_routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L130-L131)
- Internal checks: BR-GEN-1111, BR-GEN-1199, BR-GEN-1292, BR-GEN-1326, BR-GEN-1394, BR-GEN-1451, BR-GEN-1756, BR-GEN-2113, BR-GEN-2457, BR-GEN-2907, BR-GEN-3034, BR-GEN-3076, BR-GEN-3095, BR-GEN-3120, BR-GEN-3135, BR-GEN-3225, BR-GEN-828, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-OTH-138 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

## Business Rules

- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1261: Rejected with "Stored map credentials unavailable" (condition: decryption, JSON parsing or binding validation fails) [dashboard/live_credentials.py:165-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L165-L173)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1326: Rejected with "Invalid binding" when the envelope workspace ID differs from the workspace ID, or its revision differs from the revision, or the values are not a dictionary, or the values contain keys other than openweather_key, firms_key, sec_contact_email and terms_json, or any value is not a string [dashboard/live_credentials.py:156-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L156-L163)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1602: Rejected with "Credential encryption unavailable" (condition: key ring raises ValueError, TypeError or UnicodeEncodeError) [dashboard/live_credentials.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L137-L138)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2609: Rejected with "Live map terms not accepted" when the terms item is missing, the provider's terms record is missing or not a dictionary, or the record version does not match the item version [dashboard/live_credentials.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L205-L208)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3034: Rejected with "Live map terms unavailable" (condition: stored terms cannot be read) [dashboard/live_credentials.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L199-L199)
- BR-GEN-3076: Rejected with "Invalid terms records" when the stored map terms are not a valid object or contain a record that is not an object [dashboard/live_credentials.py:193-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L193-L197)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-478: Provider must be at least 1 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-64: Cik must match the required format [providers/filings.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/filings.py#L38-L38)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OTH-138: Rejected with "A PublicationFence is required" when the fence is not a publication fence [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25)
- BR-OWN-03: Cik must be at most 10 characters long [documents/_provider_fields.py:361-361](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_provider_fields.py#L361-L361) [dashboard/live_map_routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L322-L322)
- BR-OWN-05: Country must be at most 3 characters long [dashboard/live_map_routes.py:319-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L319-L319)
- BR-OWN-102: Rejected when the provider is not a live map provider (code provider_invalid) [dashboard/live_map_routes.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L330-L331)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-20: Data Source provider must be at most 120 characters long [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22)
- BR-OWN-21: Repo must be at most 100 characters long [dashboard/live_map_routes.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L321-L321)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-OWN-51: Rejected when the live credentials revision differs from the captured credentials revision (code live_map_configuration_changed) [dashboard/live_map_routes.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L347-L348) [dashboard/live_map_routes.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L449-L450)
- BR-OWN-63: Rejected when the number of registered jobs is 128 or more (code provider rate limited) (only when `job is None`) [dashboard/live_map_routes.py:126-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L126-L127)
- BR-OWN-65: Rejected when the number of observers already attached to the shared job is 128 or more (code provider rate limited) [dashboard/live_map_routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L130-L131)
- BR-OWN-83: Rejected with "Workspace not found" [dashboard/live_map_routes.py:326-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L326-L329)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat over collected knowledge](fn-tests--cap-9056fbe1) [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Open Questions

- +2 more in the rule catalogue [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313)

## Traceability

| Item | Code |
|---|---|
| S1 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [documents/schemas.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L469-L469) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [sources/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L22-L22) [documents/_provider_fields.py:361-361](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_provider_fields.py#L361-L361) [providers/filings.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/filings.py#L38-L38) [dashboard/live_map_routes.py:322-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L322-L322) [dashboard/live_map_routes.py:319-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L319-L319) [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320) [dashboard/live_map_routes.py:314-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L314-L314) [dashboard/live_map_routes.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L321-L321) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) |
| S3 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| S4 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| S5 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| S6 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S7 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E2 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E3 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `events` [dashboard/live_map_routes.py:326-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L326-L329) |
| E8 | `events` [dashboard/live_map_routes.py:330-331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L330-L331) |
| E9 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E10 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E11 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E12 | `_cipher` [dashboard/live_credentials.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L137-L138) |
| E13 | `_open_secrets` [dashboard/live_credentials.py:165-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L165-L173) |
| E14 | `require_live_terms` [dashboard/live_credentials.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L205-L208) |
| E15 | `_join_shared` [dashboard/live_map_routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L130-L131) |
| UC-OWN-08 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
