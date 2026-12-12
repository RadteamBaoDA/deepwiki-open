# UC-OTH-23: Receive GitHub webhook deliveries

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-23 [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Goal: The system checks that the request does not break this rule: Webhook body must be a JSON object. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Actors: External client [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Trigger: POST /github/webhook [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
- Confidence: inferred [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Main Flow

1. The external client sends a delivery to the POST /github/webhook endpoint. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
2. The system checks that the identifier in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining allowance for the delivery. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks the raw body, the secret, and the signature. [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
6. The system checks the request. [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
7. The system checks that the raw body does not exceed 256 KiB. [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
8. The system checks that the body is a JSON object and that the action value is valid. [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Webhook body exceeds 256 KiB". [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- If the condition is not met, the system shows "Webhook JSON exceeds its structural bound". [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- If the condition is not met, the system shows "Webhook body must be a JSON object". [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)
- If the condition is not met, the system shows "Webhook action is invalid". [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- If the condition is not met, the system shows "Webhook App identity does not match configuration". [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- If the condition is not met, the system shows "Webhook target count exceeds 100". [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)
- If the condition is not met, the system shows "Duplicate module id". [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- If the condition is not met, the system shows "Module {descriptor.id} has missing dependencies". [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- If the condition is not met, the system shows "Webhook JSON keys must be strings". (only when `isinstance(node, dict)`) [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)
- Internal checks: BR-OTH-116, BR-OTH-132, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-59, BR-OTH-78, BR-OTH-87 [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23) [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)

## Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-104: Rejected when the raw body exceeds the maximum webhook size, no secret is configured, the signature is missing, or the signature does not match the expected signature format [github/webhooks.py:106-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L106-L112)
- BR-OTH-105: Rejected with "Webhook body exceeds 256 KiB" when the raw body exceeds 256 KiB [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)
- BR-OTH-112: Rejected with "Webhook target count exceeds 100" when the number of webhook targets exceeds 100 [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-125: Rejected with "Webhook JSON exceeds its structural bound" when the webhook JSON has more than 50_000 nodes or nests deeper than 32 levels [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-14: Git hub target hint locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-15: Git hub target hint locator must be between 1 and 256 characters long [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-179: Rejected with "Webhook App identity does not match configuration" when the installation app ID is present and differs from the configured app identity [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-32: Verified git hub delivery raw sha 256 must match the required format [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)
- BR-OTH-37: Verified git hub delivery targets may contain at most 100 items [github/webhooks.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L73-L73)
- BR-OTH-53: Rejected with "Webhook action is invalid" when the action is present and is either not a string or longer than 64 characters [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337)
- BR-OTH-57: Rejected with "Webhook JSON keys must be strings" when any object key in the webhook JSON is not a string (only when `isinstance(node, dict)`) [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-64: Rejected with "Webhook body must be a JSON object" when the parsed webhook payload is not a JSON object [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-90: Rejected when the value is a boolean or is not an integer or string [github/webhooks.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L146-L147)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

## Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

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
| E1 | `parse_github_delivery` [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329) |
| E2 | `_json_shape` [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125) |
| E3 | `parse_github_delivery` [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334) |
| E4 | `parse_github_delivery` [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337) |
| E5 | `parse_github_delivery` [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345) |
| E6 | `parse_github_delivery` [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359) |
| E7 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E8 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| E9 | `_json_shape` [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128) |
| UC-OTH-23 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
