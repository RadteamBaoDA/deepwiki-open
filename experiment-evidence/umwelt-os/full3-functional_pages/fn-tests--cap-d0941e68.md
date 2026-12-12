# Test Scenarios: Personal Data Collection, Search and Chat Workspace

> Coverage is estimated from test names.

## UC-OTH-12: Consume chat response messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-12-01 | chat:response:&lt;response_id&gt;: main flow [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) | the postconditions hold | — |

## UC-OTH-13: news.document.ready

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-13-01 | news.document.ready: main flow [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) | the postconditions hold | — |

## UC-OTH-27: Consume workspace real-time messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-27-01 | realtime:workspace:*: main flow [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) | the postconditions hold | — |

## UC-OTH-14: arq:search-build

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-14-01 | arq:search-build: main flow [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) | the postconditions hold | — |

## UC-OTH-10: GET /agent-reads/{job_id}/status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-10-01 | GET /agent-reads/{job_id}/status: main flow [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) | the postconditions hold | — |

## UC-OTH-21: List sign-in sessions for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-21-01 | GET /api/v1/auth/sessions: main flow [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | — |
| TS-UC-OTH-21-02 | Boundary values of Row citations [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| 41 | rejected [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## UC-OTH-11: GET /api/v1/knowledge/changes

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-11-01 | GET /api/v1/knowledge/changes: main flow [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) | the postconditions hold | — |

## UC-OTH-19: Search workspace index items

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-19-01 | GET /api/v1/search/index: main flow [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | the postconditions hold | — |

## UC-OTH-22: Retrieve the timeline for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-22-01 | GET /api/v1/timeline: main flow [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) | the postconditions hold | — |

## UC-OTH-02: Serve generated UI frame to external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-02-01 | GET /genui-frame: main flow [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) | the postconditions hold | — |
| TS-UC-OTH-02-02 | Boundary values of New milestone [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of New milestone

| Value | Result |
|---|---|
| 500 | accepted [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| 501 | rejected [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |

## UC-OTH-18: GET /github/webhook-status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-18-01 | GET /github/webhook-status: main flow [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) | the postconditions hold | — |

## UC-OTH-03: Retrieve service metrics for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-03-01 | GET /metrics: main flow [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | the postconditions hold | — |
| TS-UC-OTH-03-02 | Exception E1: guard [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | unauthorized; no data changed | — |

## UC-OTH-29: Search CoinGecko coins for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-29-01 | GET /n8n/workflows/{source_id}/coingecko/coins: main flow [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | the postconditions hold | — |
| TS-UC-OTH-29-02 | Exception E1: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-29-03 | Exception E2: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-29-04 | Exception E3: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-29-05 | Exception E4: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-29-06 | Exception E5: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-29-07 | Exception E6: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-OTH-29-08 | Exception E7: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source not found; no data changed | — |
| TS-UC-OTH-29-09 | Exception E8: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source is not an editable CoinGecko datasource; no data changed | — |
| TS-UC-OTH-29-10 | Exception E9: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Save a CoinGecko Demo API key before searching coins; no data changed | likely covered by test_search_requires_saved_current_key_before_catalog_fetch [connectors/test_coin_catalog.py:79-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_coin_catalog.py#L79-L109); likely covered by test_paused_source_with_saved_key_can_search_catalog [connectors/test_coin_catalog.py:110-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_coin_catalog.py#L110-L157) |
| TS-UC-OTH-29-11 | Exception E10: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | ; no data changed | — |
| TS-UC-OTH-29-12 | Exception E11: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | ; no data changed | likely covered by test_non_catalog_provider_has_no_terms_gate_and_no_query [connectors/test_provider_terms.py:52-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L52-L56); likely covered by test_terms_row_query_is_workspace_predicated [connectors/test_provider_terms.py:106-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L106-L113) |
| TS-UC-OTH-29-13 | Exception E12: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | ; no data changed | — |
| TS-UC-OTH-29-14 | Exception E13: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Stored CoinGecko key is unavailable; re-enter it; no data changed | — |
| TS-UC-OTH-29-15 | Exception E14: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | CoinGecko catalog returned no data; no data changed | — |
| TS-UC-OTH-29-16 | Exception E15: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | CoinGecko catalog is too large; no data changed | — |
| TS-UC-OTH-29-17 | Boundary values of Task q [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OTH-29-18 | Boundary values of Row citations [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Task q

| Value | Result |
|---|---|
| 1 | rejected [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| 2 | accepted [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| 41 | rejected [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |

## UC-OTH-24: POST /github/oauth/callback/{source_id}/github/sync/reset

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-24-01 | POST /github/oauth/callback/{source_id}/github/sync/reset: main flow [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | the postconditions hold | — |
| TS-UC-OTH-24-02 | Exception E1: validation [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | GitHub scope review is invalid; no data changed | — |
| TS-UC-OTH-24-03 | Boundary values of Reset sync expected source generation [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OTH-24-04 | Boundary values of Reset sync expected connector revision [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reset sync expected source generation

| Value | Result |
|---|---|
| 0 | rejected [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| 1 | accepted [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |

### Boundary values of Reset sync expected connector revision

| Value | Result |
|---|---|
| 0 | rejected [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| 1 | accepted [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |

## UC-OTH-23: Receive GitHub webhook deliveries

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-23-01 | POST /github/webhook: main flow [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | the postconditions hold | — |
| TS-UC-OTH-23-02 | Exception E1: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook body exceeds 256 KiB; no data changed | — |
| TS-UC-OTH-23-03 | Exception E2: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook JSON exceeds its structural bound; no data changed | — |
| TS-UC-OTH-23-04 | Exception E3: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook body must be a JSON object; no data changed | — |
| TS-UC-OTH-23-05 | Exception E4: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook action is invalid; no data changed | — |
| TS-UC-OTH-23-06 | Exception E5: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook App identity does not match configuration; no data changed | — |
| TS-UC-OTH-23-07 | Exception E6: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook target count exceeds 100; no data changed | — |
| TS-UC-OTH-23-08 | Exception E7: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Duplicate module id; no data changed | — |
| TS-UC-OTH-23-09 | Exception E8: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-OTH-23-10 | Exception E9: guard (only when `isinstance(node, dict)`) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook JSON keys must be strings; no data changed | — |

## UC-OTH-16: Dispatch scheduled connector collection requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-16-01 | every 15 s: main flow [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | the postconditions hold | likely covered by test_dispatch_due_collections_checks_connectors_module [connectors/test_module_gate.py:33-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_module_gate.py#L33-L61) |
| TS-UC-OTH-16-02 | Exception E1: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace ID is required | — |
| TS-UC-OTH-16-03 | Exception E2: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive actor ID is required | — |
| TS-UC-OTH-16-04 | Exception E3: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive membership revision is required | — |
| TS-UC-OTH-16-05 | Exception E4: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source identity and generation must be supplied together | — |
| TS-UC-OTH-16-06 | Exception E5: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid source ID and positive generation are required | — |
| TS-UC-OTH-16-07 | Exception E6: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source not found | — |
| TS-UC-OTH-16-08 | Exception E7: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Enable this source from connector settings before collecting | — |
| TS-UC-OTH-16-09 | Exception E8: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Connector revision changed | — |
| TS-UC-OTH-16-10 | Exception E9: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Connector collection fence is stale | — |
| TS-UC-OTH-16-11 | Exception E10: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Action required: {schedule.blocked_error_code} | — |

## UC-OTH-28: Refresh hourly maintenance summary

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-28-01 | hourly: main flow [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | the postconditions hold | — |
| TS-UC-OTH-28-02 | Exception E1: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | ; no data changed | — |
| TS-UC-OTH-28-03 | Exception E2: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-28-04 | Exception E3: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-28-05 | Exception E4: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-28-06 | Exception E5: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-28-07 | Exception E6: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-28-08 | Exception E7: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-28-09 | Exception E8: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-28-10 | Exception E9: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-OTH-28-11 | Boundary values of Dashboard revision [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Dashboard revision

| Value | Result |
|---|---|
| 0 | rejected [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| 1 | accepted [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |

## UC-OTH-20: Run scheduled collection job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-20-01 | 17 3 * * *: main flow [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) | the postconditions hold | — |

## UC-OTH-25: Revoke GitHub grant

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-25-01 | revoke github grant: main flow [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) | the postconditions hold | — |
| TS-UC-OTH-25-02 | Exception E1: guard [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) | GitHub grant revocation was not confirmed; no data changed | — |

## UC-OTH-17: Get local weather

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-17-01 | get local weather: main flow [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | the postconditions hold | likely covered by test_place_failure_keeps_weather [dashboard/test_local_weather.py:79-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_local_weather.py#L79-L83); likely covered by test_weather_failure_raises [dashboard/test_local_weather.py:105-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_local_weather.py#L105-L110) |
| TS-UC-OTH-17-02 | Exception E1: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |
| TS-UC-OTH-17-03 | Exception E2: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |
| TS-UC-OTH-17-04 | Exception E3: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |

## UC-OTH-07: drive snapshot phase

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-07-01 | drive snapshot phase: main flow [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | the postconditions hold | likely covered by test_gmail_snapshot_skips_attachments_and_commits_history_cursor [connectors/test_native_source_adapters.py:30-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L30-L88); likely covered by test_drive_exports_google_docs_and_advances_changes_token_with_snapshot [connectors/test_native_source_adapters.py:219-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L219-L256); likely covered by test_home_assistant_snapshot_resumes_with_scope_bound_cursor [connectors/test_native_source_adapters.py:397-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L397-L440) |
| TS-UC-OTH-07-02 | Exception E1: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-03 | Exception E2: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-04 | Exception E3: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-05 | Exception E4: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-06 | Exception E5: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-07 | Exception E6: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-08 | Exception E7: guard (only when `not isinstance(state.get("change_token"), str)`) [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |

## UC-OTH-15: Decide an action

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-15-01 | decide action: main flow [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) | the postconditions hold | — |
| TS-UC-OTH-15-02 | Exception E1: guard [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) | ; no data changed | — |

## UC-OTH-09: Run a Telegram call

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-09-01 | telegram call: main flow [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | the postconditions hold | — |
| TS-UC-OTH-09-02 | Exception E1: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original provider Source/configuration changed; no data changed | — |
| TS-UC-OTH-09-03 | Exception E2: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original world credential changed; no data changed | — |
| TS-UC-OTH-09-04 | Exception E3: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original collection reservation changed; no data changed | — |
| TS-UC-OTH-09-05 | Exception E4: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | ; no data changed | — |
| TS-UC-OTH-09-06 | Exception E5: guard (only when `native_snapshot is not None`) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original native credential changed; no data changed | — |
| TS-UC-OTH-09-07 | Exception E6: guard (only when `github_fence is not None`) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original GitHub grant changed; no data changed | — |

## UC-OTH-04: Create a collected item

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-04-01 | create: main flow [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) | the postconditions hold | — |

## UC-OTH-06: Handle browser control callback

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-06-01 | browser control callback: main flow [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) | the postconditions hold | — |

## UC-OTH-08: Trigger a packaged collection wake

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-08-01 | post wake: main flow [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) | the postconditions hold | — |

## UC-OTH-05: Choose a phone option

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-05-01 | choose: main flow [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | the postconditions hold | — |
| TS-UC-OTH-05-02 | Exception E1: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |

## UC-OTH-01: Keep the assistant theme banner choice

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-01-01 | Keep: main flow [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | the postconditions hold | — |
| TS-UC-OTH-01-02 | Exception E1: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | ; no data changed | — |
| TS-UC-OTH-01-03 | Exception E2: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | Authentication required; no data changed | — |

## UC-OTH-26: Test connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-26-01 | Test connection: main flow [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) | the postconditions hold | — |

## UC-OTH-30: Upload documents

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-30-01 | Upload: main flow [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | the postconditions hold | — |
| TS-UC-OTH-30-02 | Exception E1: guard [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | ; no data changed | — |
| TS-UC-OTH-30-03 | Exception E2: error_handler [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | Upload failed. | — |

## UC-OTH-34: Retry

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-34-01 | Retry: main flow [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) | the postconditions hold | — |

## UC-OTH-35: lookup

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-35-01 | lookup: main flow [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) | the postconditions hold | — |

## UC-OTH-32: get conversation approvals

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-32-01 | get conversation approvals: main flow [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) | the postconditions hold | — |

## UC-OTH-33: get metric catalog

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-33-01 | get metric catalog: main flow [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) | the postconditions hold | — |

## UC-OTH-43: open event stream

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-43-01 | open event stream: main flow [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) | the postconditions hold | — |

## UC-OTH-44: build google books request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-44-01 | build google books request: main flow [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) | the postconditions hold | — |

## UC-OTH-38: drive fetch changes page

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-38-01 | drive fetch changes page: main flow [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) | the postconditions hold | — |

## UC-OTH-42: tmdb url

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-42-01 | tmdb url: main flow [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) | the postconditions hold | — |

## UC-OTH-45: usgs request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-45-01 | usgs request: main flow [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) | the postconditions hold | — |

## UC-OTH-36: expand folder children

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-36-01 | expand folder children: main flow [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) | the postconditions hold | — |

## UC-OTH-46: test keyed transport pins and does not log key

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-46-01 | test keyed transport pins and does not log key: main flow [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) | the postconditions hold | — |

## UC-OTH-31: list models

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-31-01 | list models: main flow [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) | the postconditions hold | — |

## UC-OTH-37: get page

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-37-01 | get page: main flow [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) | the postconditions hold | — |

## UC-OTH-41: collect world data

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-41-01 | collect world data: main flow [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) | the postconditions hold | — |

## UC-OTH-47: build mal request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-47-01 | build mal request: main flow [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) | the postconditions hold | — |

## UC-OTH-39: youtube fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-39-01 | youtube fetch: main flow [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) | the postconditions hold | — |

## UC-OTH-40: collect fhir observations

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-40-01 | collect fhir observations: main flow [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) | the postconditions hold | — |

