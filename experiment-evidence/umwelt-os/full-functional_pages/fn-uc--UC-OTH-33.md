# UC-OTH-33: Search CoinGecko coins for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-33 [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- Goal: An external client searches CoinGecko coins for a source through a workflow endpoint, and the request is served only when the workspace, source, credential, and quota checks pass. [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- Actors: External client [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- Trigger: GET /n8n/workflows/{source_id}/coingecko/coins [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- Side effects: _W [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- Confidence: inferred [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)

> Note: +24 more in the rule catalogue [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
> Note: flow may be incomplete [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)

## Main Flow

1. The external client requests a coin search for a given source through the workflow endpoint. [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
2. The system checks that the identifier matches the required format, that the search term Q is at least 2 characters long and does not exceed the length limits of 80, 100, 200, or 300 characters, and that the terms version matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19)
3. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the account ID is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system checks that the source is an editable CoinGecko datasource. [_routes/config.py:654-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L654-L657)
6. The system checks that a CoinGecko Demo API key has been saved before any coin search is run. [_routes/config.py:662-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L662-L673)
7. The system checks that max output tokens stays within its value limit and that the gateway identity matches the required format. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
8. The system updates the shared quota deferral record. [_routes/config.py:607-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L607-L610) [connectors/quota.py:396-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/quota.py#L396-L404)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the system shows "Source is not an editable CoinGecko datasource". [_routes/config.py:654-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L654-L657)
- If the condition is not met, the system shows "Save a CoinGecko Demo API key before searching coins". [_routes/config.py:662-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L662-L673)

## Postconditions

- The system updates the shared quota deferral record. [_routes/config.py:607-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L607-L610) [connectors/quota.py:396-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/quota.py#L396-L404)

## Business Rules

- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1614: Rejected when the body exceeds the configured maximum byte size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1985: Rejected when no terms version has been acknowledged, or the declared use is not one of the deployment uses (state: acknowledged) [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59)
- BR-GEN-1988: Rejected when the addresses are missing, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-2050: Rejected when the decision on the spec and row is not allowed [connectors/provider_terms.py:170-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L170-L171)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-2560: Rejected when the source identifier in the request differs from the source identifier in the path, or the slot in the request differs from the expected slot [connectors/credentials.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L77-L86)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2751: Rejected when the review is None, its state is not approved, it has no evidence reference, its reviewed terms version differs from the acknowledged terms version, or its allowed use is not a recognized use level; states None, acknowledged, approved [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)
- BR-GEN-2786: Rejected when no matching record exists (state: None) [dashboard/_common.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L102-L103) [dashboard/_common.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L124-L125)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3014: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-409: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-GEN-501: Q must be between 2 and 300 characters long [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19) [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157)
- BR-GEN-635: Terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-GOA-02: Citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-MEMO-40: A calculation applies to each operation listed in its scope. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-OTH-08: Coin id must match the required format [connectors/coin_catalog.py:47-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L47-L48)
- BR-OTH-107: Rejected when both a JSON body and a request body are present, with state None (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- BR-OTH-115: Rejected with "CoinGecko catalog is too large" when the body exceeds the maximum catalog size [connectors/coin_catalog.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L31-L32)
- BR-OTH-127: Rejected when the response content exceeds the maximum byte limit [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-152: Rejected with "CoinGecko catalog contains no selectable coins" when the coins list is missing or empty [connectors/coin_catalog.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L63-L64)
- BR-OTH-153: Rejected when it is not followable or has no location (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-162: Rejected with "CoinGecko catalog is invalid" when the rows value is not a list, or it contains more than 100_000 rows [connectors/coin_catalog.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L37-L38)
- BR-OTH-163: Rejected when the secret is not a string, or the binding does not match the REST binding [connectors/credentials.py:210-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L210-L213)
- BR-OTH-214: Rejected with "Save a CoinGecko Demo API key before searching coins" [_routes/config.py:662-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L662-L673)
- BR-OTH-222: Rejected when the scheme is https and the target scheme is not https (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-223: Rejected when the scheme is neither http nor https, the host is missing, or credentials are embedded (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-227: Rejected when the captured operation is neither empty nor the credential operation ID, while the request state is None or captured [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-239: Rejected with "Source is not an editable CoinGecko datasource" when the source provider is not coingecko, or the source status is neither active nor paused, in states active, paused, or status [_routes/config.py:654-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L654-L657)
- BR-OTH-261: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-27: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OTH-291: A calculation applies to the Live Map credential put operation and to each operation listed in its scope. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-OTH-34: Q must be between 2 and 300 characters long [_routes/config.py:641-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L641-L641)
- BR-OTH-40: Search or type a symbol must be between 1 and 32 characters long [connectors/coin_catalog.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L50-L50)
- BR-OTH-41: Search or type a symbol must be between 1 and 32 characters long [connectors/coin_catalog.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L50-L50)
- BR-OTH-47: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-60: Rejected when the advertised size consists of digits and is greater than the max bytes limit [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-78: Rejected with "Stored CoinGecko key is unavailable; re-enter it" [_routes/config.py:558-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L558-L561)
- BR-OTH-93: Rejected with "CoinGecko catalog returned no data" when the fetched body is None, with state None [connectors/coin_catalog.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L85-L86)
- BR-REP-151: A calculation applies when the state is active for each operation listed in its scope. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)

## Open Questions

- +24 more in the rule catalogue [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)
- flow may be incomplete [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636)

## Traceability

| Item | Code |
|---|---|
| S1 | `search_coingecko_coins` [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [news/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L19-L19) [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) [_routes/config.py:641-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L641-L641) [settings/openrouter_models.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L90-L90) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [news/routes.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L101-L101) [settings/openrouter-model-browser.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L281-L281) |
| S3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| S4 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S5 | `search_coingecko_coins` [_routes/config.py:654-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L654-L657) |
| S6 | `search_coingecko_coins` [_routes/config.py:662-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L662-L673) |
| S7 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S8 | `_load_coingecko_catalog` [_routes/config.py:607-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L607-L610) [connectors/quota.py:396-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/quota.py#L396-L404) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E12 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E13 | `_source` [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) |
| E14 | `search_coingecko_coins` [_routes/config.py:654-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L654-L657) |
| E15 | `search_coingecko_coins` [_routes/config.py:662-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L662-L673) |
| UC-OTH-33 | `search_coingecko_coins` [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |

> Coverage: the analysed code path for this use case is incomplete.
