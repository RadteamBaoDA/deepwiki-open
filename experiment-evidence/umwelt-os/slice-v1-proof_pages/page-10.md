# Deployment and Testing

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [tests/unit/modules/goals/test_scope.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/goals/test_scope.py)
- [tests/unit/modules/tasks/test_scope.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tasks/test_scope.py)
- [apps/web/src/modules/account/skin-picker.test.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.test.tsx)
- [apps/web/src/modules/tasks/due-label.test.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.test.ts)
</details>

# Deployment and Testing

The provided files contain no deployment content. None of them define deployment scripts, Dockerfiles, CI/CD pipelines, environment configuration, or release procedures. The only deployment-adjacent code is `modules/sources/worker.py`, which processes source purge operations at runtime. Everything else is unit tests under `tests/unit/`. This page therefore documents the testing approach visible in those files. Deployment behavior is not covered and cannot be described from this context.

The test suite is organized by backend module (sources, connectors, ingestion, tools, knowledge, dashboard, chat, and core events). Each module has its own test files that exercise public functions and Pydantic schemas in isolation, with database sessions and collaborators mocked.

## Test Layout

```mermaid
graph TD
    A[tests/unit] --> B[modules/sources]
    A --> C[modules/connectors]
    A --> D[modules/ingestion]
    A --> E[modules/tools]
    A --> F[modules/knowledge]
    A --> G[modules/dashboard]
    A --> H[modules/chat]
    A --> I[core/test_events]
    B --> B1[test_public and test_schemas]
    C --> C1[test_provisioning]
    D --> D1[test_public]
    E --> E1[test_mcp_client]
    F --> F1[entities and relationships]
```

Sources: [tests/unit/modules/sources/test_public.py:52-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_public.py#L52-L98), [tests/unit/modules/sources/test_schemas.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L1-L52), [tests/unit/modules/connectors/test_provisioning.py:549-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L549-L580), [tests/unit/modules/ingestion/test_public.py:360-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L415), [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641), [tests/unit/modules/knowledge/entities/test_public.py:258-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/entities/test_public.py#L258-L289), [tests/unit/core/test_events.py:173-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_events.py#L173-L207)

## Testing Conventions

### Async Tests and Mocked Sessions

Public-function tests are async and use `pytest.mark.asyncio`. Database sessions are `AsyncMock` instances, and query results are controlled through `session.scalar.return_value` or `session.get.return_value`.

| Convention | Usage | Example Source |
|---|---|---|
| `@pytest.mark.asyncio` | Marks async public-API tests | `tests/unit/modules/sources/test_public.py:145-189` |
| `AsyncMock()` session | Stands in for the DB session | `tests/unit/modules/sources/test_public.py:52-98` |
| `session.scalar.return_value` | Simulates a found or missing row | `tests/unit/modules/sources/test_public.py:145-189` |
| `_make_source` helper | Builds source fixtures with generation and status | `tests/unit/modules/sources/test_public.py:52-98` |

Sources: [tests/unit/modules/sources/test_public.py:52-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_public.py#L52-L98), [tests/unit/modules/sources/test_public.py:145-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_public.py#L145-L189)

### Patching Collaborators

Tests patch module-level helpers by dotted path so each public function is tested without real locks or workflow calls. The provisioning tests patch `lock_connector` and `_read_connector_rows`, and the ingestion tests patch `publish_event` and `commit_with_replay`.

```python
with (
    patch(
        "modules.connectors.provisioning._activation.lock_connector",
        return_value=(source, row, {}),
    ),
    patch(
        "modules.connectors.provisioning._activation._read_connector_rows",
        return_value=(source, row, {}),
    ),
):
    op_id = await begin_enable(...)
```

Sources: [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681)

Ingestion tests use a similar pattern. They patch `publish_event` and then assert on the emitted event type:

Sources: [tests/unit/modules/ingestion/test_public.py:385-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L385-L415)

### Generation Fencing

Several tests verify that operations reject stale generation or revision values. This is the main correctness guard the tests cover.

```mermaid
sequenceDiagram
    autonumber
    participant T as Test
    participant B as begin_enable
    participant L as lock_connector
    T->>B: begin_enable(generation=1, revision=2)
    B->>L: lock source and row
    L-->>B: source gen=2, row
    B-->>T: None (fence mismatch)
```

- `test_begin_enable_fence_mismatch_returns_none` uses a source at generation 2 against a request for generation 1 and expects `None`.
- `test_get_connector_source` checks that the returned configuration is a defensive copy, so later mutation of the source does not change the result.

Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664), [tests/unit/modules/sources/test_public.py:145-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_public.py#L145-L189)

### Pydantic Schema Validation

Schema tests use `pytest.raises(ValidationError)` to check bounds and literal types. Examples include invalid source types, empty or oversized dashboard names, negative layout coordinates, and generation values below 1.

| Test | Constraint Checked | Source |
|---|---|---|
| `test_invalid_source_type_rejected` | `SourceType` literal | `tests/unit/modules/sources/test_schemas.py:1-52` |
| `test_dashboard_create_minimal` | Name length 1 to 200 | `tests/unit/modules/dashboard/test_schemas.py:96-136` |
| `test_layout_item_coordinates_and_bounds` | `x` in 0..19, `w` in 1..20 | `tests/unit/modules/dashboard/test_schemas.py:96-136` |
| `test_make_source_change_invalid_generation` | `generation >= 1` | `tests/unit/core/test_events.py:173-207` |
| `test_extraction_output_max_facts` | Entity count cap | `tests/unit/modules/knowledge/entities/test_public.py:258-289` |

Sources: [tests/unit/modules/sources/test_schemas.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L1-L52), [tests/unit/modules/dashboard/test_schemas.py:96-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_schemas.py#L96-L136), [tests/unit/core/test_events.py:173-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_events.py#L173-L207), [tests/unit/modules/knowledge/entities/test_public.py:258-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/entities/test_public.py#L258-L289)

Schemas are also validated from attribute-bearing objects. `SourceRead.model_validate(DummyModel(), from_attributes=True)` confirms that ORM-like objects map correctly.

Sources: [tests/unit/modules/sources/test_schemas.py:185-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L241)

### Error Handling

Tests assert specific exception types and messages for invalid input, such as `ValueError` for out-of-range page sizes and `McpConflict` when a tool descriptor hash changes between listing and calling.

Sources: [tests/unit/modules/sources/test_public.py:580-607](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_public.py#L580-L607), [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641)

## Runtime Code Under Test

The one non-test file in the context is `modules/sources/worker.py`. The purge path checks that the queued event still matches the captured dispatch time before it deletes documents. It returns early if the source or fence no longer matches.

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

## Summary

The provided files show a unit-test suite with consistent async mocking, dotted-path patching, fence and generation checks, and Pydantic validation tests. They do not show how the system is deployed, configured for environments, or run in CI. Those topics would need additional files, such as CI workflow definitions, container configuration, or deployment documentation, before a complete page can be written.