# Test Scenarios: System Health and Operations Monitoring

> Coverage is estimated from test names.

## UC-SYS-03: GET /api/v1/system/graph/reconcile/{run_id}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-03-01 | GET /api/v1/system/graph/reconcile/{run_id}: main flow [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | the postconditions hold | — |
| TS-UC-SYS-03-02 | Exception E1: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid workspace ID is required; no data changed | — |
| TS-UC-SYS-03-03 | Exception E2: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid workspace owner is required; no data changed | — |
| TS-UC-SYS-03-04 | Exception E3: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | Instance operator identity is required; no data changed | — |
| TS-UC-SYS-03-05 | Exception E4: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid workspace owner is required; no data changed | — |
| TS-UC-SYS-03-06 | Exception E5: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-SYS-03-07 | Exception E6: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A positive actor ID is required; no data changed | — |
| TS-UC-SYS-03-08 | Exception E7: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-SYS-03-09 | Exception E8: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A positive membership revision is required; no data changed | — |
| TS-UC-SYS-03-10 | Exception E9: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A positive actor ID is required; no data changed | — |
| TS-UC-SYS-03-11 | Exception E10: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-SYS-03-12 | Exception E11: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-SYS-03-13 | Exception E12: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-SYS-03-14 | Exception E13: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | Workspace owner required; no data changed | — |
| TS-UC-SYS-03-15 | Exception E14: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-SYS-03-16 | Exception E15: guard [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-SYS-02: Check system readiness

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-02-01 | GET /api/v1/system/ready: main flow [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) | the postconditions hold | — |

## UC-SYS-01: GET /api/v1/system/runs/{kind}/{run_id}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-01-01 | GET /api/v1/system/runs/{kind}/{run_id}: main flow [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) | the postconditions hold | — |

## UC-SYS-04: Record system health samples

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-04-01 | 60: main flow [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) | the postconditions hold | — |

## UC-SYS-05: save history settings Health history retention settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-05-01 | save history settings Health history retention settings: main flow [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | the postconditions hold | — |
| TS-UC-SYS-05-02 | Exception E1: guard [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | ; no data changed | likely covered by test_save_settings_409_on_stale_revision_and_bumps_on_match [observability/test_history.py:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_history.py#L45-L60) |
| TS-UC-SYS-05-03 | Exception E2: guard [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | retention_days or sample_interval_minutes is required; no data changed | — |
| TS-UC-SYS-05-04 | Exception E3: guard [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | History settings changed; reload and retry | — |
| TS-UC-SYS-05-05 | Role OwnerWrite without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-06 | Role workspace context with role owner without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-07 | Role workspace read without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-08 | Role WorkspaceWrite without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-09 | Role admin viewer without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-10 | Role admin_viewer without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-11 | Role administrator viewer without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-12 | Role browser.owner_principal without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-13 | Role instance operator without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-14 | Role instance_admin without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-15 | Role instance_operator without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-16 | Role member without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-17 | Role non-admin viewer without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-18 | Role owner or admin_viewer role without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-19 | Role owner read admission for rest-sample without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-20 | Role owner role without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-21 | Role owner, admin_viewer without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-22 | Role owner_admin_viewer_role without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-23 | Role require account without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-24 | Role require account write without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-25 | Role run owner without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | likely covered by first run: starter packs -&gt; build my dashboard -&gt; preset applied [e2e/dashboard-ux.spec.ts:60-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/dashboard-ux.spec.ts#L60-L98) |
| TS-UC-SYS-05-26 | Role scope.role without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-27 | Role task write tools without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-28 | Role umwelt_app without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-29 | Role umwelt_chat_sql_reader without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |
| TS-UC-SYS-05-30 | Role unauthenticated caller without permission [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | action denied, no data changed | — |

## UC-SYS-06: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-06-01 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.: main flow [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) | the postconditions hold | — |

## UC-SYS-07: Load more events

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-07-01 | Load more events: main flow [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) | the postconditions hold | — |

## UC-SYS-09: 70. SYSTEM HEALTH

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-09-01 | 70. SYSTEM HEALTH: main flow [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) | the postconditions hold | — |

## UC-SYS-10: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-10-01 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.: main flow [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) | the postconditions hold | — |

## UC-SYS-11: get metrics

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-11-01 | get metrics: main flow [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) | the postconditions hold | — |

## UC-SYS-12: get quality

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-12-01 | get quality: main flow [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) | the postconditions hold | — |

## UC-SYS-13: get queue summary

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-13-01 | get queue summary: main flow [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) | the postconditions hold | — |

## UC-SYS-08: Refresh

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-SYS-08-01 | Refresh: main flow [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) | the postconditions hold | — |

