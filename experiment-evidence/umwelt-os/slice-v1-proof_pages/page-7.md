# Frontend Modules and Components

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/account/user-menu.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx)
- [apps/web/src/modules/account/preferences-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx)
- [apps/web/src/modules/goals/goal-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

# Frontend Modules and Components

The frontend lives under `apps/web`. It is organized as Next.js App Router routes in `src/app/(workspace)/` and feature modules in `src/modules/`. Route files are thin wrappers that render a feature module's top-level component, while feature modules hold the actual UI, data hooks, and translations. Examples include the sources, knowledge, settings, and ingestion modules.

This page covers the frontend pieces visible in the provided files: route entry points, the settings workspace, the global administrator settings gate, the MCP connection detail view, and the upload progress view. Backend services referenced by these components are outside the scope of this page.

## Route Entry Points

Route files in the `(workspace)` group render a single feature component and do little else. The knowledge entities route delegates entirely to `EntityList`.

```tsx
import { EntityList } from '@/modules/knowledge';

/** Renders the knowledge entities list route inside the workspace shell. */
export default function EntitiesPage() {
  return <EntityList />;
}
```

Sources: [apps/web/src/app/(workspace)/knowledge/entities/page.tsx:1-7]()

The settings workspace follows the same pattern. It is a client component (`'use client'`) that renders the data-sources page owned by the sources feature.

```mermaid
graph TD
    A[Workspace route] --> B[EntitiesPage]
    B --> C[EntityList]
    D[Settings route] --> E[SettingsWorkspace]
    E --> F[SourceList]
```

Sources: [apps/web/src/app/(workspace)/knowledge/entities/page.tsx:1-7](), [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

## Settings Workspace

`SettingsWorkspace` renders `SourceList` imported from `@/modules/sources`. The component owns no state, so the sources module controls the data-sources UI.

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

## Global Settings Access Gate

The global settings route gates its content on the instance administrator flag. `GlobalSettingsPage` reads the workspace session and returns an access-denied alert for non-admins. Otherwise it renders `GlobalSettingsContent`.

```mermaid
graph TD
    A[GlobalPage] --> B[GlobalSettingsPage]
    B --> C{isInstanceAdmin}
    C -->|false| D[Access denied alert]
    C -->|true| E[GlobalSettingsContent]
```

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159]()

| Element | Role |
|---|---|
| `useWorkspaceSession()` | Supplies `isInstanceAdmin` |
| `useTranslations('globalSettings')` | Localizes the `accessDenied` message |
| `role="alert"` | Marks the denial message for assistive technology |
| `GlobalPage` | Default export for the route |

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159]()

## MCP Connection Technical Details

`ConnectionTechnicalDetails` in the MCP editor renders a collapsible `<details>` section for the selected MCP connection. It uses the `mcp` translation namespace and the `selected`, `discovery`, and `grants` fields of the model `m`.

The section shows:

- The connection revision, always.
- The deployment profile hash, only when `selected.transport === 'stdio'`, with `unknown` as the fallback.
- A discovery identity line, when `discovery` is present, containing the connection revision, schema set hash, and profile hash (fallback `notApplicable`).
- One entry per item in `grants`.

Sources: [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697)

```mermaid
graph TD
    A[ConnectionTechnicalDetails] --> B{selected exists}
    B -->|yes| C[details summary]
    C --> D[Revision line]
    C --> E{transport is stdio}
    E -->|yes| F[Deployment profile hash]
    C --> G{discovery exists}
    G -->|yes| H[Discovery identity]
    C --> I[Grant list]
```

Sources: [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697)

## Upload Progress View

The upload component renders a progress panel from the ingestion run query `run`. The panel reports four stages: received, parsed, chunked, and embedded. The parsed and chunked lines read from the `parse_file` stage in `run.data.stages`.

Key behaviors:

- When `run.data.status` is `needs_ocr`, the parsed line shows the `upload.noText` message instead of the stage status.
- The chunked line shows the `result_count` of the `parse_file` stage. If it is missing, it shows `upload.processing` while the run is `running`, otherwise `0`.
- If `run.data.error_code` is set, an error line is rendered with the code.
- If the run query fails (`run.isError`), a `role="alert"` message is rendered.

Sources: [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)

```mermaid
sequenceDiagram
    autonumber
    participant U as Upload view
    participant Q as Run query
    participant S as Run stages
    U->>Q: Read run data
    Q-->>U: status and stages
    alt status is needs_ocr
        U->>U: Show no-text message
    else parse_file stage present
        U->>S: Read parse_file status
        S-->>U: status and result_count
    end
    opt error_code present
        U->>U: Show error line
    end
    opt query failed
        U->>U: Show progress failed alert
    end
```

Sources: [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)

### Controller Hook

`useUploadController` is the hook that holds the upload state. It reads `csrfToken` from `useWorkspaceSession()` and uses the `uiSweep` translation namespace.

Sources: [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)

## Conventions Observed

| Convention | Where it appears |
|---|---|
| Thin route files that render one feature component | Knowledge entities page, global settings page |
| Session-driven rendering via `useWorkspaceSession()` | Global settings, upload controller |
| Per-feature translation namespaces via `useTranslations` | `globalSettings`, `mcp`, `uiSweep` |
| Accessible alerts with `role="alert"` | Global settings, upload progress |
| JSDoc comments on components | All components listed above |

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159](), [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697), [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145), [apps/web/src/app/(workspace)/knowledge/entities/page.tsx:1-7]()

## Summary

The frontend follows a consistent split: route files in `src/app/(workspace)/` delegate to feature components in `src/modules/`. Access control is applied at the component level, using session flags such as `isInstanceAdmin`. Detail and progress views are built from query state and conditional rendering, with translations and accessible alert roles throughout. The provided files cover only a subset of the frontend, so other modules such as accounts, goals, and tasks are not described here.

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159](), [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)