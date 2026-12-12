# Test Scenarios: External Data Source Collection

> Coverage is estimated from test names.

## UC-CON-13: Request an agent browser access grant for a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-13-01 | GET /api/v1/connectors/sources/{source_id}/agent-browser-grant: main flow [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | the postconditions hold | — |
| TS-UC-CON-13-02 | Exception E1: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace ID is required; no data changed | — |
| TS-UC-CON-13-03 | Exception E2: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-13-04 | Exception E3: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-13-05 | Exception E4: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-13-06 | Exception E5: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-13-07 | Exception E6: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Workspace owner required; no data changed | — |
| TS-UC-CON-13-08 | Exception E7: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Instance operator identity is required; no data changed | — |
| TS-UC-CON-13-09 | Exception E8: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-13-10 | Exception E9: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CON-13-11 | Exception E10: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-13-12 | Exception E11: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CON-13-13 | Exception E12: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CON-13-14 | Exception E13: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Authentication required; no data changed | — |
| TS-UC-CON-13-15 | Exception E14: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Web source URL is unavailable; no data changed | — |
| TS-UC-CON-13-16 | Exception E15: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Browser grant requires an unambiguous credential-free HTTPS source URL; no data changed | — |

## UC-CON-12: GET /api/v1/connectors/{source_id}/oauth/google/status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-12-01 | GET /api/v1/connectors/{source_id}/oauth/google/status: main flow [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | the postconditions hold | — |
| TS-UC-CON-12-02 | Exception E1: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Workspace owner required; no data changed | — |
| TS-UC-CON-12-03 | Exception E2: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Source not found; no data changed | — |
| TS-UC-CON-12-04 | Exception E3: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Connector source not found; no data changed | — |

## UC-CON-11: List Google connector resources

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-11-01 | GET /api/v1/connectors/{source_id}/oauth/google/{provider}/resources: main flow [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | the postconditions hold | — |
| TS-UC-CON-11-02 | Exception E1: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Connector provider not found; no data changed | — |
| TS-UC-CON-11-03 | Exception E2: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Parent selection is only valid for Drive; no data changed | — |
| TS-UC-CON-11-04 | Exception E3: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid workspace ID is required; no data changed | — |
| TS-UC-CON-11-05 | Exception E4: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-11-06 | Exception E5: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-11-07 | Exception E6: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-11-08 | Exception E7: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-11-09 | Exception E8: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Workspace owner required; no data changed | — |
| TS-UC-CON-11-10 | Exception E9: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Instance operator identity is required; no data changed | — |
| TS-UC-CON-11-11 | Exception E10: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-11-12 | Exception E11: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CON-11-13 | Exception E12: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-11-14 | Exception E13: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CON-11-15 | Exception E14: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CON-11-16 | Exception E15: guard [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) | Authentication required; no data changed | — |

## UC-CON-24: Start collection from an external data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-24-01 | POST /api/v1/connectors/sources/{source_id}/collect: main flow [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) | the postconditions hold | — |

## UC-CON-07: Admit external collection request for connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-07-01 | POST /api/v1/connectors/sources/{source_id}/collection-admission: main flow [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | the postconditions hold | — |
| TS-UC-CON-07-02 | Exception E1: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace ID is required; no data changed | — |
| TS-UC-CON-07-03 | Exception E2: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-07-04 | Exception E3: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-07-05 | Exception E4: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-07-06 | Exception E5: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CON-07-07 | Exception E6: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CON-07-08 | Exception E7: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-CON-07-09 | Exception E8: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-CON-07-10 | Exception E9: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source not found; no data changed | — |
| TS-UC-CON-07-11 | Exception E10: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | MCP collector bearer is valid only for MCP sources; no data changed | likely covered by test_mcp_bearer_fallback_only_for_mcp_sources [connectors/test_collection_admission_route.py:375-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_collection_admission_route.py#L375-L397) |
| TS-UC-CON-07-12 | Exception E11: validation [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | err.cron; no data changed | — |
| TS-UC-CON-07-13 | Exception E12: validation [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | err.webhookAlias; no data changed | — |

## UC-CON-19: Request a crawl of an external data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-19-01 | POST /api/v1/connectors/sources/{source_id}/crawl: main flow [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) | the postconditions hold | — |

## UC-CON-15: Record operator review of provider terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-15-01 | PUT /api/v1/connectors/sources/{workspace_id}/{source_id}/terms-review: main flow [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) | the postconditions hold | — |
| TS-UC-CON-15-02 | Exception E1: guard [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) | Instance operator required; no data changed | likely covered by test_operator_review_requires_operator_admission [connectors/test_provider_terms.py:129-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provider_terms.py#L129-L142) |
| TS-UC-CON-15-03 | Exception E2: guard [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) | ; no data changed | — |

## UC-CON-20: Connect an API

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-20-01 | Connect an API (Source list): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON-20-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON-21: Connect a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-21-01 | Connect a source (Builtin pick step): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON-21-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON-22: Trigger an immediate collection run for a data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-22-01 | Collect now (Run history): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON-22-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON-23: Start collection for a data source from workspace settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-23-01 | Collect now (N 8 n settings workspace): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON-23-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON-05: Connect an API

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-05-01 | Connect an API (Source list): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON-05-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON-06: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-06-01 | Add Gmail source (Starter pack wizard): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON-06-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON-08: Deactivate connector from workspace settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-08-01 | Deactivate (N 8 n settings workspace): main flow [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | the postconditions hold | — |
| TS-UC-CON-08-02 | Exception E1: guard [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | ; no data changed | — |

## UC-CON-09: Save and test source fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-09-01 | Save and test fetch (Source editor body): main flow [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | the postconditions hold | — |
| TS-UC-CON-09-02 | Exception E1: guard [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | ; no data changed | — |

## UC-CON-14: Refresh GitHub OAuth authorization

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-14-01 | refresh git hub o auth: main flow [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) | the postconditions hold | — |
| TS-UC-CON-14-02 | Exception E1: guard [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) | ; no data changed | — |

## UC-CON-10: Disconnect Google

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-10-01 | disconnect google o auth: main flow [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | the postconditions hold | — |
| TS-UC-CON-10-02 | Exception E1: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | ; no data changed | — |
| TS-UC-CON-10-03 | Exception E2: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid workspace ID is required; no data changed | — |
| TS-UC-CON-10-04 | Exception E3: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-10-05 | Exception E4: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-10-06 | Exception E5: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-10-07 | Exception E6: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-10-08 | Exception E7: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | Workspace owner required; no data changed | — |
| TS-UC-CON-10-09 | Exception E8: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | Instance operator identity is required; no data changed | — |
| TS-UC-CON-10-10 | Exception E9: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-10-11 | Exception E10: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CON-10-12 | Exception E11: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-10-13 | Exception E12: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CON-10-14 | Exception E13: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CON-10-15 | Exception E14: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | Authentication required; no data changed | — |
| TS-UC-CON-10-16 | Exception E15: guard [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) | Connector source not found; no data changed | — |

## UC-CON-25: Validate draft connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-25-01 | validate draft connector: main flow [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) | the postconditions hold | — |
| TS-UC-CON-25-02 | Exception E1: guard [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) | ; no data changed | — |

## UC-CON-01: Create workflow

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-01-01 | create workflow: main flow [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) | the postconditions hold | — |
| TS-UC-CON-01-02 | Exception E1: guard [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) | n8n workflow create response omitted its ID; no data changed | — |

## UC-CON-02: set active

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-02-01 | set active: main flow [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) | the postconditions hold | — |

## UC-CON-18: Save MCP collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-18-01 | save mcp collection: main flow [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | the postconditions hold | — |
| TS-UC-CON-18-02 | Exception E1: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | ; no data changed | — |
| TS-UC-CON-18-03 | Exception E2: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid workspace ID is required; no data changed | — |
| TS-UC-CON-18-04 | Exception E3: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-18-05 | Exception E4: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-18-06 | Exception E5: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-18-07 | Exception E6: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-18-08 | Exception E7: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | Workspace owner required; no data changed | — |
| TS-UC-CON-18-09 | Exception E8: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | Instance operator identity is required; no data changed | — |
| TS-UC-CON-18-10 | Exception E9: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid workspace owner is required; no data changed | — |
| TS-UC-CON-18-11 | Exception E10: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CON-18-12 | Exception E11: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-18-13 | Exception E12: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CON-18-14 | Exception E13: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CON-18-15 | Exception E14: guard [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) | Authentication required; no data changed | — |

## UC-CON-04: Acknowledge provider terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-04-01 | acknowledge provider terms: main flow [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) | the postconditions hold | — |
| TS-UC-CON-04-02 | Exception E1: guard [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) | ; no data changed | — |

## UC-CON-16: Save connector configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-16-01 | Save configuration (Editor footer actions): main flow [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | the postconditions hold | — |
| TS-UC-CON-16-02 | Exception E1: guard [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | ; no data changed | — |

## UC-CON-17: Save and test connector fetch configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-17-01 | Save and test fetch (Source editor body): main flow [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | the postconditions hold | — |
| TS-UC-CON-17-02 | Exception E1: guard [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | ; no data changed | — |

## UC-CON-03: Update workflow

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-03-01 | update workflow: main flow [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) | the postconditions hold | — |

## UC-CON-27: Acknowledge terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-27-01 | Acknowledge terms: main flow [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) | the postconditions hold | — |

## UC-CON-26: Remove

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-26-01 | Remove: main flow [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) | the postconditions hold | — |

## UC-CON-28: Save configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-28-01 | Save configuration: main flow [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) | the postconditions hold | — |

## UC-CON-29: find workflows

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-29-01 | find workflows: main flow [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) | the postconditions hold | — |

