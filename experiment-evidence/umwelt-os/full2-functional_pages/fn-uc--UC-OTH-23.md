# UC-OTH-23: Receive and validate GitHub webhook deliveries

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-23 [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Goal: Accept inbound GitHub webhook deliveries only after they pass size, structure, and identity checks, so the connector acts only on verified events. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Actors: External client [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Trigger: POST /github/webhook [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Confidence: inferred [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

> Note: +2 more in the rule catalogue [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Main Flow

1. The external client sends a GitHub webhook delivery to the webhook receiving endpoint. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
2. The system checks that the delivery identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks the incoming request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining allowance for the delivery. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks the raw body, the secret, and the signature. [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
6. The system checks the request. [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
7. The system checks that the raw body does not exceed 256 KiB. [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
8. The system checks that the body is a JSON object. [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Tool calling is recorded as unsupported for this model when a non-probe tool request is made and tools are already known to be unsupported. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- The model gateway network policy denies the destination. [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- The model gateway stream fails when this is the first attempt or output has already been emitted. [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- If the condition is not met, the system shows "Webhook body exceeds 256 KiB". [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- If the condition is not met, the system shows "Webhook JSON exceeds its structural bound". [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- If the condition is not met, the system shows "Webhook body must be a JSON object". [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)
- If the condition is not met, the system shows "Webhook action is invalid". [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- If the condition is not met, the system shows "Webhook App identity does not match configuration". [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- If the condition is not met, the system shows "Webhook target count exceeds 100". [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)
- Module registration is refused with the message "Duplicate module id" when the module identifier is already registered. [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- Module registration is refused with the message "Module {descriptor.id} has missing dependencies" when a declared dependency has no registered module. [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)

## Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-104: Rejected when the raw body is larger than the maximum GitHub webhook size in bytes, or the secret is absent, or the signature is None or does not match the sha256 pattern, and the state is None [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
- BR-OTH-105: Rejected with "Webhook body exceeds 256 KiB" when the raw body is larger than the maximum GitHub webhook size in bytes [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- BR-OTH-112: Rejected with "Webhook target count exceeds 100" when the number of targets is greater than 100 [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-125: Rejected with "Webhook JSON exceeds its structural bound" when the node count exceeds 50_000 or the depth exceeds 32 [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-14: Git hub target hint locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-15: Git hub target hint locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-179: Rejected with "Webhook App identity does not match configuration" when the GitHub payload app ID is present and differs from the provider ID derived from the app ID, with state None [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-32: Verified git hub delivery raw sha 256 must match the required format [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
- BR-OTH-37: Verified git hub delivery targets may contain at most 100 items [github/webhooks.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L73-L73)
- BR-OTH-53: Rejected with "Webhook action is invalid" when the action is present but is not text or is longer than 64 characters [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- BR-OTH-57: Rejected with "Webhook JSON keys must be strings" when any key in the node of the webhook request is not a string (only when `isinstance(node, dict)`) [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-64: Rejected with "Webhook body must be a JSON object" when the GitHub webhook body is absent [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-90: Rejected when the submitted value is a boolean or is neither an integer nor a string [github/webhooks.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L146-L147)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

## Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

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
| E7 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E8 | `parse_github_delivery` [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329) |
| E9 | `_json_shape` [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125) |
| E10 | `parse_github_delivery` [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334) |
| E11 | `parse_github_delivery` [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337) |
| E12 | `parse_github_delivery` [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345) |
| E13 | `parse_github_delivery` [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359) |
| E14 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E15 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| UC-OTH-23 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
