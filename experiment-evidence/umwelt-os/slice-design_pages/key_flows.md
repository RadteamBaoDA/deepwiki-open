# Key Flows

## Purpose and Scope

This page describes the main flows in the app: what starts each one, the steps it runs, the data it changes, the guards and validation that can stop it, and the state changes along the way. Each flow starts from one of three triggers: an HTTP endpoint called by the web UI or an API client, a scheduled job, or an external message. The flows covered include password sign-in with session authentication, account preferences and password change, Google account link and unlink, account deletion with receipt polling, and goal list, detail, and delete. Authentication flows also enforce CSRF and origin checks on API requests. Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/deletion_service.py:22-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L22-L31) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

The account and goal flows cover the web UI actions for managing preferences, passwords, Google linking, and account deletion, along with goal management and review of AI-generated plan proposals that users can accept. Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83)

The route listing in this context is partial, and the context does not include the step-by-step detail for the main flows, so the sections that follow should be read as an outline of what each flow covers rather than a complete reference. Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83)

## Entry Points

Each flow starts from one of three kinds of trigger: an HTTP endpoint called by the web UI or an API client, a scheduled job, or an external message. The HTTP routes below are grouped by feature area. The provided context is a partial listing (the generated table notes 270 more rows), so this list covers the routes shown and is not exhaustive.

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/rout

I can't write this page yet because the `<context>` block is empty. The instructions require every paragraph, table, and diagram to cite `Sources: [path:a-b]()` labels from `<context>`, and there are none, so any content I wrote would be unsourced or invented.

I also noticed a conflict in the instructions. The outline has five H2 sections (Purpose and Scope, Entry Points, Main Flows, Error Handling, State Changes), but the `<section>` block asks for only the "Error Handling" H2. The page must also open with "Purpose and Scope."

To proceed, please provide:

1. **The source material** in `<context>`, with source labels and line ranges (for example, `[path:a-b]`) covering the guards, validation rules, and error messages for the flows.
2. **Your intended scope:** the full five-section page as outlined, or only the "Error Handling" section as the `<section>` block says.

Once I have the context, I'll write the page with the required heading order, the citation format after each block, and no more than three Mermaid diagrams.

The `<context>` block is empty, so I can't write this section. Every paragraph, table, or diagram needs a `Sources: [path:a-b]()` citation from that context, and there are no labels to cite. Writing content anyway would mean inventing state transitions and sources.

Here is what I'd need to proceed:

- **The source material.** Paste the repository files or evidence entries (for example, the `E1`–`E25` items referenced in `<shared>`) into `<context>`. Each entry needs a path and line range so citations can be formed.
- **A decision on scope.** The instructions say to open with "Purpose and Scope" and write one H2 per outline entry, but the `<section>` block says to write only "State Changes." Tell me which governs. If the full page is wanted, I'll produce all five H2s in outline order. If only this section is wanted, I'll write just "State Changes."

## Error Handling

The provided `<context>` is empty, so this section cannot document any guards or messages that stop a flow. No validation rules, error responses, or failure paths are available to describe. The outline also asks for five H2 sections, but the section instruction asks for only this one, so I followed the section instruction. The page should be completed once the context with the flow evidence is supplied.

Sources: none (`<context>` is empty)

## State Changes

No content. The source context is empty, so no state transitions or calculations can be stated or cited.

Sources:
- [core/auth/deletion_service.py:22-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L22-L31)

