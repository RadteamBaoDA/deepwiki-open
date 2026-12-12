# UC-OTH-07: drive snapshot phase

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-07 [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Goal: The system calls GET /files, GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Actors: Any authenticated user [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Trigger: Any authenticated user starts "drive snapshot phase" on the screen [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Confidence: inferred [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

> Note: +16 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
> Note: flow may be incomplete [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Main Flow

1. Any authenticated user starts "drive snapshot phase" on the screen. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
2. The system requests a starting change token from the external drive service. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
3. The system pauses the receipt when the number of requests already made has reached the per-receipt limit. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
4. The request is checked against the output token limit and the gateway identity format. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The remaining wait time is taken from the probe's remaining time when it is a positive number, otherwise from the standard breaker-open period. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system checks that the starting change token is a non-empty text value. [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268)
7. The system checks that the scope index is a whole number within the range of the file list and that the folders are a list. [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277)
8. The system retrieves each file's details from the external drive service. [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041)
9. drive snapshot cursor changes from to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
10. The system lists files and retrieves their contents or exports from the external drive service. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

## Alternative and Exception Flows

- The wait stops with an error because the process is reported as exited but no return code is available. [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- If the condition is not met, the request is rejected (value error). [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- The operation fails with a timeout error because the deadline has passed. [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- The collection fence is lost because the admission could not be renewed, and the collection stops. [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- The collection fence is lost because the source no longer exists, and the collection stops. [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- The collection fence is lost because the terms revision no longer matches the admission revision, and the collection stops. [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Tool calling is recorded as unsupported for this model, so the tool request is not made. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)

## Postconditions

- drive snapshot cursor changes from to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
- The system lists files and retrieves their contents or exports from the external drive service. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

## Business Rules

- BR-GEN-1109: Rejected with "asyncio reported process exit without a return code" when no response code is present [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1358: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405 or 422, with states rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-GEN-1520: Rejected with "Model gateway network policy denied the destination" when the underlying cause of the failure is an endpoint network policy error and the state is denied [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-GEN-1614: Rejected when the body exceeds the configured maximum byte size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1863: Rejected when the mapping is None or its model is blank after trimming whitespace; the state is None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-GEN-1988: Rejected when the addresses are missing, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-2037: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-2585: Rejected when the policy is local-only, or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3244: Rejected when the wait time is not None and is at least the inline retry-after limit in seconds [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3602: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-05: Children must be at most 3 [providers/google_api.py:1243-1243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1243-L1243)
- BR-OTH-104: Rejected when the index is a boolean or not an integer, falls outside the range from 0 to the number of file IDs, or the folders value is not a list [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277)
- BR-OTH-107: Rejected when both a JSON body and a request body are present, with state None (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- BR-OTH-126: Rejected when the number of records reaches the maximum record limit, or the current batch bytes plus the record's bytes exceed the maximum batch size in bytes [providers/google_api.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L198-L199)
- BR-OTH-127: Rejected when the response content exceeds the maximum byte limit [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-153: Rejected when it is not followable or has no location (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-155: The condition of this rule could not be worded in business terms. [providers/google_api.py:1220-1221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1220-L1221)
- BR-OTH-165: Rejected when the start token is not text or is empty [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268)
- BR-OTH-166: Rejected when the value is not an object or its id does not equal the given identifier (code drive_file_invalid) [providers/google_api.py:1043-1044](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1043-L1044)
- BR-OTH-168: Rejected when the value is not a text string, or it is empty [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-213: The condition of this rule could not be worded in business terms. (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-221: Rejected when it is not the case that the scheduler's admission renewal returns false, while the state is False or false (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-222: Rejected when the scheme is https and the target scheme is not https (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-223: Rejected when the scheme is neither http nor https, the host is missing, or credentials are embedded (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-227: Rejected when the captured operation is neither empty nor the credential operation ID, while the request state is None or captured [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-232: Rejected when the number of requests has reached the per-receipt maximum [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-233: Rejected when the total transport bytes exceed the maximum allowed total bytes [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-238: Rejected when the source is missing (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-248: Rejected when the current time has passed the operation's deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-261: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-282: drive snapshot cursor can change from any state to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
- BR-OTH-47: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-60: Rejected when the advertised size consists of digits and is greater than the max bytes limit [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Open Questions

- +16 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- flow may be incomplete [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Traceability

| Item | Code |
|---|---|
| S1 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| S2 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| S3 | `_RequestBudget.get` [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) |
| S4 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S5 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S6 | `_drive_snapshot_phase` [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268) |
| S7 | `_drive_snapshot_phase` [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277) |
| S8 | `_drive_file_metadata` [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) |
| S9 | `_drive_snapshot_phase` [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295) |
| S10 | `_drive_file_content` [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) [providers/google_api.py:1239-1239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1239-L1239) |
| E1 | `_StdioProcess.wait` [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) |
| E2 | `_RequestBudget.get` [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) |
| E3 | `_prepare_request_body` [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146) |
| E4 | `_resolve_hop` [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) |
| E5 | `_resolve_hop` [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) |
| E6 | `SendGate.__call__` [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242) |
| E7 | `_authorize` [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) |
| E8 | `_authorize` [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) |
| E9 | `_authorize` [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) |
| E10 | `_authorize` [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) |
| E11 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E12 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E13 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E14 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E15 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| UC-OTH-07 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |

> Coverage: the analysed code path for this use case is incomplete.
