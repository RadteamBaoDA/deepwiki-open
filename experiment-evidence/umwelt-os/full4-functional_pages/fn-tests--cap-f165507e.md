# Test Scenarios: External Source Data Collection and Ingestion

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-AIS-13: Read an agent profile

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-13-01 | GET /api/v1/agents/profiles/{profile_id}: main flow [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | the postconditions hold | — |
| TS-UC-AIS-13-02 | Exception E1: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-13-03 | Exception E2: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-13-04 | Exception E3: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-13-05 | Exception E4: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-13-06 | Exception E5: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-13-07 | Exception E6: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-13-08 | Exception E7: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-13-09 | Exception E8: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-13-10 | Exception E9: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-AIS-13-11 | Exception E10: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-AIS-13-12 | Exception E11: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-AIS-13-13 | Exception E12: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Duplicate module id; no data changed | — |
| TS-UC-AIS-13-14 | Exception E13: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-AIS-13-15 | Exception E14: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Authentication required; no data changed | — |
| TS-UC-AIS-13-16 | Exception E15: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Explicit configured multi-workspace flag is required; no data changed | — |
| TS-UC-AIS-13-17 | Exception E16: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Agent profile not found; no data changed | — |
| TS-UC-AIS-13-18 | Exception E17: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Browser download limit exceeded; no data changed | — |
| TS-UC-AIS-13-19 | Exception E18: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | ; no data changed | likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-AIS-13-20 | Exception E19: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-AIS-13-21 | Exception E20: validation [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |

## UC-AIS-08: Preview RSS source feed

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-08-01 | GET /api/v1/connectors/sources/{source_id}/rss: main flow [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | the postconditions hold | — |
| TS-UC-AIS-08-02 | Exception E1: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-08-03 | Exception E2: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-08-04 | Exception E3: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-08-05 | Exception E4: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-08-06 | Exception E5: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-08-07 | Exception E6: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-08-08 | Exception E7: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-08-09 | Exception E8: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-08-10 | Exception E9: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-08-11 | Exception E10: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-08-12 | Exception E11: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-08-13 | Exception E12: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-08-14 | Exception E13: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-08-15 | Exception E14: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-08-16 | Exception E15: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | A detached access fence is required; no data changed | — |
| TS-UC-AIS-08-17 | Exception E16: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AIS-08-18 | Exception E17: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-08-19 | Exception E18: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Authentication required; no data changed | — |
| TS-UC-AIS-08-20 | Exception E19: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Authentication required; no data changed | — |
| TS-UC-AIS-08-21 | Exception E20: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Authentication required; no data changed | — |
| TS-UC-AIS-08-22 | Exception E21: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Workspace not found; no data changed | — |
| TS-UC-AIS-08-23 | Exception E22: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Workspace not found; no data changed | — |
| TS-UC-AIS-08-24 | Exception E23: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Workspace not found; no data changed | — |
| TS-UC-AIS-08-25 | Exception E24: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Authentication required; no data changed | — |
| TS-UC-AIS-08-26 | Exception E25: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Workspace not found; no data changed | — |

## UC-AIS-05: Download workspace data export

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-05-01 | GET /api/v1/exports/{output_format}: main flow [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | the postconditions hold | — |
| TS-UC-AIS-05-02 | Exception E1: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-05-03 | Exception E2: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-05-04 | Exception E3: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-05-05 | Exception E4: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export actor does not match the workspace owner; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-AIS-05-06 | Exception E5: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export snapshot changed while reading owner pages; no data changed | — |
| TS-UC-AIS-05-07 | Exception E6: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Owner export exceeded its declared page bound; no data changed | — |
| TS-UC-AIS-05-08 | Exception E7: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export exceeds the 32 MiB download bound; no data changed | — |
| TS-UC-AIS-05-09 | Exception E8: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Browser download limit exceeded; no data changed | — |
| TS-UC-AIS-05-10 | Exception E9: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export contains too many records for one bounded download; no data changed | — |
| TS-UC-AIS-05-11 | Exception E10: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Owner export page did not establish a snapshot; no data changed | — |
| TS-UC-AIS-05-12 | Exception E11: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Rendered export exceeds the 32 MiB download bound; no data changed | — |
| TS-UC-AIS-05-13 | Exception E12: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Owner data changed during export; retry the download; no data changed | — |
| TS-UC-AIS-05-14 | Exception E13: guard (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Conversation export privacy changed; retry the download; no data changed | — |

## UC-AIS-11: Read country instability index scores for a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-11-01 | GET /api/v1/intelligence/cii: main flow [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | the postconditions hold | — |
| TS-UC-AIS-11-02 | Exception E1: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-11-03 | Exception E2: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-11-04 | Exception E3: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-11-05 | Exception E4: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-11-06 | Exception E5: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-11-07 | Exception E6: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-11-08 | Exception E7: guard [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | Workspace owner required; no data changed | — |
| TS-UC-AIS-11-09 | Boundary values of countries [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of countries

| Value | Result |
|---|---|
| 31 | accepted [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| 32 | rejected [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |

## UC-AIS-12: Retrieve evidence-backed correlations for a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-12-01 | GET /api/v1/intelligence/correlations: main flow [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | the postconditions hold | — |
| TS-UC-AIS-12-02 | Exception E1: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Correlation query is invalid; no data changed | — |
| TS-UC-AIS-12-03 | Exception E2: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-12-04 | Exception E3: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-12-05 | Exception E4: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-12-06 | Exception E5: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-12-07 | Exception E6: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-12-08 | Exception E7: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-12-09 | Exception E8: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-AIS-12-10 | Exception E9: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Correlation query is invalid; no data changed | — |
| TS-UC-AIS-12-11 | Exception E10: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-12-12 | Exception E11: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-12-13 | Exception E12: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-AIS-12-14 | Exception E13: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Browser download limit exceeded; no data changed | — |

## UC-AIS-09: Serve remote media through a verified proxy

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-09-01 | GET /api/v1/media/proxy: main flow [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | the postconditions hold | — |
| TS-UC-AIS-09-02 | Exception E1: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | — |
| TS-UC-AIS-09-03 | Exception E2: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | — |
| TS-UC-AIS-09-04 | Exception E3: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | likely covered by test_token_is_bound_to_its_subject [chat/test_media.py:226-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_media.py#L226-L235) |
| TS-UC-AIS-09-05 | Exception E4: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | likely covered by test_feed_token_accepts_publisher_host_and_fetches [connectors/test_news_feed_images.py:128-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_news_feed_images.py#L128-L131); likely covered by test_feed_token_tamper_and_expiry [connectors/test_news_feed_images.py:164-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_news_feed_images.py#L164-L194); likely covered by test_dto_signs_publisher_host_with_feed_kind [connectors/test_news_feed_images.py:200-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_news_feed_images.py#L200-L206) |
| TS-UC-AIS-09-06 | Exception E5: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | expired; no data changed | — |
| TS-UC-AIS-09-07 | Exception E6: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | — |
| TS-UC-AIS-09-08 | Exception E7: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | likely covered by test_proxy_accepts_search_thumbnails_and_keeps_query [chat/test_rich_answer.py:134-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_rich_answer.py#L134-L151) |
| TS-UC-AIS-09-09 | Exception E8: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-09-10 | Exception E9: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-09-11 | Exception E10: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-09-12 | Exception E11: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | Remote widget media is disabled; no data changed | — |
| TS-UC-AIS-09-13 | Exception E12: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | — |
| TS-UC-AIS-09-14 | Exception E13: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | Media unavailable; no data changed | — |
| TS-UC-AIS-09-15 | Exception E14: validation [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | Telegram token is invalid; no data changed | — |

## UC-AIS-10: GET /api/v1/media/tile/{z}/{x}/{y}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-10-01 | GET /api/v1/media/tile/{z}/{x}/{y}: main flow [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | the postconditions hold | — |
| TS-UC-AIS-10-02 | Exception E1: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | Tile out of range; no data changed | — |
| TS-UC-AIS-10-03 | Exception E2: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-10-04 | Exception E3: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-10-05 | Exception E4: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-10-06 | Exception E5: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | Remote widget media is disabled; no data changed | — |
| TS-UC-AIS-10-07 | Exception E6: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | ; no data changed | — |
| TS-UC-AIS-10-08 | Exception E7: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | Media unavailable; no data changed | — |

## UC-AIS-07: Unlink Google account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-07-01 | POST /api/v1/auth/google/unlink: main flow [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | the postconditions hold | — |
| TS-UC-AIS-07-02 | Exception E1: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication state changed; retry the request; no data changed | — |
| TS-UC-AIS-07-03 | Exception E2: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-AIS-07-04 | Exception E3: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-AIS-07-05 | Exception E4: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-AIS-07-06 | Exception E5: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-07-07 | Exception E6: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-07-08 | Exception E7: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-07-09 | Exception E8: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF token is invalid; no data changed | — |
| TS-UC-AIS-07-10 | Exception E9: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF protection is not configured; no data changed | — |
| TS-UC-AIS-07-11 | Exception E10: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Reauthentication required; no data changed | — |
| TS-UC-AIS-07-12 | Exception E11: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Google account is not linked; no data changed | — |
| TS-UC-AIS-07-13 | Exception E12: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Cannot remove the last sign-in method; no data changed | — |

## UC-AIS-03: Admit source collection requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-03-01 | POST /api/v1/connectors/sources/{source_id}/collection-admission: main flow [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | the postconditions hold | — |
| TS-UC-AIS-03-02 | Exception E1: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-03-03 | Exception E2: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-03-04 | Exception E3: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-03-05 | Exception E4: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-03-06 | Exception E5: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-03-07 | Exception E6: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-03-08 | Exception E7: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | likely covered by test_mcp_bearer_fallback_only_for_mcp_sources [connectors/test_collection_admission_route.py:375-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_collection_admission_route.py#L375-L397) |
| TS-UC-AIS-03-09 | Exception E8: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-03-10 | Exception E9: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-03-11 | Exception E10: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-03-12 | Exception E11: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-03-13 | Exception E12: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-03-14 | Exception E13: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-03-15 | Exception E14: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-03-16 | Exception E15: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Authentication required; no data changed | — |
| TS-UC-AIS-03-17 | Exception E16: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace not found; no data changed | — |
| TS-UC-AIS-03-18 | Exception E17: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace not found; no data changed | — |
| TS-UC-AIS-03-19 | Exception E18: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Authentication required; no data changed | — |
| TS-UC-AIS-03-20 | Exception E19: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace not found; no data changed | — |
| TS-UC-AIS-03-21 | Exception E20: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace not found; no data changed | — |
| TS-UC-AIS-03-22 | Exception E21: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace membership changed; no data changed | — |
| TS-UC-AIS-03-23 | Exception E22: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Workspace membership changed; no data changed | — |
| TS-UC-AIS-03-24 | Exception E23: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Original collector access changed; no data changed | — |
| TS-UC-AIS-03-25 | Exception E24: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-03-26 | Exception E25: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Connector collection unavailable; no data changed | — |

## UC-AIS-02: POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-02-01 | POST /api/v1/connectors/sources/{source_id}/no-changes: main flow [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | the postconditions hold | — |
| TS-UC-AIS-02-02 | Exception E1: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-02-03 | Exception E2: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-02-04 | Exception E3: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-02-05 | Exception E4: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-02-06 | Exception E5: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-02-07 | Exception E6: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-02-08 | Exception E7: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-02-09 | Exception E8: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-02-10 | Exception E9: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-02-11 | Exception E10: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-02-12 | Exception E11: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-02-13 | Exception E12: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-02-14 | Exception E13: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-02-15 | Exception E14: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-02-16 | Exception E15: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | A detached access fence is required; no data changed | — |
| TS-UC-AIS-02-17 | Exception E16: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AIS-02-18 | Exception E17: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-02-19 | Exception E18: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Authentication required; no data changed | — |
| TS-UC-AIS-02-20 | Exception E19: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Authentication required; no data changed | — |
| TS-UC-AIS-02-21 | Exception E20: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Authentication required; no data changed | — |
| TS-UC-AIS-02-22 | Exception E21: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Workspace not found; no data changed | — |
| TS-UC-AIS-02-23 | Exception E22: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Workspace not found; no data changed | — |
| TS-UC-AIS-02-24 | Exception E23: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Workspace not found; no data changed | — |
| TS-UC-AIS-02-25 | Exception E24: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Authentication required; no data changed | — |
| TS-UC-AIS-02-26 | Exception E25: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Workspace not found; no data changed | — |

## UC-AIS-06: Request provider data fetch for a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-06-01 | POST /api/v1/connectors/sources/{source_id}/provider-fetch: main flow [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | the postconditions hold | — |
| TS-UC-AIS-06-02 | Exception E1: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | next_eligible_at must be timezone-aware; no data changed | — |
| TS-UC-AIS-06-03 | Exception E2: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-06-04 | Exception E3: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-06-05 | Exception E4: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-06-06 | Exception E5: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-06-07 | Exception E6: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-06-08 | Exception E7: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-06-09 | Exception E8: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-06-10 | Exception E9: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-06-11 | Exception E10: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-06-12 | Exception E11: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-06-13 | Exception E12: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-06-14 | Exception E13: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-06-15 | Exception E14: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-06-16 | Exception E15: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-06-17 | Exception E16: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | A detached access fence is required; no data changed | — |
| TS-UC-AIS-06-18 | Exception E17: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AIS-06-19 | Exception E18: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-06-20 | Exception E19: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Authentication required; no data changed | — |
| TS-UC-AIS-06-21 | Exception E20: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Authentication required; no data changed | — |
| TS-UC-AIS-06-22 | Exception E21: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Authentication required; no data changed | — |
| TS-UC-AIS-06-23 | Exception E22: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Workspace not found; no data changed | — |
| TS-UC-AIS-06-24 | Exception E23: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Workspace not found; no data changed | — |
| TS-UC-AIS-06-25 | Exception E24: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Workspace not found; no data changed | — |
| TS-UC-AIS-06-26 | Exception E25: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Authentication required; no data changed | — |

## UC-AIS-15: POST /api/v1/connectors/sources/{source_id}/sync AISettingsRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-15-01 | POST /api/v1/connectors/sources/{source_id}/sync: main flow [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | the postconditions hold | — |
| TS-UC-AIS-15-02 | Exception E1: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-15-03 | Exception E2: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-15-04 | Exception E3: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-15-05 | Exception E4: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-15-06 | Exception E5: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-15-07 | Exception E6: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-15-08 | Exception E7: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-15-09 | Exception E8: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-15-10 | Exception E9: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-15-11 | Exception E10: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-15-12 | Exception E11: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-15-13 | Exception E12: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-15-14 | Exception E13: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-15-15 | Exception E14: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-15-16 | Exception E15: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | A detached access fence is required; no data changed | — |
| TS-UC-AIS-15-17 | Exception E16: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AIS-15-18 | Exception E17: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-15-19 | Exception E18: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Authentication required; no data changed | — |
| TS-UC-AIS-15-20 | Exception E19: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Authentication required; no data changed | — |
| TS-UC-AIS-15-21 | Exception E20: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Authentication required; no data changed | — |
| TS-UC-AIS-15-22 | Exception E21: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Workspace not found; no data changed | — |
| TS-UC-AIS-15-23 | Exception E22: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Workspace not found; no data changed | — |
| TS-UC-AIS-15-24 | Exception E23: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Workspace not found; no data changed | — |
| TS-UC-AIS-15-25 | Exception E24: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Authentication required; no data changed | — |
| TS-UC-AIS-15-26 | Exception E25: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Workspace not found; no data changed | — |
| TS-UC-AIS-15-27 | Boundary values of Receive batch source generation [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-28 | Boundary values of Receive batch connector revision [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-29 | Boundary values of Receive batch batch key [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-30 | Boundary values of Receive batch cursor after [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Receive batch source generation

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of Receive batch connector revision

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of Receive batch batch key

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 255 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 256 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

### Boundary values of Receive batch cursor after

| Value | Result |
|---|---|
| 4096 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 4097 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

## UC-AIS-18: Validate connector source configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-18-01 | POST /api/v1/connectors/sources/{source_id}/validate: main flow [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | the postconditions hold | — |
| TS-UC-AIS-18-02 | Exception E1: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-18-03 | Exception E2: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-18-04 | Exception E3: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-18-05 | Exception E4: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-18-06 | Exception E5: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-18-07 | Exception E6: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-18-08 | Exception E7: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-18-09 | Exception E8: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-18-10 | Exception E9: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-18-11 | Exception E10: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-18-12 | Exception E11: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-18-13 | Exception E12: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-18-14 | Exception E13: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-18-15 | Exception E14: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-18-16 | Exception E15: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Authentication required; no data changed | — |
| TS-UC-AIS-18-17 | Exception E16: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace not found; no data changed | — |
| TS-UC-AIS-18-18 | Exception E17: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace not found; no data changed | — |
| TS-UC-AIS-18-19 | Exception E18: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Authentication required; no data changed | — |
| TS-UC-AIS-18-20 | Exception E19: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace not found; no data changed | — |
| TS-UC-AIS-18-21 | Exception E20: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace not found; no data changed | — |
| TS-UC-AIS-18-22 | Exception E21: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace membership changed; no data changed | — |
| TS-UC-AIS-18-23 | Exception E22: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Workspace membership changed; no data changed | — |
| TS-UC-AIS-18-24 | Exception E23: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Original collector access changed; no data changed | — |
| TS-UC-AIS-18-25 | Exception E24: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-18-26 | Exception E25: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Connector collection unavailable; no data changed | — |
| TS-UC-AIS-18-27 | Boundary values of Rule name [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | values inside the bounds are accepted, values outside are rejected | likely covered by screens ${theme} ${vp.name} [e2e/screens-capture.spec.ts:220-290](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/screens-capture.spec.ts#L220-L290) |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 1 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 160 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 161 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |

## UC-AIS-14: POST /api/v1/ingestion/batches ModuleLifecycleRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-14-01 | POST /api/v1/ingestion/batches: main flow [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | the postconditions hold | — |
| TS-UC-AIS-14-02 | Exception E1: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Cursor exceeds 4096 UTF-8 bytes; no data changed | — |
| TS-UC-AIS-14-03 | Exception E2: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Batch payload exceeds 10 MiB; no data changed | — |
| TS-UC-AIS-14-04 | Exception E3: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | provider record metadata is reserved for trusted normalization; no data changed | — |
| TS-UC-AIS-14-05 | Exception E4: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Collector authentication required; no data changed | — |
| TS-UC-AIS-14-06 | Exception E5: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Ingestion unavailable; no data changed | — |
| TS-UC-AIS-14-07 | Exception E6: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-14-08 | Exception E7: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-14-09 | Exception E8: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-14-10 | Exception E9: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-14-11 | Exception E10: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-14-12 | Exception E11: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-14-13 | Exception E12: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-14-14 | Exception E13: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-14-15 | Exception E14: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Authentication required; no data changed | — |
| TS-UC-AIS-14-16 | Exception E15: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Workspace owner required; no data changed | — |
| TS-UC-AIS-14-17 | Exception E16: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Explicit configured multi-workspace flag is required; no data changed | — |
| TS-UC-AIS-14-18 | Exception E17: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Duplicate module id; no data changed | — |
| TS-UC-AIS-14-19 | Exception E18: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-AIS-14-20 | Exception E19: validation [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | alpha_vantage_result_exceeds_point_limit; no data changed | — |
| TS-UC-AIS-14-21 | Boundary values of Receive batch source generation [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-22 | Boundary values of Receive batch connector revision [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-23 | Boundary values of Receive batch batch key [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-24 | Boundary values of Receive batch cursor after [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-25 | Boundary values of Connector preview records [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Receive batch source generation

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of Receive batch connector revision

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of Receive batch batch key

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 255 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 256 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of Receive batch cursor after

| Value | Result |
|---|---|
| 4096 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 4097 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of Connector preview records

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 500 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 501 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

## UC-AIS-04: Delete credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-04-01 | delete: main flow [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) | the postconditions hold | — |

## UC-AIS-17: Save retention settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-17-01 | use lifecycle settings controller RetentionSettingsRecord: main flow [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | the postconditions hold | — |
| TS-UC-AIS-17-02 | Exception E1: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace session is unavailable; no data changed | — |
| TS-UC-AIS-17-03 | Exception E2: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | ; no data changed | — |
| TS-UC-AIS-17-04 | Exception E3: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-17-05 | Exception E4: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-17-06 | Exception E5: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-17-07 | Exception E6: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-17-08 | Exception E7: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-17-09 | Exception E8: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-17-10 | Exception E9: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-17-11 | Exception E10: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-17-12 | Exception E11: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required; no data changed | — |
| TS-UC-AIS-17-13 | Exception E12: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace owner required; no data changed | — |
| TS-UC-AIS-17-14 | Exception E13: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Explicit configured multi-workspace flag is required; no data changed | — |
| TS-UC-AIS-17-15 | Exception E14: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-17-16 | Exception E15: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-17-17 | Exception E16: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-17-18 | Exception E17: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AIS-17-19 | Exception E18: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AIS-17-20 | Exception E19: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-17-21 | Exception E20: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required; no data changed | — |
| TS-UC-AIS-17-22 | Exception E21: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required; no data changed | — |
| TS-UC-AIS-17-23 | Exception E22: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required; no data changed | — |
| TS-UC-AIS-17-24 | Exception E23: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace not found; no data changed | — |
| TS-UC-AIS-17-25 | Exception E24: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace not found; no data changed | — |
| TS-UC-AIS-17-26 | Exception E25: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Workspace not found; no data changed | — |
| TS-UC-AIS-17-27 | Role OwnerWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-28 | Role workspace context with role owner without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-29 | Role workspace read without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-30 | Role WorkspaceWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |

## UC-AIS-16: Rotate HTTP header credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-16-01 | rotate http header: main flow [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | the postconditions hold | — |
| TS-UC-AIS-16-02 | Exception E1: guard [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | Credential update outcome is unknown; no data changed | — |
| TS-UC-AIS-16-03 | Exception E2: guard [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | n8n rejected credential update; no data changed | — |

## UC-AIS-01: Create HTTP header credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-01-01 | create http header: main flow [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) | the postconditions hold | — |
| TS-UC-AIS-01-02 | Exception E1: guard [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) | Credential create outcome is unknown; no data changed | — |
| TS-UC-AIS-01-03 | Exception E2: guard [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) | n8n rejected credential creation; no data changed | — |
| TS-UC-AIS-01-04 | Exception E3: guard [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) | Credential create response omitted its ID; no data changed | — |

## UC-AIS-19: View/Search ModuleLifecycleRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-19-01 | View/Search ModuleLifecycleRecord: main flow [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) | the postconditions hold | — |

## UC-AIS-20: account deletion intro

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-20-01 | account deletion intro: main flow [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) | the postconditions hold | — |

