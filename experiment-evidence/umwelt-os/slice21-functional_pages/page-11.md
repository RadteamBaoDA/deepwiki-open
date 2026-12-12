# Background Workers, Events, and Queues

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/worker/main.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py)
- [apps/worker/cron_schedule.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/cron_schedule.py)
- [core/cron.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/cron.py)
- [core/events/consumer.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/consumer.py)
- [core/events/publisher.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/publisher.py)
- [core/worker_retry.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_retry.py)
- [core/worker_dlq.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_dlq.py)
- [core/heavy_work/slots.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/slots.py)
</details>

# Background Workers, Events, and Queues

> The files under `apps/worker/`, `core/cron.py`, `core/events/`, `core/worker_retry.py`, `core/worker_dlq.py`, and `core/heavy_work/slots.py` were not included in the provided context. This page is therefore limited to the worker, queue, and deferred-job logic visible in the module files listed above.

## Introduction

Background work in Umwelt-OS is implemented as per-module worker code rather than a single generic queue. The visible modules use durable database rows as work queues: timeline extraction items, blocked-policy recheck items, source purge operations, and connector collection requests. Workers claim rows by status and lease expiry, re-validate fences before acting, and defer or requeue work when a precondition fails.

Related pages would cover the connectors, timeline, and sources modules, but their content was not provided in this context.

## Queue Patterns Across Modules

Workers share a few recurring patterns:

- **Durable rows as queues.** Work is stored with `status`, `next_attempt_at`, and `lease_expires_at` columns, and a worker selects eligible rows.
- **Bounded pages.** Batch reads are capped (for example, 1 to 100 items, or 25 per recheck pass).
- **Fence re-verification.** Before mutating state, workers re-check the source, generation, and access fence.
- **Deferral over failure.** Conditions such as "not yet ready" produce a deferred result rather than an error.

## Timeline Extraction Work Selection

Timeline extraction work is claimed from pending rows whose retry time has arrived, or from running rows whose lease has expired. Rows are ordered by `next_attempt_at` and then `id`, which gives a stable, fair order.

```python
(
    (TimelineExtractionWork.status == "pending")
    & (TimelineExtractionWork.next_attempt_at <= now)
)
| (
    (TimelineExtractionWork.status == "running")
    & (TimelineExtractionWork.lease_expires_at <= now)
),
...
.order_by(TimelineExtractionWork.next_attempt_at, TimelineExtractionWork.id)
.limit(limit)
```

Sources: [modules/timeline/_extraction_work.py:149-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L149-L179)

The companion function `list_blocked_extraction_work` returns a bounded page of policy-blocked work. It rejects out-of-range limits and returns tuples describing each item and its dependency fence.

Sources: [modules/timeline/_extraction_work.py:149-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L149-L179)

## Blocked Work Recheck

Policy-blocked items are periodically rechecked. The worker processes up to 25 items per pass, and each item is either requeued or deferred for a later recheck.

```mermaid
graph TD
    A[Blocked recheck pass] --> B[Load up to 25 items]
    B --> C{Policy now allows?}
    C -->|Yes| D[Requeue blocked work]
    C -->|No| E[Defer recheck]
    D --> F[Commit session]
    E --> F
    F --> G[Return requeued IDs]
```

The fingerprint of the item is compared against the stored fingerprint before requeueing, so stale items are not reactivated.

Sources: [modules/timeline/worker.py:1002-1034](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L1002-L1034), [modules/timeline/_extraction_work.py:149-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L149-L179)

`_requeue_blocked_work` opens its own session from a factory, runs the recheck, and returns the list of requeued work IDs.

Sources: [modules/timeline/worker.py:1002-1034](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L1002-L1034)

## Source Purge Workflow

Source purge runs as a queued operation. The worker only proceeds if the purge event is still `queued` and its `dispatched_at` matches the value captured at dispatch. This prevents duplicate or stale dispatches from executing.

```mermaid
graph TD
    A[Purge event loaded] --> B{Status queued and dispatch matches?}
    B -->|No| Z[Return without action]
    B -->|Yes| C[Verify source]
    C --> D{Source found?}
    D -->|No| Z
    D -->|Yes| E[Build drafts and source fence]
    E --> F{Documents status queued?}
    F -->|Yes| G[Delete source documents]
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

## Connector Wake and Deferral

The packaged connector service wakes a workflow through an n8n webhook. It uses an HTTP client with `trust_env=False`, so proxy and environment settings are not inherited. Responses 409, 425, and 429 are treated as deferrals rather than failures.

```mermaid
sequenceDiagram
    autonumber
    participant W as Connector worker
    participant N as n8n webhook
    participant D as Database
    W->>+N: POST wake body
    alt Status 409, 425, or 429
        N-->>W: Deferred response
        W-->>-W: Return deferred result
    else Success
        N-->>-W: 2xx response
        W->>D: Check wake still current
    end
```

The wake body carries `source_id`, `source_generation`, and `connector_revision`, so the workflow can confirm it is acting on the current configuration.

Sources: [modules/connectors/service/packaged.py:292-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L292-L316)

Deferred unknown workflow creation follows the same approach. The reconciler rolls back the current session and retries the deferral in a fresh session.

Sources: [modules/connectors/_worker/reconcile.py:291-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/reconcile.py#L291-L312)

## Manual Collection Cooldown

Manual collection requests are rate-limited for slow or unofficial providers. When the provider's minimum interval is at least `COLLECT_COOLDOWN_FLOOR_MINUTES` (6 hours), the route looks up the last started attempt. A remaining wait returns HTTP 429 with a `Retry-After` header. Topic watch sources are refused with a 409 because their scheduled task is the only collector.

| Condition | Response |
|---|---|
| Cooldown not elapsed | 429, `collection_too_soon`, `Retry-After` |
| Topic watch source | 409, `managed_by_scheduled_task` |
| Terms not accepted | 409, `terms_not_accepted` |

Sources: [modules/connectors/routes.py:912-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L912-L951)

## Compensation and Error Handling

Automation workers separate rule commits from source retirement. The owner commands commit their own work first, then retire the associated source. A failure during retirement is logged by exception type and swallowed, so the rule remains valid and the source can be archived from its page later.

Sources: [modules/automations/_topic_watch.py:216-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L216-L252)

Compensation for topic-watch sources runs per source. Each failure is logged at warning level and the loop continues, so one failed compensation does not mask the original error.

Sources: [modules/automations/_topic_watch.py:216-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L216-L252)

## Webhook Outcome Recording

Tool webhook responses are persisted as effect outcomes. Any 2xx status is recorded as `succeeded`. Any other status is marked review-only, because generic receivers provide no idempotency guarantee, so the action is not retried automatically.

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

## Paging and Cursor Pattern

Background and dashboard reads use keyset pagination on `created_at` and `id` in descending order. The page limit is validated to 1 through 100, and the cursor is fingerprinted so it cannot be reused against a different query.

Sources: [modules/sources/_listing.py:168-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_listing.py#L168-L207)

## Summary

Umwelt-OS background processing is built from module-level workers that use database rows, leases, and fingerprints as queues. Workers keep work bounded, re-verify fences before mutating state, and treat conditions such as rate limits and provider readiness as deferrals. The shared outcome is that retries and recovery do not duplicate effects or act on stale state. The core runtime (scheduler, event bus, DLQ, and heavy-work slots) was outside the provided context and is not covered here.