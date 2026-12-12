# Frontend Architecture and Components

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/app/layout.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/layout.tsx)
- [apps/web/src/app/(workspace)/layout.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/layout.tsx)
- [apps/web/src/proxy.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/proxy.ts)
- [apps/web/src/core/workspace-providers.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-providers.tsx)
- [apps/web/src/core/realtime-provider.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-provider.tsx)
- [apps/web/src/core/app-shell/workspace-shell.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-shell.tsx)
- [apps/web/src/components/ui/button.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/components/ui/button.tsx)
- [apps/web/locales/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/index.ts)
</details>

# Frontend Architecture and Components

The frontend in `apps/web` is a React application organized into feature modules under `apps/web/src/modules/` and route pages under `apps/web/src/app/`. Shared, presentation-only primitives live in `apps/web/src/components/ui/`. Feature modules expose components that pages compose, for example the settings route renders the Sources feature. Access control is enforced in the UI by reading session state from `useWorkspaceSession()` and by localizing text with `useTranslations()`.

This page covers the observed structure from six frontend files: route composition, role-gated pages, shared UI components, feature panels (MCP, ingestion), and the landing navigation. Server-side and provider wiring are outside the scope of the files reviewed here.

## Route and Module Composition

Feature modules are consumed by route pages through thin wrappers. The settings workspace renders the Sources feature list and does nothing else.

```tsx
/** Renders the data-sources page owned by the source list feature. */
export function SettingsWorkspace() {
  return <SourceList />;
}
```

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

The rendering flow for a settings route is:

```mermaid
graph TD
    A[Settings route page] --> B[SettingsWorkspace]
    B --> C[SourceList feature]
    C --> D[Sources module exports]
```

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

## Role-Gated Pages

The global settings route checks `isInstanceAdmin` from the workspace session. Non-admins receive an alert message instead of the content component.

```tsx
function GlobalSettingsPage() {
  const t = useTranslations('globalSettings');
  const session = useWorkspaceSession();
  if (!session.isInstanceAdmin)
    return (
      <p role="alert" className="text-muted-foreground">
        {t('accessDenied')}
      </p>
    );
  return <GlobalSettingsContent />;
}
```

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159]()

Access decision flow:

```mermaid
graph TD
    A[GlobalPage] --> B[GlobalSettingsPage]
    B --> C{isInstanceAdmin}
    C -->|true| D[GlobalSettingsContent]
    C -->|false| E[Access denied alert]
```

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159]()

The default export `GlobalPage` wraps this gate and is the route entry point.

Sources: [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159]()

## Shared UI Components

### Pagination

The pagination control renders previous and next buttons as icon-only `Button` components. Each has a translated `aria-label` and a disabled state derived from the page position.

| Element | Attribute | Behavior |
|---|---|---|
| Previous button | `aria-label={t('previousPage')}` | Disabled when `prevDisabled` is true; calls `onPrev` |
| Next button | `aria-label={t('nextPage')}` | Disabled when `nextDisabled` is true; calls `onNext` |
| Icons | `aria-hidden` | `ChevronLeftIcon` / `ChevronRightIcon` at size 16 |
| Summary text | `total` prop | Count label rendered from `props.total` |

Sources: [apps/web/src/components/ui/pagination.tsx:92-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/components/ui/pagination.tsx#L92-L106)

## Feature Panels

### MCP Connection Details

`ConnectionTechnicalDetails` shows identity data for the selected MCP connection inside a collapsible `<details>` element. It conditionally renders the deployment profile hash for `stdio` transports and the discovery identity when discovery data exists.

```mermaid
graph TD
    A[ConnectionTechnicalDetails] --> B{selected?}
    B -->|yes| C[details summary]
    C --> D[Revision line]
    D --> E{transport is stdio?}
    E -->|yes| F[Deployment profile hash]
    C --> G{discovery present?}
    G -->|yes| H[Discovery identity line]
    C --> I[Grants list]
```

Sources: [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697)

### Ingestion Upload Progress

The upload progress view derives each displayed status from the run payload. It shows a parse-stage status, a chunk count taken from the `parse_file` stage `result_count`, and an error line when `error_code` is set. A `needs_ocr` status is shown as "no text".

```mermaid
sequenceDiagram
    autonumber
    participant UI as Upload progress view
    participant Run as run query data
    UI->>Run: Read status and stages
    alt status is needs_ocr
        UI->>UI: Show no-text label
    else otherwise
        UI->>UI: Show parse_file stage status
    end
    UI->>Run: Read parse_file result_count
    opt error_code present
        UI->>UI: Show error code line
    end
    opt run isError
        UI->>UI: Show progress-failed alert
    end
```

Sources: [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)

The controller hook `useUploadController` reads `csrfToken` from `useWorkspaceSession()` and translations from the `uiSweep` namespace.

Sources: [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145)

## Landing Navigation and Localization

The landing navigation is a `<nav>` with section anchors and a two-option language toggle. The toggle is a `role="group"` containing buttons for `en-us` and `vi-vi`. The active language uses `variant="secondary"` and `aria-pressed`, and selection calls `onLanguage(id)`.

```mermaid
graph TD
    A[Landing nav] --> B[Sources and How anchors]
    A --> C[Language group]
    C --> D[EN button en-us]
    C --> E[VI button vi-vi]
    D --> F[onLanguage]
    E --> F
```

Sources: [apps/web/src/modules/landing/landing-demo.tsx:403-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/landing/landing-demo.tsx#L403-L428)

## Summary

The frontend is organized as feature modules consumed by thin route pages, with role checks performed on the session in the page layer. Shared UI primitives such as pagination encapsulate accessibility attributes and translation keys. Feature panels such as MCP details and upload progress derive their display from typed data props and conditional rendering. Together these patterns keep route files small and move behavior into reusable modules.

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9), [apps/web/src/app/(workspace)/settings/global/page.tsx:133-159](), [apps/web/src/components/ui/pagination.tsx:92-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/components/ui/pagination.tsx#L92-L106), [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697), [apps/web/src/modules/ingestion/upload.tsx:111-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L111-L145), [apps/web/src/modules/landing/landing-demo.tsx:403-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/landing/landing-demo.tsx#L403-L428)