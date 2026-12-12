# Test Scenarios: External Data Collection and News Intelligence

> Coverage is estimated from test names.

## UC-WOR-06: Retrieve country intelligence index scores

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-06-01 | GET /api/v1/intelligence/cii: main flow [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | the postconditions hold | — |
| TS-UC-WOR-06-02 | Exception E1: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-06-03 | Exception E2: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-06-04 | Exception E3: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-06-05 | Exception E4: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-06-06 | Exception E5: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-06-07 | Exception E6: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-06-08 | Exception E7: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | Workspace owner required; no data changed | — |
| TS-UC-WOR-06-09 | Boundary values of countries [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of countries

| Value | Result |
|---|---|
| 31 | accepted [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| 32 | rejected [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |

## UC-WOR-07: Retrieve cross-domain intelligence correlations

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-07-01 | GET /api/v1/intelligence/correlations: main flow [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | the postconditions hold | — |
| TS-UC-WOR-07-02 | Exception E1: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | correlation time bounds must be timezone-aware; no data changed | — |
| TS-UC-WOR-07-03 | Exception E2: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | correlation scope is invalid; no data changed | — |
| TS-UC-WOR-07-04 | Exception E3: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-07-05 | Exception E4: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-07-06 | Exception E5: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-07-07 | Exception E6: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-07-08 | Exception E7: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-07-09 | Exception E8: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-07-10 | Exception E9: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-WOR-07-11 | Exception E10: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Correlation query is invalid; no data changed | — |
| TS-UC-WOR-07-12 | Exception E11: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace ID is required; no data changed | — |
| TS-UC-WOR-07-13 | Exception E12: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-07-14 | Exception E13: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-07-15 | Exception E14: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-WOR-07-16 | Exception E15: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid source ID and positive generation are required; no data changed | — |

## UC-WOR-03: Retrieve the workflow catalog for a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-03-01 | GET /n8n/workflows/catalog: main flow [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | the postconditions hold | — |
| TS-UC-WOR-03-02 | Exception E1: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace ID is required; no data changed | — |
| TS-UC-WOR-03-03 | Exception E2: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-03-04 | Exception E3: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-03-05 | Exception E4: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-03-06 | Exception E5: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-03-07 | Exception E6: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-03-08 | Exception E7: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-03-09 | Exception E8: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-03-10 | Exception E9: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-03-11 | Exception E10: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-WOR-03-12 | Exception E11: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-WOR-03-13 | Exception E12: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | Authentication required; no data changed | — |

## UC-WOR-02: Report the activation state of a source's workflow

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-02-01 | GET /n8n/workflows/{source_id}/activation: main flow [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) | the postconditions hold | — |

## UC-WOR-04: Retrieve managed connector configuration for a workflow source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-04-01 | GET /n8n/workflows/{source_id}/configuration: main flow [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | the postconditions hold | — |
| TS-UC-WOR-04-02 | Exception E1: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace ID is required; no data changed | — |
| TS-UC-WOR-04-03 | Exception E2: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-04-04 | Exception E3: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-04-05 | Exception E4: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-04-06 | Exception E5: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-04-07 | Exception E6: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-04-08 | Exception E7: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-04-09 | Exception E8: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-04-10 | Exception E9: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-04-11 | Exception E10: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-WOR-04-12 | Exception E11: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-WOR-04-13 | Exception E12: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Authentication required; no data changed | — |
| TS-UC-WOR-04-14 | Exception E13: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Source not found; no data changed | — |
| TS-UC-WOR-04-15 | Exception E14: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Source not found; no data changed | — |
| TS-UC-WOR-04-16 | Exception E15: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | This source has no managed connector configuration; no data changed | — |
| TS-UC-WOR-04-17 | Boundary values of citations [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |
| 41 | rejected [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |

## UC-WOR-01: Submit REST sample for workflow source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-01-01 | POST /n8n/workflows/{source_id}/rest-sample: main flow [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) | the postconditions hold | — |

## UC-WOR-09: Validate a source workflow draft

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-09-01 | POST /n8n/workflows/{source_id}/validate-draft: main flow [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | the postconditions hold | — |
| TS-UC-WOR-09-02 | Exception E1: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace ID is required; no data changed | — |
| TS-UC-WOR-09-03 | Exception E2: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-09-04 | Exception E3: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-09-05 | Exception E4: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-09-06 | Exception E5: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-09-07 | Exception E6: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-09-08 | Exception E7: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-09-09 | Exception E8: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-09-10 | Exception E9: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-09-11 | Exception E10: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-WOR-09-12 | Exception E11: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-WOR-09-13 | Exception E12: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Authentication required; no data changed | — |
| TS-UC-WOR-09-14 | Exception E13: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Source not found; no data changed | — |
| TS-UC-WOR-09-15 | Exception E14: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Active packaged connector required; no data changed | — |
| TS-UC-WOR-09-16 | Exception E15: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Source generation changed; reload before validating; no data changed | — |
| TS-UC-WOR-09-17 | Boundary values of Rule name [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-WOR-09-18 | Boundary values of citations [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 1 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 160 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 161 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 41 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |

## UC-WOR-05: Update workflow configuration for a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-05-01 | PUT /n8n/workflows/{source_id}/configuration: main flow [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | the postconditions hold | — |
| TS-UC-WOR-05-02 | Exception E1: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid workspace ID is required; no data changed | — |
| TS-UC-WOR-05-03 | Exception E2: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-05-04 | Exception E3: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-05-05 | Exception E4: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WOR-05-06 | Exception E5: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A positive membership revision is required; no data changed | — |
| TS-UC-WOR-05-07 | Exception E6: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | Instance operator identity is required; no data changed | — |
| TS-UC-WOR-05-08 | Exception E7: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid workspace owner is required; no data changed | — |
| TS-UC-WOR-05-09 | Exception E8: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WOR-05-10 | Exception E9: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A positive actor ID is required; no data changed | — |
| TS-UC-WOR-05-11 | Exception E10: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-WOR-05-12 | Exception E11: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-WOR-05-13 | Exception E12: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | Authentication required; no data changed | — |
| TS-UC-WOR-05-14 | Exception E13: guard [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | Source not found; no data changed | — |
| TS-UC-WOR-05-15 | Boundary values of New milestone [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-WOR-05-16 | Role workspace context with role owner without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-17 | Role workspace read without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-18 | Role WorkspaceWrite without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-19 | Role admin viewer without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-20 | Role admin_viewer without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-21 | Role administrator viewer without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-22 | Role browser.owner_principal without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-23 | Role instance operator without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | likely covered by test_put_configuration_403_for_non_operator [connectors/test_local_service_operator_only.py:39-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_local_service_operator_only.py#L39-L62) |
| TS-UC-WOR-05-24 | Role instance_admin without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-25 | Role instance_operator without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-26 | Role member without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-27 | Role non-admin viewer without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-28 | Role owner without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-29 | Role owner or admin_viewer role without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |
| TS-UC-WOR-05-30 | Role owner read admission for rest-sample without permission [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) | action denied, no data changed | — |

### Boundary values of New milestone

| Value | Result |
|---|---|
| 500 | accepted [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| 501 | rejected [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |

## UC-WOR-08: Validate a source's workflow definition

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WOR-08-01 | POST /n8n/workflows/{source_id}/validate: main flow [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) | the postconditions hold | — |

