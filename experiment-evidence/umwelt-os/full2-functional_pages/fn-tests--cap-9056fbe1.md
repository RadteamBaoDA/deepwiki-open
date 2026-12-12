# Test Scenarios: Workspace knowledge capture and grounded chat

> Coverage is estimated from test names.

## UC-OWN-13: GET /api/v1/auth/setup-status Share document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-13-01 | GET /api/v1/auth/setup-status: main flow [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | the postconditions hold | — |
| TS-UC-OWN-13-02 | Boundary values of Row citations [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| 41 | rejected [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |

## UC-OWN-10: Retrieve chat templates for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-10-01 | GET /api/v1/chat/templates: main flow [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | the postconditions hold | — |
| TS-UC-OWN-10-02 | Exception E1: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-10-03 | Exception E2: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-10-04 | Exception E3: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-10-05 | Exception E4: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-10-06 | Exception E5: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | Workspace not found; no data changed | — |

## UC-OWN-11: Read agent run activity for a conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-11-01 | GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity: main flow [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | the postconditions hold | — |
| TS-UC-OWN-11-02 | Exception E1: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-11-03 | Exception E2: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-11-04 | Exception E3: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-11-05 | Exception E4: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-11-06 | Exception E5: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Workspace not found; no data changed | — |
| TS-UC-OWN-11-07 | Exception E6: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Workspace owner required; no data changed | — |
| TS-UC-OWN-11-08 | Exception E7: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Conversation not found; no data changed | — |
| TS-UC-OWN-11-09 | Exception E8: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | This temporary conversation has expired; no data changed | — |

## UC-OWN-12: Read live map configuration for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-12-01 | GET /api/v1/live-map/config: main flow [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | the postconditions hold | — |
| TS-UC-OWN-12-02 | Exception E1: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Instance operator identity is required; no data changed | — |
| TS-UC-OWN-12-03 | Exception E2: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-12-04 | Exception E3: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OWN-12-05 | Exception E4: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-12-06 | Exception E5: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-12-07 | Exception E6: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-12-08 | Exception E7: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-12-09 | Exception E8: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-12-10 | Exception E9: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-12-11 | Exception E10: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-12-12 | Exception E11: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-12-13 | Exception E12: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A detached access fence is required; no data changed | — |
| TS-UC-OWN-12-14 | Exception E13: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-12-15 | Exception E14: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-OWN-12-16 | Exception E15: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Exact actor session must belong to the initial account set; no data changed | — |

## UC-OWN-08: Deliver live map events

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-08-01 | GET /api/v1/live-map/events: main flow [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | the postconditions hold | — |
| TS-UC-OWN-08-02 | Exception E1: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Instance operator identity is required; no data changed | — |
| TS-UC-OWN-08-03 | Exception E2: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-08-04 | Exception E3: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OWN-08-05 | Exception E4: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-08-06 | Exception E5: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-08-07 | Exception E6: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-08-08 | Exception E7: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Workspace not found; no data changed | — |
| TS-UC-OWN-08-09 | Exception E8: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | ; no data changed | — |
| TS-UC-OWN-08-10 | Exception E9: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-08-11 | Exception E10: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-08-12 | Exception E11: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-08-13 | Exception E12: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-08-14 | Exception E13: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-08-15 | Exception E14: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A detached access fence is required; no data changed | — |
| TS-UC-OWN-08-16 | Exception E15: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-08-17 | Boundary values of Data Source provider [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | likely covered by test_missing_evidence_reaches_the_provider [core/test_model_gateway.py:715-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_model_gateway.py#L715-L916); likely covered by test_disconnect_during_provider_request_cancels_and_drains_it [dashboard/test_live_map_routes.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L338-L372) |
| TS-UC-OWN-08-18 | Boundary values of country [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OWN-08-19 | Boundary values of owner [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | likely covered by test_admin_server_read_selects_workspace_owner_without_exposing_contact [dashboard/test_live_credentials.py:283-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_credentials.py#L283-L337); likely covered by test_administrator_can_read_live_events_with_owner_scope [dashboard/test_live_map_routes.py:286-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L286-L337) |
| TS-UC-OWN-08-20 | Boundary values of repo [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-OWN-08-21 | Boundary values of cik [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Data Source provider

| Value | Result |
|---|---|
| 0 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 1 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

### Boundary values of country

| Value | Result |
|---|---|
| 3 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 4 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

### Boundary values of owner

| Value | Result |
|---|---|
| 39 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 40 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

### Boundary values of repo

| Value | Result |
|---|---|
| 100 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 101 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

### Boundary values of cik

| Value | Result |
|---|---|
| 10 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 11 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

## UC-OWN-16: Serve live-map weather tiles to external clients

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-16-01 | GET /api/v1/live-map/weather/{layer}/{z}/{x}/{y}: main flow [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | the postconditions hold | — |
| TS-UC-OWN-16-02 | Exception E1: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Instance operator identity is required; no data changed | — |
| TS-UC-OWN-16-03 | Exception E2: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-16-04 | Exception E3: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OWN-16-05 | Exception E4: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-16-06 | Exception E5: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-16-07 | Exception E6: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-16-08 | Exception E7: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | ; no data changed | — |
| TS-UC-OWN-16-09 | Exception E8: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-16-10 | Exception E9: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-16-11 | Exception E10: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-16-12 | Exception E11: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-16-13 | Exception E12: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-16-14 | Exception E13: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A detached access fence is required; no data changed | — |
| TS-UC-OWN-16-15 | Exception E14: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-16-16 | Exception E15: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Discover actor and workspace owner before account admission; no data changed | — |

## UC-OWN-09: GET /api/v1/realtime/snapshot Share document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-09-01 | GET /api/v1/realtime/snapshot: main flow [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | the postconditions hold | — |
| TS-UC-OWN-09-02 | Exception E1: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-09-03 | Exception E2: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-09-04 | Exception E3: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-09-05 | Exception E4: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-09-06 | Exception E5: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-09-07 | Exception E6: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-09-08 | Exception E7: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-09-09 | Exception E8: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-09-10 | Exception E9: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-09-11 | Exception E10: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | ; no data changed | — |
| TS-UC-OWN-09-12 | Exception E11: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Workspace not found; no data changed | — |
| TS-UC-OWN-09-13 | Exception E12: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-09-14 | Exception E13: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-09-15 | Exception E14: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-09-16 | Exception E15: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A typed replay scope is required; no data changed | — |

## UC-OWN-04: Submit an agent read crawl request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-04-01 | POST /agent-reads/instance/crawl: main flow [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | the postconditions hold | — |
| TS-UC-OWN-04-02 | Exception E1: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Only credential-free HTTP(S) URLs are allowed; no data changed | — |
| TS-UC-OWN-04-03 | Exception E2: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | URL resolves to a non-public address; no data changed | — |
| TS-UC-OWN-04-04 | Exception E3: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Web URL has no host; no data changed | — |
| TS-UC-OWN-04-05 | Exception E4: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | ; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-OWN-04-06 | Exception E5: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Web host did not resolve to a public address; no data changed | — |
| TS-UC-OWN-04-07 | Exception E6: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | ; no data changed | — |
| TS-UC-OWN-04-08 | Exception E7: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Web redirect has no location; no data changed | — |
| TS-UC-OWN-04-09 | Exception E8: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Web redirect limit exceeded; no data changed | — |
| TS-UC-OWN-04-10 | Exception E9: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Web response was not received; no data changed | — |
| TS-UC-OWN-04-11 | Exception E10: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | _BROWSER_LIMIT_DETAIL; no data changed | — |
| TS-UC-OWN-04-12 | Exception E11: guard [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | _BROWSER_LIMIT_DETAIL; no data changed | — |
| TS-UC-OWN-04-13 | Exception E12: validation [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Browser request arguments are invalid; no data changed | — |
| TS-UC-OWN-04-14 | Exception E13: validation [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) | Packaged collection wake timeout is out of range; no data changed | — |

## UC-OWN-05: Preview an RSS feed through the browser service

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-05-01 | POST /agent-reads/instance/rss: main flow [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | the postconditions hold | — |
| TS-UC-OWN-05-02 | Exception E1: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | A browser job is already running; no data changed | — |
| TS-UC-OWN-05-03 | Exception E2: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Only credential-free HTTP(S) URLs are allowed; no data changed | — |
| TS-UC-OWN-05-04 | Exception E3: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | URL resolves to a non-public address; no data changed | — |
| TS-UC-OWN-05-05 | Exception E4: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-OWN-05-06 | Exception E5: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OWN-05-07 | Exception E6: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184); likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-OWN-05-08 | Exception E7: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Model capacity is unavailable; no data changed | — |
| TS-UC-OWN-05-09 | Exception E8: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Model request denied by privacy policy; no data changed | — |
| TS-UC-OWN-05-10 | Exception E9: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | Model gateway stream failed; no data changed | — |
| TS-UC-OWN-05-11 | Exception E10: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |
| TS-UC-OWN-05-12 | Exception E11: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |
| TS-UC-OWN-05-13 | Exception E12: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |
| TS-UC-OWN-05-14 | Exception E13: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |
| TS-UC-OWN-05-15 | Exception E14: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |
| TS-UC-OWN-05-16 | Exception E15: guard [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) | ; no data changed | — |

## UC-OWN-03: Approve a pending agent action

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-03-01 | POST /api/v1/approvals/{approval_id}/approve: main flow [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | the postconditions hold | — |
| TS-UC-OWN-03-02 | Exception E1: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-03-03 | Exception E2: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-03-04 | Exception E3: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-03-05 | Exception E4: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-OWN-03-06 | Exception E5: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-03-07 | Exception E6: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-03-08 | Exception E7: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-03-09 | Exception E8: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-03-10 | Exception E9: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-03-11 | Exception E10: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-OWN-03-12 | Exception E11: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-OWN-03-13 | Exception E12: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-OWN-03-14 | Exception E13: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | Approval not found; no data changed | — |
| TS-UC-OWN-03-15 | Exception E14: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | Approval action changed; reload before deciding; no data changed | — |
| TS-UC-OWN-03-16 | Exception E15: guard [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | WEBHOOK_PROFILES must contain at most 32 aliases; no data changed | — |
| TS-UC-OWN-03-17 | status is approved [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | action rejected, no data changed | likely covered by test_metrics_use_route_template_and_status_class [core/test_errors.py:136-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_errors.py#L136-L182); likely covered by test_run_approved_write_hands_principal_scope_to_perform [agents/test_scope.py:292-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L292-L312); likely covered by test_approved_webhook_clears_digest_and_sends [automations/test_action_step.py:316-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L316-L470); likely covered by test_telegram_ceilings_and_conflict_status_codes [connectors/test_native_collectors.py:297-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_collectors.py#L297-L385); likely covered by test_purge_status_resolves_job_scope_before_reading [observability/test_operator_scope.py:98-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_operator_scope.py#L98-L143) |
| TS-UC-OWN-03-18 | status is cancelled [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | action rejected, no data changed | likely covered by test_timeout_is_cancelled_before_rollback_once_body_is_sent [chat/test_p15_w2_worker.py:262-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L262-L282); likely covered by test_cancelling_one_shared_waiter_does_not_cancel_peer [dashboard/test_live_map_routes.py:464-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L464-L501) |
| TS-UC-OWN-03-19 | status is denied [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | action rejected, no data changed | likely covered by test_missing_key_or_consent_denied_before_any_request [generative_ui/test_decisions_router.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/generative_ui/test_decisions_router.py#L148-L173); likely covered by test_admission_denied_redacts_and_never_reaches_the_model [chat/test_a2_scope_and_recovery.py:110-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_a2_scope_and_recovery.py#L110-L123); likely covered by test_nat64_metadata_answer_is_network_denied [chat/test_p15_w2_worker.py:408-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L408-L485); likely covered by test_recovery_admits_each_workspace_separately_and_skips_denied [temporal/test_scope_fence.py:284-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/temporal/test_scope_fence.py#L284-L307); likely covered by test_denied_oldest_row_does_not_block_next [search/test_indexing_fences.py:433-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L433-L504); likely covered by test_search_send_denied_when_access_fence_changes [search/test_indexing_fences.py:796-862](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L796-L862) |
| TS-UC-OWN-03-20 | status is expired [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | action rejected, no data changed | likely covered by test_redact_expired_traces_is_workspace_bound_before_limit [agents/test_scope.py:149-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L149-L164); likely covered by test_read_refreshes_expired_head_before_sync_access [automations/test_action_step.py:892-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L892-L994); likely covered by test_slot_acquire_only_when_free_or_expired_and_bumps_fencing_token [translations/test_worker.py:98-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L98-L108) |
| TS-UC-OWN-03-21 | status is requires_review [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) | action rejected, no data changed | — |

## UC-OWN-07: Deny a pending agent action approval

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-07-01 | POST /api/v1/approvals/{approval_id}/deny: main flow [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | the postconditions hold | — |
| TS-UC-OWN-07-02 | Exception E1: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-07-03 | Exception E2: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-07-04 | Exception E3: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-07-05 | Exception E4: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-OWN-07-06 | Exception E5: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-07-07 | Exception E6: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-07-08 | Exception E7: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-07-09 | Exception E8: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-07-10 | Exception E9: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-07-11 | Exception E10: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-OWN-07-12 | Exception E11: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-OWN-07-13 | Exception E12: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-OWN-07-14 | Exception E13: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | Approval not found; no data changed | — |
| TS-UC-OWN-07-15 | Exception E14: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | Approval action changed; reload before deciding; no data changed | — |
| TS-UC-OWN-07-16 | Exception E15: guard [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | WEBHOOK_PROFILES must contain at most 32 aliases; no data changed | — |
| TS-UC-OWN-07-17 | status is approved [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | action rejected, no data changed | likely covered by test_metrics_use_route_template_and_status_class [core/test_errors.py:136-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_errors.py#L136-L182); likely covered by test_run_approved_write_hands_principal_scope_to_perform [agents/test_scope.py:292-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L292-L312); likely covered by test_approved_webhook_clears_digest_and_sends [automations/test_action_step.py:316-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L316-L470); likely covered by test_telegram_ceilings_and_conflict_status_codes [connectors/test_native_collectors.py:297-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_collectors.py#L297-L385); likely covered by test_purge_status_resolves_job_scope_before_reading [observability/test_operator_scope.py:98-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_operator_scope.py#L98-L143) |
| TS-UC-OWN-07-18 | status is cancelled [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | action rejected, no data changed | likely covered by test_timeout_is_cancelled_before_rollback_once_body_is_sent [chat/test_p15_w2_worker.py:262-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L262-L282); likely covered by test_cancelling_one_shared_waiter_does_not_cancel_peer [dashboard/test_live_map_routes.py:464-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L464-L501) |
| TS-UC-OWN-07-19 | status is denied [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | action rejected, no data changed | likely covered by test_missing_key_or_consent_denied_before_any_request [generative_ui/test_decisions_router.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/generative_ui/test_decisions_router.py#L148-L173); likely covered by test_admission_denied_redacts_and_never_reaches_the_model [chat/test_a2_scope_and_recovery.py:110-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_a2_scope_and_recovery.py#L110-L123); likely covered by test_nat64_metadata_answer_is_network_denied [chat/test_p15_w2_worker.py:408-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L408-L485); likely covered by test_recovery_admits_each_workspace_separately_and_skips_denied [temporal/test_scope_fence.py:284-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/temporal/test_scope_fence.py#L284-L307); likely covered by test_denied_oldest_row_does_not_block_next [search/test_indexing_fences.py:433-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L433-L504); likely covered by test_search_send_denied_when_access_fence_changes [search/test_indexing_fences.py:796-862](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L796-L862) |
| TS-UC-OWN-07-20 | status is expired [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | action rejected, no data changed | likely covered by test_redact_expired_traces_is_workspace_bound_before_limit [agents/test_scope.py:149-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L149-L164); likely covered by test_read_refreshes_expired_head_before_sync_access [automations/test_action_step.py:892-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L892-L994); likely covered by test_slot_acquire_only_when_free_or_expired_and_bumps_fencing_token [translations/test_worker.py:98-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L98-L108) |
| TS-UC-OWN-07-21 | status is requires_review [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) | action rejected, no data changed | — |

## UC-OWN-06: Accept external document submission

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-06-01 | POST /api/v1/documents: main flow [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | the postconditions hold | — |
| TS-UC-OWN-06-02 | Exception E1: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-06-03 | Exception E2: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-06-04 | Exception E3: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-06-05 | Exception E4: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Instance operator identity is required; no data changed | — |
| TS-UC-OWN-06-06 | Exception E5: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-06-07 | Exception E6: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OWN-06-08 | Exception E7: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-06-09 | Exception E8: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-06-10 | Exception E9: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-06-11 | Exception E10: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-06-12 | Exception E11: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-06-13 | Exception E12: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A detached access fence is required; no data changed | — |
| TS-UC-OWN-06-14 | Exception E13: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-06-15 | Exception E14: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-OWN-06-16 | Exception E15: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Exact actor session must belong to the initial account set; no data changed | — |

## UC-OWN-01: Create owner Share document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-01-01 | setup page Share document: main flow [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | the postconditions hold | — |
| TS-UC-OWN-01-02 | Exception E1: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | CSRF protection is not configured; no data changed | — |
| TS-UC-OWN-01-03 | Exception E2: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Owner setup is not configured; no data changed | — |
| TS-UC-OWN-01-04 | Exception E3: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-01-05 | Exception E4: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup token is invalid; no data changed | — |
| TS-UC-OWN-01-06 | Exception E5: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | CSRF token is invalid; no data changed | likely covered by test_csrf_cookie_expires_on_server [tests/test_auth_session.py:129-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/test_auth_session.py#L129-L138) |
| TS-UC-OWN-01-07 | Exception E6: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-OWN-01-08 | Exception E7: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | A real password hash is required; no data changed | — |
| TS-UC-OWN-01-09 | Exception E8: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Passwords do not match. | — |
| TS-UC-OWN-01-10 | Exception E9: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Enter the setup token. | — |
| TS-UC-OWN-01-11 | Exception E10: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Use at least 12 characters. | — |
| TS-UC-OWN-01-12 | Exception E11: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup could not be completed. | — |
| TS-UC-OWN-01-13 | Exception E12: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Passwords do not match. | — |
| TS-UC-OWN-01-14 | Exception E13: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Enter the setup token. | — |
| TS-UC-OWN-01-15 | Exception E14: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Use at least 12 characters. | — |
| TS-UC-OWN-01-16 | Exception E15: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup could not be completed. | — |

## UC-OWN-14: Submit response input in chat session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-14-01 | submit response input Share document: main flow [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | the postconditions hold | — |
| TS-UC-OWN-14-02 | Exception E1: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | ; no data changed | — |
| TS-UC-OWN-14-03 | Exception E2: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-14-04 | Exception E3: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-14-05 | Exception E4: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-14-06 | Exception E5: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-14-07 | Exception E6: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | Workspace not found; no data changed | — |

## UC-OWN-15: Accept workspace invitation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-15-01 | use invite requests WorkspaceMembership: main flow [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | the postconditions hold | — |
| TS-UC-OWN-15-02 | Exception E1: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | ; no data changed | likely covered by drops in-flight requests on leave and rejects stale completions [sources/connector-units.test.tsx:192-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-units.test.tsx#L192-L208) |
| TS-UC-OWN-15-03 | Exception E2: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Invitation acceptance is not enabled; no data changed | — |
| TS-UC-OWN-15-04 | Exception E3: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-15-05 | Exception E4: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Too many invitation attempts; no data changed | — |
| TS-UC-OWN-15-06 | Exception E5: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-15-07 | Exception E6: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-15-08 | Exception E7: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-15-09 | Exception E8: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Invalid email identifier | — |
| TS-UC-OWN-15-10 | Exception E9: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A positive actor ID is required | — |
| TS-UC-OWN-15-11 | Exception E10: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A valid workspace and membership role are required | — |
| TS-UC-OWN-15-12 | Exception E11: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A positive membership revision is required | — |
| TS-UC-OWN-15-13 | Exception E12: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required | — |
| TS-UC-OWN-15-14 | Exception E13: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | CSRF token is invalid | — |
| TS-UC-OWN-15-15 | Exception E14: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | CSRF protection is not configured | — |
| TS-UC-OWN-15-16 | Exception E15: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | CSRF token is invalid | likely covered by test_csrf_cookie_expires_on_server [tests/test_auth_session.py:129-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/test_auth_session.py#L129-L138) |

## UC-OWN-02: Collect web job Source Observation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-02-01 | collect web job Source Observation: main flow [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | the postconditions hold | — |
| TS-UC-OWN-02-02 | Exception E1: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | Browser collector is not configured; no data changed | — |
| TS-UC-OWN-02-03 | Exception E2: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-02-04 | Exception E3: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-02-05 | Exception E4: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | Instance operator identity is required; no data changed | — |
| TS-UC-OWN-02-06 | Exception E5: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-02-07 | Exception E6: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-OWN-02-08 | Exception E7: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-02-09 | Exception E8: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-02-10 | Exception E9: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-02-11 | Exception E10: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-OWN-02-12 | Exception E11: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-02-13 | Exception E12: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-02-14 | Exception E13: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | A detached access fence is required; no data changed | — |
| TS-UC-OWN-02-15 | Exception E14: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-02-16 | Exception E15: guard [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) | Discover actor and workspace owner before account admission; no data changed | — |

## UC-OWN-18: View/Search Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-18-01 | View/Search Owner: main flow [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) | the postconditions hold | — |

## UC-OWN-17: View/Search Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-17-01 | View/Search Owner: main flow [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) | the postconditions hold | — |

