# Test Scenarios: Manage owner-scoped chat conversations

> Coverage is estimated from test names.

## UC-CON-07: Delete a chat template

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-07-01 | DELETE /api/v1/chat/templates/{template_id}: main flow [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | the postconditions hold | — |
| TS-UC-CON-07-02 | Exception E1: guard [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-07-03 | Exception E2: guard [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-07-04 | Exception E3: guard [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-07-05 | Exception E4: guard [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | Workspace not found; no data changed | — |
| TS-UC-CON-07-06 | Exception E5: guard [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) | Built-in templates are read-only; no data changed | — |

## UC-CON-03: DELETE /api/v1/conversations/{Conversation}/pending-template Conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-03-01 | DELETE /api/v1/conversations/{Conversation}/pending-template: main flow [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) | the postconditions hold | likely covered by test_pending_requires_owned_conversation_and_template [chat/test_templates.py:151-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_templates.py#L151-L167) |
| TS-UC-CON-03-02 | Exception E1: guard [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-03-03 | Exception E2: guard [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-03-04 | Exception E3: guard [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-03-05 | Exception E4: guard [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) | Workspace not found; no data changed | — |

## UC-CON-06: Delete conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-06-01 | delete conversation: main flow [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | the postconditions hold | — |
| TS-UC-CON-06-02 | Exception E1: guard [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-CON-06-03 | Exception E2: guard [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | An explicit workspace scope is required | — |
| TS-UC-CON-06-04 | Exception E3: guard [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | Workspace owner required | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-CON-06-05 | Exception E4: guard [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | The configured multi-workspace feature flag must be a boolean | — |
| TS-UC-CON-06-06 | status is cancelled [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | likely covered by test_metrics_use_route_template_and_status_class [core/test_errors.py:136-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_errors.py#L136-L182); likely covered by test_timeout_is_cancelled_before_rollback_once_body_is_sent [chat/test_p15_w2_worker.py:262-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L262-L282); likely covered by test_telegram_ceilings_and_conflict_status_codes [connectors/test_native_collectors.py:297-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_native_collectors.py#L297-L385); likely covered by test_cancelling_one_shared_waiter_does_not_cancel_peer [dashboard/test_live_map_routes.py:464-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_live_map_routes.py#L464-L501); likely covered by test_purge_status_resolves_job_scope_before_reading [observability/test_operator_scope.py:98-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/observability/test_operator_scope.py#L98-L143) |
| TS-UC-CON-06-07 | status is denied [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | likely covered by test_member_is_denied_before_any_statement [agents/test_scope.py:51-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L51-L80); likely covered by test_missing_key_or_consent_denied_before_any_request [generative_ui/test_decisions_router.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/generative_ui/test_decisions_router.py#L148-L173); likely covered by test_admission_denied_redacts_and_never_reaches_the_model [chat/test_a2_scope_and_recovery.py:110-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_a2_scope_and_recovery.py#L110-L123); likely covered by test_nat64_metadata_answer_is_network_denied [chat/test_p15_w2_worker.py:408-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p15_w2_worker.py#L408-L485); likely covered by test_recovery_admits_each_workspace_separately_and_skips_denied [temporal/test_scope_fence.py:284-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/temporal/test_scope_fence.py#L284-L307); likely covered by test_denied_oldest_row_does_not_block_next [search/test_indexing_fences.py:433-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L433-L504); likely covered by test_search_send_denied_when_access_fence_changes [search/test_indexing_fences.py:796-862](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L796-L862) |
| TS-UC-CON-06-08 | status is expired [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | likely covered by test_redact_expired_traces_is_workspace_bound_before_limit [agents/test_scope.py:149-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_scope.py#L149-L164); likely covered by test_read_refreshes_expired_head_before_sync_access [automations/test_action_step.py:892-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L892-L994); likely covered by test_slot_acquire_only_when_free_or_expired_and_bumps_fencing_token [translations/test_worker.py:98-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L98-L108) |
| TS-UC-CON-06-09 | status is requires_review [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | — |
| TS-UC-CON-06-10 | state is failed [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | likely covered by dashboard has no gadget error states and no console errors [e2e/dashboard-datasources.spec.ts:380-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/dashboard-datasources.spec.ts#L380-L406); likely covered by ${c.id}: owner starts adding; OAuth without a configured client fails cleanly [e2e/sources-credentialed.spec.ts:69-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/sources-credentialed.spec.ts#L69-L96); likely covered by dashboard has no gadget error states and no console errors [e2e/sources-social-imports.spec.ts:145-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/sources-social-imports.spec.ts#L145-L164); likely covered by test_login_contention_is_not_recorded_as_failed_attempt [tests/test_auth_session.py:472-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/test_auth_session.py#L472-L501); likely covered by test_drain_indexing_fails_after_three_consecutive_timeouts_with_diagnostics [chat_eval/test_hybrid.py:135-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/chat_eval/test_hybrid.py#L135-L151); likely covered by test_backoff_grows_exponentially_and_fails_closed [core/test_auth_hardening.py:90-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L90-L104); likely covered by test_renew_loop_stops_when_lease_is_lost_or_redis_fails [core/test_cron_state.py:103-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_cron_state.py#L103-L124); likely covered by test_concurrent_workspaces_do_not_share_module_state [core/test_tools_principal_scope.py:82-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_tools_principal_scope.py#L82-L127); likely covered by test_release_brief_slot_internal_schedule_enabled_state [automations/test_action_step.py:762-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L762-L851); likely covered by test_state_is_bounded_to_newest_text [generative_ui/test_decisions_router.py:99-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/generative_ui/test_decisions_router.py#L99-L123); likely covered by test_allowed_sources_fails_closed_on_provided_scope [chat/test_db_query.py:714-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L714-L738); likely covered by test_lock_only_evidence_state_matches_the_unlocked_contract [chat/test_flush_revalidation_budget.py:249-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L249-L322); likely covered by test_recover_requeues_pending_and_fails_abandoned_streaming [chat/test_p14_generation_worker.py:262-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p14_generation_worker.py#L262-L304); likely covered by test_permit_and_txn_released_when_send_fails_mid_stream [chat/test_p14_sse_stream.py:307-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_p14_sse_stream.py#L307-L337); likely covered by test_crawl_fails_closed_when_pinning_cannot_resolve [connectors/test_f27_pinned_fetch.py:100-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_f27_pinned_fetch.py#L100-L136); likely covered by test_openlibrary_recent_fanout_cap_fails_without_cursor_result [connectors/test_openlibrary.py:179-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_openlibrary.py#L179-L198); likely covered by test_failed_enqueue_is_made_due_again_so_only_the_claim_governs [connectors/test_scheduler_policy.py:206-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_scheduler_policy.py#L206-L243); likely covered by test_state_resets_when_fingerprint_changes_and_legacy_fingerprint_holds [dashboard/test_highlight_delivery_t6b.py:153-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_delivery_t6b.py#L153-L201); likely covered by test_rollout_flag_and_scan_state_are_validated [ingestion/test_dispatch_loop.py:145-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_dispatch_loop.py#L145-L222); likely covered by test_non_rate_limit_gateway_error_still_fails_batch [search/test_embed_batch.py:422-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L422-L438); likely covered by test_failed_build_job_logs_the_generation_and_propagates_without_waking [search/test_hnsw_concurrent_build.py:507-530](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_hnsw_concurrent_build.py#L507-L530) |
| TS-UC-CON-06-11 | state is requires_review [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) | action rejected, no data changed | — |

## UC-CON-09: Cancel conversation deletion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-09-01 | patch conversation: main flow [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | the postconditions hold | likely covered by test_patch_conversation_marks_title_as_user_renamed [chat/test_followup.py:287-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_followup.py#L287-L340) |
| TS-UC-CON-09-02 | Exception E1: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | ; no data changed | — |
| TS-UC-CON-09-03 | Exception E2: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-09-04 | Exception E3: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-09-05 | Exception E4: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-09-06 | Exception E5: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | Workspace not found; no data changed | — |
| TS-UC-CON-09-07 | Exception E6: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | Conversation not found; no data changed | — |
| TS-UC-CON-09-08 | Exception E7: guard [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) | This temporary conversation has expired; no data changed | — |

## UC-CON-11: Save a template to the template library

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-11-01 | Save as template (Template library): main flow [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | the postconditions hold | — |
| TS-UC-CON-11-02 | Exception E1: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | ; no data changed | — |
| TS-UC-CON-11-03 | Exception E2: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-11-04 | Exception E3: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-11-05 | Exception E4: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-11-06 | Exception E5: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | Workspace not found; no data changed | — |
| TS-UC-CON-11-07 | Exception E6: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | At most {MAX_TEMPLATES} templates are allowed | — |
| TS-UC-CON-11-08 | Exception E7: guard (only when `payload.id`) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | Template not found; no data changed | — |

## UC-CON-12: What's new on {topic} today? ChatTemplate

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-12-01 | What's new on {topic} today? (Streaming bubble): main flow [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | the postconditions hold | — |
| TS-UC-CON-12-02 | Exception E1: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | ; no data changed | — |
| TS-UC-CON-12-03 | Exception E2: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-12-04 | Exception E3: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-12-05 | Exception E4: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-12-06 | Exception E5: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | Workspace not found; no data changed | — |
| TS-UC-CON-12-07 | Exception E6: guard [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | At most {MAX_TEMPLATES} templates are allowed | — |
| TS-UC-CON-12-08 | Exception E7: guard (only when `payload.id`) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) | Template not found; no data changed | — |

## UC-CON-04: Create chat conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-04-01 | create conversation: main flow [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | the postconditions hold | likely covered by test_create_conversation_stamps_scope [chat/test_workspace_stamp.py:67-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_workspace_stamp.py#L67-L78) |
| TS-UC-CON-04-02 | Exception E1: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | ; no data changed | — |
| TS-UC-CON-04-03 | Exception E2: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-04-04 | Exception E3: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-04-05 | Exception E4: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-04-06 | Exception E5: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | Workspace not found; no data changed | — |
| TS-UC-CON-04-07 | Exception E6: guard [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) | Memory export privacy state is invalid; no data changed | — |

## UC-CON-10: Send Chat Message

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-10-01 | send message: main flow [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) | the postconditions hold | — |
| TS-UC-CON-10-02 | Exception E1: guard [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) | ; no data changed | — |

## UC-CON-08: Change a chat message

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-08-01 | mutate message: main flow [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) | the postconditions hold | — |
| TS-UC-CON-08-02 | Exception E1: guard [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) | ; no data changed | — |

## UC-CON-13: Upload chat attachment

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-13-01 | upload chat attachment: main flow [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) | the postconditions hold | — |
| TS-UC-CON-13-02 | Exception E1: guard [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) | ; no data changed | — |

## UC-CON-02: Cancel chat response

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-02-01 | cancel response Response Stream Event: main flow [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | the postconditions hold | — |
| TS-UC-CON-02-02 | Exception E1: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | ; no data changed | — |
| TS-UC-CON-02-03 | Exception E2: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Response run not found; no data changed | — |
| TS-UC-CON-02-04 | Exception E3: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | A positive actor ID is required; no data changed | — |
| TS-UC-CON-02-05 | Exception E4: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CON-02-06 | Exception E5: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | A positive membership revision is required; no data changed | — |
| TS-UC-CON-02-07 | Exception E6: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Workspace not found; no data changed | — |
| TS-UC-CON-02-08 | Exception E7: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Response run not found; no data changed | — |
| TS-UC-CON-02-09 | Exception E8: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Conversation not found; no data changed | — |
| TS-UC-CON-02-10 | Exception E9: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | This temporary conversation has expired; no data changed | — |
| TS-UC-CON-02-11 | Exception E10: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Response run not found; no data changed | — |
| TS-UC-CON-02-12 | Exception E11: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | History consent is unavailable; no data changed | — |
| TS-UC-CON-02-13 | Exception E12: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | Memory export privacy state is invalid; no data changed | — |
| TS-UC-CON-02-14 | Exception E13: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | History consent fence is missing; no data changed | — |
| TS-UC-CON-02-15 | Exception E14: guard [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) | History consent changed after response admission; no data changed | — |

## UC-CON-05: Create message

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-05-01 | create message: main flow [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | the postconditions hold | — |
| TS-UC-CON-05-02 | Exception E1: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | ; no data changed | — |
| TS-UC-CON-05-03 | Exception E2: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Forced tool choice needs tools; no data changed | — |
| TS-UC-CON-05-04 | Exception E3: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Forced tool choice is not supported together with extended thinking; no data changed | — |
| TS-UC-CON-05-05 | Exception E4: guard [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) | Model gateway returned an invalid response; no data changed | — |

## UC-CON-01: Apply a template

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-01-01 | Use template: main flow [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) | the postconditions hold | likely covered by test_pending_requires_owned_conversation_and_template [chat/test_templates.py:151-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_templates.py#L151-L167) |
| TS-UC-CON-01-02 | Exception E1: guard [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |  | — |
| TS-UC-CON-01-03 | Exception E2: guard [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |  | — |

## UC-CON-14: View/Search Conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-14-01 | View/Search Conversation: main flow [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) | the postconditions hold | — |

## UC-CON-15: View/Search Conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-15-01 | View/Search Conversation: main flow [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) | the postconditions hold | — |

## UC-CON-16: get chat attachment

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON-16-01 | get chat attachment: main flow [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) | the postconditions hold | — |

