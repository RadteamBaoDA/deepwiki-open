# Test Scenarios: Owner Dashboards and Data Connectors

> Coverage is estimated from test names.

## UC-DAS2-13: Read a shared brief

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-13-01 | GET /api/v1/briefs/{brief_id}: main flow [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | the postconditions hold | — |
| TS-UC-DAS2-13-02 | Exception E1: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | Brief not found; no data changed | — |
| TS-UC-DAS2-13-03 | Exception E2: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-13-04 | Exception E3: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-13-05 | Exception E4: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-13-06 | Exception E5: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A PublicationFence is required; no data changed | — |
| TS-UC-DAS2-13-07 | Exception E6: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | Authentication required; no data changed | — |
| TS-UC-DAS2-13-08 | Exception E7: validation [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | dueInstantOffsetRequired; no data changed | — |

## UC-DAS2-14: Read the live map configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-14-01 | GET /api/v1/live-map/config: main flow [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | the postconditions hold | — |
| TS-UC-DAS2-14-02 | Exception E1: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-14-03 | Exception E2: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-14-04 | Exception E3: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-14-05 | Exception E4: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-14-06 | Exception E5: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-14-07 | Exception E6: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-14-08 | Exception E7: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-14-09 | Exception E8: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-14-10 | Exception E9: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-14-11 | Exception E10: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-14-12 | Exception E11: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-14-13 | Exception E12: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Credential encryption unavailable; no data changed | — |
| TS-UC-DAS2-14-14 | Exception E13: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Invalid binding; no data changed | — |
| TS-UC-DAS2-14-15 | Exception E14: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Stored map credentials unavailable; no data changed | — |
| TS-UC-DAS2-14-16 | Exception E15: guard [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) | Invalid terms records; no data changed | — |

## UC-DAS2-05: Request live map events

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-05-01 | GET /api/v1/live-map/events: main flow [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | the postconditions hold | — |
| TS-UC-DAS2-05-02 | Exception E1: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-05-03 | Exception E2: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-05-04 | Exception E3: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-05-05 | Exception E4: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-05-06 | Exception E5: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-05-07 | Exception E6: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-05-08 | Exception E7: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Workspace not found; no data changed | — |
| TS-UC-DAS2-05-09 | Exception E8: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | ; no data changed | — |
| TS-UC-DAS2-05-10 | Exception E9: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-05-11 | Exception E10: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-05-12 | Exception E11: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-05-13 | Exception E12: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-05-14 | Exception E13: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-05-15 | Exception E14: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Credential encryption unavailable; no data changed | — |
| TS-UC-DAS2-05-16 | Exception E15: guard [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | Invalid binding; no data changed | — |
| TS-UC-DAS2-05-17 | Boundary values of Provider [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | likely covered by test_missing_evidence_reaches_the_provider [core/test_model_gateway.py:715-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_model_gateway.py#L715-L916); likely covered by test_disconnect_during_provider_request_cancels_and_drains_it [dashboard/test_live_map_routes.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L338-L372) |
| TS-UC-DAS2-05-18 | Boundary values of FIRMS country (ISO3) [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-DAS2-05-19 | Boundary values of owner [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | likely covered by test_admin_server_read_selects_workspace_owner_without_exposing_contact [dashboard/test_live_credentials.py:283-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_credentials.py#L283-L337); likely covered by test_administrator_can_read_live_events_with_owner_scope [dashboard/test_live_map_routes.py:286-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L286-L337) |
| TS-UC-DAS2-05-20 | Boundary values of repo [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-DAS2-05-21 | Boundary values of cik [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Provider

| Value | Result |
|---|---|
| 0 | rejected [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| 1 | accepted [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |

### Boundary values of FIRMS country (ISO3)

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

## UC-DAS2-10: Review live map terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-10-01 | GET /api/v1/live-map/terms-review: main flow [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) | the postconditions hold | — |
| TS-UC-DAS2-10-02 | Boundary values of citations [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| 41 | rejected [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |

## UC-DAS2-17: Serve live map weather tiles to external clients

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-17-01 | GET /api/v1/live-map/weather/{layer}/{z}/{x}/{y}: main flow [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | the postconditions hold | — |
| TS-UC-DAS2-17-02 | Exception E1: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-17-03 | Exception E2: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-17-04 | Exception E3: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-17-05 | Exception E4: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-17-06 | Exception E5: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-17-07 | Exception E6: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-17-08 | Exception E7: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | ; no data changed | — |
| TS-UC-DAS2-17-09 | Exception E8: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-17-10 | Exception E9: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-17-11 | Exception E10: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-17-12 | Exception E11: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-17-13 | Exception E12: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-17-14 | Exception E13: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Credential encryption unavailable; no data changed | — |
| TS-UC-DAS2-17-15 | Exception E14: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Invalid binding; no data changed | — |
| TS-UC-DAS2-17-16 | Exception E15: guard [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) | Stored map credentials unavailable; no data changed | — |

## UC-DAS2-07: Retrieve an MCP connection record

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-07-01 | GET /api/v1/mcp/connections/{connection_id}: main flow [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | the postconditions hold | — |
| TS-UC-DAS2-07-02 | Exception E1: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-07-03 | Exception E2: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-07-04 | Exception E3: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-07-05 | Exception E4: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-07-06 | Exception E5: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-07-07 | Exception E6: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-07-08 | Exception E7: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-07-09 | Exception E8: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-07-10 | Exception E9: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-07-11 | Exception E10: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-07-12 | Exception E11: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-07-13 | Exception E12: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-DAS2-07-14 | Exception E13: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-07-15 | Exception E14: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-DAS2-07-16 | Exception E15: guard [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-DAS2-07-17 | Boundary values of citations [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |
| 41 | rejected [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |

## UC-DAS2-08: GET /github/oauth/callback/{source_id}/github/status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-08-01 | GET /github/oauth/callback/{source_id}/github/status: main flow [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | the postconditions hold | — |
| TS-UC-DAS2-08-02 | Exception E1: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-08-03 | Exception E2: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-08-04 | Exception E3: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-08-05 | Exception E4: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-08-06 | Exception E5: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-08-07 | Exception E6: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-08-08 | Exception E7: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-08-09 | Exception E8: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-08-10 | Exception E9: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-08-11 | Exception E10: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-08-12 | Exception E11: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-08-13 | Exception E12: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-08-14 | Exception E13: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Authentication required; no data changed | — |

## UC-DAS2-09: Retrieve GitHub source activity summary

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-09-01 | GET /{source_id}/github/summary: main flow [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | the postconditions hold | — |
| TS-UC-DAS2-09-02 | Exception E1: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-09-03 | Exception E2: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-09-04 | Exception E3: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-09-05 | Exception E4: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-09-06 | Exception E5: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-09-07 | Exception E6: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-09-08 | Exception E7: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-09-09 | Exception E8: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-09-10 | Exception E9: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-09-11 | Exception E10: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-09-12 | Exception E11: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-09-13 | Exception E12: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-09-14 | Exception E13: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Authentication required; no data changed | — |
| TS-UC-DAS2-09-15 | Exception E14: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | GitHub source not found; no data changed | — |

## UC-DAS2-06: Generate a daily brief for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-06-01 | POST /api/v1/briefs/generate: main flow [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) | the postconditions hold | — |

## UC-DAS2-04: Run draft check on MCP connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-04-01 | POST /api/v1/mcp/connections/{connection_id}/draft-check: main flow [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | the postconditions hold | — |
| TS-UC-DAS2-04-02 | Exception E1: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-04-03 | Exception E2: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-04-04 | Exception E3: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-04-05 | Exception E4: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-04-06 | Exception E5: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-04-07 | Exception E6: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-04-08 | Exception E7: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-04-09 | Exception E8: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-04-10 | Exception E9: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-04-11 | Exception E10: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-04-12 | Exception E11: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-04-13 | Exception E12: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-DAS2-04-14 | Exception E13: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-04-15 | Exception E14: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-DAS2-04-16 | Exception E15: guard [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-DAS2-04-17 | Boundary values of Rule name [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| 1 | accepted [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| 160 | accepted [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| 161 | rejected [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |

## UC-DAS2-15: POST /github/oauth/callback/{source_id}/github/sync/reset

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-15-01 | POST /github/oauth/callback/{source_id}/github/sync/reset: main flow [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | the postconditions hold | — |
| TS-UC-DAS2-15-02 | Exception E1: validation [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | GitHub scope review is invalid; no data changed | — |
| TS-UC-DAS2-15-03 | Boundary values of expectedsourcegeneration [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-DAS2-15-04 | Boundary values of expectedconnectorrevision [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of expectedsourcegeneration

| Value | Result |
|---|---|
| 0 | rejected [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| 1 | accepted [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |

### Boundary values of expectedconnectorrevision

| Value | Result |
|---|---|
| 0 | rejected [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| 1 | accepted [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |

## UC-DAS2-16: Disconnect GitHub from a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-16-01 | POST /{source_id}/github/disconnect: main flow [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | the postconditions hold | — |
| TS-UC-DAS2-16-02 | Exception E1: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | GitHub App connection is unavailable; no data changed | — |
| TS-UC-DAS2-16-03 | Exception E2: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid workspace ID is required; no data changed | — |
| TS-UC-DAS2-16-04 | Exception E3: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-16-05 | Exception E4: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-16-06 | Exception E5: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-16-07 | Exception E6: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-16-08 | Exception E7: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-16-09 | Exception E8: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-16-10 | Exception E9: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-16-11 | Exception E10: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-16-12 | Exception E11: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-16-13 | Exception E12: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DAS2-16-14 | Exception E13: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DAS2-16-15 | Exception E14: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | Authentication required; no data changed | — |
| TS-UC-DAS2-16-16 | Exception E15: guard [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | Source not found; no data changed | — |
| TS-UC-DAS2-16-17 | Boundary values of reviewedpeers [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-DAS2-16-18 | Boundary values of citations [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of reviewedpeers

| Value | Result |
|---|---|
| 0 | rejected [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| 1 | accepted [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| 100 | accepted [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| 101 | rejected [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| 41 | rejected [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |

## UC-DAS2-01: Apply a dashboard preset

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-01-01 | Apply preset (Preset picker): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-01-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-01-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-01-04 | Exception E3: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |
| TS-UC-DAS2-01-05 | Exception E4: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |

## UC-DAS2-02: Apply a bulk gadget preset to a dashboard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-02-01 | Apply (Bulk gadget step): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-02-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-02-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-02-04 | Exception E3: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |
| TS-UC-DAS2-02-05 | Exception E4: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |

## UC-DAS2-03: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-03-01 | Add Gmail source (Starter pack wizard): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-03-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-03-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-03-04 | Exception E3: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |
| TS-UC-DAS2-03-05 | Exception E4: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |

## UC-DAS2-11: Preview bulk gadget step

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-11-01 | Preview (Bulk gadget step): main flow [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | the postconditions hold | — |
| TS-UC-DAS2-11-02 | Exception E1: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | ; no data changed | — |
| TS-UC-DAS2-11-03 | Exception E2: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | slot {slot_id} must contain distinct source IDs; no data changed | — |

## UC-DAS2-12: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-12-01 | Add Gmail source (Starter pack wizard): main flow [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | the postconditions hold | — |
| TS-UC-DAS2-12-02 | Exception E1: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | ; no data changed | — |
| TS-UC-DAS2-12-03 | Exception E2: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | slot {slot_id} must contain distinct source IDs; no data changed | — |

## UC-DAS2-18: get brief slot owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-18-01 | get brief slot owner: main flow [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) | the postconditions hold | — |

## UC-DAS2-19: list dashboard presets

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-19-01 | list dashboard presets: main flow [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) | the postconditions hold | — |

## UC-DAS2-20: load

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-20-01 | load: main flow [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) | the postconditions hold | — |

