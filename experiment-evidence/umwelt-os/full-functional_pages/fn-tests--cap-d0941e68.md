# Test Scenarios: Personal knowledge and data collection platform

> Coverage is estimated from test names.

## UC-OTH-14: Consume chat response messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-14-01 | chat:response:&lt;response_id&gt;: main flow [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) | the postconditions hold | — |

## UC-OTH-15: news.document.ready

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-15-01 | news.document.ready: main flow [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) | the postconditions hold | — |

## UC-OTH-31: Publish workspace realtime messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-31-01 | realtime:workspace:*: main flow [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) | the postconditions hold | — |

## UC-OTH-16: Process search index build requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-16-01 | arq:search-build: main flow [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) | the postconditions hold | — |

## UC-OTH-11: GET /agent-reads/{job_id}/status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-11-01 | GET /agent-reads/{job_id}/status: main flow [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) | the postconditions hold | — |

## UC-OTH-25: List sign-in sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-25-01 | GET /api/v1/auth/sessions: main flow [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | — |

## UC-OTH-13: GET /api/v1/knowledge/changes

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-13-01 | GET /api/v1/knowledge/changes: main flow [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) | the postconditions hold | — |

## UC-OTH-21: Search global workspace knowledge

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-21-01 | GET /api/v1/search/global: main flow [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | the postconditions hold | — |
| TS-UC-OTH-21-02 | Exception E1: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Search query must contain non-whitespace characters; no data changed | — |

## UC-OTH-22: Retrieve the workspace search index

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-22-01 | GET /api/v1/search/index: main flow [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | the postconditions hold | — |
| TS-UC-OTH-22-02 | Exception E1: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-22-03 | Exception E2: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-22-04 | Exception E3: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-22-05 | Exception E4: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-22-06 | Exception E5: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-22-07 | Exception E6: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-22-08 | Exception E7: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-22-09 | Exception E8: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-22-10 | Exception E9: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-22-11 | Exception E10: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-22-12 | Exception E11: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-22-13 | Exception E12: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-OTH-22-14 | Exception E13: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Workspace owner required; no data changed | — |
| TS-UC-OTH-22-15 | Exception E14: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-OTH-22-16 | Exception E15: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-OTH-26: Retrieve the timeline for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-26-01 | GET /api/v1/timeline: main flow [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) | the postconditions hold | — |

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

## UC-OTH-20: GET /github/webhook-status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-20-01 | GET /github/webhook-status: main flow [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) | the postconditions hold | — |
| TS-UC-OTH-20-02 | Exception E1: guard [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) | ; no data changed | — |

## UC-OTH-03: Read service metrics for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-03-01 | GET /metrics: main flow [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | the postconditions hold | — |
| TS-UC-OTH-03-02 | Exception E1: guard [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | unauthorized; no data changed | — |

## UC-OTH-33: Search CoinGecko coins for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-33-01 | GET /n8n/workflows/{source_id}/coingecko/coins: main flow [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | the postconditions hold | — |
| TS-UC-OTH-33-02 | Exception E1: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-33-03 | Exception E2: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-33-04 | Exception E3: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-33-05 | Exception E4: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-33-06 | Exception E5: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-33-07 | Exception E6: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-33-08 | Exception E7: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-33-09 | Exception E8: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-33-10 | Exception E9: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-33-11 | Exception E10: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-33-12 | Exception E11: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-33-13 | Exception E12: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Authentication required; no data changed | — |
| TS-UC-OTH-33-14 | Exception E13: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source not found; no data changed | — |
| TS-UC-OTH-33-15 | Exception E14: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source is not an editable CoinGecko datasource; no data changed | — |
| TS-UC-OTH-33-16 | Exception E15: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Save a CoinGecko Demo API key before searching coins; no data changed | likely covered by test_search_requires_saved_current_key_before_catalog_fetch [connectors/test_coin_catalog.py:79-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_coin_catalog.py#L79-L109); likely covered by test_paused_source_with_saved_key_can_search_catalog [connectors/test_coin_catalog.py:110-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_coin_catalog.py#L110-L157) |
| TS-UC-OTH-33-17 | Boundary values of q [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OTH-33-18 | Boundary values of citations [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of q

| Value | Result |
|---|---|
| 1 | rejected [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| 2 | accepted [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| 41 | rejected [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |

## UC-OTH-24: List GitHub peers for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-24-01 | GET /{source_id}/github/peers: main flow [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | the postconditions hold | — |
| TS-UC-OTH-24-02 | Exception E1: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-24-03 | Exception E2: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-24-04 | Exception E3: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-24-05 | Exception E4: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-24-06 | Exception E5: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-24-07 | Exception E6: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Workspace owner required; no data changed | — |
| TS-UC-OTH-24-08 | Exception E7: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-24-09 | Exception E8: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-24-10 | Exception E9: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-24-11 | Exception E10: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-24-12 | Exception E11: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-24-13 | Exception E12: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-24-14 | Exception E13: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Authentication required; no data changed | — |
| TS-UC-OTH-24-15 | Exception E14: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Source not found; no data changed | — |
| TS-UC-OTH-24-16 | Exception E15: validation [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | dueInstantOffsetRequired; no data changed | — |

## UC-OTH-12: Report browser job event from external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-12-01 | POST /api/v1/browser-control/jobs/{job_id}/event: main flow [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | the postconditions hold | — |
| TS-UC-OTH-12-02 | Exception E1: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-12-03 | Exception E2: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-12-04 | Exception E3: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-12-05 | Exception E4: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-12-06 | Exception E5: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-12-07 | Exception E6: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-12-08 | Exception E7: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Invalid email identifier; no data changed | — |
| TS-UC-OTH-12-09 | Exception E8: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-12-10 | Exception E9: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-12-11 | Exception E10: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-OTH-12-12 | Exception E11: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Workspace owner required; no data changed | — |
| TS-UC-OTH-12-13 | Exception E12: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-OTH-12-14 | Exception E13: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job was already claimed; no data changed | — |
| TS-UC-OTH-12-15 | Exception E14: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser network capability is unverified; no data changed | — |
| TS-UC-OTH-12-16 | Exception E15: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job authority was revoked; no data changed | — |
| TS-UC-OTH-12-17 | Boundary values of citations [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OTH-12-18 | Boundary values of claimgeneration [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| 41 | rejected [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |

### Boundary values of claimgeneration

| Value | Result |
|---|---|
| 0 | rejected [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| 1 | accepted [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |

## UC-OTH-27: Receive GitHub webhook deliveries

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-27-01 | POST /github/webhook: main flow [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | the postconditions hold | — |
| TS-UC-OTH-27-02 | Exception E1: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-27-03 | Exception E2: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184) |
| TS-UC-OTH-27-04 | Exception E3: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-27-05 | Exception E4: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-27-06 | Exception E5: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-27-07 | Exception E6: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-27-08 | Exception E7: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | ; no data changed | — |
| TS-UC-OTH-27-09 | Exception E8: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Gateway rejected capability; no data changed | — |
| TS-UC-OTH-27-10 | Exception E9: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook body exceeds 256 KiB; no data changed | — |
| TS-UC-OTH-27-11 | Exception E10: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook JSON exceeds its structural bound; no data changed | — |
| TS-UC-OTH-27-12 | Exception E11: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook JSON keys must be strings; no data changed | — |
| TS-UC-OTH-27-13 | Exception E12: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook body must be a JSON object; no data changed | — |
| TS-UC-OTH-27-14 | Exception E13: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook action is invalid; no data changed | — |
| TS-UC-OTH-27-15 | Exception E14: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook App identity does not match configuration; no data changed | — |
| TS-UC-OTH-27-16 | Exception E15: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook target count exceeds 100; no data changed | — |

## UC-OTH-28: Resolve a source backend transition

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-28-01 | POST /{source_id}/backend-transition/resolve: main flow [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | the postconditions hold | — |
| TS-UC-OTH-28-02 | Exception E1: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-28-03 | Exception E2: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-28-04 | Exception E3: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-28-05 | Exception E4: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-28-06 | Exception E5: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-28-07 | Exception E6: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-28-08 | Exception E7: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-28-09 | Exception E8: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-28-10 | Exception E9: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-28-11 | Exception E10: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-28-12 | Exception E11: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-28-13 | Exception E12: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | Authentication required; no data changed | — |
| TS-UC-OTH-28-14 | Exception E13: guard [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) | Source not found; no data changed | — |

## UC-OTH-34: Set agent browser access grant for a web source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-34-01 | PUT /api/v1/connectors/sources/{source_id}/agent-browser-grant: main flow [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | the postconditions hold | likely covered by test_agent_browser_scope_reads_local_only_from_source_fence [typing_regressions/test_none_handling_regressions.py:103-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L103-L165) |
| TS-UC-OTH-34-02 | Exception E1: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-34-03 | Exception E2: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-34-04 | Exception E3: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-34-05 | Exception E4: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-34-06 | Exception E5: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-34-07 | Exception E6: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace owner required; no data changed | — |
| TS-UC-OTH-34-08 | Exception E7: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-34-09 | Exception E8: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-34-10 | Exception E9: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-34-11 | Exception E10: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-34-12 | Exception E11: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-34-13 | Exception E12: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-34-14 | Exception E13: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Authentication required; no data changed | — |
| TS-UC-OTH-34-15 | Exception E14: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Browser grant owner is unavailable; no data changed | — |
| TS-UC-OTH-34-16 | Exception E15: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Active configured web source is unavailable; no data changed | — |

## UC-OTH-18: Dispatch connector collection requests on a 15-second cycle

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-18-01 | every 15 s: main flow [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | the postconditions hold | likely covered by test_dispatch_due_collections_checks_connectors_module [connectors/test_module_gate.py:33-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_module_gate.py#L33-L61) |
| TS-UC-OTH-18-02 | Exception E1: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace ID is required | — |
| TS-UC-OTH-18-03 | Exception E2: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive actor ID is required | — |
| TS-UC-OTH-18-04 | Exception E3: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive membership revision is required | — |
| TS-UC-OTH-18-05 | Exception E4: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source identity and generation must be supplied together | — |
| TS-UC-OTH-18-06 | Exception E5: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid source ID and positive generation are required | — |
| TS-UC-OTH-18-07 | Exception E6: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace owner is required | — |
| TS-UC-OTH-18-08 | Exception E7: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive actor ID is required | — |
| TS-UC-OTH-18-09 | Exception E8: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace and membership role are required | — |
| TS-UC-OTH-18-10 | Exception E9: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Authentication required | — |
| TS-UC-OTH-18-11 | Exception E10: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Workspace owner required | — |
| TS-UC-OTH-18-12 | Exception E11: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Explicit configured multi-workspace flag is required | — |
| TS-UC-OTH-18-13 | Exception E12: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Workspace access fence changed | — |
| TS-UC-OTH-18-14 | Exception E13: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Duplicate module id | — |
| TS-UC-OTH-18-15 | Exception E14: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Module {descriptor.id} has missing dependencies | — |
| TS-UC-OTH-18-16 | Exception E15: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source not found | — |

## UC-OTH-32: Maintain hourly system summary

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-32-01 | hourly: main flow [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | the postconditions hold | — |
| TS-UC-OTH-32-02 | Exception E1: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | ; no data changed | — |
| TS-UC-OTH-32-03 | Exception E2: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-32-04 | Exception E3: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-32-05 | Exception E4: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-32-06 | Exception E5: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-32-07 | Exception E6: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-32-08 | Exception E7: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-32-09 | Exception E8: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-32-10 | Exception E9: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Invalid email identifier; no data changed | — |
| TS-UC-OTH-32-11 | Exception E10: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-32-12 | Exception E11: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-32-13 | Exception E12: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-32-14 | Exception E13: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-32-15 | Boundary values of revision [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of revision

| Value | Result |
|---|---|
| 0 | rejected [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| 1 | accepted [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |

## UC-OTH-23: 17 3 * * *

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-23-01 | 17 3 * * *: main flow [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) | the postconditions hold | — |

## UC-OTH-29: Revoke GitHub grant

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-29-01 | revoke github grant: main flow [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) | the postconditions hold | — |
| TS-UC-OTH-29-02 | Exception E1: guard [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) | GitHub grant revocation was not confirmed; no data changed | — |

## UC-OTH-06: Call browser service

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-06-01 | call browser service: main flow [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | the postconditions hold | — |
| TS-UC-OTH-06-02 | Exception E1: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service identity is invalid; no data changed | — |
| TS-UC-OTH-06-03 | Exception E2: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-06-04 | Exception E3: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184) |
| TS-UC-OTH-06-05 | Exception E4: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-06-06 | Exception E5: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-06-07 | Exception E6: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-06-08 | Exception E7: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-06-09 | Exception E8: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | ; no data changed | — |
| TS-UC-OTH-06-10 | Exception E9: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Gateway rejected capability; no data changed | — |
| TS-UC-OTH-06-11 | Exception E10: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service instance changed; no data changed | — |
| TS-UC-OTH-06-12 | Exception E11: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | A browser job is already running; no data changed | — |
| TS-UC-OTH-06-13 | Exception E12: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service envelope exceeds its limit; no data changed | — |
| TS-UC-OTH-06-14 | Exception E13: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service envelope exceeds its limit; no data changed | — |
| TS-UC-OTH-06-15 | Exception E14: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service rejected operation; no data changed | — |
| TS-UC-OTH-06-16 | Exception E15: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service response is invalid; no data changed | — |

## UC-OTH-19: Show local weather

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-19-01 | get local weather: main flow [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | the postconditions hold | likely covered by test_place_failure_keeps_weather [dashboard/test_local_weather.py:79-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_local_weather.py#L79-L83); likely covered by test_weather_failure_raises [dashboard/test_local_weather.py:105-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_local_weather.py#L105-L110) |
| TS-UC-OTH-19-02 | Exception E1: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |
| TS-UC-OTH-19-03 | Exception E2: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |
| TS-UC-OTH-19-04 | Exception E3: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | ; no data changed | — |

## UC-OTH-07: drive snapshot phase

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-07-01 | drive snapshot phase: main flow [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | the postconditions hold | likely covered by test_gmail_snapshot_skips_attachments_and_commits_history_cursor [connectors/test_native_source_adapters.py:30-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L30-L88); likely covered by test_drive_exports_google_docs_and_advances_changes_token_with_snapshot [connectors/test_native_source_adapters.py:219-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L219-L256); likely covered by test_home_assistant_snapshot_resumes_with_scope_bound_cursor [connectors/test_native_source_adapters.py:397-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L397-L440) |
| TS-UC-OTH-07-02 | Exception E1: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | asyncio reported process exit without a return code; no data changed | likely covered by test_process_wait_and_exit [tools/test_mcp_stdio.py:91-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_stdio.py#L91-L102) |
| TS-UC-OTH-07-03 | Exception E2: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-04 | Exception E3: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_json_body_turns_the_request_into_a_pinned_post [connectors/test_rest_provider.py:90-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_rest_provider.py#L90-L122); likely covered by test_revoke_github_grant_sends_delete_with_json_body [typing_regressions/test_none_handling_regressions.py:213-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L213-L240) |
| TS-UC-OTH-07-05 | Exception E4: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-06 | Exception E5: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-OTH-07-07 | Exception E6: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-08 | Exception E7: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-09 | Exception E8: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-10 | Exception E9: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_matrix_every_source_gets_each_fitting_category_and_big_get_two [chat_eval/test_draft_matrix.py:40-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/chat_eval/test_draft_matrix.py#L40-L65); likely covered by test_non_ascii_or_spaced_password_rejected [core/test_chat_sql_provision.py:38-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_chat_sql_provision.py#L38-L82); likely covered by test_collect_source_commits_before_running [automations/test_action_step.py:1050-1067](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L1050-L1067); likely covered by test_non_denial_error_skips_workspace_and_continues [automations/test_scope.py:275-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_scope.py#L275-L305); likely covered by test_start_agent_locks_fence_before_run_and_sources_and_drift_is_transient [automations/test_scope.py:629-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_scope.py#L629-L682); likely covered by test_structured_documents_rank_per_source [chat/test_db_query.py:332-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L332-L346); likely covered by test_allowed_sources_fails_closed_on_provided_scope [chat/test_db_query.py:714-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L714-L738); likely covered by test_structured_documents_rank_phrase_matches_first_within_source [chat/test_db_query.py:828-843](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L828-L843); likely covered by test_allowed_sources_requires_provider_and_reports_overflow [chat/test_db_query_backlog.py:104-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query_backlog.py#L104-L126); likely covered by test_source_fences_are_one_batched_query [chat/test_flush_revalidation_budget.py:130-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L130-L190); likely covered by test_non_2xx_and_redirect_are_provider_error [chat/test_web_search.py:205-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_web_search.py#L205-L213); likely covered by test_reddit_uses_read_endpoint_and_returns_source_link_cursor [connectors/test_native_source_adapters.py:441-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L441-L483); likely covered by test_operator_review_route_rejects_non_operator_before_any_write [connectors/test_provider_terms.py:329-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L329-L350); likely covered by test_scheduler_rolls_back_and_skips_terms_ineligible_source [connectors/test_terms_ineligible_callers.py:172-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_terms_ineligible_callers.py#L172-L215); likely covered by test_collection_fence_orders_access_source_provisioning [connectors/test_w2_scope_callers.py:246-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_w2_scope_callers.py#L246-L285); likely covered by test_preset_apply_validates_slot_sources [dashboard/test_gadgets_templates.py:86-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_gadgets_templates.py#L86-L120); likely covered by test_count_source_gadgets_carries_workspace_predicate_in_both_subqueries [dashboard/test_highlight_rules_t6a.py:443-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L443-L462); likely covered by test_non_rate_limit_gateway_error_still_fails_batch [search/test_embed_batch.py:422-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L422-L438); likely covered by test_build_job_skips_a_missing_or_non_running_generation [search/test_hnsw_concurrent_build.py:397-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_hnsw_concurrent_build.py#L397-L421); likely covered by test_non_http_scope_closed [tools/test_mcp_auth.py:234-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_auth.py#L234-L245); likely covered by test_many_evaluates_rows_against_one_source_read [tools/test_native_fences_many.py:30-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_native_fences_many.py#L30-L55) |
| TS-UC-OTH-07-11 | Exception E10: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_reranker_does_not_send_after_config_revision_bump [admission/test_scope_call_shapes_and_config_fences.py:299-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/admission/test_scope_call_shapes_and_config_fences.py#L299-L340); likely covered by test_conditional_headers_need_validators_stored_under_the_current_revision [connectors/test_collection.py:480-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_collection.py#L480-L518); likely covered by test_operator_review_route_uses_bootstrap_operator_admission_and_clears_terms_gate [connectors/test_provider_terms.py:280-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L280-L326); likely covered by test_backend_transition_route_maps_terms_to_terms_not_accepted [connectors/test_terms_ineligible_callers.py:86-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_terms_ineligible_callers.py#L86-L132); likely covered by test_terms_accept_and_revoke_are_revision_guarded [dashboard/test_live_credentials.py:54-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_credentials.py#L54-L122); likely covered by test_event_cache_is_workspace_and_revision_scoped [dashboard/test_live_map_routes.py:24-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L24-L96) |
| TS-UC-OTH-07-12 | Exception E11: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-07-13 | Exception E12: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184); likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-OTH-07-14 | Exception E13: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-07-15 | Exception E14: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-07-16 | Exception E15: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model gateway network policy denied the destination; no data changed | — |

## UC-OTH-09: Recover failed dispatch of remote heavy guard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-09-01 | recover failed dispatch RemoteHeavyGuard: main flow [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | the postconditions hold | — |
| TS-UC-OTH-09-02 | Exception E1: guard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | Remote heavy guard does not exist; no data changed | — |

## UC-OTH-10: Send Telegram call

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-10-01 | telegram call: main flow [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | the postconditions hold | — |
| TS-UC-OTH-10-02 | Exception E1: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-10-03 | Exception E2: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-10-04 | Exception E3: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original provider Source/configuration changed; no data changed | — |
| TS-UC-OTH-10-05 | Exception E4: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original native credential changed; no data changed | — |
| TS-UC-OTH-10-06 | Exception E5: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original world credential changed; no data changed | — |
| TS-UC-OTH-10-07 | Exception E6: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original GitHub grant changed; no data changed | — |
| TS-UC-OTH-10-08 | Exception E7: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original collection reservation changed; no data changed | — |
| TS-UC-OTH-10-09 | Exception E8: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-10-10 | Exception E9: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184) |
| TS-UC-OTH-10-11 | Exception E10: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-10-12 | Exception E11: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-10-13 | Exception E12: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-10-14 | Exception E13: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-10-15 | Exception E14: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | ; no data changed | — |
| TS-UC-OTH-10-16 | Exception E15: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Gateway rejected capability; no data changed | — |

## UC-OTH-04: Create a new item

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-04-01 | create: main flow [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) | the postconditions hold | — |

## UC-OTH-17: Create message

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-17-01 | create message: main flow [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | the postconditions hold | — |
| TS-UC-OTH-17-02 | Exception E1: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | ; no data changed | — |
| TS-UC-OTH-17-03 | Exception E2: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Forced tool choice needs tools; no data changed | — |
| TS-UC-OTH-17-04 | Exception E3: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Forced tool choice is not supported together with extended thinking; no data changed | — |
| TS-UC-OTH-17-05 | Exception E4: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Model gateway returned an invalid response; no data changed | — |

## UC-OTH-08: Post wake signal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-08-01 | post wake: main flow [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) | the postconditions hold | — |

## UC-OTH-35: Save Live Map provider settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-35-01 | put Live Map Credential: main flow [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | the postconditions hold | — |
| TS-UC-OTH-35-02 | Exception E1: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-OTH-35-03 | Exception E2: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-35-04 | Exception E3: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-35-05 | Exception E4: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-35-06 | Exception E5: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | At least one setting is required; no data changed | — |
| TS-UC-OTH-35-07 | Exception E6: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Invalid provider terms selection; no data changed | — |
| TS-UC-OTH-35-08 | Exception E7: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Declared use is required; no data changed | — |
| TS-UC-OTH-35-09 | Exception E8: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-OTH-35-10 | Exception E9: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-OTH-35-11 | Exception E10: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Workspace owner required; no data changed | — |
| TS-UC-OTH-35-12 | Exception E11: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-35-13 | Exception E12: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-35-14 | Exception E13: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-35-15 | Exception E14: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-35-16 | Exception E15: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-35-17 | review_state is approved [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | action rejected, no data changed | — |

## UC-OTH-05: Choose a pick option from a phone

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-05-01 | choose: main flow [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | the postconditions hold | — |
| TS-UC-OTH-05-02 | Exception E1: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-03 | Exception E2: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-04 | Exception E3: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-05 | Exception E4: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-06 | Exception E5: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |

## UC-OTH-01: Keep the assistant theme banner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-01-01 | Keep: main flow [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | the postconditions hold | — |
| TS-UC-OTH-01-02 | Exception E1: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | ; no data changed | — |
| TS-UC-OTH-01-03 | Exception E2: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | Authentication required; no data changed | — |

## UC-OTH-30: Test connector connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-30-01 | Test connection: main flow [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) | the postconditions hold | — |
| TS-UC-OTH-30-02 | Exception E1: guard [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) | ; no data changed | — |

## UC-OTH-36: Upload a document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-36-01 | Upload: main flow [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | the postconditions hold | — |
| TS-UC-OTH-36-02 | Exception E1: guard [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | ; no data changed | — |
| TS-UC-OTH-36-03 | Exception E2: error_handler [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) | Upload failed. | — |

## UC-OTH-40: Retry

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-40-01 | Retry: main flow [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) | the postconditions hold | — |

## UC-OTH-50: lookup

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-50-01 | lookup: main flow [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) | the postconditions hold | — |

## UC-OTH-38: get conversation approvals

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-38-01 | get conversation approvals: main flow [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) | the postconditions hold | — |

## UC-OTH-39: get metric catalog

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-39-01 | get metric catalog: main flow [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) | the postconditions hold | — |

## UC-OTH-49: Load more

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-49-01 | Load more: main flow [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) | the postconditions hold | — |

## UC-OTH-48: open event stream

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-48-01 | open event stream: main flow [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) | the postconditions hold | — |

## UC-OTH-51: build google books request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-51-01 | build google books request: main flow [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) | the postconditions hold | — |

## UC-OTH-41: drive fetch changes page

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-41-01 | drive fetch changes page: main flow [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) | the postconditions hold | — |

## UC-OTH-47: tmdb url

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-47-01 | tmdb url: main flow [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) | the postconditions hold | — |

## UC-OTH-52: usgs request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-52-01 | usgs request: main flow [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) | the postconditions hold | — |

## UC-OTH-42: expand folder children

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-42-01 | expand folder children: main flow [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) | the postconditions hold | — |

## UC-OTH-53: test keyed transport pins and does not log key

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-53-01 | test keyed transport pins and does not log key: main flow [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) | the postconditions hold | — |

## UC-OTH-37: list models

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-37-01 | list models: main flow [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) | the postconditions hold | — |

## UC-OTH-43: get page

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-43-01 | get page: main flow [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) | the postconditions hold | — |

## UC-OTH-46: collect world data

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-46-01 | collect world data: main flow [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) | the postconditions hold | — |

## UC-OTH-54: build mal request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-54-01 | build mal request: main flow [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) | the postconditions hold | — |

## UC-OTH-44: youtube fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-44-01 | youtube fetch: main flow [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) | the postconditions hold | — |

## UC-OTH-45: collect fhir observations

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-45-01 | collect fhir observations: main flow [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) | the postconditions hold | — |

