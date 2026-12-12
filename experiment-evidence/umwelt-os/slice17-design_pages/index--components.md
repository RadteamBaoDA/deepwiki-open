# Components

## Purpose and Scope

- [Core Auth Component](component--core-auth): Provides authentication, session management, first-run owner setup, Google OAuth sign-in, and staged, resumable erasure of account data.
- [Goals Module](component--modules-goals): Owns the goals domain: goal persistence, owner-scoped operations, export snapshots, plan acceptance that creates tasks and milestones, and the REST, agent-tool, and demo-seed paths.
- [Tasks Module](component--modules-tasks): Owns the task domain: persistence model, validation DTOs, owner-scoped REST routes, agent tools, export and write paths through a public facade, demo seeding, and module registration metadata.
- [Web Account Feature](component--apps-web-modules-account): Provides account UI: preferences, password change, Google account linking, account deletion and its status page, appearance and skin selection, and the header user menu.
- [Web Goals Feature](component--apps-web-modules-goals): Provides the goals UI: goal list, detail, create/edit form, AI plan proposal review and acceptance, client API wrappers for /api/v1/goals, and shared goal types.
- [Web Tasks Feature](component--apps-web-modules-tasks): Provides the owner task UI: task list, detail view, create/edit form, client API wrapper for task CRUD and batch lookup, and pure helpers for classifying and labeling tasks.