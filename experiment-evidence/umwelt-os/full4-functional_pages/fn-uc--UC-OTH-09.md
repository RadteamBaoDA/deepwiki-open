# UC-OTH-09: Send messaging bot call

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-09 | Deliver one supported messaging bot method call to the external provider within workspace limits and report the outcome. | User (not determined) | User (not determined) starts "Send messaging bot call" on Run telegram | inferred [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Run telegram
  participant s1 as System
  participant x1 as POST /bot token / method
  a1->>u1: Send messaging bot call
  u1->>s1: Send messaging bot call
  s1->>s1: checks
  s1->>s1: validates the request
  s1->>x1: POST /bot token / method
  s1->>s1: checks response status code
  s1-->>u1: result
  break value error
  s1-->>u1: value error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: Original provider Source/configuration…
  end
  Note over s1: 13 more exceptions: see table
```

[providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Main Flow

1. A user starts a messaging bot call from the run screen. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
2. The system checks whether the requested method is supported and rejects the call when it is not. [providers/telegram.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L88-L89)
3. The system builds the outgoing request for the bot call. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining allowance for the call. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system sends the request to the external messaging provider. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)
6. The system verifies response status code. [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108)
7. The system checks a condition that the request must meet. [providers/telegram.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L58-L59)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the requested method is not one of the supported Telegram methods (code telegram_method_unsupported) [providers/telegram.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L88-L89) | value error |  | [BR-GEN-2191](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "Original provider Source/configuration changed" when the current source fence differs from the source fence, or the activation row is missing, or the collection fence check fails for the source generation and connector revision [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355) | Original provider Source/configuration changed |  | [BR-GEN-1376](fn-rules--cap-gen) |
| E5 | Rejected with "Original world credential changed" when the source provider is alpha_vantage and the world operation identifier is not a valid UUID or the world credential operation fails validation in the current unit of work for the source generation and connector revision [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) | Original world credential changed |  | [BR-GEN-3659](fn-rules--cap-gen) |
| E6 | Rejected with "Original collection reservation changed" when the connector collection reservation can no longer be validated for the given source, lease, scope and fences [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) | Original collection reservation changed |  | [BR-GEN-2357](fn-rules--cap-gen) |
| E7 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E8 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E10 | Rejected with "Model gateway network policy denied the destination" when the underlying cause of the wrapped transport error is an endpoint network-policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E11 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E12 | Rejected with "Model gateway error ({upstream reason(exc)})" when the upstream gateway returns a 400 rejection of the max tokens parameter from a protocol that requires it [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Gateway rejected capability" when the gateway responds with HTTP status 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E14 | Rejected when the response status code is 429 [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108) | provider rate limited |  | [BR-GEN-3298](fn-rules--cap-gen) |
| E15 | Rejected with "Original native credential changed" when the current native snapshot differs from the native snapshot or the native snapshot's access fence differs from the access fence (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366) | Original native credential changed |  | [BR-GEN-1364](fn-rules--cap-gen) |
| E16 | Rejected with "Original GitHub grant changed" when the current binding differs from the github fence, the grant is None, or the github binding differs from the pair of the grant's operation id and token revision (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) | Original GitHub grant changed |  | [BR-GEN-1356](fn-rules--cap-gen) |
| E17 | Rejected when the provider's rate-limit wait is present and at least the inline retry threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) | model gateway unavailable |  | [BR-OTH-305](fn-rules--cap-d0941e68) |

- Internal checks: BR-GEN-1749, BR-GEN-3323 [providers/telegram.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L58-L59) [providers/telegram.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L60-L61)

## Postconditions

- The system sends the request to the external messaging provider. [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Business Rules

[BR-GEN-1356](fn-rules--cap-gen), [BR-GEN-1364](fn-rules--cap-gen), [BR-GEN-1376](fn-rules--cap-gen), [BR-GEN-1749](fn-rules--cap-gen), [BR-GEN-2191](fn-rules--cap-gen), [BR-GEN-2357](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3298](fn-rules--cap-gen), [BR-GEN-3323](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3659](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96)

## Traceability

| Item | Code |
|---|---|
| S1 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| S2 | `_telegram_call` [providers/telegram.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L88-L89) |
| S3 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S4 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S5 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| S6 | `_telegram_call` [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108) |
| S7 | `_rate_limit_deadline` [providers/telegram.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L58-L59) |
| E1 | `_telegram_call` [providers/telegram.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L88-L89) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E4 | `native_send_fence` [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355) |
| E5 | `native_send_fence` [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) |
| E6 | `native_send_fence` [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) |
| E7 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E8 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E9 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E10 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E11 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E12 | `_raise_status_error` [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) |
| E13 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E14 | `_telegram_call` [providers/telegram.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L107-L108) |
| E15 | `native_send_fence` [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366) |
| E16 | `native_send_fence` [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) |
| E17 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| UC-OTH-09 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
