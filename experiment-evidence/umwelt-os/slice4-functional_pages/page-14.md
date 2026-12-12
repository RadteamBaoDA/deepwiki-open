# Monitoring, Security Policies, and Operations

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [infrastructure/monitoring/prometheus.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/monitoring/prometheus.yml)
- [infrastructure/monitoring/alerts.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/monitoring/alerts.yml)
- [infrastructure/monitoring/grafana/dashboards/umwelt-overview.json](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/monitoring/grafana/dashboards/umwelt-overview.json)
- [core/metrics.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics.py)
- [core/system/health.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py)
- [core/net_policy.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/net_policy.py)
- [modules/tools/mcp_stdio.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py)
- [modules/tools/mcp_transport.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py)
</details>

# Monitoring, Security Policies, and Operations

This page covers the security and operational controls that are visible in the provided source files. The files supplied for this page did not include the monitoring stack (`infrastructure/monitoring/*`, `core/metrics.py`, `core/system/health.py`) or the network policy module (`core/net_policy.py`), so metrics, alerting, health checks, and network policy are not documented here. The MCP transport files (`modules/tools/mcp_stdio.py`, `modules/tools/mcp_transport.py`) were also not provided.

The controls described below are implemented as fences, verified re-reads, bounded exports, and outcome recording across the tools, sources, connectors, and timeline modules.

## Access Fencing and Verified Re-reads

Several background and tool paths re-verify state against a fence before acting. The source purge worker re-reads the delete event and checks that it is still `queued` and that its `dispatched_at` matches the captured delivery. It then re-verifies the source with the access fence before deleting documents.

```python
if (
    event is None
    or event.status != "queued"
    or event.dispatched_at != captured_delivery.dispatched_at
):
    return
source = await _verified_purge_source(
    session, identifier, source, operation, scope=scope, flag=flag, access_fence=access_fence,
)
if source is None:
    return
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

The GitHub timeline tool resolves the source through `get_tool_source` using the caller's source IDs, owner flag, destination, and scope. It also re-checks the connector's provider. If either check fails, it records empty output fences and returns no items. Otherwise it records each evidence identity as an output fence at the source's current generation.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

Connector RSS calls use the same pattern. Before the outbound HTTP call, the route verifies the original RSS configuration, proves the collection admission, and checks the collector token. It then calls `session.rollback()` so no database transaction is held during network I/O. A changed configuration returns HTTP 409.

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

The timeline export validator checks that every source fence still matches the retained sources. A mismatch returns `reason="record_changed"`.

Sources: [modules/timeline/_export.py:519-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_export.py#L519-L536)

### Fence Summary

| Control | Location | Failure behavior |
|---|---|---|
| Purge event re-check (status and `dispatched_at`) | `modules/sources/worker.py` 648-676 | Return without action |
| Tool source resolution with scope and destination | `modules/tools/builtins.py` 405-436 | Empty items, empty output fences |
| RSS configuration and admission proof | `modules/connectors/routes.py` 1296-1324 | HTTP 409 |
| Timeline export source-fence comparison | `modules/timeline/_export.py` 519-536 | `valid=False`, `record_changed` |

## Outcome Recording for Outbound Webhooks

The webhook tool treats a 2xx response as a successful effect. It records `succeeded` through `mark_effect_outcome`. Any other status is review-only, because the tool assumes generic receivers do not guarantee idempotency.

```mermaid
graph TD
    A[Webhook response received] --> B{Status 2xx?}
    B -->|Yes| C[Mark effect succeeded]
    C --> D[Return accepted result]
    B -->|No| E[Mark for review only]
    E --> F[Return result with status code]
```

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

## Bounded and Redacted Exports

Source metadata export reads only explicit columns. The docstring states that connector configuration is never loaded and that provider secrets are excluded. `export_page` rejects a mismatched owner, a `record_kind` other than `sources`, or a limit outside 1 to 100. Cursors are bound to a fingerprint of the access fence, scope, sort order, kind, and limit.

| Parameter | Constraint |
|---|---|
| `owner_id` | Must equal `fence.user_id` |
| `record_kind` | Must be `"sources"` |
| `limit` | 1 to 100, default 50 |
| `cursor` | Decoded and validated against the fingerprint |

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

## Input Sanitization for External Feed Validators

When the feed collector stores HTTP cache validators, it accepts only strings within length limits and without control characters. `etag` is limited to 256 characters and `last_modified` to 64. Any value containing a character below code point 32 or equal to 127 is dropped.

Sources: [modules/connectors/providers/feed_catalog.py:951-967](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L951-L967)

## Integrity Checks for Tool Descriptors

MCP tool calls compare the live capability descriptor hash with the stored one. A mismatch raises `McpConflict` with the message "descriptor changed", which prevents a call against a changed tool definition.

Sources: [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641)

## Policy-Blocked Work Recheck

The timeline worker periodically rechecks up to 25 policy-blocked extraction items per workspace. Each item is either requeued with its new fingerprint or deferred for a later recheck. The function returns only the IDs that were requeued.

Sources: [modules/timeline/worker.py:1002-1034](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L1002-L1034)

## Summary

Across the provided files, the operational safety model relies on fences that are re-verified immediately before side effects, outcome recording for external calls, bounded and secret-free exports, and input validation on externally supplied values. The monitoring, health, metrics, and network policy components are not covered by these files and would require additional source files to document.