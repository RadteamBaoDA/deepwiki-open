# UC-OTH-23: POST /github/webhook

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-23 | The system validates the request. | External client | POST /github/webhook | inferred [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: POST /github/webhook
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: GitHub webhook receiver is unavailable
  end
  break rejected
  s1-->>a1: GitHub webhook requires application/json
  end
  break rejected
  s1-->>a1: GitHub webhook headers are invalid
  end
  break rejected
  s1-->>a1: Model request denied by privacy policy
  end
  Note over s1: 16 more exceptions: see table
```

[_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Main Flow

1. External client calls POST /github/webhook. [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)
2. The system checks the entered data (Id must match the required format). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: GitHub webhook receiver is unavailable. [_routes/delivery.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L58-L59)
4. The system checks that the request does not break this rule: GitHub webhook requires application/json. [_routes/delivery.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L61-L62)
5. The system checks that the request does not break this rule: GitHub webhook length is invalid. [_routes/delivery.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L65-L66)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
8. The system validates the request. [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "GitHub webhook receiver is unavailable" when the GitHub app ID or webhook secret is not set [_routes/delivery.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L58-L59) | GitHub webhook receiver is unavailable |  | [BR-OTH-154](fn-rules--cap-d0941e68) |
| E2 | Rejected with "GitHub webhook requires application/json" when the content type, ignoring parameters and letter case, is not application/json [_routes/delivery.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L61-L62) | GitHub webhook requires application/json |  | [BR-OTH-75](fn-rules--cap-d0941e68) |
| E3 | Rejected with "GitHub webhook headers are invalid" when the delivery ID is empty or longer than 128 characters, contains characters outside printable ASCII, or the event name does not start with a lowercase letter followed by up to 63 lowercase letters, digits or underscores [_routes/delivery.py:72-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L72-L77) | GitHub webhook headers are invalid |  | [BR-OTH-148](fn-rules--cap-d0941e68) |
| E4 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E5 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Model gateway network policy denied the destination" when the underlying cause of the wrapped transport error is an endpoint network-policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E8 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Model gateway error ({upstream reason(exc)})" when the upstream gateway returns a 400 rejection of the max tokens parameter from a protocol that requires it [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E10 | Rejected with "Gateway rejected capability" when the gateway responds with HTTP status 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E11 | Rejected with "GitHub webhook body exceeds 256 KiB" when the accumulated GitHub webhook body size plus the incoming chunk exceeds the 256 KiB webhook body limit [_routes/delivery.py:82-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L82-L84) | GitHub webhook body exceeds 256 KiB |  | [BR-OTH-108](fn-rules--cap-d0941e68) |
| E12 | Rejected with "GitHub webhook signature is invalid" when the GitHub webhook signature does not verify against the request body, the signature and the configured secret [_routes/delivery.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L89-L90) | GitHub webhook signature is invalid |  | [BR-OTH-225](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the system shows "GitHub webhook payload is invalid". [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)  | 400: GitHub webhook payload is invalid |  | [BR-OTH-122](fn-rules--cap-d0941e68), [BR-OTH-146](fn-rules--cap-d0941e68), [BR-OTH-68](fn-rules--cap-d0941e68), [BR-OTH-53](fn-rules--cap-d0941e68), [BR-OTH-244](fn-rules--cap-d0941e68), [BR-OTH-130](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Webhook unavailable" when the connectors module is not enabled in this build [_routes/delivery.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L106-L107) | Webhook unavailable |  | [BR-OTH-209](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E17 | Rejected with "GitHub webhook length is invalid" when the content-length header value is not all decimal digits (only when `raw_length is not None`) [_routes/delivery.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L65-L66) | GitHub webhook length is invalid |  | [BR-OTH-208](fn-rules--cap-d0941e68) |
| E18 | Rejected with "GitHub webhook body exceeds 256 KiB" when the declared content length exceeds the GitHub webhook body limit of 256 KiB (only when `raw_length is not None`) [_routes/delivery.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L67-L68) | GitHub webhook body exceeds 256 KiB |  | [BR-OTH-94](fn-rules--cap-d0941e68) |
| E19 | Rejected when the provider's rate-limit wait is present and at least the inline retry threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) | model gateway unavailable |  | [BR-OTH-305](fn-rules--cap-d0941e68) |
| E20 | Rejected with "Webhook JSON keys must be strings" when any key in a webhook JSON object is not text (only when `isinstance(node, dict)`) [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)  | 400: GitHub webhook payload is invalid |  | [BR-OTH-59](fn-rules--cap-d0941e68) |


## Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-101](fn-rules--cap-d0941e68), [BR-OTH-108](fn-rules--cap-d0941e68), [BR-OTH-121](fn-rules--cap-d0941e68), [BR-OTH-122](fn-rules--cap-d0941e68), [BR-OTH-130](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-14](fn-rules--cap-d0941e68), [BR-OTH-146](fn-rules--cap-d0941e68), [BR-OTH-148](fn-rules--cap-d0941e68), [BR-OTH-15](fn-rules--cap-d0941e68), [BR-OTH-154](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-208](fn-rules--cap-d0941e68), [BR-OTH-209](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-225](fn-rules--cap-d0941e68), [BR-OTH-244](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-32](fn-rules--cap-d0941e68), [BR-OTH-37](fn-rules--cap-d0941e68), [BR-OTH-53](fn-rules--cap-d0941e68), [BR-OTH-59](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-68](fn-rules--cap-d0941e68), [BR-OTH-75](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-94](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47)

## Traceability

| Item | Code |
|---|---|
| S1 | — [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | `receive_github_webhook` [_routes/delivery.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L58-L59) |
| S4 | `receive_github_webhook` [_routes/delivery.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L61-L62) |
| S5 | `receive_github_webhook` [_routes/delivery.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L65-L66) |
| S6 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S7 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S8 | — [github/webhooks.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L54-L54) [github/webhooks.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L66-L66) [github/webhooks.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L73-L73) |
| E1 | `receive_github_webhook` [_routes/delivery.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L58-L59) |
| E2 | `receive_github_webhook` [_routes/delivery.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L61-L62) |
| E3 | `receive_github_webhook` [_routes/delivery.py:72-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L72-L77) |
| E4 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E5 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E6 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E7 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E8 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E9 | `_raise_status_error` [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) |
| E10 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E11 | `receive_github_webhook` [_routes/delivery.py:82-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L82-L84) |
| E12 | `receive_github_webhook` [_routes/delivery.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L89-L90) |
| E13 | `parse_github_delivery` [github/webhooks.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L328-L329)  [github/webhooks.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L124-L125) [github/webhooks.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L333-L334) [github/webhooks.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L336-L337) [github/webhooks.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L344-L345) [github/webhooks.py:358-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L358-L359) |
| E14 | `receive_github_webhook` [_routes/delivery.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L106-L107) |
| E15 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E16 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| E17 | `receive_github_webhook` [_routes/delivery.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L65-L66) |
| E18 | `receive_github_webhook` [_routes/delivery.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L67-L68) |
| E19 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| E20 | `_json_shape` [github/webhooks.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/webhooks.py#L127-L128)  |
| UC-OTH-23 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
