# UC-OTH-10: Send Telegram call

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-10 [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Goal: An authenticated user sends a Telegram bot call within a valid workspace, with privacy, capability, and rate-limit checks applied before and after the outbound request. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Actors: Any authenticated user [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Trigger: Any authenticated user starts "Send Telegram call" on Run telegram [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
- Confidence: inferred [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

> Note: +1 more in the rule catalogue [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Main Flow

1. An authenticated user starts the Telegram call from the run screen. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
2. The system confirms that a valid workspace ID is provided before continuing. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the requested maximum output tokens stay within the configured limit and that the gateway identity matches the required format. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system sets the remaining wait time to the provider's reported remaining block time when that value is a positive whole number, otherwise to the default breaker open period. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system confirms that the policy, role, mapping, and capabilities allow the model request, and denies it under privacy policy if they do not. [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
6. The system sends the request to the Telegram Bot API for the requested method, using the bot token. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
7. The system checks that the request does not break this rule: response.status_code == 429. [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108)

## Alternative and Exception Flows

- The call stops with the message "A valid workspace ID is required" when the workspace identifier is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- If the condition is not met, the system shows "Original native credential changed". [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- The call stops with an error stating that the original world credential has changed when the world credential operation is missing or can no longer be validated for this source. [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- If the condition is not met, the system shows "Original GitHub grant changed". [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- The call stops with an error stating that the original collection reservation has changed when the connector collection reservation can no longer be validated. [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- The call stops with the message "Tool calling is recorded as unsupported for this model" when tools are requested and this model is already recorded as not supporting them. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the request is rejected (model gateway unavailable). [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)

## Postconditions

- The system sends the request to the Telegram Bot API for the requested method, using the bot token. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Business Rules

- BR-GEN-1205: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or no grant exists, or the GitHub binding differs from the grant's operation ID and token revision, while the state is None [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1213: Rejected with "Original native credential changed" when the current native state differs from the native snapshot, or the native snapshot's access fence differs from the access fence, while the state is native or snapshot [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1223: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, there is no row, or the provisioning collection fence requirement is not met; states None, provisioning [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-1358: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405 or 422, with states rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-GEN-1520: Rejected with "Model gateway network policy denied the destination" when the underlying cause of the failure is an endpoint network policy error and the state is denied [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-GEN-1863: Rejected when the mapping is None or its model is blank after trimming whitespace; the state is None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-GEN-2013: Rejected with "Original collection reservation changed" [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2037: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-2585: Rejected when the policy is local-only, or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-GEN-2727: The condition of this rule could not be worded in business terms. [providers/feed_catalog.py:362-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L362-L364) [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3027: Rejected with "Original world credential changed" when the source provider is alpha_vantage and either the world operation identifier is not a valid UUID or the world credential operation fails validation within the unit of work [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3244: Rejected when the wait time is not None and is at least the inline retry-after limit in seconds [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3602: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)

## Screens

- Run telegram [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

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
| E4 | `native_send_fence` [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366) |
| E5 | `native_send_fence` [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) |
| E6 | `native_send_fence` [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) |
| E7 | `native_send_fence` [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) |
| E8 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E9 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E10 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E11 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E12 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E13 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E14 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| E15 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| UC-OTH-10 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
