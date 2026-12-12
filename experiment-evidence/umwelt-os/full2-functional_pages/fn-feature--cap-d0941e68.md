# Personal knowledge ingestion, search and timeline

## What It Is For

News documents are received as they become ready for use. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) Search index builds are handled as separate requests, which keeps the searchable store current without blocking other work. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) Changes to the workspace are published as they happen, so connected screens can show new material without a manual refresh. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) Chat responses are handled the same way as they are produced. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) External clients can also read timeline events drawn from that retained knowledge, which gives a chronological view of what was collected and when. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) Clients that need to track updates can request a list of recent knowledge changes. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) For example, requests that ask for a set number of results must fall within a range of 1 to 100. Search text is also capped at a maximum length of 1024 characters. [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190) External clients see only their own login sessions. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) System health metrics are released only to clients that present the correct bearer token, and all other requests are refused as unauthorized. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-OTH-12 | Consume chat response messages | command | Message producer [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |
| UC-OTH-13 | news.document.ready | command | Message producer [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |
| UC-OTH-27 | Deliver workspace realtime messages | command | Message producer [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |
| UC-OTH-14 | Process search index build requests | command | Message producer [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |
| UC-OTH-10 | GET /agent-reads/{job_id}/status | command | External client [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |
| UC-OTH-21 | List login sessions for an external client | command | External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| UC-OTH-11 | GET /api/v1/knowledge/changes | command | External client [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |
| UC-OTH-19 | Read Search Index for External Client | command | External client [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |
| UC-OTH-22 | Retrieve timeline events for an external client | command | External client [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |
| UC-OTH-02 | Serve generated UI frame to external client | command | External client [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| UC-OTH-18 | Check GitHub webhook receiver readiness | command | External client [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |
| UC-OTH-03 | Serve metrics to bearer-token-authorized clients | command | External client [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |
| UC-OTH-29 | [Search CoinGecko coins through a scheduled source workflow](fn-uc--UC-OTH-29) | command | External client [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| UC-OTH-24 | POST /github/oauth/callback/{source_id}/github/sync/reset | command | External client [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| UC-OTH-23 | [Receive and validate GitHub webhook deliveries](fn-uc--UC-OTH-23) | command | External client [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| UC-OTH-16 | [Dispatch scheduled connector collection requests](fn-uc--UC-OTH-16) | command | Timer [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| UC-OTH-28 | [Refresh hourly maintenance summary](fn-uc--UC-OTH-28) | command | Timer [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| UC-OTH-20 | Dispatch scheduled knowledge collection runs | command | Timer [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |
| UC-OTH-25 | Revoke GitHub grant | command | Any authenticated user [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| UC-OTH-17 | Show local weather | command | Any authenticated user [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |
| UC-OTH-07 | [drive snapshot phase](fn-uc--UC-OTH-07) | command | Any authenticated user [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| UC-OTH-15 | Decide action from action row | command | Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-OTH-09 | [Send a Telegram API request](fn-uc--UC-OTH-09) | command | Any authenticated user [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| UC-OTH-04 | Create a knowledge record | command | Any authenticated user [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |
| UC-OTH-06 | Handle browser control callback | command | Any authenticated user [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| UC-OTH-08 | Wake packaged collection | command | Any authenticated user [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |
| UC-OTH-05 | Choose a phone pick option | command | Any authenticated user [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |
| UC-OTH-01 | Keep the Assistant theme banner choice | command | Any authenticated user [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |
| UC-OTH-26 | Test connection | command | Any authenticated user [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |
| UC-OTH-30 | Upload documents | command | Any authenticated user [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |
| UC-OTH-34 | Retry | query | Any authenticated user [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |
| UC-OTH-35 | lookup | query | Any authenticated user [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |
| UC-OTH-32 | get conversation approvals | query | Any authenticated user [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |
| UC-OTH-33 | get metric catalog | query | Any authenticated user [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) |
| UC-OTH-43 | open event stream | query | Any authenticated user [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |
| UC-OTH-44 | build google books request | query | Any authenticated user [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |
| UC-OTH-38 | drive fetch changes page | query | Any authenticated user [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |
| UC-OTH-42 | tmdb url | query | Any authenticated user [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |
| UC-OTH-45 | usgs request | query | Any authenticated user [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |
| UC-OTH-36 | expand folder children | query | Any authenticated user [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |
| UC-OTH-46 | test keyed transport pins and does not log key | query | Any authenticated user [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |
| UC-OTH-31 | list models | query | Any authenticated user [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |
| UC-OTH-37 | get page | query | Any authenticated user [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |
| UC-OTH-41 | collect world data | query | Any authenticated user [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |
| UC-OTH-47 | build mal request | query | Any authenticated user [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |
| UC-OTH-39 | youtube fetch | query | Any authenticated user [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |
| UC-OTH-40 | collect fhir observations | query | Any authenticated user [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |

### UC-OTH-12: Consume chat response messages

#### Summary

- Id: UC-OTH-12 [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Goal: Allow the message producer to receive and process each chat response message as it is published. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Actors: Message producer [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Trigger: chat:response:&lt;response_id&gt; [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Confidence: confirmed [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)

#### Main Flow

1. The message producer consumes a chat response message identified by its response ID. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-13: news.document.ready

#### Summary

- Id: UC-OTH-13 [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Goal: The system receives a message on news.document.ready. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Actors: Message producer [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Trigger: news.document.ready [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Confidence: confirmed [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

#### Main Flow

1. The system receives a message on news.document.ready. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-27: Deliver workspace realtime messages

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-27 [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Goal: Deliver realtime messages to workspace consumers as the message producer emits them. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Actors: Message producer [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Trigger: realtime:workspace:* [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Confidence: inferred [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)

#### Main Flow

1. The message producer sends a workspace-scoped realtime message to the consumer. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-14: Process search index build requests

#### Summary

- Id: UC-OTH-14 [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Goal: The system receives a message on arq:search-build. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Actors: Message producer [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Trigger: arq:search-build [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Confidence: confirmed [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)

#### Main Flow

1. The message producer sends a search index build request, which the consumer receives and processes. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-10: GET /agent-reads/{job_id}/status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-10 [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Goal: The system checks a condition that the request must meet. [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Actors: External client [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Trigger: GET /agent-reads/{job_id}/status [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Confidence: inferred [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)

#### Main Flow

1. External client calls GET /agent-reads/{job_id}/status. [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
2. The system validates the request. [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
3. The system checks a condition that the request must meet. [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Business Rules

- BR-GEN-292: Agent cancel job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)



### UC-OTH-21: List login sessions for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-21 [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Goal: An external client retrieves its current login sessions from Umwelt-OS. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Actors: External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Trigger: GET /api/v1/auth/sessions [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Confidence: inferred [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

#### Preconditions

- Requires account. [auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210)

#### Main Flow

1. The external client requests a list of its login sessions. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
2. The system checks that the Terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-AUT-188: For the listed operations and the Live Map credential put, no calculation is defined. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: For the listed operations, the calculation applies when the state is complete or completed, and the onboarding step is saved with the current UTC time. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-150: For the listed operations, the calculation applies when the state is active. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: For the listed operations, no calculation is defined. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)



### UC-OTH-11: GET /api/v1/knowledge/changes

#### Summary

- Id: UC-OTH-11 [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Goal: External client calls GET /api/v1/knowledge/changes. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Actors: External client [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Trigger: GET /api/v1/knowledge/changes [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Confidence: confirmed [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)

#### Preconditions

- Requires workspace read. [temporal/routes.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L168-L168)

#### Main Flow

1. External client calls GET /api/v1/knowledge/changes. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)

#### Business Rules

- BR-OTH-01: must pass its query ge 1 le 100 check [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190)
- BR-OTH-02: must pass its query max length 1024 check [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-19: Read Search Index for External Client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-19 [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Goal: An external client reads the retained knowledge search index for a workspace after its identity, ownership, and request details are validated. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Actors: External client [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Trigger: GET /api/v1/search/index [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Confidence: inferred [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)

#### Preconditions

- Requires workspace observer read. [search/routes.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L202-L202)

#### Main Flow

1. An external client requests the search index. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
2. The system checks that the workspace identifier is valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system checks that the request is well formed. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system checks the mapping for the requested search. [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
6. The system reads the search index items. [search/public.py:1326-1328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1326-L1328)

#### Alternative and Exception Flows

- If the workspace identifier is not valid, the request stops with the message "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace identifier or a revision value is not valid, the request stops with the message "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor identifier is not a positive number, the request stops with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace identifier or membership role is not valid, the request stops with the message "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive number, the request stops with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the actor identifier is not a positive number, the request stops with the message "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If only one of the source identity and source generation is supplied, the request stops with the message "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source identifier or source generation is not valid, the request stops with the message "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the scope is not an explicit &lt;label&gt; scope, the request stops with the message "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If an administrator tries to change a locked workspace, the request stops with the message "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)



### UC-OTH-22: Retrieve timeline events for an external client

#### Summary

- Id: UC-OTH-22 [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Goal: Give an external client read access to timeline events from retained knowledge. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Actors: External client [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Trigger: GET /api/v1/timeline [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Confidence: confirmed [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L98-L98)

#### Main Flow

1. The external client requests the timeline. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
2. The system checks that the requested precision matches the required format. [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Business Rules

- BR-OTH-28: Precision must match the required format [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)



### UC-OTH-02: Serve generated UI frame to external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-02 [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Goal: Give an external client the generated UI frame after the milestone and public origin inputs are validated. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Actors: External client [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Trigger: GET /genui-frame [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Confidence: inferred [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)

#### Main Flow

1. An external client requests the generated UI frame. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
2. The request is checked so that the milestone is at most 500 characters long. [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system checks whether the value is missing or is not a valid http or https address, and if so, yields no origin. [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12)
4. The system checks that the protocol and host are valid http or https values before using them to build the public origin. [core/public-origin.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L39-L39)

#### Business Rules

- BR-GOA-28: New milestone must be at most 500 characters long [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
- BR-OTH-45: Rejected when the value is empty [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12) [core/guarded-navigation.tsx:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/guarded-navigation.tsx#L213-L213)
- BR-OTH-49: Rejected when the protocol is neither http nor https, or the host is missing, or the host does not match the allowed host pattern [core/public-origin.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L39-L39)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)



### UC-OTH-18: Check GitHub webhook receiver readiness

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-18 [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Goal: The system checks a condition that the request must meet. [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Actors: External client [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Trigger: GET /github/webhook-status [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Confidence: inferred [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)

#### Main Flow

1. External client calls GET /github/webhook-status. [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
2. The request input must match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the webhook capacity record is available. [_routes/delivery.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L123-L124)
4. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
5. The system checks whether the workspace has changed before returning the response body. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)



### UC-OTH-03: Serve metrics to bearer-token-authorized clients

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-03 [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Goal: The metrics endpoint returns its data only to external clients that present the correct bearer token and rejects all others as unauthorized. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Actors: External client [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Trigger: GET /metrics [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Confidence: inferred [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)

#### Main Flow

1. The external client sends a request to the metrics endpoint. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
2. The system checks whether the request carries a bearer token that matches the configured metrics access token. [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "unauthorized". [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Business Rules

- BR-OTH-63: Rejected with "unauthorized" when the bearer token is missing or does not match [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)



### UC-OTH-24: POST /github/oauth/callback/{source_id}/github/sync/reset

#### Summary

- Id: UC-OTH-24 [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Goal: The system validates the request. [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Actors: External client [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Trigger: POST /github/oauth/callback/{source_id}/github/sync/reset [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Confidence: confirmed [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)

#### Main Flow

1. External client calls POST /github/oauth/callback/{source_id}/github/sync/reset. [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
2. The system checks that the expected source generation and expected connector revision are each at least 1, and that the expected scope digest has the required format. [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
3. The system checks the reset request. [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104) [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105)

#### Alternative and Exception Flows

- If Reset sync expected scope sha 256 is invalid, the system shows "GitHub scope review is invalid". [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105) [service/github_binding.py:912-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L912-L913)

#### Business Rules

- BR-OTH-05: Reset sync expected connector revision must be at least 1 [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104)
- BR-OTH-06: GitHub scope review is invalid [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105) [service/github_binding.py:912-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L912-L913)
- BR-OTH-07: Reset sync expected source generation must be at least 1 [_routes/common.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L103-L103)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)



### UC-OTH-20: Dispatch scheduled knowledge collection runs

#### Summary

- Id: UC-OTH-20 [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Goal: Collect scheduled personal knowledge from external sources on a fixed daily timer so the retained knowledge stays current. [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Actors: Timer [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Trigger: 17 3 * * * [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Confidence: confirmed [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)

#### Main Flow

1. The Timer starts the job on the schedule 17 3 * * *. [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-25: Revoke GitHub grant

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-25 [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Goal: Let any authenticated user revoke the GitHub grant so that the connection is removed and access is confirmed as withdrawn. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Actors: Any authenticated user [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Trigger: Any authenticated user starts "Revoke GitHub grant" on Revoke github grant [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Confidence: inferred [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Main Flow

1. Any authenticated user starts "revoke github grant" on Revoke github grant. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
2. The system sends a grant revocation request to GitHub. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
3. The system checks that the request does not break this rule: GitHub grant revocation was not confirmed. [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "GitHub grant revocation was not confirmed". [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Postconditions

- The system sends a grant revocation request to GitHub. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Business Rules

- BR-GEN-2702: Rejected with "GitHub grant revocation was not confirmed" when the response status code is not 204 [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Screens

- Revoke github grant [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)



### UC-OTH-17: Show local weather

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-17 [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Goal: test missing extras are none changes to granted, hidden. [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Actors: Any authenticated user [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Trigger: Any authenticated user chooses "Show local weather" on Local weather route [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Confidence: inferred [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

> Note: flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:732-732](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L732-L732)

#### Main Flow

1. Any authenticated user chooses Show local weather on the Local weather screen. [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response is valid for use. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calculates the coordinates, key, and unit to use for the weather request. [dashboard/local_weather.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L192-L192) [dashboard/weather-model.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/weather-model.ts#L58-L58)
6. The system moves the test missing extras are none entity to the granted, hidden state. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (local weather unavailable). [dashboard/local_weather.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L63-L64)
- If the condition is not met, the request is rejected (local weather unavailable). [dashboard/local_weather.py:126-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L126-L127)

#### Postconditions

- The system moves the test missing extras are none entity to the granted, hidden state. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Business Rules

- BR-OTH-12: Lat has a value limit [dashboard/routes.py:734-734](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L734-L734)
- BR-OTH-13: Locale must match the required format [dashboard/routes.py:736-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L736-L736)
- BR-OTH-136: Rejected when the current value is not an object (code local_weather_unavailable) [dashboard/local_weather.py:126-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L126-L127)
- BR-OTH-16: Lon has a value limit [dashboard/routes.py:735-735](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L735-L735)
- BR-OTH-190: Rejected when the response is a redirect, returns a status code of 400 or above, or its content exceeds the maximum byte limit, with the status state applied (code local_weather_unavailable) [dashboard/local_weather.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L63-L64)
- BR-OTH-235: test missing extras are none can change from any state to granted. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44)
- BR-OTH-236: test missing extras are none can change from any state to hidden. [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)
- BR-OTH-243: Retrieving local weather is covered by this rule, but no calculation condition is defined. [dashboard/local-weather.tsx:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L22-L22)
- BR-OTH-244: When local weather is requested, a calculation derives the weather result returned. [dashboard/local_weather.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L192-L192)
- BR-OTH-249: Local weather is retrieved as part of this calculation. [dashboard/weather-model.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/weather-model.ts#L58-L58)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Local weather route [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Open Questions

- flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-15: Decide action from action row

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-15 [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Goal: The system checks a condition that the request must meet. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Actors: Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Trigger: Any authenticated user starts "Decide action from action row" on Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Confidence: inferred [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:625-625](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L625-L625) [automations/routes.py:626-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L626-L626)

#### Main Flow

1. Any authenticated user starts the decide action from the action row. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OTH-24: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-OTH-25: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)



### UC-OTH-04: Create a knowledge record

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-04 [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Goal: An authenticated user creates a new knowledge record in Umwelt-OS, and the system prepares it for search by calling external embedding and reranking services. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Actors: Any authenticated user [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Trigger: Any authenticated user starts "Create a knowledge record" on the screen [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Confidence: inferred [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Main Flow

1. Any authenticated user starts the create action. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
2. The system calls the external embedding and reranking services to process the new record. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Postconditions

- The system calls the external embedding and reranking services to process the new record. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)



### UC-OTH-06: Handle browser control callback

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-06 [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Goal: An authenticated user starts a browser control callback that the system checks and reports back to an external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Actors: Any authenticated user [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Trigger: Any authenticated user starts "Handle browser control callback" on Fetch static target permit [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Confidence: inferred [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Main Flow

1. An authenticated user starts the browser control callback. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
2. The system checks the incoming request. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
3. The system reports the job event to the external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Postconditions

- The system reports the job event to the external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Business Rules

- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)

#### Screens

- Fetch static target permit [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)



### UC-OTH-08: Wake packaged collection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-08 [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Goal: The system calls POST /webhook/{webhook_path}. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Actors: Any authenticated user [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Trigger: Any authenticated user starts "Wake packaged collection" on Wake packaged collection [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Confidence: inferred [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Main Flow

1. An authenticated user starts the wake of the packaged collection. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
2. The system sends a webhook request to the configured webhook address to wake the packaged collection. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Postconditions

- The system sends a webhook request to the configured webhook address to wake the packaged collection. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Screens

- Wake packaged collection [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)



### UC-OTH-05: Choose a phone pick option

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-05 [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Goal: An authenticated user selects an offered option on the Pick phone screen so the pick session moves from scanned to picked. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Actors: Any authenticated user [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Trigger: Any authenticated user starts "Choose a phone pick option" on Pick phone [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Confidence: inferred [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Preconditions

- PickSession state is one of: scanned. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Main Flow

1. Any authenticated user starts the choose action on the Pick phone screen. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure and, if so, surfaces the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The pick session moves from the scanned state to the picked state. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L100-L101)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)

#### Postconditions

- The pick session moves from the scanned state to the picked state. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Business Rules

- BR-GEN-2059: The condition of this rule could not be worded in business terms. [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2369: Rejected when the session identifier does not match the required pattern [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2671: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-OTH-140: The condition of this rule could not be worded in business terms. [pick/public.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L100-L101)
- BR-OTH-237: PickSession can change from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)



### UC-OTH-01: Keep the Assistant theme banner choice

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-01 [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Goal: Let an authenticated user keep their Assistant theme banner choice after the system verifies the workspace state, the request, and the session identity. [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Actors: Any authenticated user [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Trigger: Any authenticated user chooses "Keep" on Assistant theme banner [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Confidence: inferred [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Preconditions

- Requires account write. [settings/routes.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L86-L86)
- The action is enabled only when: !(saving \|\| !confirmedPreferences). [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Main Flow

1. Any authenticated user chooses Keep on the Assistant theme banner. [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request by rejecting control characters or names over 80 characters, requiring a valid IANA timezone, and requiring a session digest. [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-143: Reject control characters or names over 80 characters [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-637: Time zone must be at least 1 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OWN-07: Your name (optional) must be at most 200 characters long [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Assistant theme banner [chat/assistant-theme-banner.tsx:78-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L78-L95)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)



### UC-OTH-26: Test connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-26 [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Goal: An authenticated user checks whether a connector's REST sample request succeeds and sees the result. [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Actors: Any authenticated user [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Trigger: Any authenticated user chooses "Test connection" on Rest test [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Confidence: inferred [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)

#### Main Flow

1. Any authenticated user chooses Test connection on the REST test screen. [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
2. The system sends a sample request to the REST sample endpoint of the selected connector. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a sample request to the REST sample endpoint of the selected connector. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Rest test [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)



### UC-OTH-30: Upload documents

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-30 [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Goal: Any authenticated user uploads a document into the workspace and receives confirmation that the upload run has started. [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Actors: Any authenticated user [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Trigger: Any authenticated user chooses "Upload" on Upload [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Confidence: inferred [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)

#### Main Flow

1. Any authenticated user chooses Upload on the Upload screen. [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
2. The system submits the chosen file to the document intake service, using the finance import path when finance mode is selected and the standard upload path otherwise. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success before it accepts the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the request fails, the system shows "Upload failed.". [ingestion/upload.tsx:182-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L182-L182)

#### Postconditions

- The system submits the chosen file to the document intake service, using the finance import path when finance mode is selected and the standard upload path otherwise. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)



### UC-OTH-34: Retry

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-34 [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Goal: not stated [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Actors: Any authenticated user [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Trigger: Any authenticated user chooses "Retry" on Global settings content [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Confidence: inferred [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)

#### Preconditions

- Requires owner. [system/routes.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L35-L35) [connectors/routes.py:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L85-L85)

#### Main Flow

1. Any authenticated user opens Global settings content and chooses "Retry". [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
2. The system checks that the request does not break this rule: globalSettings.accessDenied. [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)
3. The system checks that the request does not break this rule: Workspace context is unavailable. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
4. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
5. The system calls GET /api/v1/operator/live-map/terms-review. [global/page.tsx:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L72-L72)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "globalSettings.accessDenied". [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)
- If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the request fails, the system shows "Could not load global settings. Reload and try again.". [global/page.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L87-L87)

#### Business Rules

- BR-OTH-213: Rejected with "globalSettings.accessDenied" when the session is not an instance administrator [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80) [global/page.tsx:146-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L146-L151)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-124: Rejected with "Workspace context is unavailable" [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Global settings content [global/page.tsx:53-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L53-L140)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)



### UC-OTH-35: lookup

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-35 [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Goal: not stated [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Actors: Any authenticated user [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Trigger: Any authenticated user starts "lookup" on Trip images handler run [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Confidence: inferred [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)

#### Main Flow

1. Any authenticated user starts "lookup" on Trip images handler run. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
2. The system calls GET https://en.wikipedia.org/api/rest_v1/page/summary/. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163)
3. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
4. The system checks that the request does not break this rule: host_denied. [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
5. The system checks that the request does not break this rule: not_commons. [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
6. The system calls GET https://commons.wikimedia.org/w/api.php. [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
7. The system checks that the request does not break this rule: license_rejected. [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the condition is not met, the request is rejected (media error). [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- If the condition is not met, the request is rejected (media error). [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- If the condition is not met, the request is rejected (media error). [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- If the condition is not met, the request is rejected (media error). [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- If the condition is not met, the request is rejected (media error). [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
- If the condition is not met, the request is rejected (media error). [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)
- If the condition is not met, the request is rejected (media error). [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- If the condition is not met, the request is rejected (media error). [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)

#### Business Rules

- BR-GEN-1257: Rejected when the declared value consists only of digits and exceeds the limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the body is greater than the limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2353: Rejected when the upstream response is unsuccessful or the response type is not acceptable (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OTH-114: Rejected when the url is longer than 2048 characters, or is not https, or has an empty host, an IP literal host, a localhost, .local, .internal or single-label host, or contains userinfo, a port, a fragment or control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- BR-OTH-150: The condition of this rule could not be worded in business terms. (code license_rejected) [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)
- BR-OTH-157: Rejected when no secret is provided (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- BR-OTH-176: The condition of this rule could not be worded in business terms. (code not_commons) [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
- BR-OTH-178: The condition of this rule could not be worded in business terms. (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)

#### Screens

- Trip images handler run [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)



### UC-OTH-32: get conversation approvals

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-32 [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Goal: not stated [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Actors: Any authenticated user [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Trigger: Any authenticated user starts "get conversation approvals" on Conversation agent activity [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Confidence: inferred [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)

#### Main Flow

1. Any authenticated user starts "get conversation approvals" on Conversation agent activity. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Conversation agent activity [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)



### UC-OTH-33: get metric catalog

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-33 [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Goal: not stated [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Actors: Any authenticated user [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Trigger: Any authenticated user starts "get metric catalog" on Gadget editor [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Confidence: inferred [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L618-L618)

#### Main Flow

1. Any authenticated user starts "get metric catalog" on Gadget editor. [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calls GET /api/v1/gadget-templates. [dashboard/api.ts:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L541-L541)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Gadget editor [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)



### UC-OTH-43: open event stream

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-43 [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Goal: not stated [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Actors: Any authenticated user [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Trigger: Any authenticated user starts "open event stream" on Consume with resume [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Confidence: inferred [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)

#### Main Flow

1. Any authenticated user starts "open event stream" on Consume with resume. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
2. The system calls GET /api/v1/responses/{responseId}/events. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
3. The system checks a condition that the request must meet. [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)
4. The system checks a condition that the request must meet. [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (error). [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)
- If the condition is not met, the request is rejected (error). [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)

#### Business Rules

- BR-OTH-43: Rejected when a reader is present [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)
- BR-OTH-44: Rejected when the response indicates success [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)

#### Screens

- Consume with resume [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)



### UC-OTH-44: build google books request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-44 [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Goal: not stated [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Actors: Any authenticated user [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Trigger: Any authenticated user starts "build google books request" on the screen [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Confidence: inferred [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Main Flow

1. Any authenticated user starts "build google books request" on the screen. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
2. The system checks that the request does not break this rule: Google Books requires a query or subject. [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
3. The system checks a condition that the request must meet. [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
4. The system checks a condition that the request must meet. [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
5. The system calls GET /books/v1/volumes. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Google Books requires a query or subject". [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- If the condition is not met, the request is rejected (provider payload error). [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- If the condition is not met, the request is rejected (provider payload error). [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Business Rules

- BR-GEN-2007: Rejected when the API key is missing, longer than 256 characters, contains non-printable characters, or has leading or trailing spaces (code coingecko_key_invalid) [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- BR-GEN-229: Google Books query or subject is invalid [connectors/provider_options_media.py:394-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L394-L401)
- BR-GEN-2361: Rejected when the secret is missing, exceeds the maximum key length, contains non-printable characters, or has leading or trailing whitespace [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- BR-GEN-2620: Rejected with "Google Books requires a query or subject" when both the query and the subject are None, in the None state [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- BR-GEN-551: REST credential is invalid [providers/keyed.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L112-L112) [connectors/credentials.py:181-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L181-L184)
- BR-GEN-552: Secret is required [providers/keyed.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L111-L111)
- BR-OTH-46: Rejected when the request URL does not include the placeholder for the given name (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)



### UC-OTH-38: drive fetch changes page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-38 [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Goal: not stated [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Actors: Any authenticated user [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Trigger: Any authenticated user starts "drive fetch changes page" on Native google [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Confidence: inferred [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

> Note: +15 more in the rule catalogue [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
> Note: flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Main Flow

1. Any authenticated user starts "drive fetch changes page" on Native google. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
2. The system calls GET /changes. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337)
3. The system checks a condition that the request must meet. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
4. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system checks a condition that the request must meet. [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
7. The system checks that the request does not break this rule: drive_next_token_invalid. [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
8. The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "asyncio reported process exit without a return code". [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- If the condition is not met, the request is rejected (value error). [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199)
- If the condition is not met, the request is rejected (timeout error). [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If the condition is not met, the system shows "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)

#### Postconditions

- The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1643: Rejected when the body is greater than the maximum allowed size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-10: Drive_file_identity_invalid [providers/google_api.py:952-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L952-L953)
- BR-OTH-108: Rejected when the response content is larger than the maximum allowed byte size [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-113: Rejected when the text length is greater than 1_000_000 characters [providers/google_api.py:958-959](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L958-L959)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-124: Rejected when there is no next page and the new start value is missing or is not a non-empty string (code drive_next_token_invalid) [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-133: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-139: Rejected when the file is not an object, its ID is not a string, or its ID is empty (code drive_file_invalid) [providers/google_api.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L950-L951)
- BR-OTH-149: Rejected when the value is not a text string or is empty [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-175: Rejected when the parsed timestamp has no time zone (only when `isinstance(value, str) and value`) [providers/google_api.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L152-L153)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-195: The condition of this rule could not be worded in business terms. (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-199: The condition of this rule could not be worded in business terms. (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-200: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-201: The condition of this rule could not be worded in business terms. (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-206: Rejected when the captured operation is present and differs from the credential operation ID, and the state is None or captured (only when `credential_operation_id is not None`) [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-211: Rejected when the requests count is at least the maximum requests allowed per receipt [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-212: Rejected when the transport byte count exceeds the maximum total bytes limit [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-214: Rejected when the source is missing (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-219: Rejected when the current time is past the deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-227: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-42: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-56: Rejected when the advertised size consists only of digits and exceeds the maximum bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-91: Rejected when both a JSON body and a request body are present (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)

#### Screens

- Native google [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Open Questions

- +15 more in the rule catalogue [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-42: tmdb url

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-42 [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Goal: not stated [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Actors: Any authenticated user [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Trigger: Any authenticated user starts "tmdb url" on Run coingecko [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Confidence: inferred [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)

#### Main Flow

1. Any authenticated user starts "tmdb url" on Run coingecko. [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
2. The system checks that the request does not break this rule: TMDB certification requires a certification country. [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
3. The system checks that the request does not break this rule: TMDB certification is unavailable in changes mode. [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)
4. The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "TMDB certification requires a certification country". [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
- If the condition is not met, the system shows "TMDB certification is unavailable in changes mode". [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)

#### Postconditions

- The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Business Rules

- BR-OTH-130: Rejected with "TMDB certification requires a certification country" when the TMDB certification country is not configured [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
- BR-OTH-184: Rejected with "TMDB certification is unavailable in changes mode" when the provider is TMDB Movies and the mode is changes, which is unavailable [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)

#### Screens

- Run coingecko [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)



### UC-OTH-45: usgs request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-45 [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Goal: not stated [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Actors: Any authenticated user [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Trigger: Any authenticated user starts "usgs request" on the screen [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Confidence: inferred [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Main Flow

1. Any authenticated user starts "usgs request" on the screen. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
2. The system calls GET https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.geojson. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)



### UC-OTH-36: expand folder children

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-36 [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Goal: not stated [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Actors: Any authenticated user [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Trigger: Any authenticated user starts "expand folder children" on Expand drive scope [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Confidence: inferred [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

> Note: +13 more in the rule catalogue [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
> Note: flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Main Flow

1. Any authenticated user starts "expand folder children" on Expand drive scope. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
2. The system checks a condition that the request must meet. [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
3. The system calls GET /files. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
4. The system checks a condition that the request must meet. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
5. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
6. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
7. The system checks a condition that the request must meet. [providers/google_api.py:1090-1091](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1090-L1091)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
- If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- If the condition is not met, the request is rejected (value error). [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199)
- If the condition is not met, the request is rejected (timeout error). [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- If the condition is not met, the request is rejected (collection fence lost). [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If the condition is not met, the system shows "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1643: Rejected when the body is greater than the maximum allowed size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-102: Rejected when the combined number of files and visited folders exceeds the maximum record limit [providers/google_api.py:1090-1091](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1090-L1091)
- BR-OTH-108: Rejected when the response content is larger than the maximum allowed byte size [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-133: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-149: Rejected when the value is not a text string or is empty [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-172: Rejected when the number of pages exceeds the maximum page limit [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-195: The condition of this rule could not be worded in business terms. (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-199: The condition of this rule could not be worded in business terms. (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-200: The condition of this rule could not be worded in business terms. (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-201: The condition of this rule could not be worded in business terms. (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-206: Rejected when the captured operation is present and differs from the credential operation ID, and the state is None or captured (only when `credential_operation_id is not None`) [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-211: Rejected when the requests count is at least the maximum requests allowed per receipt [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-212: Rejected when the transport byte count exceeds the maximum total bytes limit [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-214: Rejected when the source is missing (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-219: Rejected when the current time is past the deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-227: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-42: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-56: Rejected when the advertised size consists only of digits and exceeds the maximum bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-91: Rejected when both a JSON body and a request body are present (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)

#### Screens

- Expand drive scope [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Open Questions

- +13 more in the rule catalogue [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-46: test keyed transport pins and does not log key

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-46 [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Goal: not stated [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Actors: Any authenticated user [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Trigger: Any authenticated user starts "test keyed transport pins and does not log key" on the screen [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Confidence: inferred [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)

#### Main Flow

1. Any authenticated user starts "test keyed transport pins and does not log key" on the screen. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
2. The system checks that the request does not break this rule: weather_tile_invalid. [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)
3. The system calls GET /map/{layer}/{z}/{x}/{y}.png. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
4. The system checks that the request does not break this rule: url_not_allowed. [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
5. The system checks that the request does not break this rule: weather_response_invalid. [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)
- If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- If the condition is not met, the request is rejected (provider rate limited). [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369)
- If the condition is not met, the request is rejected (rest provider http error). [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371)
- If the condition is not met, the request is rejected (collection incomplete). [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- If the condition is not met, the request is rejected (value error). [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)
- If the condition is not met, the request is rejected (collection incomplete). (only when `encoding in {"", "identity"}`) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Business Rules

- BR-GEN-1643: Rejected when the body is greater than the maximum allowed size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-2703: Rejected when the response status code is 429 [providers/feed_catalog.py:362-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L362-L364) [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- BR-GEN-2704: Rejected when the response status code is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-OTH-108: Rejected when the response content is larger than the maximum allowed byte size [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-117: Rejected when the match is None (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-129: Rejected when the body does not start with the PNG signature bytes (code weather_response_invalid) [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)
- BR-OTH-168: Rejected when the value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed result is missing (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed timestamp has no time zone or no UTC offset [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-177: Rejected when the scheme is not https, the hostname is missing, or a username or password is present (code url_not_allowed) [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
- BR-OTH-203: Rejected when the seconds value is less than or equal to zero (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard seconds value is zero or less (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-51: Rejected when the response status code is 300 or higher but below 400, with the status state recorded (code redirect_blocked) [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369) [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- BR-OTH-66: Rejected when the bucket has already been seen (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-96: Rejected when the layer is not one of the allowed layers, or the zoom level z is not between 0 and 18, or x is not between 0 and 2 to the power of z minus one, or y is not between 0 and 2 to the power of z minus one, or the key is absent (code weather_tile_invalid) [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)



### UC-OTH-31: list models

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-31 [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Goal: not stated [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Actors: Any authenticated user [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Trigger: Any authenticated user starts "list models" on Anthropic messages protocol list models [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Confidence: inferred [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)

#### Main Flow

1. Any authenticated user starts "list models" on Anthropic messages protocol list models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
2. The system calls GET /models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
3. The system checks that the request does not break this rule: hardcover_mode_required. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system checks a condition that the request must meet. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks that the request does not break this rule: Model gateway returned an invalid response. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the condition is not met, the system shows "Model gateway returned an invalid response". [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Business Rules

- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2704: Rejected when the response status code is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-OTH-191: Rejected with "Model gateway returned an invalid response" when the response body cannot be parsed as JSON [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Screens

- Anthropic messages protocol list models [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)



### UC-OTH-37: get page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-37 [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Goal: not stated [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Actors: Any authenticated user [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Trigger: Any authenticated user starts "get page" on Native github releases [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Confidence: inferred [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

> Note: +9 more in the rule catalogue [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Main Flow

1. Any authenticated user starts "get page" on Native github releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
2. The system calls GET /repos/{owner}/{repository}/releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
3. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks a condition that the request must meet. [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
6. The system checks that the request does not break this rule: github_provider_unavailable. [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
7. The system checks that the request does not break this rule: github_response_too_large. [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If the condition is not met, the system shows "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- If the condition is not met, the request is rejected (provider rate limited). [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1222: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or no grant is present, or the GitHub binding does not match the grant's operation and token revision, while the state is None (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1230: Rejected with "Original native credential changed" when the current native snapshot differs from the native snapshot, or the snapshot's access fence differs from the access fence, while the state is native or snapshot (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1238: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, or the provisioning row is absent, or the provisioning collection fence is not satisfied [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-2023: Rejected with "Original collection reservation changed" [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3002: Rejected with "Original world credential changed" when the source provider is 'alpha_vantage' and either the world operation ID is not a UUID or the world credential operation fails validation in the unit of work [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-117: Rejected when the match is None (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-168: Rejected when the value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed result is missing (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed timestamp has no time zone or no UTC offset [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-192: Rejected when the response status code is 429, or the response status code is 403 and a rate-limit header is present [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
- BR-OTH-193: The condition of this rule could not be worded in business terms. (code github_provider_unavailable) [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
- BR-OTH-203: Rejected when the seconds value is less than or equal to zero (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard seconds value is zero or less (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-66: Rejected when the bucket has already been seen (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-99: Rejected when the request body length exceeds the smaller of the page byte limit and the supplied byte limit (code github_response_too_large) [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)

#### Screens

- Native github releases [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Open Questions

- +9 more in the rule catalogue [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)



### UC-OTH-41: collect world data

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-41 [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Goal: not stated [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Actors: Any authenticated user [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Trigger: Any authenticated user starts "collect world data" on Native world data [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Confidence: inferred [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

> Note: +17 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
> Note: flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Main Flow

1. Any authenticated user starts "collect world data" on Native world data. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system checks that the request does not break this rule: collected_at must be timezone-aware. [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484)
5. The system calls GET https://api.open-meteo.com/v1/forecast. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system recalculates region, remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [providers/world_data.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L356-L356)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "collected_at must be timezone-aware". [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484)
- If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If the condition is not met, the system shows "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- If the condition is not met, the request is rejected (value error). [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)

#### Business Rules

- BR-GEN-1222: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or no grant is present, or the GitHub binding does not match the grant's operation and token revision, while the state is None (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1230: Rejected with "Original native credential changed" when the current native snapshot differs from the native snapshot, or the snapshot's access fence differs from the access fence, while the state is native or snapshot (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1238: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, or the provisioning row is absent, or the provisioning collection fence is not satisfied [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-2023: Rejected with "Original collection reservation changed" [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2538: Rejected when the source identifier in the payload does not match the source identifier in the path, or the slot in the payload does not match the slot of the request [connectors/credentials.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L77-L86)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3002: Rejected with "Original world credential changed" when the source provider is 'alpha_vantage' and either the world operation ID is not a UUID or the world credential operation fails validation in the unit of work [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-117: Rejected when the match is None (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-123: The condition of this rule could not be worded in business terms. [providers/world_data.py:537-538](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L537-L538)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-137: Rejected when the decoded payload is not a JSON object (code world_data_response_invalid) [providers/world_data.py:200-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L200-L201)
- BR-OTH-141: Rejected when the metadata is not a key-value object or the series is not a key-value object (code alpha_vantage_response_invalid) [providers/world_data.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L275-L277)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-168: Rejected when the value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed result is missing (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed timestamp has no time zone or no UTC offset [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-203: Rejected when the seconds value is less than or equal to zero (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard seconds value is zero or less (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-247: The collect world data operation applies this calculation. [providers/world_data.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L356-L356)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-34: World_data_response_too_large [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194)
- BR-OTH-39: Open_meteo_time_scope_invalid [providers/world_data.py:386-391](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L386-L391)
- BR-OTH-47: Rejected when the normalized world data mentions premium or entitlement (code alpha_vantage_entitlement_unavailable) (only when `envelope is not None`) [providers/world_data.py:254-255](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L254-L255)
- BR-OTH-58: Rejected when the API key is not text, or the binding provider, generation, revision or fingerprint does not match (code alpha_vantage_credentials_unavailable) [providers/world_data.py:115-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L115-L122)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-66: Rejected when the bucket has already been seen (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-67: Rejected with "collected_at must be timezone-aware" when the collected timestamp has no timezone or no valid UTC offset [providers/macro.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/macro.py#L199-L200) [providers/feed_catalog.py:1042-1043](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L1042-L1043)
- BR-OTH-70: Rejected when no credential is present (code alpha_vantage_credentials_required) [providers/world_data.py:525-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L525-L526)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-82: Rejected when the field is 'Error Message' and the normalized text contains 'invalid api call' (code alpha_vantage_symbol_or_endpoint_unavailable) (only when `envelope is not None`) [providers/world_data.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L252-L253)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-97: Rejected when the body is greater than the maximum response size (code world_data_response_too_large) [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194)

#### Screens

- Native world data [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Open Questions

- +17 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-47: build mal request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-47 [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Goal: not stated [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Actors: Any authenticated user [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Trigger: Any authenticated user starts "build mal request" on the screen [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Confidence: inferred [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Main Flow

1. Any authenticated user starts "build mal request" on the screen. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
2. The system checks that the request does not break this rule: MAL ranking target is invalid. [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
3. The system checks a condition that the request must meet. [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
4. The system checks a condition that the request must meet. [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
5. The system calls GET /v2/{path}. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (provider payload error). [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- If the condition is not met, the request is rejected (provider payload error). [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- If the condition is not met, the system shows "MAL ranking target is invalid". (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Business Rules

- BR-GEN-2007: Rejected when the API key is missing, longer than 256 characters, contains non-printable characters, or has leading or trailing spaces (code coingecko_key_invalid) [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- BR-GEN-2361: Rejected when the secret is missing, exceeds the maximum key length, contains non-printable characters, or has leading or trailing whitespace [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- BR-GEN-3230: Rejected with "MAL ranking target is invalid" when the year is not None, the season is not None, or the ranking is not among the allowed rankings (None) (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- BR-GEN-551: REST credential is invalid [providers/keyed.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L112-L112) [connectors/credentials.py:181-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L181-L184)
- BR-GEN-552: Secret is required [providers/keyed.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L111-L111)
- BR-OTH-46: Rejected when the request URL does not include the placeholder for the given name (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)



### UC-OTH-39: youtube fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-39 [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Goal: not stated [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Actors: Any authenticated user [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Trigger: Any authenticated user starts "youtube fetch" on Native keyed media [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Confidence: inferred [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Main Flow

1. Any authenticated user starts "youtube fetch" on Native keyed media. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
2. The system calls GET /youtube/v3/{endpoint}. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Screens

- Native keyed media [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)



### UC-OTH-40: collect fhir observations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-40 [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Goal: not stated [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Actors: Any authenticated user [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Trigger: Any authenticated user starts "collect fhir observations" on Native local service [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Confidence: inferred [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

> Note: +8 more in the rule catalogue [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
> Note: flow may be incomplete [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Main Flow

1. Any authenticated user starts "collect fhir observations" on Native local service. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
2. The system checks that the request does not break this rule: patient_id_invalid. [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
3. The system recalculates floor. [providers/local_services.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L370-L370)
4. The system checks that the request does not break this rule: collection_time_invalid. [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
5. The system calls GET {base_path}/Observation. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
6. The system checks that the request does not break this rule: pagination_loop. [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
7. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
8. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:62-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L62-L70)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L180)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L78-L79)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If the condition is not met, the system shows "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:142-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L142-L143)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-3527: This calculation rule applies to the same broad set of operations and screens with history states, but no calculation logic is specified. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-106: Rejected when the number of FHIR observation records exceeds 500 (code record_limit_exceeded) (only when `mapped is not None`) [providers/local_services.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L404-L405)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-134: Rejected when the bundle is not a dictionary, its resource type is not Bundle, or its entries are not a list (code fhir_bundle_invalid) [providers/local_services.py:393-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L393-L398)
- BR-OTH-142: The condition of this rule could not be worded in business terms. [providers/local_services.py:265-266](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L265-L266)
- BR-OTH-154: The condition of this rule could not be worded in business terms. (code patient_id_invalid) [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-17: Max bytes has a value limit [providers/local_services.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L179)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-188: Rejected when the reference does not point to the Patient resource for this patient [providers/local_services.py:269-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L269-L270)
- BR-OTH-194: Rejected when the response status code is 401 or 403 (code authorization_rejected) [providers/local_services.py:142-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L142-L143)
- BR-OTH-202: The condition of this rule could not be worded in business terms. (code configured_origin_invalid) [providers/local_services.py:62-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L62-L70)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-27: Patient id must be at most 128 characters long [providers/local_services.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L365)
- BR-OTH-50: Rejected when the requested maximum byte count is not between 1 and the maximum response size in bytes inclusive (code response_limit_invalid) [providers/local_services.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L180)
- BR-OTH-51: Rejected when the response status code is 300 or higher but below 400, with the status state recorded (code redirect_blocked) [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369) [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- BR-OTH-52: Rejected when the origin of the next link differs from the expected origin or the path of the next link differs from the expected path (code pagination_origin_changed) [providers/local_services.py:422-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L422-L427)
- BR-OTH-54: Rejected when the actual value differs from the expected value (code origin_changed) [providers/local_services.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L78-L79)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-68: Rejected when the collected timestamp has no timezone information (code collection_time_invalid) [providers/local_services.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L263-L264)
- BR-OTH-72: Rejected when the current item has already been visited (code pagination_loop) [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-83: Rejected when the floor timestamp has no time zone or the collected timestamp has no time zone (state None) (code collection_time_invalid) [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)

#### Screens

- Native local service [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Test Scenarios

- [Test Scenarios: Personal knowledge ingestion, search and timeline](fn-tests--cap-d0941e68) [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Open Questions

- +8 more in the rule catalogue [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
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

## Data

- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- BrowserPageEvidence 
- Connector Admission Slot [connectors/models.py:861-908](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L861-L908)
- ConnectorCollectionRequest 
- ConnectorSchedule 
- connector workspace dispatch [connectors/models.py:911-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L911-L920)
- test claims use keyset and coalesce events 
- Maintenance Summary [observability/models.py:13-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L13-L29)
- ModuleLifecycleRecord 
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- SearchIndexItem 
- automation run 
- _W 
- shared quota deferral 

## Rules

The business rules of this feature are listed in [Business Rules: Personal knowledge ingestion, search and timeline](fn-rules--cap-d0941e68) [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190) [providers/google_api.py:1243-1243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1243-L1243).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-d0941e68 describe?  | open |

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
