# UC-OTH-07: drive snapshot phase

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-07 [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Goal: The system calls GET /files. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Actors: Any authenticated user [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Trigger: Any authenticated user starts "drive snapshot phase" on Native google [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- Confidence: inferred [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

> Note: +19 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
> Note: flow may be incomplete [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Main Flow

1. Any authenticated user starts "drive snapshot phase" on Native google. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
2. The system requests the starting change token from Google Drive. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
3. The system checks whether the request count for this receipt has reached the per-receipt cap. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
4. The system sends a page request to Google Drive within the shared credential and send limits. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The system calculates the remaining request allowance for the current receipt. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system checks whether a valid start token is present. [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268)
7. The system checks whether the scope index, folders and file identifiers are present and valid. [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277)
8. The system retrieves file metadata, exports and media content for the files in scope. [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028)
9. drive snapshot cursor changes to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
10. The system lists files from Google Drive. [providers/google_api.py:1239-1239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1239-L1239)

## Alternative and Exception Flows

- The run fails when the process is reported as exited without a return code. [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- The receipt pauses when the request count reaches the per-receipt cap. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- The run fails with a value error when both a JSON body and a request body are supplied. [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- The request is refused as an unsafe destination when the scheme is not http or https, the host is missing, or embedded credentials are present. [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- The request is refused as an unsafe destination when no address is resolved or any resolved address is not public. [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199)
- The run fails with a timeout error when the deadline has passed. [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- Collection stops with a collection fence lost condition when the admission cannot be renewed. [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- Collection stops with a collection fence lost condition when the source no longer exists. [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- Collection stops with a collection fence lost condition when the terms revision no longer matches the admission revision. [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Tool calling is recorded as unsupported for this model, so the tool-calling request is not made. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- The model gateway denies the destination under its network policy. [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- The model gateway stream fails and the failure is handled as a stream failure. [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)

## Postconditions

- The system retrieves file metadata, exports and media content for the files in scope. [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028)
- drive snapshot cursor changes to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)

## Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1643: Rejected when the body is greater than the maximum allowed size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-03: Children must be at most 3 [providers/google_api.py:1243-1243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1243-L1243)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-10: Drive_file_identity_invalid [providers/google_api.py:952-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L952-L953)
- BR-OTH-107: Rejected when the record count reaches the maximum record limit, or the current batch bytes plus the record's bytes exceed the maximum batch size [providers/google_api.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L198-L199)
- BR-OTH-108: Rejected when the response content is larger than the maximum allowed byte size [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-113: Rejected when the text length is greater than 1_000_000 characters [providers/google_api.py:958-959](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L958-L959)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-133: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-135: Rejected when the child is not a dictionary or its identifier is not a string [providers/google_api.py:1220-1221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1220-L1221)
- BR-OTH-139: Rejected when the file is not an object, its ID is not a string, or its ID is empty (code drive_file_invalid) [providers/google_api.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L950-L951)
- BR-OTH-146: The condition of this rule could not be worded in business terms. (only when `not isinstance(state.get("change_token"), str)`) [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268)
- BR-OTH-147: Rejected when the value is not a structured record or its id field does not equal the identifier (code drive_file_invalid) [providers/google_api.py:1043-1044](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1043-L1044)
- BR-OTH-149: Rejected when the value is not a text string or is empty [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-175: Rejected when the parsed timestamp has no time zone (only when `isinstance(value, str) and value`) [providers/google_api.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L152-L153)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-195: The condition of this rule could not be worded in business terms. (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-199: The condition of this rule could not be worded in business terms. (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-200: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-201: The condition of this rule could not be worded in business terms. (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-206: Rejected when the captured operation is present and differs from the credential operation ID, and the state is None or captured (only when `credential_operation_id is not None`) [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-211: Rejected when the requests count is at least the maximum requests allowed per receipt [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-212: Rejected when the transport byte count exceeds the maximum total bytes limit [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-214: Rejected when the source is missing (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-219: Rejected when the current time is past the deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-227: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-240: drive snapshot cursor can change from any state to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
- BR-OTH-42: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-56: Rejected when the advertised size consists only of digits and exceeds the maximum bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-88: Rejected when the index is a boolean or a non-integer, lies outside the range from 0 to the number of file IDs, or the folders value is not a list [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277)
- BR-OTH-91: Rejected when both a JSON body and a request body are present (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)

## Screens

- Native google [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Open Questions

- +19 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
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
| S8 | `_drive_file_metadata` [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |
| S9 | `_drive_snapshot_phase` [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295) |
| S10 | `_drive_fetch_folder_page` [providers/google_api.py:1239-1239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1239-L1239) |
| E1 | `_StdioProcess.wait` [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) |
| E2 | `_RequestBudget.get` [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) |
| E3 | `_prepare_request_body` [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146) |
| E4 | `_resolve_hop` [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) |
| E5 | `_resolve_hop` [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) |
| E6 | `_authorize` [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) |
| E7 | `_authorize` [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) |
| E8 | `_authorize` [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) |
| E9 | `_authorize` [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) |
| E10 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E11 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E12 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E13 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E14 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E15 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| UC-OTH-07 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |

> Coverage: the analysed code path for this use case is incomplete.
