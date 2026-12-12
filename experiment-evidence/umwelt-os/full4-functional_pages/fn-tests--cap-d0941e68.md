# Test Scenarios: Personal Knowledge and Data Collection

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-OTH-12: Consume chat response messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-12-01 | chat:response:&lt;response_id&gt;: main flow [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) | the postconditions hold | — |

## UC-OTH-13: news.document.ready

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-13-01 | news.document.ready: main flow [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) | the postconditions hold | — |

## UC-OTH-27: Consume workspace realtime messages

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

## UC-OTH-21: GET /api/v1/auth/sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-21-01 | GET /api/v1/auth/sessions: main flow [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | — |
| TS-UC-OTH-21-02 | Boundary values of Row citations [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| 41 | rejected [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## UC-OTH-11: Retrieve knowledge change feed

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-11-01 | GET /api/v1/knowledge/changes: main flow [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) | the postconditions hold | — |

## UC-OTH-19: Read the workspace search index

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-19-01 | GET /api/v1/search/index: main flow [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | the postconditions hold | — |
| TS-UC-OTH-19-02 | Exception E1: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-19-03 | Exception E2: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-19-04 | Exception E3: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-19-05 | Exception E4: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-19-06 | Exception E5: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-19-07 | Exception E6: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-19-08 | Exception E7: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-19-09 | Exception E8: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-19-10 | Exception E9: guard [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) | Workspace owner required; no data changed | — |

## UC-OTH-22: View workspace timeline

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-22-01 | GET /api/v1/timeline: main flow [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) | the postconditions hold | — |

## UC-OTH-02: Serve generated UI frame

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
| TS-UC-OTH-18-02 | Exception E1: guard [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) | Display preferences are unavailable; no data changed | — |
| TS-UC-OTH-18-03 | Exception E2: guard [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) | ; no data changed | — |

## UC-OTH-03: Request system metrics

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-03-01 | GET /metrics: main flow [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | the postconditions hold | — |
| TS-UC-OTH-03-02 | Exception E1: guard [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) | unauthorized; no data changed | — |

## UC-OTH-29: GET /n8n/workflows/{source_id}/coingecko/coins shared quota deferral

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-29-01 | GET /n8n/workflows/{source_id}/coingecko/coins: main flow [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | the postconditions hold | — |
| TS-UC-OTH-29-02 | Exception E1: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-29-03 | Exception E2: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-29-04 | Exception E3: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-29-05 | Exception E4: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-29-06 | Exception E5: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-29-07 | Exception E6: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace owner required; no data changed | — |
| TS-UC-OTH-29-08 | Exception E7: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-29-09 | Exception E8: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-29-10 | Exception E9: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-29-11 | Exception E10: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-29-12 | Exception E11: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OTH-29-13 | Exception E12: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OTH-29-14 | Exception E13: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OTH-29-15 | Exception E14: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-OTH-29-16 | Exception E15: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-OTH-29-17 | Exception E16: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Authentication required; no data changed | — |
| TS-UC-OTH-29-18 | Exception E17: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Authentication required; no data changed | — |
| TS-UC-OTH-29-19 | Exception E18: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Authentication required; no data changed | — |
| TS-UC-OTH-29-20 | Exception E19: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace not found; no data changed | — |
| TS-UC-OTH-29-21 | Exception E20: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace not found; no data changed | — |
| TS-UC-OTH-29-22 | Exception E21: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace not found; no data changed | — |
| TS-UC-OTH-29-23 | Exception E22: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Authentication required; no data changed | — |
| TS-UC-OTH-29-24 | Exception E23: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace not found; no data changed | — |
| TS-UC-OTH-29-25 | Exception E24: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace not found; no data changed | — |
| TS-UC-OTH-29-26 | Exception E25: guard [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | Workspace membership changed; no data changed | — |
| TS-UC-OTH-29-27 | Boundary values of Task q [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OTH-29-28 | Boundary values of Row citations [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) | values inside the bounds are accepted, values outside are rejected | — |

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

## UC-OTH-23: POST /github/webhook

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-23-01 | POST /github/webhook: main flow [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | the postconditions hold | — |
| TS-UC-OTH-23-02 | Exception E1: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook receiver is unavailable; no data changed | — |
| TS-UC-OTH-23-03 | Exception E2: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook requires application/json; no data changed | — |
| TS-UC-OTH-23-04 | Exception E3: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook headers are invalid; no data changed | — |
| TS-UC-OTH-23-05 | Exception E4: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-23-06 | Exception E5: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-23-07 | Exception E6: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-23-08 | Exception E7: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-23-09 | Exception E8: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-23-10 | Exception E9: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Model gateway error ({upstream reason(exc)}); no data changed | — |
| TS-UC-OTH-23-11 | Exception E10: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Gateway rejected capability; no data changed | — |
| TS-UC-OTH-23-12 | Exception E11: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook body exceeds 256 KiB; no data changed | — |
| TS-UC-OTH-23-13 | Exception E12: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook signature is invalid; no data changed | — |
| TS-UC-OTH-23-14 | Exception E13: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook payload is invalid; no data changed | — |
| TS-UC-OTH-23-15 | Exception E14: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Webhook unavailable; no data changed | — |
| TS-UC-OTH-23-16 | Exception E15: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Duplicate module id; no data changed | — |
| TS-UC-OTH-23-17 | Exception E16: guard [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-OTH-23-18 | Exception E17: guard (only when `raw_length is not None`) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook length is invalid; no data changed | — |
| TS-UC-OTH-23-19 | Exception E18: guard (only when `raw_length is not None`) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook body exceeds 256 KiB; no data changed | — |
| TS-UC-OTH-23-20 | Exception E19: guard (only when `exc.status_code == 429`) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | ; no data changed | — |
| TS-UC-OTH-23-21 | Exception E20: guard (only when `isinstance(node, dict)`) [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) | GitHub webhook payload is invalid; no data changed | — |

## UC-OTH-16: every 15 s Connector Admission Slot

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-16-01 | every 15 s: main flow [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | the postconditions hold | likely covered by test_dispatch_due_collections_checks_connectors_module [connectors/test_module_gate.py:33-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_module_gate.py#L33-L61) |
| TS-UC-OTH-16-02 | Exception E1: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace ID is required | — |
| TS-UC-OTH-16-03 | Exception E2: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive actor ID is required | — |
| TS-UC-OTH-16-04 | Exception E3: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive membership revision is required | — |
| TS-UC-OTH-16-05 | Exception E4: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source identity and generation must be supplied together | — |
| TS-UC-OTH-16-06 | Exception E5: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid source ID and positive generation are required | — |
| TS-UC-OTH-16-07 | Exception E6: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace owner is required | — |
| TS-UC-OTH-16-08 | Exception E7: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A positive actor ID is required | — |
| TS-UC-OTH-16-09 | Exception E8: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | A valid workspace and membership role are required | — |
| TS-UC-OTH-16-10 | Exception E9: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Authentication required | — |
| TS-UC-OTH-16-11 | Exception E10: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Workspace owner required | — |
| TS-UC-OTH-16-12 | Exception E11: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Explicit configured multi-workspace flag is required | — |
| TS-UC-OTH-16-13 | Exception E12: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Duplicate module id | — |
| TS-UC-OTH-16-14 | Exception E13: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Module {descriptor.id} has missing dependencies | — |
| TS-UC-OTH-16-15 | Exception E14: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source not found | — |
| TS-UC-OTH-16-16 | Exception E15: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Enable this source from connector settings before collecting | — |
| TS-UC-OTH-16-17 | Exception E16: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Connector collection fence is stale | — |
| TS-UC-OTH-16-18 | Exception E17: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Action required: {schedule.blocked_error_code} | — |
| TS-UC-OTH-16-19 | Exception E18: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |  | — |
| TS-UC-OTH-16-20 | Exception E19: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Provider asked to retry later | — |
| TS-UC-OTH-16-21 | Exception E20: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Enter a source name. | — |
| TS-UC-OTH-16-22 | Exception E21: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |  | — |
| TS-UC-OTH-16-23 | Exception E22: guard [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Source created. Configuration can be saved and enabled separately. | — |
| TS-UC-OTH-16-24 | Exception E23: guard (only when `trigger == "scheduled"`) [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) | Collection is not due | — |

## UC-OTH-28: Record hourly maintenance summary

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-28-01 | hourly: main flow [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | the postconditions hold | — |
| TS-UC-OTH-28-02 | Exception E1: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | ; no data changed | — |
| TS-UC-OTH-28-03 | Exception E2: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OTH-28-04 | Exception E3: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OTH-28-05 | Exception E4: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-OTH-28-06 | Exception E5: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-28-07 | Exception E6: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-28-08 | Exception E7: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Instance operator identity is required; no data changed | — |
| TS-UC-OTH-28-09 | Exception E8: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-28-10 | Exception E9: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OTH-28-11 | Exception E10: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Authentication required; no data changed | — |
| TS-UC-OTH-28-12 | Exception E11: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-13 | Exception E12: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-14 | Exception E13: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Authentication required; no data changed | — |
| TS-UC-OTH-28-15 | Exception E14: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-16 | Exception E15: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-17 | Exception E16: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace membership changed; no data changed | — |
| TS-UC-OTH-28-18 | Exception E17: guard [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace membership changed; no data changed | — |
| TS-UC-OTH-28-19 | Exception E18: guard (only when `isinstance(scope, AdminWorkspaceReadContext)`) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-20 | Exception E19: guard (only when `isinstance(scope, AdminWorkspaceReadContext)`) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace access fence changed; no data changed | likely covered by test_maintenance_redacts_per_workspace_with_owner_scope [observability/test_operator_scope.py:207-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_operator_scope.py#L207-L254) |
| TS-UC-OTH-28-21 | Exception E20: guard (only when `isinstance(scope, InternalJobScope)`) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | Workspace not found; no data changed | — |
| TS-UC-OTH-28-22 | Boundary values of Dashboard revision [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Dashboard revision

| Value | Result |
|---|---|
| 0 | rejected [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| 1 | accepted [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |

## UC-OTH-20: Dispatch scheduled collection requests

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
| TS-UC-OTH-17-03 | Exception E2: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | Weather provider unavailable; no data changed | — |
| TS-UC-OTH-17-04 | Exception E3: guard [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) | Display preferences are unavailable; no data changed | — |

## UC-OTH-07: drive snapshot phase

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-07-01 | drive snapshot phase: main flow [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | the postconditions hold | likely covered by test_gmail_snapshot_skips_attachments_and_commits_history_cursor [connectors/test_native_source_adapters.py:30-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L30-L88); likely covered by test_drive_exports_google_docs_and_advances_changes_token_with_snapshot [connectors/test_native_source_adapters.py:219-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L219-L256); likely covered by test_home_assistant_snapshot_resumes_with_scope_bound_cursor [connectors/test_native_source_adapters.py:397-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L397-L440) |
| TS-UC-OTH-07-02 | Exception E1: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | asyncio reported process exit without a return code; no data changed | likely covered by test_process_wait_and_exit [tools/test_mcp_stdio.py:91-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_stdio.py#L91-L102) |
| TS-UC-OTH-07-03 | Exception E2: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-04 | Exception E3: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-05 | Exception E4: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-OTH-07-06 | Exception E5: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-07 | Exception E6: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-08 | Exception E7: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_non_ascii_or_spaced_password_rejected [core/test_chat_sql_provision.py:38-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_chat_sql_provision.py#L38-L82); likely covered by test_collect_source_commits_before_running [automations/test_action_step.py:1050-1067](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L1050-L1067); likely covered by test_non_denial_error_skips_workspace_and_continues [automations/test_scope.py:275-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_scope.py#L275-L305); likely covered by test_start_agent_locks_fence_before_run_and_sources_and_drift_is_transient [automations/test_scope.py:629-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_scope.py#L629-L682); likely covered by test_structured_documents_rank_per_source [chat/test_db_query.py:332-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L332-L346); likely covered by test_allowed_sources_fails_closed_on_provided_scope [chat/test_db_query.py:714-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L714-L738); likely covered by test_structured_documents_rank_phrase_matches_first_within_source [chat/test_db_query.py:828-843](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L828-L843); likely covered by test_allowed_sources_requires_provider_and_reports_overflow [chat/test_db_query_backlog.py:104-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query_backlog.py#L104-L126); likely covered by test_source_fences_are_one_batched_query [chat/test_flush_revalidation_budget.py:130-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L130-L190); likely covered by test_non_2xx_and_redirect_are_provider_error [chat/test_web_search.py:205-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_web_search.py#L205-L213); likely covered by test_reddit_uses_read_endpoint_and_returns_source_link_cursor [connectors/test_native_source_adapters.py:441-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_source_adapters.py#L441-L483); likely covered by test_operator_review_route_rejects_non_operator_before_any_write [connectors/test_provider_terms.py:329-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L329-L350); likely covered by test_scheduler_rolls_back_and_skips_terms_ineligible_source [connectors/test_terms_ineligible_callers.py:172-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_terms_ineligible_callers.py#L172-L215); likely covered by test_collection_fence_orders_access_source_provisioning [connectors/test_w2_scope_callers.py:246-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_w2_scope_callers.py#L246-L285); likely covered by test_preset_apply_validates_slot_sources [dashboard/test_gadgets_templates.py:86-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_gadgets_templates.py#L86-L120); likely covered by test_count_source_gadgets_carries_workspace_predicate_in_both_subqueries [dashboard/test_highlight_rules_t6a.py:443-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L443-L462); likely covered by test_non_rate_limit_gateway_error_still_fails_batch [search/test_embed_batch.py:422-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L422-L438); likely covered by test_build_job_skips_a_missing_or_non_running_generation [search/test_hnsw_concurrent_build.py:397-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_hnsw_concurrent_build.py#L397-L421); likely covered by test_non_http_scope_closed [tools/test_mcp_auth.py:234-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_auth.py#L234-L245); likely covered by test_many_evaluates_rows_against_one_source_read [tools/test_native_fences_many.py:30-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_native_fences_many.py#L30-L55) |
| TS-UC-OTH-07-09 | Exception E8: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Alpha Vantage daily equities; no data changed | — |
| TS-UC-OTH-07-10 | Exception E9: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-07-11 | Exception E10: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-07-12 | Exception E11: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model request denied by privacy policy; no data changed | likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-OTH-07-13 | Exception E12: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-07-14 | Exception E13: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-07-15 | Exception E14: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Model gateway error ({upstream reason(exc)}); no data changed | — |
| TS-UC-OTH-07-16 | Exception E15: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | Gateway rejected capability; no data changed | — |
| TS-UC-OTH-07-17 | Exception E16: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_stream_error_status_before_first_chunk_maps_to_gateway_error [core/test_anthropic_transport.py:194-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_anthropic_transport.py#L194-L209); likely covered by test_metrics_use_route_template_and_status_class [core/test_errors.py:136-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_errors.py#L136-L182); likely covered by test_telegram_ceilings_and_conflict_status_codes [connectors/test_native_collectors.py:297-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_collectors.py#L297-L385); likely covered by test_redirect_is_not_followed_and_429_keeps_full_retry_after [connectors/test_rest_provider.py:184-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_rest_provider.py#L184-L208); likely covered by test_purge_status_resolves_job_scope_before_reading [observability/test_operator_scope.py:98-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_operator_scope.py#L98-L143) |
| TS-UC-OTH-07-18 | Exception E17: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-19 | Exception E18: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-20 | Exception E19: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-21 | Exception E20: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | likely covered by test_small_gzip_body_is_decoded_and_unknown_encoding_refused [connectors/test_native_web_mcp.py:75-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_web_mcp.py#L75-L120) |
| TS-UC-OTH-07-22 | Exception E21: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-23 | Exception E22: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-24 | Exception E23: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-25 | Exception E24: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |
| TS-UC-OTH-07-26 | Exception E25: guard [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) | ; no data changed | — |

## UC-OTH-15: Decide action

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-15-01 | decide action: main flow [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) | the postconditions hold | — |
| TS-UC-OTH-15-02 | Exception E1: guard [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) | ; no data changed | — |

## UC-OTH-09: Send messaging bot call

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-09-01 | telegram call: main flow [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | the postconditions hold | — |
| TS-UC-OTH-09-02 | Exception E1: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | ; no data changed | — |
| TS-UC-OTH-09-03 | Exception E2: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | A valid workspace ID is required; no data changed | — |
| TS-UC-OTH-09-04 | Exception E3: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | A valid workspace owner is required; no data changed | — |
| TS-UC-OTH-09-05 | Exception E4: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original provider Source/configuration changed; no data changed | — |
| TS-UC-OTH-09-06 | Exception E5: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original world credential changed; no data changed | — |
| TS-UC-OTH-09-07 | Exception E6: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original collection reservation changed; no data changed | — |
| TS-UC-OTH-09-08 | Exception E7: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-09-09 | Exception E8: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model capacity is unavailable; no data changed | — |
| TS-UC-OTH-09-10 | Exception E9: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OTH-09-11 | Exception E10: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-OTH-09-12 | Exception E11: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model gateway stream failed; no data changed | — |
| TS-UC-OTH-09-13 | Exception E12: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Model gateway error ({upstream reason(exc)}); no data changed | — |
| TS-UC-OTH-09-14 | Exception E13: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Gateway rejected capability; no data changed | — |
| TS-UC-OTH-09-15 | Exception E14: guard [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | ; no data changed | — |
| TS-UC-OTH-09-16 | Exception E15: guard (only when `native_snapshot is not None`) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original native credential changed; no data changed | — |
| TS-UC-OTH-09-17 | Exception E16: guard (only when `github_fence is not None`) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | Original GitHub grant changed; no data changed | — |
| TS-UC-OTH-09-18 | Exception E17: guard (only when `exc.status_code == 429`) [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) | ; no data changed | — |

## UC-OTH-04: Create a knowledge item

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-04-01 | create: main flow [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) | the postconditions hold | — |

## UC-OTH-06: Handle browser control callback

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-06-01 | browser control callback: main flow [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) | the postconditions hold | — |

## UC-OTH-08: Wake packaged collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-08-01 | post wake: main flow [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) | the postconditions hold | — |

## UC-OTH-05: Choose an offered option on the pick phone screen

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-05-01 | choose: main flow [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | the postconditions hold | — |
| TS-UC-OTH-05-02 | Exception E1: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-03 | Exception E2: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-04 | Exception E3: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-05 | Exception E4: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |
| TS-UC-OTH-05-06 | Exception E5: guard [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) | ; no data changed | — |

## UC-OTH-01: Keep assistant theme preference

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-01-01 | Keep: main flow [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | the postconditions hold | — |
| TS-UC-OTH-01-02 | Exception E1: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | ; no data changed | — |
| TS-UC-OTH-01-03 | Exception E2: guard [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) | Authentication required; no data changed | — |

## UC-OTH-26: Test connector connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OTH-26-01 | Test connection: main flow [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) | the postconditions hold | — |
| TS-UC-OTH-26-02 | Exception E1: guard [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) | ; no data changed | — |

## UC-OTH-30: Upload document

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

