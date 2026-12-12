# UC-OTH-27: Receive GitHub webhook deliveries

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-27 [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Goal: Accept a GitHub webhook delivery from an external client only after its size, signature, structure, and target limits pass validation. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Actors: External client [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Trigger: POST /github/webhook [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Confidence: inferred [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

> Note: +2 more in the rule catalogue [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Main Flow

1. The external client sends a POST request to /github/webhook. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
2. The system checks that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the maximum output tokens has a value limit and that the gateway identity matches the required format. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining wait time as the positive time-to-live reading, or as the breaker open duration when no positive reading exists. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system rejects the delivery when the raw body is too large, the secret is missing, the signature is missing, or the signature does not match the sha256 pattern. [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
6. The system checks that the locator has between 1 and 256 characters, that the raw sha256 matches the required format, and that the targets contain at most 100 items. [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
7. The system checks that the webhook body does not exceed 256 KiB. [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
8. The system checks that the webhook body is a JSON object. [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Outcome: tool calling is recorded as unsupported for this model, when tools are requested outside a probe and the model is known not to support them. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the request is rejected (model gateway unavailable). [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- Outcome: webhook body exceeds 256 KiB, when the raw body is larger than the maximum GitHub webhook size. [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- Outcome: webhook JSON exceeds its structural bound, when it has more than 50,000 nodes or a depth greater than 32. [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- Outcome: webhook JSON keys must be strings, when any key in the payload is not a string. [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)
- Outcome: webhook body must be a JSON object, when the parsed body is empty. [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)
- Outcome: webhook action is invalid, when the action is present but is not a string or is longer than 64 characters. [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- Outcome: webhook App identity does not match configuration, when the payload app identifier is present and differs from the configured identifier. [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- Outcome: webhook target count exceeds 100, when more than 100 targets are supplied. [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)

## Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1358: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405 or 422, with states rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-GEN-1520: Rejected with "Model gateway network policy denied the destination" when the underlying cause of the failure is an endpoint network policy error and the state is denied [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-GEN-1863: Rejected when the mapping is None or its model is blank after trimming whitespace; the state is None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-2037: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-2585: Rejected when the policy is local-only, or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3244: Rejected when the wait time is not None and is at least the inline retry-after limit in seconds [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3602: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-106: Rejected when the value is a boolean or is neither an integer nor a string [github/webhooks.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L146-L147)
- BR-OTH-123: Rejected when the raw body exceeds the maximum GitHub webhook size in bytes, or the secret is empty, or the signature is None, or the signature does not match the SHA-256 pattern, with the state None [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
- BR-OTH-124: Rejected with "Webhook body exceeds 256 KiB" [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- BR-OTH-130: Rejected with "Webhook target count exceeds 100" when the number of targets exceeds 100 [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)
- BR-OTH-142: Rejected with "Webhook JSON exceeds its structural bound" when the node count exceeds 50_000 or the depth exceeds 32 [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- BR-OTH-18: Locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-19: Locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-193: Rejected with "Webhook App identity does not match configuration" when the payload app ID is present and differs from the provider ID of the app (state: None) [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- BR-OTH-35: Raw sha 256 must match the required format [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
- BR-OTH-42: Targets may contain at most 100 items [github/webhooks.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L73-L73)
- BR-OTH-58: Rejected with "Webhook action is invalid" when the webhook action is present and is either not text or longer than 64 characters; states: None [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- BR-OTH-62: Rejected with "Webhook JSON keys must be strings" when any key in the webhook node is not a string [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)
- BR-OTH-69: Rejected with "Webhook body must be a JSON object" when the webhook request body is missing (state None) [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Open Questions

- +2 more in the rule catalogue [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Traceability

| Item | Code |
|---|---|
| S1 | — [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S4 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S5 | `verify_github_signature` [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112) |
| S6 | — [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66) [github/webhooks.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L73-L73) |
| S7 | `parse_github_delivery` [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329) |
| S8 | `parse_github_delivery` [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334) |
| E1 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E2 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E3 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E4 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E5 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E6 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E7 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| E8 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E9 | `parse_github_delivery` [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329) |
| E10 | `_json_shape` [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125) |
| E11 | `_json_shape` [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128) |
| E12 | `parse_github_delivery` [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334) |
| E13 | `parse_github_delivery` [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337) |
| E14 | `parse_github_delivery` [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345) |
| E15 | `parse_github_delivery` [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359) |
| UC-OTH-27 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
