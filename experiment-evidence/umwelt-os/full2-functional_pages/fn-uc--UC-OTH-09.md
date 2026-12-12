# UC-OTH-09: Send a Telegram API request

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-09 [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Goal: An authenticated user sends a request to the Telegram bot API from a valid workspace and receives a checked response. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Actors: Any authenticated user [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Trigger: Any authenticated user starts "Send a Telegram API request" on Run telegram [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Confidence: inferred [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

> Note: +1 more in the rule catalogue [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Main Flow

1. An authenticated user starts a Telegram call from the Run Telegram screen. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
2. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining amount. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks the policy, role, mapping and capabilities, and denies the model request if the privacy policy does not allow it. [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
6. The system sends a POST request to the Telegram bot method endpoint. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
7. The system checks a condition that the request must meet. [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108)

## Alternative and Exception Flows

- The call is refused because no valid workspace ID is provided: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The call is refused because the original provider source or configuration has changed. [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- The call is refused because the original world credential has changed. [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- The call is refused because the original collection reservation has changed. [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Tool calling is recorded as unsupported for this model. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- The provider rate limits the request: provider rate limited. [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108)
- If the condition is not met, the system shows "Original native credential changed". (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- The call is refused because the original GitHub grant has changed. (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)

## Postconditions

- The system sends a POST request to the Telegram bot method endpoint. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Business Rules

- BR-GEN-1222: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or no grant is present, or the GitHub binding does not match the grant's operation and token revision, while the state is None (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1230: Rejected with "Original native credential changed" when the current native snapshot differs from the native snapshot, or the snapshot's access fence differs from the access fence, while the state is native or snapshot (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1238: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, or the provisioning row is absent, or the provisioning collection fence is not satisfied [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-2023: Rejected with "Original collection reservation changed" [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2703: Rejected when the response status code is 429 [providers/feed_catalog.py:362-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L362-L364) [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3002: Rejected with "Original world credential changed" when the source provider is 'alpha_vantage' and either the world operation ID is not a UUID or the world credential operation fails validation in the unit of work [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)

## Screens

- Run telegram [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Open Questions

- +1 more in the rule catalogue [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Traceability

| Item | Code |
|---|---|
| S1 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| S2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| S3 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S4 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S5 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| S6 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| S7 | `_telegram_call` [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `native_send_fence` [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355) |
| E4 | `native_send_fence` [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) |
| E5 | `native_send_fence` [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) |
| E6 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E7 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E8 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E9 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E10 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E11 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E12 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E13 | `_telegram_call` [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108) |
| E14 | `native_send_fence` [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366) |
| E15 | `native_send_fence` [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) |
| UC-OTH-09 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
