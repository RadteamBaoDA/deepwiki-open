# Test Scenarios: External data source collection and ingestion

> Coverage is estimated from test names.

## UC-AIS-13: Retrieve an agent profile

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-13-01 | GET /api/v1/agents/profiles/{profile_id}: main flow [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | the postconditions hold | — |
| TS-UC-AIS-13-02 | Exception E1: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Agent profile not found; no data changed | — |
| TS-UC-AIS-13-03 | Exception E2: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | ; no data changed | likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-AIS-13-04 | Exception E3: guard [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-AIS-13-05 | Exception E4: validation [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |

## UC-AIS-08: Preview RSS items of a connector source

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
| TS-UC-AIS-08-10 | Exception E9: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-08-11 | Exception E10: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Source not found; no data changed | — |
| TS-UC-AIS-08-12 | Exception E11: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | ; no data changed | — |
| TS-UC-AIS-08-13 | Exception E12: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Connector collection fence is stale; no data changed | — |
| TS-UC-AIS-08-14 | Exception E13: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Source is not active; no data changed | — |
| TS-UC-AIS-08-15 | Exception E14: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | REST connector requires items_path; no data changed | — |
| TS-UC-AIS-08-16 | Exception E15: guard [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) | Only credential-free HTTP(S) URLs are allowed; no data changed | — |

## UC-AIS-05: GET /api/v1/exports/{output_format}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-05-01 | GET /api/v1/exports/{output_format}: main flow [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | the postconditions hold | — |
| TS-UC-AIS-05-02 | Exception E1: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-05-03 | Exception E2: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-05-04 | Exception E3: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-05-05 | Exception E4: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export actor does not match the workspace owner; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-AIS-05-06 | Exception E5: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Owner export exceeded its declared page bound; no data changed | — |
| TS-UC-AIS-05-07 | Exception E6: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export exceeds the 32 MiB download bound; no data changed | — |
| TS-UC-AIS-05-08 | Exception E7: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Export contains too many records for one bounded download; no data changed | — |
| TS-UC-AIS-05-09 | Exception E8: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Rendered export exceeds the 32 MiB download bound; no data changed | — |
| TS-UC-AIS-05-10 | Exception E9: guard [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Owner data changed during export; retry the download; no data changed | — |
| TS-UC-AIS-05-11 | Exception E10: guard (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) | Conversation export privacy changed; retry the download; no data changed | — |

## UC-AIS-11: Return country intelligence index scope to external client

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

## UC-AIS-12: Retrieve correlated intelligence signals for a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-12-01 | GET /api/v1/intelligence/correlations: main flow [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | the postconditions hold | — |
| TS-UC-AIS-12-02 | Exception E1: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | correlation time bounds must be timezone-aware; no data changed | — |
| TS-UC-AIS-12-03 | Exception E2: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | correlation scope is invalid; no data changed | — |
| TS-UC-AIS-12-04 | Exception E3: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Instance operator identity is required; no data changed | — |
| TS-UC-AIS-12-05 | Exception E4: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-12-06 | Exception E5: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AIS-12-07 | Exception E6: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-12-08 | Exception E7: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-12-09 | Exception E8: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-12-10 | Exception E9: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-AIS-12-11 | Exception E10: guard [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) | Correlation query is invalid; no data changed | — |

## UC-AIS-09: Deliver proxied remote media to an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-09-01 | GET /api/v1/media/proxy: main flow [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | the postconditions hold | — |
| TS-UC-AIS-09-02 | Exception E1: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | ; no data changed | likely covered by test_token_is_bound_to_its_subject [chat/test_media.py:226-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_media.py#L226-L235) |
| TS-UC-AIS-09-03 | Exception E2: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | expired; no data changed | — |
| TS-UC-AIS-09-04 | Exception E3: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-09-05 | Exception E4: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-09-06 | Exception E5: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-09-07 | Exception E6: guard [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | Remote widget media is disabled; no data changed | — |
| TS-UC-AIS-09-08 | Exception E7: validation [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) | Telegram token is invalid; no data changed | — |

## UC-AIS-10: Serve map tile media to an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-10-01 | GET /api/v1/media/tile/{z}/{x}/{y}: main flow [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | the postconditions hold | — |
| TS-UC-AIS-10-02 | Exception E1: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | ; no data changed | — |
| TS-UC-AIS-10-03 | Exception E2: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-10-04 | Exception E3: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AIS-10-05 | Exception E4: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-10-06 | Exception E5: guard [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) | Remote widget media is disabled; no data changed | — |

## UC-AIS-07: POST /api/v1/auth/google/unlink identity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-07-01 | POST /api/v1/auth/google/unlink: main flow [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | the postconditions hold | — |
| TS-UC-AIS-07-02 | Exception E1: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF token is invalid; no data changed | — |
| TS-UC-AIS-07-03 | Exception E2: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF protection is not configured; no data changed | — |
| TS-UC-AIS-07-04 | Exception E3: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Reauthentication required; no data changed | — |
| TS-UC-AIS-07-05 | Exception E4: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Google account is not linked; no data changed | — |
| TS-UC-AIS-07-06 | Exception E5: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Cannot remove the last sign-in method; no data changed | — |

## UC-AIS-03: Admit a collection request for a data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-03-01 | POST /api/v1/connectors/sources/{source_id}/collection-admission: main flow [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | the postconditions hold | — |
| TS-UC-AIS-03-02 | Exception E1: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace ID is required; no data changed | — |
| TS-UC-AIS-03-03 | Exception E2: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid workspace owner is required; no data changed | — |
| TS-UC-AIS-03-04 | Exception E3: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive actor ID is required; no data changed | — |
| TS-UC-AIS-03-05 | Exception E4: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A positive membership revision is required; no data changed | — |
| TS-UC-AIS-03-06 | Exception E5: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AIS-03-07 | Exception E6: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AIS-03-08 | Exception E7: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-03-09 | Exception E8: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source collector authentication required; no data changed | — |
| TS-UC-AIS-03-10 | Exception E9: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-03-11 | Exception E10: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | Source not found; no data changed | — |
| TS-UC-AIS-03-12 | Exception E11: guard [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | MCP collector bearer is valid only for MCP sources; no data changed | likely covered by test_mcp_bearer_fallback_only_for_mcp_sources [connectors/test_collection_admission_route.py:375-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_collection_admission_route.py#L375-L397) |
| TS-UC-AIS-03-13 | Exception E12: validation [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | err.cron; no data changed | — |
| TS-UC-AIS-03-14 | Exception E13: validation [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) | err.webhookAlias; no data changed | — |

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
| TS-UC-AIS-02-10 | Exception E9: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-02-11 | Exception E10: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Source not found; no data changed | — |
| TS-UC-AIS-02-12 | Exception E11: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | ; no data changed | — |
| TS-UC-AIS-02-13 | Exception E12: guard [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Connector collection fence is stale; no data changed | — |
| TS-UC-AIS-02-14 | Exception E13: validation [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) | Duplicate provider id; no data changed | — |

## UC-AIS-06: Request a provider fetch for a connector source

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
| TS-UC-AIS-06-11 | Exception E10: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-06-12 | Exception E11: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Source not found; no data changed | — |
| TS-UC-AIS-06-13 | Exception E12: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Native provider is not configured; no data changed | — |
| TS-UC-AIS-06-14 | Exception E13: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Provider is collected by the scheduler only; no data changed | — |
| TS-UC-AIS-06-15 | Exception E14: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | REST connector requires items_path; no data changed | — |
| TS-UC-AIS-06-16 | Exception E15: guard [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) | Connector collection fence is stale; no data changed | — |

## UC-AIS-15: Sync connector source collection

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
| TS-UC-AIS-15-10 | Exception E9: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-15-11 | Exception E10: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source not found; no data changed | — |
| TS-UC-AIS-15-12 | Exception E11: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | ; no data changed | — |
| TS-UC-AIS-15-13 | Exception E12: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Connector collection fence is stale; no data changed | — |
| TS-UC-AIS-15-14 | Exception E13: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | Source is not active; no data changed | — |
| TS-UC-AIS-15-15 | Exception E14: guard [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | REST connector requires items_path; no data changed | — |
| TS-UC-AIS-15-16 | Exception E15: validation [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | alpha_vantage_result_exceeds_point_limit; no data changed | — |
| TS-UC-AIS-15-17 | Boundary values of Receive batch source generation [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-18 | Boundary values of Receive batch connector revision [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-19 | Boundary values of Receive batch batch key [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-20 | Boundary values of Receive batch cursor after [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-15-21 | Boundary values of Connector preview records [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) | values inside the bounds are accepted, values outside are rejected | — |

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

### Boundary values of Connector preview records

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 1 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 500 | accepted [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| 501 | rejected [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |

## UC-AIS-18: Validate external data source connection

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
| TS-UC-AIS-18-10 | Exception E9: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-18-11 | Exception E10: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source not found; no data changed | — |
| TS-UC-AIS-18-12 | Exception E11: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | ; no data changed | — |
| TS-UC-AIS-18-13 | Exception E12: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Connector validation fence is stale; no data changed | — |
| TS-UC-AIS-18-14 | Exception E13: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Source is not active; no data changed | — |
| TS-UC-AIS-18-15 | Exception E14: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | REST connector requires items_path; no data changed | — |
| TS-UC-AIS-18-16 | Exception E15: guard [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | Only credential-free HTTP(S) URLs are allowed; no data changed | — |
| TS-UC-AIS-18-17 | Boundary values of Rule name [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) | values inside the bounds are accepted, values outside are rejected | likely covered by screens ${theme} ${vp.name} [e2e/screens-capture.spec.ts:220-290](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/screens-capture.spec.ts#L220-L290) |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 1 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 160 | accepted [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| 161 | rejected [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |

## UC-AIS-14: Receive ingestion batch from external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-14-01 | POST /api/v1/ingestion/batches: main flow [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | the postconditions hold | — |
| TS-UC-AIS-14-02 | Exception E1: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Cursor exceeds 4096 UTF-8 bytes; no data changed | — |
| TS-UC-AIS-14-03 | Exception E2: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Batch payload exceeds 10 MiB; no data changed | — |
| TS-UC-AIS-14-04 | Exception E3: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | provider record metadata is reserved for trusted normalization; no data changed | — |
| TS-UC-AIS-14-05 | Exception E4: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Collector authentication required; no data changed | — |
| TS-UC-AIS-14-06 | Exception E5: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Ingestion unavailable; no data changed | — |
| TS-UC-AIS-14-07 | Exception E6: validation [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | alpha_vantage_result_exceeds_point_limit; no data changed | — |
| TS-UC-AIS-14-08 | Boundary values of Receive batch source generation [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-09 | Boundary values of Receive batch connector revision [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-10 | Boundary values of Receive batch batch key [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-11 | Boundary values of Receive batch cursor after [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AIS-14-12 | Boundary values of Connector preview records [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |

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

## UC-AIS-04: Delete a credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-04-01 | delete: main flow [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) | the postconditions hold | — |

## UC-AIS-17: use lifecycle settings controller RetentionSettingsRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-17-01 | use lifecycle settings controller RetentionSettingsRecord: main flow [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | the postconditions hold | — |
| TS-UC-AIS-17-02 | Exception E1: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | ; no data changed | — |
| TS-UC-AIS-17-03 | Exception E2: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AIS-17-04 | Exception E3: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Retention settings singleton could not be initialized | — |
| TS-UC-AIS-17-05 | Exception E4: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Retention settings changed; reload before saving | — |
| TS-UC-AIS-17-06 | Exception E5: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Authentication required | — |
| TS-UC-AIS-17-07 | Exception E6: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Unknown module | — |
| TS-UC-AIS-17-08 | Exception E7: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Instance modules cannot be changed through workspace settings | — |
| TS-UC-AIS-17-09 | Exception E8: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | This module is not available in this build | — |
| TS-UC-AIS-17-10 | Exception E9: guard [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Module settings changed; reload before saving | — |
| TS-UC-AIS-17-11 | Exception E11: guard (only when `update.enabled`) [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | Enable dependencies first | — |
| TS-UC-AIS-17-12 | Role OwnerWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-13 | Role workspace context with role owner without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-14 | Role workspace read without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-15 | Role WorkspaceWrite without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-16 | Role admin viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-17 | Role admin_viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-18 | Role administrator viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-19 | Role browser.owner_principal without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-20 | Role instance operator without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-21 | Role instance_admin without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-22 | Role instance_operator without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-23 | Role member without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-24 | Role non-admin viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-25 | Role owner or admin_viewer role without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-26 | Role owner read admission for rest-sample without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-27 | Role owner role without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-28 | Role owner, admin_viewer without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-29 | Role owner_admin_viewer_role without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |
| TS-UC-AIS-17-30 | Role require account without permission [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) | action denied, no data changed | — |

## UC-AIS-16: Rotate HTTP header credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-16-01 | rotate http header: main flow [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | the postconditions hold | — |
| TS-UC-AIS-16-02 | Exception E1: guard [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | Credential update outcome is unknown; no data changed | — |
| TS-UC-AIS-16-03 | Exception E2: guard [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) | n8n rejected credential update; no data changed | — |

## UC-AIS-01: Create HTTP header

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-01-01 | create http header: main flow [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) | the postconditions hold | — |

## UC-AIS-19: View/Search ModuleLifecycleRecord

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-19-01 | View/Search ModuleLifecycleRecord: main flow [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) | the postconditions hold | — |

## UC-AIS-20: account deletion intro

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AIS-20-01 | account deletion intro: main flow [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) | the postconditions hold | — |

