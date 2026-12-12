# Extending Umwelt-OS: Modules, Connectors, Skills, and MCP Tools

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/connectors/providers/rest.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py)
- [modules/connectors/provider_specs.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_specs.py)
- [modules/tools/mcp_server.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_server.py)
- [modules/tools/builtins.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py)
- [core/tools/registry.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py)
- [apps/web/locales/en-us/common.json](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json)
- [apps/web/src/core/skin.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/skin.ts)
- [scripts/sync_skills.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/sync_skills.py)
- [AGENTS.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/AGENTS.md)
</details>

# Extending Umwelt-OS: Modules, Connectors, Skills, and MCP Tools

Umwelt-OS is extended through a small set of contracts: module descriptors that declare routes, events, jobs, and tools; a tool registry populated by built-in and MCP-backed tools; connector providers that feed sources; and a workspace lifecycle that enables or disables modules with compare-and-swap and dependency checks. This page covers the parts of those contracts visible in the provided files.

The provided context does not include the skills implementation (`scripts/sync_skills.py`, `AGENTS.md`), the REST and provider-spec connector files, the MCP server, the tool registry, or the web skin and locale files. Statements about those areas are omitted here. See [Module Descriptors](#module-descriptors) and [MCP Tools](#mcp-tools) for the covered material.

## Module Descriptors

Each module declares a frozen `ModuleDescriptor` subclass. The ingestion module shows the full set of declared extension points: identity, dependencies, optional dependencies, scheduled jobs, emitted and consumed events, routes, and routers.

```python
@dataclass(frozen=True)
class IngestionDescriptor(ModuleDescriptor):
    id: str = "ingestion"
    dependencies: tuple[str, ...] = ("sources", "knowledge.documents")
    optional_dependencies: tuple[str, ...] = ("connectors", "knowledge.observations")
    scheduled_jobs: tuple[str, ...] = (...)
    consumed_events: tuple[str, ...] = (...)
    tools: tuple[str, ...] = ()
    routers: tuple[RouterSpec, ...] = (...)
```

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

The lifecycle service reads these descriptors to build each module's entry. It records `dependencies`, `blocked_by`, `tools`, `scheduled_jobs`, and `navigation`, and marks a module blocked when its descriptor is disabled.

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

### Lifecycle Enablement

`save_module_lifecycle` persists a workspace's module choice after auth and access locks, using CAS and dependency checks. Per its docstring, instance-level toggles fail with 422 before any settings mutation, and unavailable dependencies fail with 409. A valid workspace save drops legacy instance IDs. No process registry is updated in this path.

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

```mermaid
graph TD
    A[Module descriptor] --> B[Lifecycle entry built]
    B --> C{Dependencies available}
    C -->|No| D[Fail 409]
    C -->|Instance toggle| E[Fail 422]
    C -->|Yes| F[CAS save of workspace choice]
    F --> G[Caller commits session]
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

## Built-in Tools

Built-in tools are registered with a spec that sets confirmation, timeouts, byte limits, permissions, and owning module. The webhook tool shows these fields in use.

| Field | Webhook value | Purpose |
|---|---|---|
| `confirmation_required` | `True` | Requires user confirmation before execution |
| `timeout_seconds` | `30` | Execution timeout |
| `max_arguments_bytes` | `64_000` | Argument size cap |
| `max_result_bytes` | `8_192` | Result size cap |
| `permissions` | `("webhook.send",)` | Required permission |
| `module` | `"tools"` | Owning module |

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

The webhook result handler records a 2xx response as `succeeded`. Any other status is review-only, since generic receivers give no idempotency guarantee.

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

```mermaid
sequenceDiagram
    autonumber
    participant T as Tool runner
    participant W as Webhook tool
    participant R as Receiver
    participant E as Effect store
    T->>+W: Send webhook
    W->>+R: POST payload
    R-->>-W: Status code
    alt 2xx
        W->>E: Mark succeeded
        W-->>T: accepted true
    else other status
        W-->>T: Review only
    end
    W-->>-T: Result
```

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

### Source-Scoped Tools

The `get_tool_source` path scopes tool access by principal, source IDs, owner-all flag, and destination. The GitHub timeline tool requires the connector source's provider to be `github`. Otherwise it records empty output fences and returns no items. Evidence identities are captured as output fences at the source's current generation.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

## MCP Tools

### Client Capability Discovery

The MCP client enumerates server capabilities across three kinds: `tool`, `resource`, and `resource_template`. Each kind is skipped when the server does not advertise the matching capability.

Sources: [modules/tools/mcp_client.py:427-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L427-L440)

```python
for kind, capability_name in (
    ("tool", "tools"),
    ("resource", "resources"),
    ("resource_template", "resources"),
):
    if getattr(server_capabilities, capability_name, None) is None:
        continue
```

Sources: [modules/tools/mcp_client.py:427-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L427-L440)

### Descriptor Drift and Result Validation

Each capability carries a `descriptor_hash`. If a tool's descriptor changes between discovery and call, `call_tool` raises `McpConflict` with a "descriptor changed" message. The test suite also verifies that `_validate_result` rejects results whose `is_error` flag is set.

Sources: [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641)

```mermaid
sequenceDiagram
    autonumber
    participant C as Caller
    participant M as McpSdkClient
    participant S as MCP server
    C->>+M: call_tool with fence
    M->>+S: List capability pages
    S-->>-M: Descriptors and hashes
    alt Hash differs
        M-->>C: McpConflict descriptor changed
    else Hash matches
        M->>+S: Invoke tool
        S-->>-M: Result
        alt is_error set
            M-->>C: Validation error
        else ok
            M-->>C: Result
        end
    end
    M-->>-C: Done
```

Sources: [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641)

### Connection Storage

The MCP repository lists a owner's connections with a bounded ID projection of 101 rows. If more than 100 exist, it raises `McpConflict("MCP runtime supports at most 100 connections")`. Each row is then refreshed before conversion, to avoid an unbounded ORM load.

Sources: [modules/tools/mcp_repository.py:1170-1183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1170-L1183)

### MCP Connector Source Locking

The MCP connector locks its source with the expected access fence, then re-reads the source and checks that both the `connectors` module and the related module are still enabled. If the lock fails, the function returns `None`.

Sources: [modules/connectors/mcp.py:702-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L702-L729)

## Connector Crawls and Ingestion

Connector crawls are queued through `queue_connector_crawl`. The test verifies that a successful queue creates a batch, a run, and a `collect_web` stage, publishes a `connector.crawl.requested` event, and returns a `CrawlReceipt`. The ingestion descriptor lists this event as consumed.

Sources: [tests/unit/modules/ingestion/test_public.py:360-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L415)

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

Source worker purges check that the queued purge event is still current and that the source's delivery timestamp matches before deleting documents. Documents and timeline drafts are created from the source fence.

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

## Chat Plan Tool

The plan tool builds a validated `PlanPayload` from either explicit steps or grounded answer text. Explicit dict steps get default IDs (`step-N`) and titles (`Step N`) when missing. Evidence items supply provenance IDs.

Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

## Summary

Extensions connect through module descriptors, which the lifecycle service validates against dependencies and workspace state. Tools declare explicit limits and permissions, and external MCP tools are guarded by descriptor hashes, result validation, and connection caps. Connector work flows through queued events and source fences. The skills system and the REST and web-side extension files are not covered by the provided context.