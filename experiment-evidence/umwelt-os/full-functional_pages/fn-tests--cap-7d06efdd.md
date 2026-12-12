# Test Scenarios: External data source collection and ingestion

> Coverage is estimated from test names.

## UC-MODU-06: Retrieve an agent profile

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-06-01 | GET /api/v1/agents/profiles/{profile_id}: main flow [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | the postconditions hold | — |
| TS-UC-MODU-06-02 | Exception E1: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-06-03 | Exception E2: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-06-04 | Exception E3: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-06-05 | Exception E4: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-06-06 | Exception E5: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-06-07 | Exception E6: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-06-08 | Exception E7: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-06-09 | Exception E8: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-06-10 | Exception E9: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-MODU-06-11 | Exception E10: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MODU-06-12 | Exception E11: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-MODU-06-13 | Exception E12: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Duplicate module id; no data changed | — |
| TS-UC-MODU-06-14 | Exception E13: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-MODU-06-15 | Exception E14: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Authentication required; no data changed | — |
| TS-UC-MODU-06-16 | Exception E15: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Explicit configured multi-workspace flag is required; no data changed | — |

## UC-MODU-05: Collect RSS records for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-05-01 | GET /api/v1/connectors/sources/{source_id}/rss: main flow [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | the postconditions hold | — |
| TS-UC-MODU-05-02 | Exception E1: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-05-03 | Exception E2: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-05-04 | Exception E3: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-05-05 | Exception E4: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-05-06 | Exception E5: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-05-07 | Exception E6: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-05-08 | Exception E7: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-05-09 | Exception E8: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-05-10 | Exception E9: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Source not found; no data changed | — |
| TS-UC-MODU-05-11 | Exception E10: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | ; no data changed | — |
| TS-UC-MODU-05-12 | Exception E11: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Connector collection fence is stale; no data changed | — |
| TS-UC-MODU-05-13 | Exception E12: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-05-14 | Exception E13: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-05-15 | Exception E14: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-05-16 | Exception E15: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) | A positive actor ID is required; no data changed | — |

## UC-MODU-02: Record a no-change collection result for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-02-01 | POST /api/v1/connectors/sources/{source_id}/no-changes: main flow [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | the postconditions hold | — |
| TS-UC-MODU-02-02 | Exception E1: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-02-03 | Exception E2: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-02-04 | Exception E3: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-02-05 | Exception E4: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-02-06 | Exception E5: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-02-07 | Exception E6: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-02-08 | Exception E7: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-02-09 | Exception E8: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-02-10 | Exception E9: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source not found; no data changed | — |
| TS-UC-MODU-02-11 | Exception E10: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | ; no data changed | — |
| TS-UC-MODU-02-12 | Exception E11: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Connector collection fence is stale; no data changed | — |
| TS-UC-MODU-02-13 | Exception E12: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-02-14 | Exception E13: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-02-15 | Exception E14: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-02-16 | Exception E15: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive actor ID is required; no data changed | — |

## UC-MODU-04: Submit provider fetch request for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-04-01 | POST /api/v1/connectors/sources/{source_id}/provider-fetch: main flow [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | the postconditions hold | — |
| TS-UC-MODU-04-02 | Exception E1: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | next_eligible_at must be timezone-aware; no data changed | — |
| TS-UC-MODU-04-03 | Exception E2: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-04-04 | Exception E3: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-04-05 | Exception E4: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-04-06 | Exception E5: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-04-07 | Exception E6: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-04-08 | Exception E7: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-04-09 | Exception E8: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-04-10 | Exception E9: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-04-11 | Exception E10: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source not found; no data changed | — |
| TS-UC-MODU-04-12 | Exception E11: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-04-13 | Exception E12: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-04-14 | Exception E13: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Authentication required; no data changed | — |
| TS-UC-MODU-04-15 | Exception E14: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Workspace owner required; no data changed | — |
| TS-UC-MODU-04-16 | Exception E15: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Explicit configured multi-workspace flag is required; no data changed | — |

## UC-MODU-07: Sync a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-07-01 | POST /api/v1/connectors/sources/{source_id}/sync: main flow [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | the postconditions hold | — |
| TS-UC-MODU-07-02 | Exception E1: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-07-03 | Exception E2: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-07-04 | Exception E3: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-07-05 | Exception E4: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-07-06 | Exception E5: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-07-07 | Exception E6: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-07-08 | Exception E7: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-07-09 | Exception E8: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-07-10 | Exception E9: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source not found; no data changed | — |
| TS-UC-MODU-07-11 | Exception E10: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | ; no data changed | — |
| TS-UC-MODU-07-12 | Exception E11: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Connector collection fence is stale; no data changed | — |
| TS-UC-MODU-07-13 | Exception E12: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-07-14 | Exception E13: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-07-15 | Exception E14: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-07-16 | Exception E15: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-07-17 | Boundary values of sourcegeneration [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-MODU-07-18 | Boundary values of connectorrevision [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-MODU-07-19 | Boundary values of batchkey [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-MODU-07-20 | Boundary values of cursorafter [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-MODU-07-21 | Boundary values of records [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of sourcegeneration

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of connectorrevision

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of batchkey

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 255 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 256 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of cursorafter

| Value | Result |
|---|---|
| 4096 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 4097 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of records

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 500 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 501 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

## UC-MODU-11: Validate a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-11-01 | POST /api/v1/connectors/sources/{source_id}/validate: main flow [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | the postconditions hold | — |
| TS-UC-MODU-11-02 | Exception E1: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-11-03 | Exception E2: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-11-04 | Exception E3: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-11-05 | Exception E4: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-11-06 | Exception E5: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-11-07 | Exception E6: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-11-08 | Exception E7: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-11-09 | Exception E8: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source collector authentication required; no data changed | — |
| TS-UC-MODU-11-10 | Exception E9: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source not found; no data changed | — |
| TS-UC-MODU-11-11 | Exception E10: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | ; no data changed | — |
| TS-UC-MODU-11-12 | Exception E11: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Connector validation fence is stale; no data changed | — |
| TS-UC-MODU-11-13 | Exception E12: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-11-14 | Exception E13: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-11-15 | Exception E14: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-11-16 | Exception E15: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-11-17 | Boundary values of Rule name [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 1 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 160 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 161 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |

## UC-MODU-03: nightly Content Translation Job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-03-01 | nightly: main flow [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) | the postconditions hold | — |

## UC-MODU-01: Translate brief text into a chosen language

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-01-01 | Translate to {language}: main flow [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | the postconditions hold | — |
| TS-UC-MODU-01-02 | Exception E1: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Workspace context is unavailable; no data changed | — |
| TS-UC-MODU-01-03 | Exception E2: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | ; no data changed | — |
| TS-UC-MODU-01-04 | Exception E3: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-01-05 | Exception E4: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-01-06 | Exception E5: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Duplicate item references; no data changed | — |
| TS-UC-MODU-01-07 | Exception E6: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | live_event items require source; no data changed | — |
| TS-UC-MODU-01-08 | Exception E7: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-01-09 | Exception E8: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-01-10 | Exception E9: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-01-11 | Exception E10: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Authentication required; no data changed | — |
| TS-UC-MODU-01-12 | Exception E11: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Too many translation batches; no data changed | — |
| TS-UC-MODU-01-13 | Exception E12: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Translation queue is full; no data changed | — |
| TS-UC-MODU-01-14 | Exception E13: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Authentication required | — |

## UC-MODU-09: Save retention settings for module lifecycle

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-09-01 | use lifecycle settings controller RetentionSettingsRecord: main flow [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | the postconditions hold | — |
| TS-UC-MODU-09-02 | Exception E1: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | ; no data changed | — |
| TS-UC-MODU-09-03 | Exception E2: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-09-04 | Exception E3: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-09-05 | Exception E4: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-09-06 | Exception E5: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-09-07 | Exception E6: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-09-08 | Exception E7: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-09-09 | Exception E8: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-09-10 | Exception E9: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-09-11 | Exception E10: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required; no data changed | — |
| TS-UC-MODU-09-12 | Exception E11: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace owner required; no data changed | — |
| TS-UC-MODU-09-13 | Exception E12: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Explicit configured multi-workspace flag is required; no data changed | — |
| TS-UC-MODU-09-14 | Exception E13: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-09-15 | Exception E14: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-09-16 | Exception E15: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-09-17 | Role OwnerWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-18 | Role workspace context with role owner without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-19 | Role workspace read without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-20 | Role WorkspaceWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-21 | Role admin viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-22 | Role admin_viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-23 | Role administrator viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-24 | Role browser.owner_principal without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-25 | Role instance operator without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-26 | Role instance_admin without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-27 | Role instance_operator without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-28 | Role member without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-29 | Role non-admin viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-MODU-09-30 | Role owner or admin_viewer role without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |

## UC-MODU-08: Save translation settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-08-01 | save translation settings TranslationSettingsRecord: main flow [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | the postconditions hold | — |
| TS-UC-MODU-08-02 | Exception E1: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | ; no data changed | likely covered by test_stale_revision_is_409 [translations/test_translations.py:110-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_translations.py#L110-L119) |
| TS-UC-MODU-08-03 | Exception E2: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-08-04 | Exception E3: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-08-05 | Exception E4: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-08-06 | Exception E5: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-MODU-08-07 | Exception E6: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace owner required; no data changed | — |
| TS-UC-MODU-08-08 | Exception E7: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-08-09 | Exception E8: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-08-10 | Exception E9: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Instance operator identity is required; no data changed | — |
| TS-UC-MODU-08-11 | Exception E10: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-08-12 | Exception E11: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MODU-08-13 | Exception E12: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-08-14 | Exception E13: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MODU-08-15 | Exception E14: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MODU-08-16 | Exception E15: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Translation settings could not be initialized | — |
| TS-UC-MODU-08-17 | status is blocked [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | action rejected, no data changed | likely covered by test_disable_bumps_revision_and_blocks_pending [translations/test_translations.py:122-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_translations.py#L122-L140) |
| TS-UC-MODU-08-18 | status is ready [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | action rejected, no data changed | — |

## UC-MODU-10: Translate workspace content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-10-01 | Translate: main flow [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | the postconditions hold | — |
| TS-UC-MODU-10-02 | Exception E1: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | ; no data changed | — |
| TS-UC-MODU-10-03 | Exception E2: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Duplicate item references; no data changed | — |
| TS-UC-MODU-10-04 | Exception E3: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | live_event items require source; no data changed | — |
| TS-UC-MODU-10-05 | Exception E4: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A positive actor ID is required; no data changed | — |
| TS-UC-MODU-10-06 | Exception E5: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MODU-10-07 | Exception E6: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A positive membership revision is required; no data changed | — |
| TS-UC-MODU-10-08 | Exception E7: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Authentication required; no data changed | — |
| TS-UC-MODU-10-09 | Exception E8: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace ID is required; no data changed | — |
| TS-UC-MODU-10-10 | Exception E9: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace owner is required; no data changed | — |
| TS-UC-MODU-10-11 | Exception E10: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Too many translation batches; no data changed | — |
| TS-UC-MODU-10-12 | Exception E11: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Translation queue is full; no data changed | — |
| TS-UC-MODU-10-13 | Exception E12: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Authentication required | — |

## UC-MODU-12: View/Search ModuleLifecycleRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MODU-12-01 | View/Search ModuleLifecycleRecord: main flow [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) | the postconditions hold | — |

