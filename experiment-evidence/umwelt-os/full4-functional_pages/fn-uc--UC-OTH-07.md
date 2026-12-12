# UC-OTH-07: drive snapshot phase

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-07 | The system calls GET /files. | User (not determined) | User (not determined) starts "drive snapshot phase" on Native google | inferred [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |

> Note: +16 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
> Note: flow may be incomplete [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Native google
  participant s1 as System
  participant d1 as Data drive snapshot cursor
  participant x1 as GET /changes/startPageToken
  participant x2 as GET /files/ id , GET /files/ id /export…
  participant x3 as GET /files
  a1->>u1: drive snapshot phase
  u1->>s1: drive snapshot phase
  s1->>x1: GET /changes/startPageToken
  s1->>s1: validates the request
  s1->>s1: checks start token
  s1->>s1: checks index, folders, file ids
  s1->>x2: GET /files/ id , GET /files/ id /export…
  Note over d1: status: any -> changes
  s1->>x3: GET /files
  s1-->>u1: result
  break rejected
  s1-->>u1: asyncio reported process exit without a…
  end
  break receipt pause
  s1-->>u1: receipt pause
  end
  break unsafe destination
  s1-->>u1: unsafe destination
  end
  break timeout error
  s1-->>u1: timeout error
  end
  Note over s1: 21 more exceptions: see table
```

[providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Main Flow

1. User (not determined) starts "drive snapshot phase" on Native google. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
2. The system requests the starting change token from the cloud drive provider. [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
3. The system checks the provider's response to the token request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks that the start token is a non-empty text value and rejects it otherwise. [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268)
6. The system checks that the index is a whole number within the bounds of the file list and that the folders are a list, and rejects them otherwise. [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277)
7. The system retrieves each file's metadata, export, or media content from the cloud drive provider. [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028)
8. drive snapshot cursor changes to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)
9. The system checks that the request does not break this rule: drive_cursor_invalid. [providers/google_api.py:1300-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1300-L1301)
10. The system requests the file listing from the cloud drive provider. [providers/google_api.py:1239-1239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1239-L1239)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "asyncio reported process exit without a return code" when the process return code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E2 | Rejected when the number of requests made in this receipt reaches or exceeds the per-receipt request cap [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) | receipt pause |  | [BR-OTH-288](fn-rules--cap-d0941e68) |
| E3 | Rejected when the destination is not an HTTP or HTTPS URL, lacks a host, or contains embedded credentials (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) | unsafe destination |  | [BR-OTH-275](fn-rules--cap-d0941e68) |
| E4 | Rejected when the destination resolves to no address or to any non-public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) | unsafe destination |  | [BR-GEN-2320](fn-rules--cap-gen) |
| E5 | Rejected when the deadline has passed [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) | timeout error |  | [BR-OTH-298](fn-rules--cap-d0941e68) |
| E6 | Rejected when the scheduler admission for the request cannot be renewed (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) | collection fence lost |  | [BR-OTH-273](fn-rules--cap-d0941e68) |
| E7 | Rejected when the source cannot be found during the collection check (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) | collection fence lost |  | [BR-OTH-291](fn-rules--cap-d0941e68) |
| E8 | Rejected when the provider terms revision differs from the terms revision captured for the collection (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) | collection fence lost | Alpha Vantage daily equities  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-OTH-267](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E10 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E11 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E12 | Rejected with "Model gateway network policy denied the destination" when the underlying cause of the wrapped transport error is an endpoint network-policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Model gateway error ({upstream reason(exc)})" when the upstream gateway returns a 400 rejection of the max tokens parameter from a protocol that requires it [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Gateway rejected capability" when the gateway responds with HTTP status 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E16 | Rejected when the response status is 429, meaning the provider has rate-limited the request [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288) | provider rate limited |  | [BR-OTH-308](fn-rules--cap-d0941e68) |
| E17 | Rejected when redirects are not followable or no location is given (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211) | unsafe destination |  | [BR-OTH-159](fn-rules--cap-d0941e68) |
| E18 | Rejected when the redirect target is not HTTPS while the original request was HTTPS (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214) | unsafe destination |  | [BR-OTH-274](fn-rules--cap-d0941e68) |
| E19 | Rejected when the response content is longer than the allowed maximum byte count [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362) | collection incomplete |  | [BR-OTH-126](fn-rules--cap-d0941e68) |
| E20 | Rejected when the response content encoding is not a supported compression encoding [providers/rest.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L370-L371) | provider http error |  | [BR-OTH-82](fn-rules--cap-d0941e68) |
| E21 | Rejected when the advertised content length is present, numeric and exceeds the maximum allowed bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303) | collection incomplete |  | [BR-OTH-58](fn-rules--cap-d0941e68) |
| E22 | Rejected when the accumulated transport bytes are greater than the total byte limit [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111) | rest collection incomplete |  | [BR-OTH-289](fn-rules--cap-d0941e68) |
| E23 | Rejected when the scope index is a boolean or not an integer, lies outside the range from 0 to the number of file IDs, or the folder list is not a list [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277) | google provider error |  | [BR-OTH-98](fn-rules--cap-d0941e68) |
| E24 | The condition of this rule could not be worded in business terms. (code drive_file_invalid) [providers/google_api.py:1043-1044](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1043-L1044) | google provider error |  | [BR-OTH-190](fn-rules--cap-d0941e68) |
| E25 | Rejected when the file identifier is not a non-empty string or the MIME type is not a string (code drive_file_invalid) [providers/google_api.py:1022-1023](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1022-L1023) | google provider error |  | [BR-OTH-172](fn-rules--cap-d0941e68) |


## Postconditions

- The system retrieves each file's metadata, export, or media content from the cloud drive provider. [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028)
- drive snapshot cursor changes to changes. [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295)

## Business Rules

[BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1857](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-OTH-03](fn-rules--cap-d0941e68), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-10](fn-rules--cap-d0941e68), [BR-OTH-114](fn-rules--cap-d0941e68), [BR-OTH-117](fn-rules--cap-d0941e68), [BR-OTH-125](fn-rules--cap-d0941e68), [BR-OTH-126](fn-rules--cap-d0941e68), [BR-OTH-131](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-159](fn-rules--cap-d0941e68), [BR-OTH-163](fn-rules--cap-d0941e68), [BR-OTH-170](fn-rules--cap-d0941e68), [BR-OTH-172](fn-rules--cap-d0941e68), [BR-OTH-174](fn-rules--cap-d0941e68), [BR-OTH-177](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-186](fn-rules--cap-d0941e68), [BR-OTH-190](fn-rules--cap-d0941e68), [BR-OTH-193](fn-rules--cap-d0941e68), [BR-OTH-195](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-234](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-267](fn-rules--cap-d0941e68), [BR-OTH-273](fn-rules--cap-d0941e68), [BR-OTH-274](fn-rules--cap-d0941e68), [BR-OTH-275](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-283](fn-rules--cap-d0941e68), [BR-OTH-288](fn-rules--cap-d0941e68), [BR-OTH-289](fn-rules--cap-d0941e68), [BR-OTH-291](fn-rules--cap-d0941e68), [BR-OTH-298](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-308](fn-rules--cap-d0941e68), [BR-OTH-321](fn-rules--cap-d0941e68), [BR-OTH-42](fn-rules--cap-d0941e68), [BR-OTH-58](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-82](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68), [BR-OTH-98](fn-rules--cap-d0941e68) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Open Questions

- +16 more in the rule catalogue [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)
- flow may be incomplete [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263)

## Traceability

| Item | Code |
|---|---|
| S1 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| S2 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| S3 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S4 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S5 | `_drive_snapshot_phase` [providers/google_api.py:1267-1268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1267-L1268) |
| S6 | `_drive_snapshot_phase` [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277) |
| S7 | `_drive_file_metadata` [providers/google_api.py:1039-1041](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1039-L1041) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |
| S8 | `_drive_snapshot_phase` [providers/google_api.py:1295-1295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1295-L1295) |
| S9 | `_drive_snapshot_phase` [providers/google_api.py:1300-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1300-L1301) |
| S10 | `_drive_fetch_folder_page` [providers/google_api.py:1239-1239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1239-L1239) |
| E1 | `_StdioProcess.wait` [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) |
| E2 | `_RequestBudget.get` [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) |
| E3 | `_resolve_hop` [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) |
| E4 | `_resolve_hop` [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) |
| E5 | `_authorize` [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) |
| E6 | `_authorize` [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) |
| E7 | `_authorize` [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) |
| E8 | `_authorize` [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) |
| E9 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E10 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E11 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E12 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E13 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E14 | `_raise_status_error` [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) |
| E15 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E16 | `fetch_bounded` [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288) |
| E17 | `_redirect_target` [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211) |
| E18 | `_redirect_target` [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214) |
| E19 | `_read_capped` [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362) |
| E20 | `_read_capped` [providers/rest.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L370-L371) |
| E21 | `fetch_bounded` [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303) |
| E22 | `_RequestBudget.get` [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111) |
| E23 | `_drive_snapshot_phase` [providers/google_api.py:1271-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1271-L1277) |
| E24 | `_drive_file_metadata` [providers/google_api.py:1043-1044](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1043-L1044) |
| E25 | `_drive_file_content` [providers/google_api.py:1022-1023](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1022-L1023) |
| UC-OTH-07 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |

> Coverage: the analysed code path for this use case is incomplete.
