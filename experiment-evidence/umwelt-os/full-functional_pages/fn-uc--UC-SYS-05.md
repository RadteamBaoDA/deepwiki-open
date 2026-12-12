# UC-SYS-05: save history settings Health History Retention Settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-SYS-05 [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Goal: The system updates Health History Retention Settings. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Actors: owner [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Trigger: owner submits History retention [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Confidence: inferred [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

## Preconditions

- Only owner can run this use case. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Requires owner write. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

## Main Flow

1. owner submits History retention. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that at least one of retention days or sample interval minutes is provided. [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)
5. The system validates the request. [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
6. The system updates Health History Retention Settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "retention_days or sample_interval_minutes is required". [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)
- If the condition is not met, the system shows "History settings changed; reload and retry". [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83)
- If the user does not have the required role, the action is denied. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

## Postconditions

- The system updates Health History Retention Settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

## Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-SYS-01: Expected revision must be between 1 and 9007199254740991 [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128)
- BR-SYS-02: Retention_days or sample_interval_minutes is required [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136)
- BR-SYS-05: History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
- BR-SYS-06: History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
- BR-SYS-08: Rejected with "History settings changed; reload and retry" when the history settings record cannot be found or its state is history [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83)
- BR-SYS-09: Rejected with "retention_days or sample_interval_minutes is required" when neither a retention period in days nor a sample interval in minutes is provided [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)

## Screens

- History retention [observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34)

## Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

## Traceability

| Item | Code |
|---|---|
| S1 | `saveHistorySettings` [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| S3 | `apiRequest` [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) |
| S4 | `HistorySettingsUpdate._require_a_change` [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) |
| S5 | — [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136) |
| S6 | `save_history_settings` [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `HistorySettingsUpdate._require_a_change` [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) |
| E3 | `save_history_settings` [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) |
| E4 | — [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-05 | `saveHistorySettings` [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
