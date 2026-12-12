# Dashboard and Gadgets

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/dashboard/dashboard-page.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-page.tsx)
- [apps/web/src/modules/dashboard/dashboard-grid.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-grid.tsx)
- [apps/web/src/modules/dashboard/widget-registry.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/widget-registry.tsx)
- [apps/web/src/modules/dashboard/use-layout-save.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/use-layout-save.ts)
- [modules/dashboard/layouts.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/layouts.py)
- [modules/dashboard/gadgets.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py)
- [modules/dashboard/briefs.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py)
- [modules/dashboard/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py)
</details>

# Dashboard and Gadgets

The Dashboard and Gadgets feature lets users compose named dashboards from gadget instances placed on a responsive grid. The backend, under `modules/dashboard/`, owns dashboard persistence, layout placements per breakpoint, gadget renderer and template catalogs, and export validation. The frontend, under `apps/web/src/modules/dashboard/`, renders the page, manages edit-mode layout sessions, and provides gadget components such as the GitHub project activity gadget.

Gadgets draw their data from sources owned by the Sources module. The dashboard only receives metadata-only source selection pages, and the GitHub tool reads events through the Timeline public API. Related pages: [Sources and Connectors](#sources-and-connectors), [Timeline](#timeline), and [Tools](#tools).

## Architecture Overview

The feature spans three layers: the React page and gadget components, the dashboard Python service modules, and the shared Sources and Timeline public APIs.

```mermaid
graph TD
    A[Dashboard page tsx] --> B[Dashboard data hooks]
    B --> C[Dashboard reads and CRUD]
    C --> D[Dashboard models]
    A --> E[GitHub project gadget]
    C --> F[Gadget renderer catalog]
    F --> G[Presets projection]
    G --> H[Source selection listing]
    E --> I[GitHub timeline tool]
    I --> J[Timeline public API]
```

Sources: [apps/web/src/modules/dashboard/dashboard-page.tsx:671-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-page.tsx#L671-L718), [modules/dashboard/_reads.py:274-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L274-L299), [modules/dashboard/_crud.py:1119-1141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_crud.py#L1119-L1141), [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832), [modules/dashboard/_presets.py:67-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_presets.py#L67-L121), [modules/sources/_listing.py:168-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_listing.py#L168-L207), [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [apps/web/src/modules/dashboard/gadgets/github-project-gadget.tsx:269-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/github-project-gadget.tsx#L269-L286)

## Persistence Model

The `Dashboard` model is the root entity. It requires a `workspace_id`, uses a safe-integer `revision` that increments on structural edits, and enforces workspace-scoped foreign keys.

| Field or constraint | Definition | Notes |
|---|---|---|
| `workspace_id` | `Uuid`, not nullable | Mandatory workspace identity |
| `revision` | Check `BETWEEN 1 AND 9007199254740991` | Named `ck_dashboards_revision` |
| `owner_id` | Foreign key to `owner.id`, cascade delete | Paired with workspace through `fk_w2_dashboards_principal` |
| `ix_w2_dashboards_scope` | Index on `workspace_id, id` | Scope lookups |
| `ix_w2_dashboards_work` | Index on `workspace_id, created_at, id` | Ordered listing |

Sources: [modules/dashboard/models.py:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L1-L63)

## Gadget Renderer Catalog and Validation

Renderers are described by descriptors that expose capabilities, minimum dimensions, runtime state, source mode, source limits, and accepted data shapes. The projection in `_presets.py` serializes these fields and sorts `accepted_shapes` when present.

```python
"accepted_shapes": sorted(row.accepted_shapes)
    if row.accepted_shapes is not None
    else None,
```

Sources: [modules/dashboard/_presets.py:67-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_presets.py#L67-L94)

`validate_renderer_configuration` enforces source compatibility. Single-source renderers allow one source, other renderers use `max_sources`, and both source-count and shape checks raise `GadgetConfigError` with stable codes.

| Check | Error code | Field |
|---|---|---|
| Renderer does not accept data sources | `source_incompatible` | `source_ids` |
| Source count exceeds limit | `source_limit` | `source_ids` |
| No source produces an accepted shape | `source_incompatible` | `source_ids` |

Sources: [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832)

At import time, `_check_templates` validates every generic template. It raises `ValueError` when a template names an unknown renderer or carries an invalid default configuration.

Sources: [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832)

## Templates and Source Selection

`list_templates` projects each generic template together with compatibility data from its renderer, including `accepted_shapes`, `source_mode`, scope, and filters.

Sources: [modules/dashboard/_presets.py:88-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_presets.py#L88-L121)

`list_gadget_sources` returns a bounded, metadata-only page. Shape information is added in the dashboard layer, so the Sources module does not import dashboard code.

Sources: [modules/dashboard/_presets.py:88-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_presets.py#L88-L121)

The Sources listing enforces these rules:

- The page limit must be between 1 and 100.
- Results use keyset pagination ordered by `created_at` and `id` descending.
- The cursor is fingerprinted against the access, scope, and limit.
- Only selection fields are queried, so connector configuration, credentials, scopes, and content are excluded.
- Owner admission is required, but provider item-level authorization is not established by this projection.

```mermaid
sequenceDiagram
    autonumber
    participant UI as Dashboard UI
    participant Pres as Presets
    participant Src as Sources listing
    participant DB as Database
    UI->>+Pres: list_gadget_sources
    Pres->>+Src: list_gadget_sources
    Src->>Src: admit source scope
    Src->>+DB: select selection fields
    DB-->>-Src: limit plus one rows
    Src-->>-Pres: selection page with cursor
    Pres-->>-UI: page with data shapes
```

Sources: [modules/sources/_listing.py:138-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_listing.py#L138-L207), [modules/dashboard/_presets.py:88-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_presets.py#L88-L121)

## Dashboard Read Path

`_dashboard_read` assembles a `DashboardDetail`. It loads groups, instances with source states, and layout rows joined to the dashboard, then groups placements by breakpoint. The breakpoints include `mobile`, and each layout contributes its `columns` value.

Sources: [modules/dashboard/_reads.py:256-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L256-L284), [modules/dashboard/_reads.py:274-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L274-L299)

## Layout and Group Editing

Layout saves and group deletions run under an admission lock and revision check.

- **Layout save:** The dashboard revision is bumped with `_bump`. The change is committed through `commit_with_replay` with `make_dashboard_change`, carrying the access fence.
- **Group delete:** The group row is locked with `with_for_update`. The overview group is immutable and raises `overview_immutable`. A group that still contains instances cannot be deleted, so instances must be moved or removed first.

```mermaid
graph TD
    A[Save layout request] --> B[Admit with lock]
    B --> C[Lock dashboard row]
    C --> D{Revision matches}
    D -->|No| E[Revision conflict]
    D -->|Yes| F[Replace placements]
    F --> G[Bump revision]
    G --> H[Commit with replay]
    H --> I[Return dashboard read]
```

Sources: [modules/dashboard/_crud.py:1119-1141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_crud.py#L1119-L1141), [modules/dashboard/_crud.py:333-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_crud.py#L333-L371)

## Frontend Page Composition

`DashboardPage` composes several hooks: `useDashboardData`, `useLayoutSession`, `useLayoutSave`, `useGadgetMembership`, and `useDashboardCrud`. The composed `ops` object (session, save, membership) is passed to header, tab, and overlay components. The root section sets `data-dashboard-ready` from `dashboardRouteReady`.

Sources: [apps/web/src/modules/dashboard/dashboard-page.tsx:671-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-page.tsx#L671-L718)

The page tests confirm the editing behavior. Toggling edit mode starts with `dirty=false undo=false redo=false`. Moving a placement sets `dirty=true undo=true`.

Sources: [apps/web/src/modules/dashboard/dashboard-page.test.tsx:116-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-page.test.tsx#L116-L172)

## GitHub Project Gadget

The GitHub project gadget renders an empty-state notice when there is no activity. The notice links to `/settings/sources` so the user can configure a source. Otherwise it renders events as an ordered list keyed by event ID.

Sources: [apps/web/src/modules/dashboard/gadgets/github-project-gadget.tsx:269-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/github-project-gadget.tsx#L269-L286)

On the backend, the GitHub timeline tool requires a source that is visible to the principal and whose provider is `github`. If either check fails, it records empty output fences and returns no items. Otherwise, it reads events from the Timeline public API and records every evidence identity as an output fence at the source's current generation.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

## Export and Validation

Dashboard exports are paged by record kind. Brief exports accept a cursor, while brief schedule exports reject one. Dashboard exports use the access fence.

`_dashboard_export_validation` is read-only and fails closed (`valid=False`) when any of these conditions holds:

- The dashboard count at the cutoff changed.
- A newer definition exists.
- A fenced dashboard row has vanished.
- The revision, timestamps, or content digest differ from the fence.

The caller enforces admission and the 100-fence limit.

Sources: [modules/dashboard/_export.py:895-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L895-L938), [modules/dashboard/_export.py:Dashboard export validation function]()

## Summary

The Dashboard and Gadgets feature combines a revisioned, workspace-scoped dashboard model with a validated gadget renderer catalog, metadata-only source selection, and a frontend edit session that tracks dirty, undo, and redo state. Gadgets such as the GitHub activity view depend on Sources and Timeline through their public APIs. Export validation uses fences to detect drift, so exports fail closed when the dashboard changes.