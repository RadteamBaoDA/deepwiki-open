# Business Rules: System Health and Operations Monitoring

## Rules

| Class | Rules |
|---|---|
| validation | 12 |
| calculation | 5 |
| integrity | 3 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-SYS-01 | History settings expected revision must be at least 1 [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) | validation | api |  |
| BR-SYS-02 | Retention_days or sample_interval_minutes is required [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136) | validation | api |  |
| BR-SYS-03 | Price rate input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) | validation | domain |  |
| BR-SYS-04 | Price rate output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295) | validation | domain |  |
| BR-SYS-05 | History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) | validation | api |  |
| BR-SYS-06 | History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) | validation | api |  |
| BR-SYS-07 | History retention has a value limit [sources/_purge_jobs.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_purge_jobs.py#L586-L586) [versions/0009_system_health_history.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L36-L36) | validation | db, domain | Inconsistency |
| BR-SYS-08 | Rejected when the PostgreSQL health state is not "healthy" [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42) | validation | — |  |
| BR-SYS-09 | Rejected with "Reconciliation run not found" when no reconciliation run is found for the requested run ID [temporal/routes.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L102-L103) | validation | — |  |
| BR-SYS-10 | Rejected with "Run not found" when no run is found for the requested kind and run ID [observability/operations_routes.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L51-L52) | validation | — |  |
| BR-SYS-11 | Rejected with "History settings changed; reload and retry" when the history settings row is missing [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) | validation | — |  |
| BR-SYS-12 | Rejected with "retention_days or sample_interval_minutes is required" when retention_days is None and sample_interval_minutes is None [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) | validation | — |  |
| BR-SYS-13 | Pg tps avg is the average transactions per second, computed from the change in committed transaction count divided by the change in elapsed time, rounded to 2 decimals. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237) | calculation | — |  |
| BR-SYS-14 | Queue writable is calculated as whether the redis_memory value for "used_bytes" (defaulting to 0) is less than max_bytes multiplied by QUEUE_FULL_RATIO. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30) | calculation | — |  |
| BR-SYS-15 | Graph Reconcile Run queued is the scanned count minus the done, held and errors counts. [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101) | calculation | — |  |
| BR-SYS-16 | Usage estimated cost is calculated from the input token count times the input rate per 1000, plus the output token count times the output rate per 1000, divided by 1000. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345) | calculation | — |  |
| BR-SYS-17 | Usage unknown is the sum of the values of the 'model_usage_unknown_total' counter when processes are present, otherwise 'null'. [observability/usage-panel.tsx:91-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/usage-panel.tsx#L91-L93) | calculation | — |  |
| BR-SYS-18 | Health history retention settings id must pass its custom check [versions/0009_system_health_history.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L35-L35) | integrity | db |  |
| BR-SYS-19 | System Health Check queue backlog must be at least 0 [versions/0009_system_health_history.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L25-L25) | integrity | db |  |
| BR-SYS-20 | Automatic collection must pass its custom check [versions/0009_system_health_history.py:37-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L37-L39) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-SYS-01 | `HistorySettingsUpdate.expected_revision (min)` [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) |
| BR-SYS-02 | `HistorySettingsUpdate (custom)` [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136) |
| BR-SYS-03 | `PriceRate.input_per_1k (min)` [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) |
| BR-SYS-04 | `PriceRate.output_per_1k (min)` [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295) |
| BR-SYS-05 | `HistorySettingsUpdate.retention_days (max)` [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) |
| BR-SYS-06 | `HistorySettingsUpdate.retention_days (min)` [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) |
| BR-SYS-07 | `retention_days (range)`, `system_history_settings.retention_days (range)` [sources/_purge_jobs.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_purge_jobs.py#L586-L586) [versions/0009_system_health_history.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L36-L36) |
| BR-SYS-08 | `guard:core/system/health.py:41` [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42) |
| BR-SYS-09 | `guard:modules/knowledge/temporal/routes.py:102` [temporal/routes.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L102-L103) |
| BR-SYS-10 | `guard:modules/observability/operations_routes.py:51` [observability/operations_routes.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L51-L52) |
| BR-SYS-11 | `guard:settings_revision_conflict` [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) |
| BR-SYS-12 | `HistorySettingsUpdate._require_a_change:guard` [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) |
| BR-SYS-13 | `pg_tps_avg` [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237) |
| BR-SYS-14 | `queue_writable.threshold` [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30) |
| BR-SYS-15 | `reconcile_status.queued` [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101) |
| BR-SYS-16 | `Usage.estimated_cost` [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345) |
| BR-SYS-17 | `usageUnknown` [observability/usage-panel.tsx:91-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/usage-panel.tsx#L91-L93) |
| BR-SYS-18 | `system_history_settings.id (custom)` [versions/0009_system_health_history.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L35-L35) |
| BR-SYS-19 | `system_health_samples.queue_backlog (min)` [versions/0009_system_health_history.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L25-L25) |
| BR-SYS-20 | `system_history_settings.sample_interval_minutes (custom)` [versions/0009_system_health_history.py:37-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L37-L39) |
