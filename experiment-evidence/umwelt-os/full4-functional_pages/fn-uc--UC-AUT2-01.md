# UC-AUT2-01: Handle browser read requests

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-01 | The system calls POST /jobs/{payload.job_id}/event. | Signed-in user | Signed-in user starts "Handle browser read requests" on Handle browser read | inferred [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |

> Note: +7 more in the rule catalogue [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Handle browser read
  participant s1 as System
  participant x1 as POST /jobs/ payload.job_id /event
  a1->>u1: Handle browser read requests
  u1->>s1: Handle browser read requests
  s1->>s1: checks
  s1->>s1: checks service instance id
  s1->>s1: validates the request
  s1->>x1: POST /jobs/ payload.job_id /event
  s1-->>u1: result
  break rejected
  s1-->>u1: Browser service authentication required
  end
  break rejected
  s1-->>u1: Browser service identity is invalid
  end
  break rejected
  s1-->>u1: Model request denied by privacy policy
  end
  break rejected
  s1-->>u1: Model capacity is unavailable
  end
  Note over s1: 21 more exceptions: see table
```

[tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Main Flow

1. A signed-in user starts a browser read by calling the browser service. [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
2. The system checks that the request does not break this rule: Browser service authentication required. [connectors/crawl.py:701-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L701-L706)
3. The system checks that the request does not break this rule: Browser service identity is invalid. [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
4. The system receives the browser read request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The system calculates the time remaining for the operation. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system receives the browser job request. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
7. The system checks that the request does not break this rule: Browser operation authentication required. [connectors/crawl.py:720-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L720-L726)
8. The system receives the browser operation request. [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
9. The system sends a job event to the external job service. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Browser service authentication required" when the expected shared token is empty, the authorization scheme is not bearer, or the presented token does not match the expected token [connectors/crawl.py:701-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L701-L706) | Browser service authentication required |  | [BR-AUT2-23](fn-rules--cap-262f19d2) |
| E2 | Rejected with "Browser service identity is invalid" when the browser service instance identifier is not text, is empty, or is longer than 128 characters [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) | Browser service identity is invalid |  | [BR-AUT2-24](fn-rules--cap-262f19d2) |
| E3 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E4 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E5 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Model gateway network policy denied the destination" when the underlying cause of the wrapped transport error is an endpoint network-policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E8 | Rejected with "Model gateway error ({upstream reason(exc)})" when the upstream gateway returns a 400 rejection of the max tokens parameter from a protocol that requires it [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Gateway rejected capability" when the gateway responds with HTTP status 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E10 | Rejected with "Browser operation authentication required" when the expected shared token is empty, the authorization scheme is not bearer, the presented token does not match the expected token, or the job token does not match the payload [connectors/crawl.py:720-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L720-L726) | Browser operation authentication required |  | [BR-AUT2-22](fn-rules--cap-262f19d2) |
| E11 | Rejected with "Browser service instance changed" when the service instance identifier differs from the current service instance [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) | Browser service instance changed |  | [BR-AUT2-32](fn-rules--cap-262f19d2) |
| E12 | Rejected with "A browser job is already running" when a browser job is already running [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730) | A browser job is already running |  | [BR-GEN-908](fn-rules--cap-gen) |
| E13 | Rejected with "Browser target is outside the service instance or source scope" when the service instance does not match the current one, or the target URL, origin and path prefix fall outside the allowed agent scope [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645) | Browser target is outside the service instance or source scope |  | [BR-AUT2-31](fn-rules--cap-262f19d2) |
| E14 | Rejected with "Browser network capability or authority is unavailable" when the browser service does not acknowledge the registration callback [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647) | Browser network capability or authority is unavailable |  | [BR-AUT2-21](fn-rules--cap-262f19d2) |
| E15 | Rejected with "Browser request limit exceeded" when the browser request count is greater than 6 [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544) | Browser request limit exceeded |  | [BR-AUT2-40](fn-rules--cap-262f19d2) |
| E16 | Rejected with "Browser redirect left the granted source scope" when the browser redirect target falls outside the granted source scope for the origin and path prefix [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) | Browser redirect left the granted source scope |  | [BR-AUT2-11](fn-rules--cap-262f19d2) |
| E17 | Rejected with "MCP operation deadline expired" when the remaining time before the shared operation deadline is zero or less [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93) | MCP operation deadline expired |  | [BR-GEN-3264](fn-rules--cap-gen) |
| E18 | Rejected with "Browser response byte budget exceeded" when the total browser response size is greater than 5 * 1024 * 1024 bytes [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579) | Browser response byte budget exceeded |  | [BR-AUT2-41](fn-rules--cap-262f19d2) |
| E19 | Rejected with "Browser source returned an unsuccessful status" when the browser source returns a status of 400 or higher [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591) | Browser source returned an unsuccessful status |  | [BR-AUT2-42](fn-rules--cap-262f19d2) |
| E20 | Rejected with "Browser source did not return a static HTML page" when the response content type, ignoring parameters and letter case, is neither text/html nor application/xhtml+xml [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596) | Browser source did not return a static HTML page |  | [BR-AUT2-14](fn-rules--cap-262f19d2) |
| E21 | Rejected with "asyncio reported process exit without a return code" when the process return code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E23 | Rejected with "Browser source returned no pages within the granted scope" when the browser source returned no pages [connectors/crawl.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L671-L672) | Browser source returned no pages within the granted scope |  | [BR-AUT2-29](fn-rules--cap-262f19d2) |
| E24 | Rejected with "Browser completion could not be acknowledged" when the browser service does not acknowledge the completion callback with the page count, byte count and result hash [connectors/crawl.py:674-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L674-L683) | Browser completion could not be acknowledged |  | [BR-AUT2-20](fn-rules--cap-262f19d2) |
| E25 | Rejected with "Browser result envelope exceeded its limit" when the combined wire size of the browser result pages is greater than 8 * 1024 * 1024 [connectors/crawl.py:737-739](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L737-L739) | Browser result envelope exceeded its limit |  | [BR-AUT2-12](fn-rules--cap-262f19d2) |


## Postconditions

- The system sends a job event to the external job service. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

## Business Rules

[BR-AUT2-11](fn-rules--cap-262f19d2), [BR-AUT2-12](fn-rules--cap-262f19d2), [BR-AUT2-14](fn-rules--cap-262f19d2), [BR-AUT2-15](fn-rules--cap-262f19d2), [BR-AUT2-17](fn-rules--cap-262f19d2), [BR-AUT2-20](fn-rules--cap-262f19d2), [BR-AUT2-21](fn-rules--cap-262f19d2), [BR-AUT2-22](fn-rules--cap-262f19d2), [BR-AUT2-23](fn-rules--cap-262f19d2), [BR-AUT2-24](fn-rules--cap-262f19d2), [BR-AUT2-26](fn-rules--cap-262f19d2), [BR-AUT2-28](fn-rules--cap-262f19d2), [BR-AUT2-29](fn-rules--cap-262f19d2), [BR-AUT2-31](fn-rules--cap-262f19d2), [BR-AUT2-32](fn-rules--cap-262f19d2), [BR-AUT2-33](fn-rules--cap-262f19d2), [BR-AUT2-34](fn-rules--cap-262f19d2), [BR-AUT2-40](fn-rules--cap-262f19d2), [BR-AUT2-41](fn-rules--cap-262f19d2), [BR-AUT2-42](fn-rules--cap-262f19d2), [BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-292](fn-rules--cap-gen), [BR-GEN-293](fn-rules--cap-gen), [BR-GEN-3264](fn-rules--cap-gen), [BR-GEN-369](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-372](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-432](fn-rules--cap-gen), [BR-GEN-619](fn-rules--cap-gen), [BR-GEN-632](fn-rules--cap-gen), [BR-GEN-67](fn-rules--cap-gen), [BR-GEN-908](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) [connectors/crawl.py:737-739](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L737-L739)

## Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Open Questions

- +7 more in the rule catalogue [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Traceability

| Item | Code |
|---|---|
| S1 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
| S2 | `agent_read_instance` [connectors/crawl.py:701-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L701-L706) |
| S3 | `_call_browser_service` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| S4 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S5 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S6 | — [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53) [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51) [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50) [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54) |
| S7 | `agent_read` [connectors/crawl.py:720-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L720-L726) |
| S8 | — [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) |
| S9 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| E1 | `agent_read_instance` [connectors/crawl.py:701-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L701-L706) |
| E2 | `_call_browser_service` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| E3 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E4 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E5 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E6 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E7 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E8 | `_raise_status_error` [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) |
| E9 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E10 | `agent_read` [connectors/crawl.py:720-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L720-L726) |
| E11 | `agent_read` [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) |
| E12 | `agent_read` [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730) |
| E13 | `_execute_static_agent_read` [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645) |
| E14 | `_execute_static_agent_read` [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647) |
| E15 | `_fetch_static_target` [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544) |
| E16 | `_fetch_static_target` [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) |
| E17 | `McpOperationNetworkBudget.remaining_seconds` [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93) |
| E18 | `_fetch_static_target` [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579) |
| E19 | `_fetch_static_target` [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591) |
| E20 | `_fetch_static_target` [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596) |
| E21 | `_StdioProcess.wait` [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) |
| E22 | `crawl.append` [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) |
| E23 | `_execute_static_agent_read` [connectors/crawl.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L671-L672) |
| E24 | `_execute_static_agent_read` [connectors/crawl.py:674-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L674-L683) |
| E25 | `agent_read` [connectors/crawl.py:737-739](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L737-L739) |
| UC-AUT2-01 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
