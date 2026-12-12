# Business Rules: System Health and Operations Observability

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-SYS-01 | Expected revision must be between 1 and 9007199254740991 [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) | validation | api |  |
| BR-SYS-02 | Retention_days or sample_interval_minutes is required [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136) | validation | api |  |
| BR-SYS-03 | Input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) | validation | domain |  |
| BR-SYS-04 | Output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295) | validation | domain |  |
| BR-SYS-05 | History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) | validation | api |  |
| BR-SYS-06 | History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) | validation | api |  |
| BR-SYS-07 | History retention must be between 1 and 90 [sources/_purge_jobs.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_purge_jobs.py#L586-L586) [versions/0009_system_health_history.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L36-L36) | validation | db, domain | Inconsistency |
| BR-SYS-08 | Rejected with "History settings changed; reload and retry" when the history settings record cannot be found or its state is history [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) | validation | — |  |
| BR-SYS-09 | Rejected with "retention_days or sample_interval_minutes is required" when neither a retention period in days nor a sample interval in minutes is provided [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) | validation | — |  |
| BR-SYS-10 | The system derives the system calculation result for this rule. [app-shell/connection-footer.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/connection-footer.tsx#L81-L81) | calculation | — |  |
| BR-SYS-11 | The condition of this rule could not be worded in business terms. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237) | calculation | — |  |
| BR-SYS-12 | The condition of this rule could not be worded in business terms. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30) | calculation | — |  |
| BR-SYS-13 | The condition of this rule could not be worded in business terms. [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101) | calculation | — |  |
| BR-SYS-14 | The condition of this rule could not be worded in business terms. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345) | calculation | — |  |
| BR-SYS-15 | Id must pass its custom check [versions/0009_system_health_history.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L35-L35) | integrity | db |  |
| BR-SYS-16 | Queue backlog must be at least 0 [versions/0009_system_health_history.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L25-L25) | integrity | db |  |
| BR-SYS-17 | Reservations evidence reservations has a value limit [temporal/models.py:61-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L61-L64) | integrity | db |  |
| BR-SYS-18 | Automatic collection must pass its custom check [versions/0009_system_health_history.py:37-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L37-L39) | integrity | db |  |
| BR-SYS-19 | Source id generation ordinal must be unique [temporal/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L60-L60) | integrity | db |  |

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
| BR-SYS-08 | `guard:settings_revision_conflict` [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) |
| BR-SYS-09 | `HistorySettingsUpdate._require_a_change:guard` [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) |
| BR-SYS-10 | `overall` [app-shell/connection-footer.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/connection-footer.tsx#L81-L81) |
| BR-SYS-11 | `pg_tps_avg` [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237) |
| BR-SYS-12 | `queue_writable.threshold` [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30) |
| BR-SYS-13 | `reconcile_status.queued` [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101) |
| BR-SYS-14 | `Usage.estimated_cost` [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345) |
| BR-SYS-15 | `system_history_settings.id (custom)` [versions/0009_system_health_history.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L35-L35) |
| BR-SYS-16 | `system_health_samples.queue_backlog (min)` [versions/0009_system_health_history.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L25-L25) |
| BR-SYS-17 | `reservations, evidence_reservations (range)` [temporal/models.py:61-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L61-L64) |
| BR-SYS-18 | `system_history_settings.sample_interval_minutes (custom)` [versions/0009_system_health_history.py:37-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0009_system_health_history.py#L37-L39) |
| BR-SYS-19 | `source_id, generation, ordinal (unique)` [temporal/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L60-L60) |
