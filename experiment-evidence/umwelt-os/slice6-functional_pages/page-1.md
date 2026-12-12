# Project Introduction and Scope

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [README.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/README.md)
- [OSS_USED.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/OSS_USED.md)
- [THIRD_PARTY_NOTICES.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/THIRD_PARTY_NOTICES.md)
- [specs/personal-intelligence-os-spec-v2.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/specs/personal-intelligence-os-spec-v2.md)
</details>

# Project Introduction and Scope

The provided context does not include the contents of the README, specification, or license files, so this page covers only what the module excerpts show about Umwelt-OS. The excerpts describe a Python backend organized into domain modules: sources, connectors, knowledge documents and entities, chat, memory, automations, tools, dashboard, and ingestion. Nearly every operation takes a `scope` and a `multi_workspace_enabled` flag, which indicates workspace-scoped data isolation throughout the codebase.

The modules interact through public facades (for example `modules.sources.public`, `modules.timeline.public`, and `modules.connectors.public`). Asynchronous work runs through worker modules and cleanup events, and privacy rules such as local-only documents are enforced at the query and tool-dispatch layers.

## Module Map

```mermaid
graph TD
    Workspace[Workspace Scope] --> Sources[Sources Module]
    Connectors[Connectors Module] --> Sources
    Sources --> Documents[Knowledge Documents]
    Entities[Knowledge Entities] --> Documents
    Documents --> Chat[Chat Module]
    Memory[Memory Module] --> Chat
    Sources --> Tools[Tools Module]
    Tools --> Chat
    Automations[Automations Module] --> Connectors
    Dashboard[Dashboard Module] --> Sources
    Timeline[Timeline Module] --> Tools
```

The diagram reflects cross-module calls visible in the excerpts. The tools module reads sources and timeline events (`modules/tools/builtins.py`), the topic-watch automation retires connector sources (`modules/automations/_topic_watch.py`), and the dashboard reads source states (`modules/dashboard/_reads.py`).

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [modules/automations/_topic_watch.py:216-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L216-L252), [modules/dashboard/_reads.py:175-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L175-L203)

## Workspace Scoping and Access Control

Most functions accept a `scope` object and a `multi_workspace_enabled` flag, and they admit each call through an access fence before reading or writing rows. Entity operations, for example, call `_admit` with `lock=True` before resolving canonical IDs.

| Concept | Where it appears | Behavior |
|---|---|---|
| `scope` / `workspace_id` | Entities, sources, memory, chat | Filters every query to one workspace |
| `multi_workspace_enabled` | Nearly all public functions | Passed through to scope resolution |
| Access fence | Entity CRUD, cleanup worker, memory purge | Admission check that precedes row locks |
| `source_ids` / `owner_all` | Source tool listing | Limits visible sources to the caller's set |

```python
fence = await _admit(
    session, scope=scope, multi_workspace_enabled=multi_workspace_enabled, lock=True
)
```

Sources: [modules/knowledge/entities/_crud.py:348-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L348-L380), [modules/memory/_service.py:1339-1369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L1339-L1369), [modules/knowledge/documents/_worker/cleanup.py:483-505](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L483-L505)

## Privacy: Local-Only Sources

Sources carry a `local_only` flag. Remote tool destinations exclude these sources before ordering and pagination, and chat rejects selections that include local-only documents.

```mermaid
sequenceDiagram
    autonumber
    participant Tool as Tool Builtin
    participant Src as Sources Public
    participant TL as Timeline Public
    Tool->>Src: get_tool_source with destination
    Src-->>Tool: source or none
    Tool->>Src: get_connector_source
    Src-->>Tool: detached connector
    alt source missing or not github
        Tool-->>Tool: return empty items
    else source valid
        Tool->>TL: list_timeline query
        TL-->>Tool: timeline page
    end
```

The `local_only` filter in the source listing is applied as `Source.local_only.is_(False)` when the destination is not local. Chat raises `CHAT_SELECTION_LOCAL_ONLY` when a selection includes local-only documents.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [modules/sources/_tools.py:358-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L358-L400), [modules/chat/_public/conversations.py:582-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L582-L616)

## Source Ingestion and Deletion

Source deletion is handled in stages. The worker verifies the queued purge event and its dispatch timestamp, then deletes source documents and collects timeline drafts. Document deletion removes `Document` rows for the source and revokes resource shares in batches of 1000.

```mermaid
graph TD
    Queued[Purge event queued] --> Verify[Verify source and fence]
    Verify --> Drafts[Build source drafts]
    Drafts --> DeleteDocs[Delete source documents]
    DeleteDocs --> Revoke[Revoke document shares]
    Revoke --> Done[Timeline drafts returned]
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676), [modules/knowledge/documents/_deletion.py:1043-1059](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_deletion.py#L1043-L1059)

## Export Provenance

The document export query joins sources, documents, versions, chunks, and normalized provenance. It filters to sources in the `active`, `paused`, or `archived` states and to export-eligible source IDs, and it reports the minimum and maximum accepted generation.

Sources: [modules/knowledge/documents/_export.py:1043-1066](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_export.py#L1043-L1066)

## Generative Plans

The plan builder accepts explicit steps or grounded answer text and defaults the technology label to `"Umwelt-OS Checklist"`. It attaches provenance IDs from the first evidence item.

Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

## Summary

The excerpts show a workspace-scoped, access-fenced Python backend with explicit local-only privacy handling, staged asynchronous deletion, and cross-module public APIs. The README and specification referenced in the file list were not part of the supplied context, so product goals, roadmap, and third-party dependency details are not covered here.

Sources: [modules/sources/_tools.py:358-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L358-L400), [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)