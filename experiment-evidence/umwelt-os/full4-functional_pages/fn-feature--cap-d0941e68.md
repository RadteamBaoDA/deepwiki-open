# Personal Knowledge and Data Collection

## What It Is For

The feature gathers information for each workspace on a schedule. Requests are dispatched separately for each workspace and are limited by admission slots and quota limits, so collection stays within defined capacity and provider limits. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572)

```mermaid
flowchart LR
  u1["Consume chat response messages"]
  a1("Message producer")
  u2["news.document.ready"]
  u3["Consume workspace realtime messages"]
  u4["arq search-build"]
  u5["GET /agent-reads/ job_id /status"]
  a2("External client")
  u6["GET /api/v1/auth/sessions"]
  a3("Signed-in user")
  u7["Retrieve knowledge change feed"]
  a4("User with workspace read access")
  u8["Read the workspace search index"]
  a5("User with workspace observer read access")
  e1[("SearchIndexItem")]
  u9["View workspace timeline"]
  u10["Serve generated UI frame"]
  u11["GET /github/webhook-status"]
  u12["Request system metrics"]
  a1 --> u1
  a1 --> u2
  a1 --> u3
  a1 --> u4
  a2 --> u5
  a3 --> u6
  a4 --> u7
  a5 --> u8
  u8 -.->|"R"| e1
  a5 --> u9
  a2 --> u10
  a2 --> u11
  a3 --> u12
```

[chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

> 35 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OTH-12 | Consume chat response messages | The system receives a message on chat:response:&lt;response_id&gt;. | chat:response:&lt;response_id&gt; | below [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |
| UC-OTH-13 | news.document.ready | The system receives a message on news.document.ready. | news.document.ready | below [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |
| UC-OTH-27 | Consume workspace realtime messages | Deliver workspace-scoped realtime messages to the message producer as a consumer. | realtime:workspace:* | below [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |
| UC-OTH-14 | arq:search-build | The system receives a message on arq:search-build. | arq:search-build | below [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |
| UC-OTH-10 | GET /agent-reads/{job_id}/status | The system checks a condition that the request must meet. | GET /agent-reads/{job_id}/status | below [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |
| UC-OTH-21 | GET /api/v1/auth/sessions | The system checks the entered data (Terms version must match the required format). | GET /api/v1/auth/sessions | below [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| UC-OTH-11 | Retrieve knowledge change feed | User with workspace read access calls GET /api/v1/knowledge/changes. | GET /api/v1/knowledge/changes | below [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |
| UC-OTH-19 | Read the workspace search index | The system reads SearchIndexItem. | GET /api/v1/search/index | below [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |
| UC-OTH-22 | View workspace timeline | The system checks the entered data (Precision must match the required format). | GET /api/v1/timeline | below [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |
| UC-OTH-02 | Serve generated UI frame | The system verifies proto, host. | GET /genui-frame | below [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| UC-OTH-18 | GET /github/webhook-status | The system verifies is stale. | GET /github/webhook-status | below [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |
| UC-OTH-03 | Request system metrics | The system checks that the request does not break this rule: unauthorized. | GET /metrics | below [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |
| UC-OTH-29 | GET /n8n/workflows/{source_id}/coingecko/coins shared quota deferral | The system updates _W, shared quota deferral. | GET /n8n/workflows/{source_id}/coingecko/coins | [Open](fn-uc--UC-OTH-29) [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| UC-OTH-24 | POST /github/oauth/callback/{source_id}/github/sync/reset | The system validates the request. | POST /github/oauth/callback/{source_id}/github/sync/reset | below [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| UC-OTH-23 | POST /github/webhook | The system validates the request. | POST /github/webhook | [Open](fn-uc--UC-OTH-23) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| UC-OTH-16 | every 15 s Connector Admission Slot | The system updates Connector Admission Slot. | every 15 s | [Open](fn-uc--UC-OTH-16) [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| UC-OTH-28 | Record hourly maintenance summary | The system creates/updates Maintenance Summary. | hourly | [Open](fn-uc--UC-OTH-28) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| UC-OTH-20 | Dispatch scheduled collection requests | The system runs the scheduled job (17 3 * * *). | 17 3 * * * | below [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |
| UC-OTH-25 | Revoke GitHub grant | Revoke the user's GitHub grant so that the connection to their GitHub account is removed. | User (not determined) starts "Revoke GitHub grant" on Revoke github grant | below [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| UC-OTH-17 | Get local weather | test missing extras are none changes to granted, hidden. | User with workspace observer read access chooses "Show local weather" on Local weather route | below [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |
| UC-OTH-07 | drive snapshot phase | The system calls GET /files. | User (not determined) starts "drive snapshot phase" on Native google | [Open](fn-uc--UC-OTH-07) [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| UC-OTH-15 | Decide action | The system verifies response. | User with account write and workspace write access starts "Decide action" on Action row | below [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-OTH-09 | Send messaging bot call |  | User (not determined) starts "Send messaging bot call" on Run telegram | [Open](fn-uc--UC-OTH-09) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| UC-OTH-04 | Create a knowledge item | Let a user create a new knowledge item that is matched and ranked using external language services. | User (not determined) starts "Create a knowledge item" on the screen | below [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |
| UC-OTH-06 | Handle browser control callback |  | User (not determined) starts "Handle browser control callback" on Fetch static target permit | below [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| UC-OTH-08 | Wake packaged collection | Start a packaged collection by waking it through a webhook call from an undetermined user. | User (not determined) starts "Wake packaged collection" on Wake packaged collection | below [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |
| UC-OTH-05 | Choose an offered option on the pick phone screen | PickSession changes from scanned to picked. | Visitor starts "Choose an offered option on the pick phone screen" on Pick phone | below [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |
| UC-OTH-01 | Keep assistant theme preference | The system validates the request. | User with account write access chooses "Keep" on Assistant theme banner | below [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |
| UC-OTH-26 | Test connector connection |  | User (not determined) chooses "Test connection" on Rest test | below [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |
| UC-OTH-30 | Upload document | The system verifies response. | User (not determined) chooses "Upload" on Upload | below [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |
| UC-OTH-34 | Retry |  | User with owner access chooses "Retry" on Global settings content | below [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |
| UC-OTH-35 | lookup |  | User (not determined) starts "lookup" on Trip images handler run | below [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |
| UC-OTH-32 | get conversation approvals |  | User (not determined) starts "get conversation approvals" on Conversation agent activity | below [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |
| UC-OTH-33 | get metric catalog |  | User with workspace observer read access starts "get metric catalog" on Gadget editor | below [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) |
| UC-OTH-43 | open event stream |  | User (not determined) starts "open event stream" on Consume with resume | below [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |
| UC-OTH-44 | build google books request |  | User (not determined) starts "build google books request" on the screen | below [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |
| UC-OTH-38 | drive fetch changes page |  | User (not determined) starts "drive fetch changes page" on Native google | below [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |
| UC-OTH-42 | tmdb url |  | User (not determined) starts "tmdb url" on Run coingecko | below [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |
| UC-OTH-45 | usgs request |  | User (not determined) starts "usgs request" on the screen | below [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |
| UC-OTH-36 | expand folder children |  | User (not determined) starts "expand folder children" on Expand drive scope | below [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |
| UC-OTH-46 | test keyed transport pins and does not log key |  | User (not determined) starts "test keyed transport pins and does not log key" on the screen | below [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |
| UC-OTH-31 | list models |  | User (not determined) starts "list models" on Anthropic messages protocol list models | below [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |
| UC-OTH-37 | get page |  | User (not determined) starts "get page" on Native github releases | below [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |
| UC-OTH-41 | collect world data |  | User (not determined) starts "collect world data" on Native world data | below [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |
| UC-OTH-47 | build mal request |  | User (not determined) starts "build mal request" on the screen | below [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |
| UC-OTH-39 | youtube fetch |  | User (not determined) starts "youtube fetch" on Native keyed media | below [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |
| UC-OTH-40 | collect fhir observations |  | Visitor starts "collect fhir observations" on Native local service | below [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |

### UC-OTH-12: Consume chat response messages

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-12 | The system receives a message on chat:response:&lt;response_id&gt;. | Message producer | chat:response:&lt;response_id&gt; | confirmed [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |

#### Main Flow

1. The message producer publishes a chat response message for the response, and the consumer receives and processes it. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-13: news.document.ready

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-13 | The system receives a message on news.document.ready. | Message producer | news.document.ready | confirmed [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |

#### Main Flow

1. The system receives a message on news.document.ready. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-27: Consume workspace realtime messages

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-27 | Deliver workspace-scoped realtime messages to the message producer as a consumer. | Message producer | realtime:workspace:* | inferred [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |

#### Main Flow

1. The message producer consumes the workspace-scoped realtime messages it receives. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-14: arq:search-build

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-14 | The system receives a message on arq:search-build. | Message producer | arq:search-build | confirmed [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |

#### Main Flow

1. The message producer sends a search index build request, and the consumer takes it from the queue to process. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-10: GET /agent-reads/{job_id}/status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-10 | The system checks a condition that the request must meet. | External client | GET /agent-reads/{job_id}/status | inferred [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: GET /agent-reads/ job_id /status
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>a1: result
```

[connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)

#### Main Flow

1. External client calls GET /agent-reads/{job_id}/status. [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
2. The system validates the request. [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
3. The system checks a condition that the request must meet. [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Business Rules

[BR-GEN-292](fn-rules--cap-gen), [BR-GEN-293](fn-rules--cap-gen), [BR-GEN-369](fn-rules--cap-gen), [BR-GEN-372](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-432](fn-rules--cap-gen), [BR-GEN-619](fn-rules--cap-gen), [BR-GEN-632](fn-rules--cap-gen), [BR-GEN-67](fn-rules--cap-gen) [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)



### UC-OTH-21: GET /api/v1/auth/sessions

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-21 | The system checks the entered data (Terms version must match the required format). | Signed-in user | GET /api/v1/auth/sessions | inferred [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: GET /api/v1/auth/sessions
  s1->>s1: validates the request
  s1-->>a1: result
```

[auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

#### Preconditions

- Requires account. [auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210)

#### Main Flow

1. The signed-in user requests a list of their login sessions. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
2. The system checks that the terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

[BR-AUT-209](fn-rules--cap-5fb87755), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)



### UC-OTH-11: Retrieve knowledge change feed

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-11 | User with workspace read access calls GET /api/v1/knowledge/changes. | User with workspace read access | GET /api/v1/knowledge/changes | confirmed [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |

#### Preconditions

- Requires workspace read. [temporal/routes.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L168-L168)

#### Main Flow

1. The user with workspace read access requests the knowledge change feed for the workspace. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)

#### Business Rules

[BR-OTH-01](fn-rules--cap-d0941e68), [BR-OTH-02](fn-rules--cap-d0941e68) [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-19: Read the workspace search index

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-19 | The system reads SearchIndexItem. | User with workspace observer read access | GET /api/v1/search/index | inferred [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data SearchIndexItem
  a1->>s1: Read the workspace search index
  s1->>s1: checks workspace id
  s1->>s1: checks workspace owner user id
  s1->>s1: validates the request
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 5 more exceptions: see table
```

[search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)

#### Preconditions

- Requires workspace observer read. [search/routes.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L202-L202)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/search/index. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system processes the incoming request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system verifies mapping. [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
6. The system reads the search index items. [search/public.py:1326-1328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1326-L1328)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)



### UC-OTH-22: View workspace timeline

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-22 | The system checks the entered data (Precision must match the required format). | User with workspace observer read access | GET /api/v1/timeline | confirmed [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: View workspace timeline
  s1->>s1: validates the request
  s1-->>a1: result
```

[timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L98-L98)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/timeline. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
2. The system checks that the precision value matches the required format. [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Business Rules

[BR-OTH-28](fn-rules--cap-d0941e68) [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)



### UC-OTH-02: Serve generated UI frame

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-02 | The system verifies proto, host. | External client | GET /genui-frame | inferred [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Serve generated UI frame
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks proto, host
  s1-->>a1: result
```

[genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)

#### Main Flow

1. An external client requests the generated UI frame. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
2. The milestone must be at most 500 characters long. [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system checks that the value is present and rejects it when it is missing. [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12)
4. The system checks that the protocol is http or https and that the host is present and matches the allowed host format, and rejects the request otherwise. [core/public-origin.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L39-L39)

#### Business Rules

[BR-GOA-28](fn-rules--cap-3f0d8680), [BR-OTH-44](fn-rules--cap-d0941e68), [BR-OTH-49](fn-rules--cap-d0941e68) [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)



### UC-OTH-18: GET /github/webhook-status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-18 | The system verifies is stale. | External client | GET /github/webhook-status | inferred [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: GET /github/webhook-status
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: Display preferences are unavailable
  end
  break stale workspace error
  s1-->>a1: stale workspace error
  end
```

[_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)

#### Main Flow

1. External client calls GET /github/webhook-status. [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
2. The system checks that the request's identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks a condition that the request must meet. [_routes/delivery.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L123-L124)
4. The system checks that display preferences are available and rejects the request if they are not. [core/query-provider.tsx:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/query-provider.tsx#L34-L34)
5. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Display preferences are unavailable" when the display preference context is unavailable [core/query-provider.tsx:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/query-provider.tsx#L34-L34) | Display preferences are unavailable |  | [BR-OWN-39](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-39](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)



### UC-OTH-03: Request system metrics

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-03 | The system checks that the request does not break this rule: unauthorized. | Signed-in user | GET /metrics | inferred [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: Request system metrics
  s1->>s1: checks authorization header, metrics to…
  s1-->>a1: result
  break rejected
  s1-->>a1: unauthorized
  end
```

[core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)

#### Main Flow

1. A signed-in user requests the metrics endpoint. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
2. The system checks the Authorization header against the configured metrics token and rejects the request when the token does not match. [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "unauthorized" when the configured metrics token is non-empty [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66) | unauthorized |  | [BR-OTH-67](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-OTH-67](fn-rules--cap-d0941e68) [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)



### UC-OTH-24: POST /github/oauth/callback/{source_id}/github/sync/reset

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-24 | The system validates the request. | External client | POST /github/oauth/callback/{source_id}/github/sync/reset | confirmed [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: POST /github/oauth/callback/ source_id…
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1-->>a1: result
  break invalid expectedscopesha 256
  s1-->>a1: GitHub scope review is invalid
  end
```

[_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)

#### Main Flow

1. External client calls POST /github/oauth/callback/{source_id}/github/sync/reset. [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
2. The system checks that the expected source generation and connector revision are at least 1 and that the expected scope digest has the required format. [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
3. The system may process the reset request after validating its contents. [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104) [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the expected scope digest is not in the required format, the system rejects the request with the message "GitHub scope review is invalid". [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105) [service/github_binding.py:912-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L912-L913) | GitHub scope review is invalid |  | [BR-OTH-06](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-OTH-05](fn-rules--cap-d0941e68), [BR-OTH-06](fn-rules--cap-d0941e68), [BR-OTH-07](fn-rules--cap-d0941e68), [BR-REP-14](fn-rules--cap-323e93ee) [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104) [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)



### UC-OTH-20: Dispatch scheduled collection requests

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-20 | The system runs the scheduled job (17 3 * * *). | Timer | 17 3 * * * | confirmed [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |

#### Main Flow

1. The Timer fires on the schedule 17 3 * * * and starts the scheduled collection job. [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-25: Revoke GitHub grant

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-25 | Revoke the user's GitHub grant so that the connection to their GitHub account is removed. | User (not determined) | User (not determined) starts "Revoke GitHub grant" on Revoke github grant | inferred [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Revoke github grant
  participant s1 as System
  participant x1 as DELETE /applications/ client_id /grant
  a1->>u1: Revoke GitHub grant
  u1->>s1: Revoke GitHub grant
  s1->>x1: DELETE /applications/ client_id /grant
  s1->>s1: checks response status code
  s1-->>u1: result
  break rejected
  s1-->>u1: GitHub grant revocation was not confirm…
  end
```

[github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Main Flow

1. A user starts the revoke GitHub grant action. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
2. The system sends a grant revocation request to GitHub. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
3. The system checks that the request does not break this rule: GitHub grant revocation was not confirmed. [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "GitHub grant revocation was not confirmed" when the response status code is not 204 [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193) | GitHub grant revocation was not confirmed |  | [BR-GEN-3297](fn-rules--cap-gen) |


#### Postconditions

- The system sends a grant revocation request to GitHub. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Business Rules

[BR-GEN-3297](fn-rules--cap-gen) [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)



### UC-OTH-17: Get local weather

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-17 | test missing extras are none changes to granted, hidden. | User with workspace observer read access | User with workspace observer read access chooses "Show local weather" on Local weather route | inferred [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |

> Note: flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Local weather route
  participant s1 as System
  participant d1 as Data LocalWeather
  a1->>u1: Show local weather
  u1->>s1: Get local weather
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  Note over d1: status set from request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Weather provider unavailable
  end
  break rejected
  s1-->>u1: Display preferences are unavailable
  end
```

[dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:732-732](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L732-L732)

#### Main Flow

1. User with workspace observer read access opens Local weather route and chooses "Show local weather". [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the weather provider response is not successful and rejects the request if it is. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calculates the coordinates, key, and temperature unit for the weather result. [dashboard/local_weather.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L192-L192) [dashboard/weather-model.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/weather-model.ts#L58-L58)
6. The local weather entity moves to granted and hidden. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Weather provider unavailable". [dashboard/local_weather.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L63-L64)  | 502: Weather provider unavailable |  | [BR-OTH-259](fn-rules--cap-d0941e68), [BR-OTH-167](fn-rules--cap-d0941e68), [BR-OTH-165](fn-rules--cap-d0941e68), [BR-OTH-188](fn-rules--cap-d0941e68) |
| E3 | Rejected with "Display preferences are unavailable" when the display preference context is unavailable [core/query-provider.tsx:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/query-provider.tsx#L34-L34) | Display preferences are unavailable |  | [BR-OWN-39](fn-rules--cap-9056fbe1) |


#### Postconditions

- The local weather entity moves to granted and hidden. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Business Rules

[BR-OTH-12](fn-rules--cap-d0941e68), [BR-OTH-13](fn-rules--cap-d0941e68), [BR-OTH-16](fn-rules--cap-d0941e68), [BR-OTH-165](fn-rules--cap-d0941e68), [BR-OTH-167](fn-rules--cap-d0941e68), [BR-OTH-188](fn-rules--cap-d0941e68), [BR-OTH-259](fn-rules--cap-d0941e68), [BR-OTH-316](fn-rules--cap-d0941e68), [BR-OTH-317](fn-rules--cap-d0941e68), [BR-OTH-324](fn-rules--cap-d0941e68), [BR-OTH-325](fn-rules--cap-d0941e68), [BR-OTH-330](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-39](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/routes.py:734-734](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L734-L734) [dashboard/routes.py:736-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L736-L736)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Open Questions

- flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-15: Decide action

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-15 | The system verifies response. | User with account write and workspace write access | User with account write and workspace write access starts "Decide action" on Action row | inferred [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Action row
  participant s1 as System
  a1->>u1: Decide action
  u1->>s1: Decide action
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:625-625](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L625-L625) [automations/routes.py:626-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L626-L626)

#### Main Flow

1. A user with account write and workspace write access starts deciding an action from the Action row. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and rejects the request if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OTH-24](fn-rules--cap-d0941e68), [BR-OTH-25](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)



### UC-OTH-04: Create a knowledge item

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-04 | Let a user create a new knowledge item that is matched and ranked using external language services. | User (not determined) | User (not determined) starts "Create a knowledge item" on the screen | inferred [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as POST /embeddings , POST /rerank
  a1->>s1: Create a knowledge item
  s1->>x1: POST /embeddings , POST /rerank
  s1-->>a1: result
```

[model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Main Flow

1. A user starts the creation of a new item. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
2. The system sends the item content to an external service to generate embeddings and to rerank related results. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Postconditions

- The system sends the item content to an external service to generate embeddings and to rerank related results. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)



### UC-OTH-06: Handle browser control callback

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-06 | Process a browser control callback request and report the resulting job event back to the originating job. | User (not determined) | User (not determined) starts "Handle browser control callback" on Fetch static target permit | inferred [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Fetch static target permit
  participant s1 as System
  participant x1 as POST /jobs/ payload.job_id /event
  a1->>u1: Handle browser control callback
  u1->>s1: Handle browser control callback
  s1->>s1: validates the request
  s1->>x1: POST /jobs/ payload.job_id /event
  s1-->>u1: result
```

[connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Main Flow

1. A user starts a browser control callback. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
2. The system checks that the incoming callback is a valid request. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
3. The system sends the job event back to the job's service endpoint. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Postconditions

- The system sends the job event back to the job's service endpoint. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Business Rules

[BR-GEN-293](fn-rules--cap-gen), [BR-GEN-369](fn-rules--cap-gen), [BR-GEN-372](fn-rules--cap-gen), [BR-GEN-432](fn-rules--cap-gen), [BR-GEN-619](fn-rules--cap-gen), [BR-GEN-632](fn-rules--cap-gen), [BR-GEN-67](fn-rules--cap-gen) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)



### UC-OTH-08: Wake packaged collection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-08 | Start a packaged collection by waking it through a webhook call from an undetermined user. | User (not determined) | User (not determined) starts "Wake packaged collection" on Wake packaged collection | inferred [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Wake packaged collection
  participant s1 as System
  participant x1 as POST /webhook/ webhook_path
  a1->>u1: Wake packaged collection
  u1->>s1: Wake packaged collection
  s1->>x1: POST /webhook/ webhook_path
  s1-->>u1: result
```

[service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Main Flow

1. A user whose role is not determined starts the post wake action on the packaged collection screen. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
2. The system sends an outbound webhook request to the packaged collection's webhook endpoint. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Postconditions

- The system sends an outbound webhook request to the packaged collection's webhook endpoint. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)



### UC-OTH-05: Choose an offered option on the pick phone screen

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-05 | PickSession changes from scanned to picked. | Visitor | Visitor starts "Choose an offered option on the pick phone screen" on Pick phone | inferred [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Pick phone
  participant s1 as System
  participant d1 as Data PickSession
  a1->>u1: Choose an offered option on the pick ph…
  u1->>s1: Choose an offered option on the pick ph…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  Note over d1: status: scanned -> picked
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break pick unavailable
  s1-->>u1: pick unavailable
  end
  Note over s1: 3 more exceptions: see table
```

[pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Preconditions

- PickSession state is one of: scanned. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Main Flow

1. The Visitor starts choosing an option on the Pick phone screen. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The pick session moves from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the session ID is not an exact 128-bit URL-safe token [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55) | pick unavailable |  | [BR-GEN-2883](fn-rules--cap-gen) |
| E3 | Rejected when the pick session is missing, not in the expected state, or past its expiry time [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) | pick unavailable |  | [BR-GEN-2411](fn-rules--cap-gen) |
| E4 | Rejected when the chosen index is not an integer (booleans excluded) or is not among the offered indexes [pick/public.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L100-L101) | pick unavailable |  | [BR-OTH-173](fn-rules--cap-d0941e68) |
| E5 | Rejected when the remaining time is zero or less [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72) | pick unavailable |  | [BR-GEN-3261](fn-rules--cap-gen) |


#### Postconditions

- The pick session moves from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Business Rules

[BR-GEN-2411](fn-rules--cap-gen), [BR-GEN-2883](fn-rules--cap-gen), [BR-GEN-3261](fn-rules--cap-gen), [BR-OTH-173](fn-rules--cap-d0941e68), [BR-OTH-318](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)



### UC-OTH-01: Keep assistant theme preference

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-01 | The system validates the request. | User with account write access | User with account write access chooses "Keep" on Assistant theme banner | inferred [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Assistant theme banner
  participant s1 as System
  a1->>u1: Keep
  u1->>s1: Keep assistant theme preference
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Authentication required
  end
```

[chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Preconditions

- Requires account write. [settings/routes.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L86-L86)
- The action is enabled only when: !(saving \|\| !confirmedPreferences). [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Main Flow

1. The user with account write access chooses Keep on the Assistant theme banner. [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the reply was successful and rejects the request if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request, rejecting control characters or names over 80 characters, requiring a valid IANA timezone, and requiring a session digest. [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-143](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-637](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OWN-07](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)



### UC-OTH-26: Test connector connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-26 | Verify that a connector can reach its external source by requesting a sample response and checking that the workspace is still current. | User (not determined) | User (not determined) chooses "Test connection" on Rest test | inferred [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Rest test
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /rest-samp…
  a1->>u1: Test connection
  u1->>s1: Test connector connection
  s1->>x1: POST /api/v1/connectors/$ id /rest-samp…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)

#### Main Flow

1. The user chooses Test connection on the Rest test screen. [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
2. The system sends a sample request for the selected connector to its external source. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the sample response reports a failure, and if so, returns the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a sample request for the selected connector to its external source. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)



### UC-OTH-30: Upload document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-30 | The system verifies response. | User (not determined) | User (not determined) chooses "Upload" on Upload | inferred [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Upload
  participant s1 as System
  participant x1 as POST /api/v1/documents/finance-import ,…
  a1->>u1: Upload
  u1->>s1: Upload document
  s1->>x1: POST /api/v1/documents/finance-import ,…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break Upload failed.
  s1-->>u1: Upload failed.
  end
```

[ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)

#### Main Flow

1. The user chooses the file to upload from the Upload screen. [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
2. The system sends the upload to the finance import or standard document upload path, depending on the selected mode. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)
3. If the response cannot be read, the system checks whether the workspace has changed since the request started. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success, and if it does not, it reports the failure with the returned error. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the request fails, the system shows "Upload failed.". [ingestion/upload.tsx:182-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L182-L182) | Upload failed. |  | — |


#### Postconditions

- The system sends the upload to the finance import or standard document upload path, depending on the selected mode. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)



### UC-OTH-34: Retry

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-34 | not stated | User with owner access | User with owner access chooses "Retry" on Global settings content | inferred [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |

```mermaid
sequenceDiagram
  participant a1 as User with owner access
  participant u1 as UI Global settings content
  participant s1 as System
  participant x1 as GET /api/v1/operator/live-map/terms-rev…
  a1->>u1: Retry
  u1->>s1: Retry
  s1->>s1: checks session is instance admin
  s1->>s1: checks
  s1->>s1: checks value
  s1->>x1: GET /api/v1/operator/live-map/terms-rev…
  s1-->>u1: result
  break rejected
  s1-->>u1: globalSettings.accessDenied
  end
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break rejected
  s1-->>u1: Workspace context is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  Note over s1: 1 more exceptions: see table
```

[global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)

#### Preconditions

- Requires owner. [system/routes.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L35-L35) [connectors/routes.py:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L85-L85)

#### Main Flow

1. User with owner access opens Global settings content and chooses "Retry". [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
2. The system checks that the request does not break this rule: globalSettings.accessDenied. [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)
3. The system checks that the request does not break this rule: Workspace session is unavailable. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20)
4. The system checks that the request does not break this rule: Workspace context is unavailable. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
5. The system calls GET /api/v1/operator/live-map/terms-review. [global/page.tsx:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L72-L72)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "globalSettings.accessDenied". [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80) | globalSettings.accessDenied |  | [BR-OTH-290](fn-rules--cap-d0941e68) |
| E2 | If the condition is not met, the system shows "Workspace session is unavailable". [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E3 | If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33) | Workspace context is unavailable |  | [BR-OWN-138](fn-rules--cap-9056fbe1) |
| E4 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E5 | If the request fails, the system shows "Could not load global settings. Reload and try again.". [global/page.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L87-L87) | Could not load global settings. Reload and try again. |  | — |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-OTH-290](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-138](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)



### UC-OTH-35: lookup

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-35 | not stated | User (not determined) | User (not determined) starts "lookup" on Trip images handler run | inferred [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Trip images handler run
  participant s1 as System
  participant x1 as GET https //en.wikipedia.org/api/rest_v…
  participant x2 as GET https //commons.wikimedia.org/w/api…
  a1->>u1: lookup
  u1->>s1: lookup
  s1->>x1: GET https //en.wikipedia.org/api/rest_v…
  s1->>s1: checks
  s1->>s1: checks
  s1->>x2: GET https //commons.wikimedia.org/w/api…
  s1->>s1: checks licence, credit
  s1-->>u1: result
  break value error
  s1-->>u1: value error
  end
  break media error
  s1-->>u1: media error
  end
  Note over s1: 9 more exceptions: see table
```

[chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)

#### Main Flow

1. User (not determined) starts "lookup" on Trip images handler run. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
2. The system calls GET https://en.wikipedia.org/api/rest_v1/page/summary/. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163)
3. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
4. The system checks that the request does not break this rule: upstream_error. [chat/media.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L164-L165)
5. The system checks that the request does not break this rule: no_image. [chat/media.py:168-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L168-L169)
6. The system calls GET https://commons.wikimedia.org/w/api.php. [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
7. The system checks that the request does not break this rule: license_rejected. [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (media error). [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100) | media error |  | [BR-GEN-2865](fn-rules--cap-gen) |
| E3 | If the condition is not met, the request is rejected (media error). [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103) | media error |  | [BR-GEN-1400](fn-rules--cap-gen) |
| E4 | If the condition is not met, the request is rejected (media error). [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107) | media error |  | [BR-GEN-1853](fn-rules--cap-gen) |
| E5 | If the condition is not met, the request is rejected (media error). [chat/media.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L164-L165) | media error |  | [BR-OTH-187](fn-rules--cap-d0941e68) |
| E6 | If the condition is not met, the request is rejected (media error). [chat/media.py:168-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L168-L169) | media error |  | [BR-OTH-184](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the request is rejected (media error). [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82) | media error |  | [BR-OTH-240](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the request is rejected (media error). [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146) | media error |  | [BR-OTH-238](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the request is rejected (media error). [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183) | media error |  | [BR-OTH-199](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the request is rejected (media error). [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120) | media error |  | [BR-OTH-132](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the request is rejected (media error). [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60) | media error |  | [BR-OTH-210](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1400](fn-rules--cap-gen), [BR-GEN-1853](fn-rules--cap-gen), [BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-2865](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-GEN-689](fn-rules--cap-gen), [BR-OTH-132](fn-rules--cap-d0941e68), [BR-OTH-184](fn-rules--cap-d0941e68), [BR-OTH-187](fn-rules--cap-d0941e68), [BR-OTH-199](fn-rules--cap-d0941e68), [BR-OTH-210](fn-rules--cap-d0941e68), [BR-OTH-238](fn-rules--cap-d0941e68), [BR-OTH-240](fn-rules--cap-d0941e68) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)



### UC-OTH-32: get conversation approvals

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-32 | not stated | User (not determined) | User (not determined) starts "get conversation approvals" on Conversation agent activity | inferred [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Conversation agent activity
  participant s1 as System
  a1->>u1: get conversation approvals
  u1->>s1: get conversation approvals
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: invariant violated unexpected type for…
  end
```

[agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)

#### Main Flow

1. User (not determined) starts "get conversation approvals" on Conversation agent activity. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2521](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)



### UC-OTH-33: get metric catalog

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-33 | not stated | User with workspace observer read access | User with workspace observer read access starts "get metric catalog" on Gadget editor | inferred [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Gadget editor
  participant s1 as System
  participant x1 as GET /api/v1/gadget-templates
  a1->>u1: get metric catalog
  u1->>s1: get metric catalog
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>x1: GET /api/v1/gadget-templates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L618-L618)

#### Main Flow

1. User with workspace observer read access starts "get metric catalog" on Gadget editor. [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calls GET /api/v1/gadget-templates. [dashboard/api.ts:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L541-L541)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)



### UC-OTH-43: open event stream

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-43 | not stated | User (not determined) | User (not determined) starts "open event stream" on Consume with resume | inferred [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Consume with resume
  participant s1 as System
  participant x1 as GET /api/v1/responses/ responseId /even…
  a1->>u1: open event stream
  u1->>s1: open event stream
  s1->>x1: GET /api/v1/responses/ responseId /even…
  s1->>s1: checks response
  s1->>s1: checks reader
  s1-->>u1: result
  break error
  s1-->>u1: error
  end
  Note over s1: 1 more exceptions: see table
```

[chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)

#### Main Flow

1. User (not determined) starts "open event stream" on Consume with resume. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
2. The system calls GET /api/v1/responses/{responseId}/events. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
3. The system verifies response. [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)
4. The system verifies reader. [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (error). [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788) | error |  | [BR-GEN-785](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (error). [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794) | error |  | [BR-OTH-43](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-785](fn-rules--cap-gen), [BR-OTH-43](fn-rules--cap-d0941e68) [core/realtime-connection.ts:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L64-L64) [core/realtime-connection.ts:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L68-L68)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)



### UC-OTH-44: build google books request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-44 | not stated | User (not determined) | User (not determined) starts "build google books request" on the screen | inferred [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /books/v1/volumes
  a1->>s1: build google books request
  s1->>s1: checks query, subject
  s1->>s1: checks
  s1->>s1: checks
  s1->>x1: GET /books/v1/volumes
  s1-->>a1: result
  break rejected
  s1-->>a1: Google Books requires a query or subject
  end
  break rejected
  s1-->>a1: Google Books query or subject is invalid
  end
  break rejected
  s1-->>a1: Google Books subject must be plain text
  end
  break rejected
  s1-->>a1: Google Books print type is unsupported
  end
  Note over s1: 4 more exceptions: see table
```

[providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Main Flow

1. User (not determined) starts "build google books request" on the screen. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
2. The system checks that the request does not break this rule: Google Books requires a query or subject. [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
3. The system checks that the request does not break this rule: Google Books query or subject is invalid. [connectors/provider_options_media.py:395-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L395-L401)
4. The system checks that the request does not break this rule: Google Books subject must be plain text. [connectors/provider_options_media.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L402-L403)
5. The system calls GET /books/v1/volumes. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Google Books requires a query or subject". [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393) | Google Books requires a query or subject |  | [BR-GEN-3198](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "Google Books query or subject is invalid". [connectors/provider_options_media.py:395-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L395-L401) | Google Books query or subject is invalid |  | [BR-GEN-3875](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "Google Books subject must be plain text". [connectors/provider_options_media.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L402-L403) | Google Books subject must be plain text |  | [BR-GEN-1768](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Google Books print type is unsupported". [connectors/provider_options_media.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L404-L405) | Google Books print type is unsupported |  | [BR-GEN-1179](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Google Books ebook filter is unsupported". [connectors/provider_options_media.py:406-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L406-L407) | Google Books ebook filter is unsupported |  | [BR-GEN-1178](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E7 | If the condition is not met, the request is rejected (provider payload error). [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116) | provider payload error |  | [BR-GEN-2874](fn-rules--cap-gen) |
| E8 | If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138) | provider payload error |  | [BR-OTH-46](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1178](fn-rules--cap-gen), [BR-GEN-1179](fn-rules--cap-gen), [BR-GEN-1768](fn-rules--cap-gen), [BR-GEN-229](fn-rules--cap-gen), [BR-GEN-2874](fn-rules--cap-gen), [BR-GEN-3198](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3875](fn-rules--cap-gen), [BR-GEN-551](fn-rules--cap-gen), [BR-GEN-552](fn-rules--cap-gen), [BR-OTH-46](fn-rules--cap-d0941e68) [connectors/provider_options_media.py:406-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L406-L407) [connectors/provider_options_media.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L404-L405)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)



### UC-OTH-38: drive fetch changes page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-38 | not stated | User (not determined) | User (not determined) starts "drive fetch changes page" on Native google | inferred [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |

> Note: +10 more in the rule catalogue [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
> Note: flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Native google
  participant s1 as System
  participant x1 as GET /changes
  participant x2 as GET /files/ id /export , GET /files/ id…
  a1->>u1: drive fetch changes page
  u1->>s1: drive fetch changes page
  s1->>x1: GET /changes
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks
  s1->>x2: GET /files/ id /export , GET /files/ id…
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

[providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Main Flow

1. User (not determined) starts "drive fetch changes page" on Native google. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
2. The system calls GET /changes. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337)
3. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks that the request does not break this rule: drive_changes_invalid. [providers/google_api.py:1348-1349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1348-L1349)
6. The system checks that the request does not break this rule: drive_change_invalid. [providers/google_api.py:1351-1352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1351-L1352)
7. The system checks that the request does not break this rule: drive_next_token_invalid. [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
8. The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "asyncio reported process exit without a return code". [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) | receipt pause |  | [BR-OTH-288](fn-rules--cap-d0941e68) |
| E3 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) | unsafe destination |  | [BR-OTH-275](fn-rules--cap-d0941e68) |
| E4 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) | unsafe destination |  | [BR-GEN-2320](fn-rules--cap-gen) |
| E5 | If the condition is not met, the request is rejected (timeout error). [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) | timeout error |  | [BR-OTH-298](fn-rules--cap-d0941e68) |
| E6 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) | collection fence lost |  | [BR-OTH-273](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) | collection fence lost |  | [BR-OTH-291](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) | collection fence lost | Alpha Vantage daily equities  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-OTH-267](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E12 | If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the system shows "Model gateway error ({upstream reason(exc)})". [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the request is rejected (provider rate limited). [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288) | provider rate limited |  | [BR-OTH-308](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211) | unsafe destination |  | [BR-OTH-159](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214) | unsafe destination |  | [BR-OTH-274](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362) | collection incomplete |  | [BR-OTH-126](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the request is rejected (provider http error). [providers/rest.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L370-L371) | provider http error |  | [BR-OTH-82](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303) | collection incomplete |  | [BR-OTH-58](fn-rules--cap-d0941e68) |
| E22 | If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111) | rest collection incomplete |  | [BR-OTH-289](fn-rules--cap-d0941e68) |
| E23 | If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:1348-1349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1348-L1349) | google provider error |  | [BR-OTH-176](fn-rules--cap-d0941e68) |
| E24 | If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:1351-1352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1351-L1352) | google provider error |  | [BR-OTH-113](fn-rules--cap-d0941e68) |
| E25 | If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134) | google provider error |  | [BR-OTH-193](fn-rules--cap-d0941e68) |


#### Postconditions

- The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Business Rules

[BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1857](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-10](fn-rules--cap-d0941e68), [BR-OTH-113](fn-rules--cap-d0941e68), [BR-OTH-117](fn-rules--cap-d0941e68), [BR-OTH-126](fn-rules--cap-d0941e68), [BR-OTH-131](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-145](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-159](fn-rules--cap-d0941e68), [BR-OTH-170](fn-rules--cap-d0941e68), [BR-OTH-172](fn-rules--cap-d0941e68), [BR-OTH-176](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-193](fn-rules--cap-d0941e68), [BR-OTH-195](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-234](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-267](fn-rules--cap-d0941e68), [BR-OTH-273](fn-rules--cap-d0941e68), [BR-OTH-274](fn-rules--cap-d0941e68), [BR-OTH-275](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-283](fn-rules--cap-d0941e68), [BR-OTH-288](fn-rules--cap-d0941e68), [BR-OTH-289](fn-rules--cap-d0941e68), [BR-OTH-291](fn-rules--cap-d0941e68), [BR-OTH-298](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-308](fn-rules--cap-d0941e68), [BR-OTH-42](fn-rules--cap-d0941e68), [BR-OTH-58](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-82](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Open Questions

- +10 more in the rule catalogue [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-42: tmdb url

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-42 | not stated | User (not determined) | User (not determined) starts "tmdb url" on Run coingecko | inferred [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Run coingecko
  participant s1 as System
  participant x1 as GET /discover/movie tv , GET /movie/cha…
  a1->>u1: tmdb url
  u1->>s1: tmdb url
  s1->>s1: checks
  s1->>s1: checks tmdb certification country
  s1->>s1: checks
  s1->>x1: GET /discover/movie tv , GET /movie/cha…
  s1-->>u1: result
  break rejected
  s1-->>u1: TMDB mode is unsupported
  end
  break rejected
  s1-->>u1: TMDB certification requires a certifica…
  end
  break rejected
  s1-->>u1: TMDB certification is unavailable in ch…
  end
  break rejected
  s1-->>u1: TMDB metadata filters are unavailable i…
  end
```

[providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)

#### Main Flow

1. User (not determined) starts "tmdb url" on Run coingecko. [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
2. The system checks that the request does not break this rule: TMDB mode is unsupported. [connectors/provider_options_media.py:470-471](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L470-L471)
3. The system checks that the request does not break this rule: TMDB certification requires a certification country. [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
4. The system checks that the request does not break this rule: TMDB metadata filters are unavailable in changes mode. [connectors/provider_options_media.py:473-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L473-L476)
5. The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "TMDB mode is unsupported". [connectors/provider_options_media.py:470-471](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L470-L471) | TMDB mode is unsupported |  | [BR-GEN-2207](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "TMDB certification requires a certification country". [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499) | TMDB certification requires a certification country |  | [BR-OTH-156](fn-rules--cap-d0941e68) |
| E3 | If the condition is not met, the system shows "TMDB certification is unavailable in changes mode". [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501) | TMDB certification is unavailable in changes mode |  | [BR-OTH-250](fn-rules--cap-d0941e68) |
| E4 | If the condition is not met, the system shows "TMDB metadata filters are unavailable in changes mode". [connectors/provider_options_media.py:473-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L473-L476) | TMDB metadata filters are unavailable in changes mode |  | [BR-GEN-2200](fn-rules--cap-gen) |


#### Postconditions

- The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Business Rules

[BR-GEN-2200](fn-rules--cap-gen), [BR-GEN-2207](fn-rules--cap-gen), [BR-OTH-156](fn-rules--cap-d0941e68), [BR-OTH-250](fn-rules--cap-d0941e68) [connectors/provider_options_media.py:473-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L473-L476) [connectors/provider_options_media.py:470-471](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L470-L471)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)



### UC-OTH-45: usgs request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-45 | not stated | User (not determined) | User (not determined) starts "usgs request" on the screen | inferred [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET https //earthquake.usgs.gov/earthqu…
  a1->>s1: usgs request
  s1->>x1: GET https //earthquake.usgs.gov/earthqu…
  s1-->>a1: result
```

[providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Main Flow

1. User (not determined) starts "usgs request" on the screen. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
2. The system calls GET https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.geojson. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)



### UC-OTH-36: expand folder children

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-36 | not stated | User (not determined) | User (not determined) starts "expand folder children" on Expand drive scope | inferred [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |

> Note: +6 more in the rule catalogue [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
> Note: flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Expand drive scope
  participant s1 as System
  participant x1 as GET /files
  a1->>u1: expand folder children
  u1->>s1: expand folder children
  s1->>s1: checks pages
  s1->>x1: GET /files
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>u1: result
  break rest collection incomplete
  s1-->>u1: rest collection incomplete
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

[providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Main Flow

1. User (not determined) starts "expand folder children" on Expand drive scope. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
2. The system verifies pages. [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
3. The system calls GET /files. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
4. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system checks that the request does not break this rule: drive_folder_children_invalid. [providers/google_api.py:1079-1080](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1079-L1080)
7. The system checks that the request does not break this rule: drive_folder_child_invalid. [providers/google_api.py:1082-1083](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1082-L1083)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069) | rest collection incomplete |  | [BR-OTH-229](fn-rules--cap-d0941e68) |
| E2 | If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97) | receipt pause |  | [BR-OTH-288](fn-rules--cap-d0941e68) |
| E3 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195) | unsafe destination |  | [BR-OTH-275](fn-rules--cap-d0941e68) |
| E4 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) | unsafe destination |  | [BR-GEN-2320](fn-rules--cap-gen) |
| E5 | If the condition is not met, the request is rejected (timeout error). [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293) | timeout error |  | [BR-OTH-298](fn-rules--cap-d0941e68) |
| E6 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301) | collection fence lost |  | [BR-OTH-273](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307) | collection fence lost |  | [BR-OTH-291](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314) | collection fence lost | Alpha Vantage daily equities  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-OTH-267](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E12 | If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the system shows "Model gateway error ({upstream reason(exc)})". [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the request is rejected (provider rate limited). [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288) | provider rate limited |  | [BR-OTH-308](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211) | unsafe destination |  | [BR-OTH-159](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214) | unsafe destination |  | [BR-OTH-274](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362) | collection incomplete |  | [BR-OTH-126](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the request is rejected (provider http error). [providers/rest.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L370-L371) | provider http error |  | [BR-OTH-82](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303) | collection incomplete |  | [BR-OTH-58](fn-rules--cap-d0941e68) |
| E22 | If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111) | rest collection incomplete |  | [BR-OTH-289](fn-rules--cap-d0941e68) |
| E23 | If the condition is not met, the system shows "asyncio reported process exit without a return code". [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E24 | If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:1079-1080](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1079-L1080) | google provider error |  | [BR-OTH-177](fn-rules--cap-d0941e68) |
| E25 | If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:1082-1083](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1082-L1083) | google provider error |  | [BR-OTH-164](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1857](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-118](fn-rules--cap-d0941e68), [BR-OTH-126](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-159](fn-rules--cap-d0941e68), [BR-OTH-164](fn-rules--cap-d0941e68), [BR-OTH-177](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-193](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-229](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-267](fn-rules--cap-d0941e68), [BR-OTH-273](fn-rules--cap-d0941e68), [BR-OTH-274](fn-rules--cap-d0941e68), [BR-OTH-275](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-283](fn-rules--cap-d0941e68), [BR-OTH-288](fn-rules--cap-d0941e68), [BR-OTH-289](fn-rules--cap-d0941e68), [BR-OTH-291](fn-rules--cap-d0941e68), [BR-OTH-298](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-308](fn-rules--cap-d0941e68), [BR-OTH-42](fn-rules--cap-d0941e68), [BR-OTH-58](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-82](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Open Questions

- +6 more in the rule catalogue [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-46: test keyed transport pins and does not log key

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-46 | not stated | User (not determined) | User (not determined) starts "test keyed transport pins and does not log key" on the screen | inferred [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /map/ layer / z / x / y .png
  a1->>s1: test keyed transport pins and does not…
  s1->>s1: checks layer, z, x, y, key
  s1->>x1: GET /map/ layer / z / x / y .png
  s1->>s1: checks parts
  s1->>s1: checks body
  s1-->>a1: result
  break value error
  s1-->>a1: value error
  end
  break rest unsafe destination
  s1-->>a1: rest unsafe destination
  end
  break unsafe destination
  s1-->>a1: unsafe destination
  end
  break provider rate limited
  s1-->>a1: provider rate limited
  end
  Note over s1: 11 more exceptions: see table
```

[connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)

#### Main Flow

1. User (not determined) starts "test keyed transport pins and does not log key" on the screen. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
2. The system checks that the request does not break this rule: weather_tile_invalid. [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)
3. The system calls GET /map/{layer}/{z}/{x}/{y}.png. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
4. The system checks that the request does not break this rule: url_not_allowed. [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
5. The system checks that the request does not break this rule: weather_response_invalid. [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (value error). [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388) | value error |  | [BR-OTH-107](fn-rules--cap-d0941e68) |
| E2 | If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349) | rest unsafe destination |  | [BR-OTH-239](fn-rules--cap-d0941e68) |
| E3 | If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107) | unsafe destination |  | [BR-GEN-2320](fn-rules--cap-gen) |
| E4 | If the condition is not met, the request is rejected (provider rate limited). [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367) | provider rate limited |  | [BR-GEN-3298](fn-rules--cap-gen) |
| E5 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386) | value error |  | [BR-OTH-137](fn-rules--cap-d0941e68) |
| E6 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389) | value error |  | [BR-OTH-70](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415) | value error |  | [BR-OTH-230](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421) | value error |  | [BR-OTH-278](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452) | value error |  | [BR-OTH-295](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369) | rest unsafe destination |  | [BR-OTH-51](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the request is rejected (rest provider http error). [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) | rest provider http error |  | [BR-GEN-3300](fn-rules--cap-gen) |
| E12 | If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362) | collection incomplete |  | [BR-OTH-126](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the request is rejected (provider http error). [providers/rest.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L370-L371) | provider http error |  | [BR-OTH-82](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the request is rejected (value error). [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392) | value error |  | [BR-OTH-155](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the request is rejected (collection incomplete). (only when `encoding in {"", "identity"}`) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) | collection incomplete |  | [BR-GEN-1857](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1857](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-3298](fn-rules--cap-gen), [BR-GEN-3300](fn-rules--cap-gen), [BR-OTH-107](fn-rules--cap-d0941e68), [BR-OTH-126](fn-rules--cap-d0941e68), [BR-OTH-137](fn-rules--cap-d0941e68), [BR-OTH-155](fn-rules--cap-d0941e68), [BR-OTH-224](fn-rules--cap-d0941e68), [BR-OTH-230](fn-rules--cap-d0941e68), [BR-OTH-233](fn-rules--cap-d0941e68), [BR-OTH-239](fn-rules--cap-d0941e68), [BR-OTH-278](fn-rules--cap-d0941e68), [BR-OTH-295](fn-rules--cap-d0941e68), [BR-OTH-51](fn-rules--cap-d0941e68), [BR-OTH-70](fn-rules--cap-d0941e68), [BR-OTH-82](fn-rules--cap-d0941e68) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/rest.py:378-379](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L378-L379)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)



### UC-OTH-31: list models

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-31 | not stated | User (not determined) | User (not determined) starts "list models" on Anthropic messages protocol list models | inferred [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Anthropic messages protocol list mod…
  participant s1 as System
  participant x1 as GET /models
  a1->>u1: list models
  u1->>s1: list models
  s1->>x1: GET /models
  s1->>s1: checks mode
  s1->>s1: checks response status code
  s1->>s1: checks response
  s1-->>u1: result
  break value error
  s1-->>u1: value error
  end
  break rejected
  s1-->>u1: Model gateway returned an invalid respo…
  end
```

[model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)

#### Main Flow

1. User (not determined) starts "list models" on Anthropic messages protocol list models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
2. The system calls GET /models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
3. The system checks that the request does not break this rule: hardcover_mode_required. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system verifies response status code. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks that the request does not break this rule: Model gateway returned an invalid response. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "Model gateway returned an invalid response". [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496) | Model gateway returned an invalid response |  | [BR-OTH-261](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-3300](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-OTH-261](fn-rules--cap-d0941e68) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)



### UC-OTH-37: get page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-37 | not stated | User (not determined) | User (not determined) starts "get page" on Native github releases | inferred [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Native github releases
  participant s1 as System
  participant x1 as GET /repos/ owner / repository /releases
  a1->>u1: get page
  u1->>s1: get page
  s1->>x1: GET /repos/ owner / repository /releases
  s1->>s1: validates the request
  s1->>s1: checks response status code, response h…
  s1->>s1: checks response status code
  s1-->>u1: result
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: Original provider Source/configuration…
  end
  break rejected
  s1-->>u1: Original world credential changed
  end
  Note over s1: 20 more exceptions: see table
```

[providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Main Flow

1. User (not determined) starts "get page" on Native github releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
2. The system calls GET /repos/{owner}/{repository}/releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
3. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system verifies response status code, response headers. [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
6. The system checks that the request does not break this rule: github_provider_unavailable. [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
7. The system checks that the request does not break this rule: github_response_too_large. [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355) | Original provider Source/configuration changed |  | [BR-GEN-1376](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) | Original world credential changed |  | [BR-GEN-3659](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) | Original collection reservation changed |  | [BR-GEN-2357](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the system shows "Model gateway error ({upstream reason(exc)})". [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E12 | If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the request is rejected (provider rate limited). [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139) | provider rate limited |  | [BR-OTH-262](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386) | value error |  | [BR-OTH-137](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389) | value error |  | [BR-OTH-70](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415) | value error |  | [BR-OTH-230](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421) | value error |  | [BR-OTH-278](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452) | value error |  | [BR-OTH-295](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the request is rejected (value error). [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141) | value error |  | [BR-OTH-264](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the request is rejected (value error). [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146) | value error |  | [BR-OTH-112](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the system shows "asyncio reported process exit without a return code". [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E22 | If the condition is not met, the system shows "Original native credential changed". (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366) | Original native credential changed |  | [BR-GEN-1364](fn-rules--cap-gen) |
| E23 | If the condition is not met, the system shows "Original GitHub grant changed". (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) | Original GitHub grant changed |  | [BR-GEN-1356](fn-rules--cap-gen) |
| E24 | If the condition is not met, the request is rejected (model gateway unavailable). (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) | model gateway unavailable |  | [BR-OTH-305](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1356](fn-rules--cap-gen), [BR-GEN-1364](fn-rules--cap-gen), [BR-GEN-1376](fn-rules--cap-gen), [BR-GEN-2357](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3659](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-112](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-137](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-224](fn-rules--cap-d0941e68), [BR-OTH-230](fn-rules--cap-d0941e68), [BR-OTH-233](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-262](fn-rules--cap-d0941e68), [BR-OTH-264](fn-rules--cap-d0941e68), [BR-OTH-278](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-295](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-70](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)



### UC-OTH-41: collect world data

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-41 | not stated | User (not determined) | User (not determined) starts "collect world data" on Native world data | inferred [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |

> Note: +19 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
> Note: flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Native world data
  participant s1 as System
  participant x1 as GET https //api.open-meteo.com/v1/forec…
  a1->>u1: collect world data
  u1->>s1: collect world data
  s1->>s1: checks workspace id
  s1->>s1: checks workspace owner user id
  s1->>s1: checks collected at
  s1->>x1: GET https //api.open-meteo.com/v1/forec…
  s1-->>u1: result
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: collected_at must be timezone-aware
  end
  break rejected
  s1-->>u1: Original provider Source/configuration…
  end
  Note over s1: 21 more exceptions: see table
```

[providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Main Flow

1. User (not determined) starts "collect world data" on Native world data. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system checks that the request does not break this rule: collected_at must be timezone-aware. [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484)
5. The system calls GET https://api.open-meteo.com/v1/forecast. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system recalculates region, remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [providers/world_data.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L356-L356)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "collected_at must be timezone-aware". [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484) | collected_at must be timezone-aware |  | [BR-OTH-72](fn-rules--cap-d0941e68) |
| E4 | If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355) | Original provider Source/configuration changed |  | [BR-GEN-1376](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381) | Original world credential changed | Alpha Vantage daily equities  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-GEN-3659](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421) | Original collection reservation changed |  | [BR-GEN-2357](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E12 | If the condition is not met, the system shows "Model gateway error ({upstream reason(exc)})". [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the request is rejected (provider rate limited). [providers/world_data.py:184-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L184-L186) | provider rate limited |  | [BR-GEN-3298](fn-rules--cap-gen) |
| E15 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386) | value error |  | [BR-OTH-137](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389) | value error |  | [BR-OTH-70](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415) | value error |  | [BR-OTH-230](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421) | value error |  | [BR-OTH-278](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452) | value error |  | [BR-OTH-295](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:188-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L188-L189) | value error |  | [BR-OTH-260](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194) | value error |  | [BR-OTH-109](fn-rules--cap-d0941e68) |
| E22 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:200-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L200-L201) | value error |  | [BR-OTH-168](fn-rules--cap-d0941e68) |
| E23 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:379-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L379-L384) | value error |  | [BR-OTH-171](fn-rules--cap-d0941e68) |
| E24 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:386-391](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L386-L391) | value error |  | [BR-OTH-189](fn-rules--cap-d0941e68) |
| E25 | If the condition is not met, the request is rejected (value error). [providers/world_data.py:398-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L398-L404) | value error |  | [BR-OTH-198](fn-rules--cap-d0941e68) |

- Internal checks: BR-GEN-2012 [connectors/credentials.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L22-L23)

#### Business Rules

[BR-GEN-1356](fn-rules--cap-gen), [BR-GEN-1364](fn-rules--cap-gen), [BR-GEN-1376](fn-rules--cap-gen), [BR-GEN-2012](fn-rules--cap-gen), [BR-GEN-2357](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3099](fn-rules--cap-gen), [BR-GEN-3298](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3659](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-109](fn-rules--cap-d0941e68), [BR-OTH-124](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-137](fn-rules--cap-d0941e68), [BR-OTH-144](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-166](fn-rules--cap-d0941e68), [BR-OTH-168](fn-rules--cap-d0941e68), [BR-OTH-171](fn-rules--cap-d0941e68), [BR-OTH-175](fn-rules--cap-d0941e68), [BR-OTH-178](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-185](fn-rules--cap-d0941e68), [BR-OTH-189](fn-rules--cap-d0941e68), [BR-OTH-198](fn-rules--cap-d0941e68), [BR-OTH-201](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-224](fn-rules--cap-d0941e68), [BR-OTH-230](fn-rules--cap-d0941e68), [BR-OTH-233](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-260](fn-rules--cap-d0941e68), [BR-OTH-278](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-292](fn-rules--cap-d0941e68), [BR-OTH-295](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-328](fn-rules--cap-d0941e68), [BR-OTH-33](fn-rules--cap-d0941e68), [BR-OTH-34](fn-rules--cap-d0941e68), [BR-OTH-39](fn-rules--cap-d0941e68), [BR-OTH-47](fn-rules--cap-d0941e68), [BR-OTH-60](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-70](fn-rules--cap-d0941e68), [BR-OTH-72](fn-rules--cap-d0941e68), [BR-OTH-77](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-91](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Open Questions

- +19 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-47: build mal request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-47 | not stated | User (not determined) | User (not determined) starts "build mal request" on the screen | inferred [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /v2/ path
  a1->>s1: build mal request
  s1->>s1: checks year, season, ranking
  s1->>s1: checks
  s1->>s1: checks url, name
  s1->>x1: GET /v2/ path
  s1-->>a1: result
  break provider payload error
  s1-->>a1: provider payload error
  end
  break rejected
  s1-->>a1: Browser download limit exceeded
  end
  break rejected
  s1-->>a1: MAL ranking target is invalid
  end
  break rejected
  s1-->>a1: MAL anime season requires a season and…
  end
  Note over s1: 4 more exceptions: see table
```

[providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Main Flow

1. User (not determined) starts "build mal request" on the screen. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
2. The system checks that the request does not break this rule: MAL ranking target is invalid. [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
3. The system checks that the request does not break this rule: MAL anime season requires a season and year without a ranking type. [connectors/provider_options_media.py:378-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L378-L384)
4. The system verifies url, name. [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
5. The system calls GET /v2/{path}. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (provider payload error). [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84) | provider payload error |  | [BR-GEN-2333](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (provider payload error). [providers/crypto.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L85-L86) | provider payload error |  | [BR-GEN-2337](fn-rules--cap-gen) |
| E3 | If the condition is not met, the request is rejected (provider payload error). [providers/crypto.py:92-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L92-L100) | provider payload error |  | [BR-GEN-2299](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E5 | If the condition is not met, the request is rejected (provider payload error). [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116) | provider payload error |  | [BR-GEN-2874](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "MAL ranking target is invalid". (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376) | MAL ranking target is invalid |  | [BR-GEN-3953](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "MAL anime season requires a season and year without a ranking type". (only when `mode == "season" and provider == "mal_anime"`) [connectors/provider_options_media.py:378-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L378-L384) | MAL anime season requires a season and year without a ranking type |  | [BR-GEN-3833](fn-rules--cap-gen) |
| E8 | If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138) | provider payload error |  | [BR-OTH-46](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-2299](fn-rules--cap-gen), [BR-GEN-2333](fn-rules--cap-gen), [BR-GEN-2337](fn-rules--cap-gen), [BR-GEN-2874](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3833](fn-rules--cap-gen), [BR-GEN-3953](fn-rules--cap-gen), [BR-GEN-551](fn-rules--cap-gen), [BR-GEN-552](fn-rules--cap-gen), [BR-OTH-46](fn-rules--cap-d0941e68) [providers/crypto.py:92-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L92-L100) [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)



### UC-OTH-39: youtube fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-39 | not stated | User (not determined) | User (not determined) starts "youtube fetch" on Native keyed media | inferred [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Native keyed media
  participant s1 as System
  participant x1 as GET /youtube/v3/ endpoint
  a1->>u1: youtube fetch
  u1->>s1: youtube fetch
  s1->>x1: GET /youtube/v3/ endpoint
  s1-->>u1: result
```

[providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Main Flow

1. User (not determined) starts "youtube fetch" on Native keyed media. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
2. The system calls GET /youtube/v3/{endpoint}. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)



### UC-OTH-40: collect fhir observations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-40 | not stated | Visitor | Visitor starts "collect fhir observations" on Native local service | inferred [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |

> Note: +12 more in the rule catalogue [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
> Note: flow may be incomplete [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Native local service
  participant s1 as System
  participant x1 as GET base_path /Observation
  a1->>u1: collect fhir observations
  u1->>s1: collect fhir observations
  s1->>s1: checks patient id
  s1->>s1: checks floor, collected
  s1->>x1: GET base_path /Observation
  s1->>s1: checks current
  s1-->>u1: result
  break local service error
  s1-->>u1: local service error
  end
  break rejected
  s1-->>u1: Model request denied by privacy policy
  end
  break rejected
  s1-->>u1: Model capacity is unavailable
  end
  break rejected
  s1-->>u1: Model gateway network policy denied the…
  end
  Note over s1: 21 more exceptions: see table
```

[providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Main Flow

1. Visitor starts "collect fhir observations" on Native local service. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
2. The system checks that the request does not break this rule: patient_id_invalid. [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
3. The system recalculates floor. [providers/local_services.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L370-L370)
4. The system checks that the request does not break this rule: collection_time_invalid. [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
5. The system calls GET {base_path}/Observation. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
6. The system checks that the request does not break this rule: pagination_loop. [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
7. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
8. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366) | local service error |  | [BR-OTH-204](fn-rules--cap-d0941e68) |
| E2 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:62-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L62-L70) | local service error |  | [BR-OTH-276](fn-rules--cap-d0941e68) |
| E3 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372) | local service error |  | [BR-OTH-92](fn-rules--cap-d0941e68) |
| E4 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387) | local service error |  | [BR-OTH-79](fn-rules--cap-d0941e68) |
| E5 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L180) | local service error |  | [BR-OTH-50](fn-rules--cap-d0941e68) |
| E6 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L78-L79) | local service error |  | [BR-OTH-54](fn-rules--cap-d0941e68) |
| E7 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L81-L82) | local service error |  | [BR-OTH-74](fn-rules--cap-d0941e68) |
| E8 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L84-L85) | local service error |  | [BR-OTH-243](fn-rules--cap-d0941e68) |
| E9 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L107-L108) | local service error |  | [BR-OTH-153](fn-rules--cap-d0941e68) |
| E10 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:116-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L116-L119) | local service error |  | [BR-OTH-71](fn-rules--cap-d0941e68) |
| E11 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:120-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L120-L127) | local service error |  | [BR-OTH-55](fn-rules--cap-d0941e68) |
| E12 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:128-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L128-L129) | local service error |  | [BR-OTH-147](fn-rules--cap-d0941e68) |
| E13 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the system shows "Model gateway error ({upstream reason(exc)})". [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141) | local service error |  | [BR-OTH-51](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:142-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L142-L143) | local service error |  | [BR-OTH-266](fn-rules--cap-d0941e68) |
| E22 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L144-L145) | local service error |  | [BR-OTH-263](fn-rules--cap-d0941e68) |
| E23 | If the condition is not met, the system shows "http_{response.status_code}". [providers/local_services.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L146-L147) | http_{response.status_code} |  | [BR-OTH-265](fn-rules--cap-d0941e68) |
| E24 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L149-L150) | local service error |  | [BR-OTH-57](fn-rules--cap-d0941e68) |
| E25 | If the condition is not met, the request is rejected (local service error). [providers/local_services.py:151-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L151-L152) | local service error |  | [BR-OTH-258](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-110](fn-rules--cap-d0941e68), [BR-OTH-123](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-147](fn-rules--cap-d0941e68), [BR-OTH-153](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-162](fn-rules--cap-d0941e68), [BR-OTH-17](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-180](fn-rules--cap-d0941e68), [BR-OTH-194](fn-rules--cap-d0941e68), [BR-OTH-204](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-235](fn-rules--cap-d0941e68), [BR-OTH-243](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-254](fn-rules--cap-d0941e68), [BR-OTH-258](fn-rules--cap-d0941e68), [BR-OTH-263](fn-rules--cap-d0941e68), [BR-OTH-265](fn-rules--cap-d0941e68), [BR-OTH-266](fn-rules--cap-d0941e68), [BR-OTH-27](fn-rules--cap-d0941e68), [BR-OTH-276](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-50](fn-rules--cap-d0941e68), [BR-OTH-51](fn-rules--cap-d0941e68), [BR-OTH-52](fn-rules--cap-d0941e68), [BR-OTH-54](fn-rules--cap-d0941e68), [BR-OTH-55](fn-rules--cap-d0941e68), [BR-OTH-57](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-71](fn-rules--cap-d0941e68), [BR-OTH-73](fn-rules--cap-d0941e68), [BR-OTH-74](fn-rules--cap-d0941e68), [BR-OTH-79](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-92](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101)

#### Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Open Questions

- +12 more in the rule catalogue [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- flow may be incomplete [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)


> Coverage: the analysed code path for this use case is incomplete.


## Screens

| Screen | Route |
|---|---|
| Action row  | — |
| Anthropic messages protocol list models  | — |
| Conversation agent activity  | — |
| Gadget editor  | — |
| Global settings content [global/page.tsx:53-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L53-L140) | — |
| Trip images handler run  | — |
| Expand drive scope  | — |
| Fetch static target permit  | — |
| Native github releases  | — |
| Native google  | — |
| Native keyed media  | — |
| Native local service  | — |
| Native world data  | — |
| Run coingecko  | — |
| Run telegram  | — |
| Assistant theme banner [chat/assistant-theme-banner.tsx:78-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L78-L95) | — |
| Consume with resume  | — |
| Local weather route  | — |
| Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95) | — |
| Rest test  | — |
| Revoke github grant  | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |
| Wake packaged collection  | — |

### Upload

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Upload</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Upload a document</div><div style="font-weight:700;margin:4px 0">Upload progress</div><div style="font-size:12px;opacity:.7">Up to 25 MiB. Supported text formats: TXT, Markdown, JSON, CSV, PDF, DOCX.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">file</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Import type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Source</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">File</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Upload</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Remove attachment: {name}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Let it read</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep private</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Re-attach as shared</span></div></div></div>

[ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) [chat/chat-attachments.tsx:429-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-attachments.tsx#L429-L441)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| file | text | — | — |
| Import type | select | — | — |
| Source | select | — | — |
| File | text | — | — |
| Upload | button (primary) | — | UC-OTH-30 |
| Remove attachment: {name} | button | — | — |
| Let it read | button | — | — |
| Keep private | button | — | — |
| Re-attach as shared | button | `!disabled` | — |

### Action row

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Action row</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Runs of {name}</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open in Chat</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Approve</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Deny</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Back</span></div></div></div>

[automations/run-detail.tsx:47-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/run-detail.tsx#L47-L49) [automations/run-detail.tsx:127-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/run-detail.tsx#L127-L129)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Open in Chat | button | — | — |
| Approve | button | `decide.isPending \|\| expired \|\| !spec` | — |
| Deny | button | — | — |
| Refresh | button | — | — |
| Back | button | — | — |

### Gadget editor

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Gadget editor</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Map mode</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Change template</span></div></div></div>

[dashboard/gadget-editor.tsx:353-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L353-L357) [dashboard/gadget-editor.tsx:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L584-L584)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Name | text | — | — |
| Map mode | select | — | — |
| Cancel | button | `save.isPending` | — |
| Change template | button | — | — |

### Global settings content

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Global settings content</span></div><div style="padding:12px"><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open workspace</span></div></div></div>

[global/page.tsx:53-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L53-L140) [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retry | button | — | — |
| Open workspace | button | — | — |

## Data

```mermaid
erDiagram
  e1["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e2["ConnectorAdmissionSlot"] {
    int slot_id
    UUID occupied_request_id
    UUID workspace_id
    UUID admission_token
    str lease_kind
    UUID source_owner_id
    datetime expires_at
  }
  e3["ConnectorWorkspaceDispatch"] {
    UUID workspace_id
    datetime last_considered_at
    datetime last_dispatched_at
  }
  e4["MaintenanceSummary"] {
    int id
    datetime completed_at
    int agent_traces_redacted
    int temporary_data_deleted
    datetime next_eligible_at
  }
  e5["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e5 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [connectors/models.py:861-908](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L861-L908)

## Rules

The business rules of this feature are listed in [Business Rules: Personal Knowledge and Data Collection](fn-rules--cap-d0941e68): 305 validation, 17 state, 8 calculation, 1 integrity [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190) [providers/google_api.py:1243-1243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1243-L1243).

## Traceability

| Use case | Code |
|---|---|
| UC-OTH-12 | — [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |
| UC-OTH-13 | — [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |
| UC-OTH-27 | `run_realtime_wakeup_listener` [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |
| UC-OTH-14 | — [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |
| UC-OTH-10 | `agent_read_status` [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |
| UC-OTH-21 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| UC-OTH-11 | `changes` [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |
| UC-OTH-19 | `index_status` [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |
| UC-OTH-22 | `list_timeline` [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |
| UC-OTH-02 | `GET` [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| UC-OTH-18 | `get_github_webhook_status` [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |
| UC-OTH-03 | `MetricsMiddleware._scrape` [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |
| UC-OTH-29 | `search_coingecko_coins` [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| UC-OTH-24 | `reset_github_sync` [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| UC-OTH-23 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| UC-OTH-16 | `dispatch_due_collections` [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| UC-OTH-28 | `run_retention_maintenance` [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| UC-OTH-20 | — [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |
| UC-OTH-25 | `revoke_github_grant` [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| UC-OTH-17 | `getLocalWeather` [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |
| UC-OTH-07 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| UC-OTH-15 | `decideAction` [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-OTH-09 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| UC-OTH-04 | `OpenAICompatProtocol.create` [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |
| UC-OTH-06 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| UC-OTH-08 | `_post_wake` [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |
| UC-OTH-05 | `PickPhone.choose` [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |
| UC-OTH-01 | `AssistantThemeBanner.keep` [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |
| UC-OTH-26 | `run` [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |
| UC-OTH-30 | `useUploadController.upload` [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |
| UC-OTH-34 | — [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |
| UC-OTH-35 | — [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |
| UC-OTH-32 | — [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |
| UC-OTH-33 | — [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) [dashboard/api.ts:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L541-L541) |
| UC-OTH-43 | — [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |
| UC-OTH-44 | — [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |
| UC-OTH-38 | — [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) |
| UC-OTH-42 | — [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |
| UC-OTH-45 | — [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |
| UC-OTH-36 | — [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |
| UC-OTH-46 | — [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |
| UC-OTH-31 | — [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |
| UC-OTH-37 | — [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |
| UC-OTH-41 | — [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |
| UC-OTH-47 | — [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |
| UC-OTH-39 | — [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |
| UC-OTH-40 | — [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |
