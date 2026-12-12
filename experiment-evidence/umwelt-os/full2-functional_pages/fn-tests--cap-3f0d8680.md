# Test Scenarios: Owner goal and task planning management

> Coverage is estimated from test names.

## UC-GOA-05: Read current context

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-05-01 | GET /api/v1/context/current: main flow [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | the postconditions hold | — |
| TS-UC-GOA-05-02 | Exception E1: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | timezone must be a valid IANA timezone; no data changed | — |
| TS-UC-GOA-05-03 | Exception E2: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-05-04 | Exception E3: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-05-05 | Exception E4: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-05-06 | Exception E5: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-05-07 | Exception E6: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-05-08 | Exception E7: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-05-09 | Exception E8: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-05-10 | Exception E9: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-05-11 | Exception E10: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-05-12 | Exception E11: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-05-13 | Exception E12: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-05-14 | Exception E13: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-05-15 | Exception E14: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-05-16 | Exception E15: guard [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-GOA-05-17 | Boundary values of Context items [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) | values inside the bounds are accepted, values outside are rejected | likely covered by test_purge_commits_between_items_and_locks_once_per_transaction [chat/test_purge_per_item.py:17-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_purge_per_item.py#L17-L66); likely covered by test_estimate_and_cap_are_pinned_for_every_item_count [connectors/test_topic_watch_collector.py:62-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_topic_watch_collector.py#L62-L217); likely covered by test_mixed_batch_keeps_order_and_only_valid_item_is_persisted [translations/test_translations.py:189-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_translations.py#L189-L231) |

### Boundary values of Context items

| Value | Result |
|---|---|
| 100 | accepted [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |
| 101 | rejected [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |

## UC-GOA-10: Search global knowledge for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-10-01 | GET /api/v1/search/global: main flow [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | the postconditions hold | — |
| TS-UC-GOA-10-02 | Exception E1: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-10-03 | Exception E2: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-10-04 | Exception E3: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-10-05 | Exception E4: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Search query must contain non-whitespace characters; no data changed | — |
| TS-UC-GOA-10-06 | Exception E5: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-10-07 | Exception E6: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-10-08 | Exception E7: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-10-09 | Exception E8: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-10-10 | Exception E9: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-10-11 | Exception E10: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | invariant violated: unexpected type for workspace; no data changed | — |
| TS-UC-GOA-10-12 | Exception E11: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Search source fence exceeds its supported bound; no data changed | — |
| TS-UC-GOA-10-13 | Exception E12: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Remote search requires current source-generation fences; no data changed | — |
| TS-UC-GOA-10-14 | Exception E13: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Workspace owner required; no data changed | — |
| TS-UC-GOA-10-15 | Exception E14: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-10-16 | Exception E15: guard [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-10-17 | Boundary values of Allowed sources [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-GOA-10-18 | Boundary values of Task q [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Allowed sources

| Value | Result |
|---|---|
| 32 | accepted [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |
| 33 | rejected [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |

### Boundary values of Task q

| Value | Result |
|---|---|
| 1 | rejected [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |
| 2 | accepted [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |

## UC-GOA-11: List news stories for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-11-01 | GET /api/v1/stories: main flow [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | the postconditions hold | — |
| TS-UC-GOA-11-02 | Exception E1: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | Story dates must include a timezone; no data changed | — |
| TS-UC-GOA-11-03 | Exception E2: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | source_ids must be unique; no data changed | — |
| TS-UC-GOA-11-04 | Exception E3: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-11-05 | Exception E4: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-11-06 | Exception E5: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-11-07 | Exception E6: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-11-08 | Exception E7: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-11-09 | Exception E8: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-11-10 | Exception E9: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-11-11 | Exception E10: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-11-12 | Exception E11: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-11-13 | Exception E12: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-11-14 | Exception E13: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-11-15 | Exception E14: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-11-16 | Exception E15: guard [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-11-17 | Boundary values of Allowed sources [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-GOA-11-18 | Boundary values of Task q [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Allowed sources

| Value | Result |
|---|---|
| 32 | accepted [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |
| 33 | rejected [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |

### Boundary values of Task q

| Value | Result |
|---|---|
| 1 | rejected [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |
| 2 | accepted [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |

## UC-GOA-01: Review notifications

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-01-01 | Notifications, {count} unread: main flow [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | the postconditions hold | — |
| TS-UC-GOA-01-02 | Exception E1: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-01-03 | Exception E2: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-01-04 | Exception E3: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-01-05 | Exception E4: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-01-06 | Exception E5: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-01-07 | Exception E6: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-01-08 | Exception E7: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-01-09 | Exception E8: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-01-10 | Exception E9: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-01-11 | Exception E10: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-01-12 | Exception E11: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-01-13 | Exception E12: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-01-14 | Exception E13: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-01-15 | Exception E14: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-GOA-01-16 | Exception E15: guard [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-GOA-02: Mark notifications as read

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-02-01 | No notifications.: main flow [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | No notifications. | — |
| TS-UC-GOA-02-02 | Exception E1: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-02-03 | Exception E2: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-02-04 | Exception E3: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-02-05 | Exception E4: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-02-06 | Exception E5: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-02-07 | Exception E6: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-02-08 | Exception E7: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-02-09 | Exception E8: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-02-10 | Exception E9: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-02-11 | Exception E10: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-02-12 | Exception E11: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-02-13 | Exception E12: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-02-14 | Exception E13: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-02-15 | Exception E14: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-GOA-02-16 | Exception E15: guard [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-GOA-06: Delete goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-06-01 | delete goal: main flow [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | the postconditions hold | — |
| TS-UC-GOA-06-02 | Exception E1: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-06-03 | Exception E2: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-06-04 | Exception E3: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-06-05 | Exception E4: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-06-06 | Exception E5: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-06-07 | Exception E6: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-06-08 | Exception E7: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-06-09 | Exception E8: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-06-10 | Exception E9: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-06-11 | Exception E10: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-06-12 | Exception E11: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-06-13 | Exception E12: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-06-14 | Exception E13: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-06-15 | Exception E14: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-06-16 | Exception E15: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-GOA-07: delete task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-07-01 | delete task: main flow [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | the postconditions hold | — |
| TS-UC-GOA-07-02 | Exception E1: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-07-03 | Exception E2: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-07-04 | Exception E3: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-07-05 | Exception E4: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-07-06 | Exception E5: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-07-07 | Exception E6: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-07-08 | Exception E7: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-07-09 | Exception E8: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-07-10 | Exception E9: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-07-11 | Exception E10: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-07-12 | Exception E11: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-07-13 | Exception E12: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-07-14 | Exception E13: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-07-15 | Exception E14: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-GOA-07-16 | Exception E15: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-GOA-14: Update goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-14-01 | update goal: main flow [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | the postconditions hold | — |
| TS-UC-GOA-14-02 | Exception E1: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-14-03 | Exception E2: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | goal patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-14-04 | Exception E3: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-14-05 | Exception E4: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-14-06 | Exception E5: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-14-07 | Exception E6: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-14-08 | Exception E7: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-14-09 | Exception E8: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-14-10 | Exception E9: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-14-11 | Exception E10: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-14-12 | Exception E11: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-14-13 | Exception E12: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-14-14 | Exception E13: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-14-15 | Exception E14: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-14-16 | Exception E15: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |

## UC-GOA-15: Mark task state

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-15-01 | Mark {title} {state} (Task list): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-GOA-15-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-15-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | task patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-15-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-15-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-15-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-15-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-15-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-15-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-15-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-15-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-15-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-15-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-15-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-15-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-15-16 | Exception E15: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |

## UC-GOA-16: Update task from Task form

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-16-01 | update task (Task form): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-GOA-16-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-16-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | task patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-16-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-16-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-16-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-16-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-16-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-16-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-16-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-16-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-16-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-16-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-16-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-16-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-16-16 | Exception E15: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |

## UC-GOA-08: Generate brief

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-08-01 | Generate brief (First run setup): main flow [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) | the postconditions hold | — |
| TS-UC-GOA-08-02 | Exception E1: guard [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) | ; no data changed | — |

## UC-GOA-09: Generate daily brief

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-09-01 | Generate brief (Daily brief): main flow [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) | the postconditions hold | — |
| TS-UC-GOA-09-02 | Exception E1: guard [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) | ; no data changed | — |

## UC-GOA-03: Create goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-03-01 | create goal: main flow [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | the postconditions hold | — |
| TS-UC-GOA-03-02 | Exception E1: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-03-03 | Exception E2: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-03-04 | Exception E3: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A new goal cannot link tasks before it exists; no data changed | — |
| TS-UC-GOA-03-05 | Exception E4: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A goal may contain at most 100 milestone and entity references; no data changed | — |
| TS-UC-GOA-03-06 | Exception E5: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-03-07 | Exception E6: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-03-08 | Exception E7: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-03-09 | Exception E8: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-03-10 | Exception E9: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-03-11 | Exception E10: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-03-12 | Exception E11: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-03-13 | Exception E12: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-03-14 | Exception E13: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-03-15 | Exception E14: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-03-16 | Exception E15: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A valid source ID and positive generation are required; no data changed | — |

## UC-GOA-12: Search or run a command

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-12-01 | Search or run a command (Command palette): main flow [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | the postconditions hold | — |
| TS-UC-GOA-12-02 | Exception E1: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | ; no data changed | likely covered by test_stale_clause_uses_each_routes_own_window [core/test_dispatch_stale_window.py:33-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_dispatch_stale_window.py#L33-L45) |
| TS-UC-GOA-12-03 | Exception E2: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-12-04 | Exception E3: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-12-05 | Exception E4: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-12-06 | Exception E5: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-12-07 | Exception E6: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-12-08 | Exception E7: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-12-09 | Exception E8: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-12-10 | Exception E9: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-12-11 | Exception E10: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | invariant violated: unexpected type for workspace; no data changed | — |
| TS-UC-GOA-12-12 | Exception E11: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Search source fence exceeds its supported bound; no data changed | — |
| TS-UC-GOA-12-13 | Exception E12: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Remote search requires current source-generation fences; no data changed | — |
| TS-UC-GOA-12-14 | Exception E13: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Workspace owner required; no data changed | — |
| TS-UC-GOA-12-15 | Exception E14: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-12-16 | Exception E15: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Source identity and generation must be supplied together; no data changed | — |

## UC-GOA-13: Add selected context items to a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-13-01 | Add selected (Context picker): main flow [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | the postconditions hold | — |
| TS-UC-GOA-13-02 | Exception E1: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | ; no data changed | likely covered by test_stale_clause_uses_each_routes_own_window [core/test_dispatch_stale_window.py:33-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_dispatch_stale_window.py#L33-L45) |
| TS-UC-GOA-13-03 | Exception E2: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-13-04 | Exception E3: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-13-05 | Exception E4: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-13-06 | Exception E5: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-13-07 | Exception E6: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-13-08 | Exception E7: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-13-09 | Exception E8: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-13-10 | Exception E9: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-13-11 | Exception E10: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | invariant violated: unexpected type for workspace; no data changed | — |
| TS-UC-GOA-13-12 | Exception E11: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Search source fence exceeds its supported bound; no data changed | — |
| TS-UC-GOA-13-13 | Exception E12: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Remote search requires current source-generation fences; no data changed | — |
| TS-UC-GOA-13-14 | Exception E13: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Workspace owner required; no data changed | — |
| TS-UC-GOA-13-15 | Exception E14: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-13-16 | Exception E15: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Source identity and generation must be supplied together; no data changed | — |

## UC-GOA-04: Create task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-04-01 | create task: main flow [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | the postconditions hold | — |
| TS-UC-GOA-04-02 | Exception E1: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-GOA-04-03 | Exception E2: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-GOA-04-04 | Exception E3: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid workspace ID is required; no data changed | — |
| TS-UC-GOA-04-05 | Exception E4: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-04-06 | Exception E5: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Instance operator identity is required; no data changed | — |
| TS-UC-GOA-04-07 | Exception E6: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid workspace owner is required; no data changed | — |
| TS-UC-GOA-04-08 | Exception E7: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-GOA-04-09 | Exception E8: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-04-10 | Exception E9: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-GOA-04-11 | Exception E10: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A positive membership revision is required; no data changed | — |
| TS-UC-GOA-04-12 | Exception E11: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A positive actor ID is required; no data changed | — |
| TS-UC-GOA-04-13 | Exception E12: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-GOA-04-14 | Exception E13: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-GOA-04-15 | Exception E14: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-GOA-04-16 | Exception E15: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |

## UC-GOA-22: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-22-01 | View/Search Goal: main flow [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) | the postconditions hold | — |

## UC-GOA-19: View/Search daily brief evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-19-01 | View/Search daily brief evidence: main flow [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75) | the postconditions hold | — |

## UC-GOA-17: View/Search daily brief evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-17-01 | View/Search daily brief evidence: main flow [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11) | the postconditions hold | — |

## UC-GOA-18: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-18-01 | View/Search Goal: main flow [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) | the postconditions hold | — |

## UC-GOA-21: View/Search Task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-21-01 | View/Search Task: main flow [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) | the postconditions hold | — |

## UC-GOA-20: Review current task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-20-01 | Review current task: main flow [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) | the postconditions hold | — |

