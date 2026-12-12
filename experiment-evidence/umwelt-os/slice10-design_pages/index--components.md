# Components

## Purpose and Scope

- [Components](component--core-auth): Covers the core/auth package: owner bootstrap and first-run setup, password and Google OAuth login, sessions, CSRF protection, and account lifecycle rules and guards.
- [component--modules-goals](component--modules-goals): Covers the goals module: owner-scoped goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, paginated export snapshots, REST and agent-tool exposure, and module registration.
- [component--modules-tasks](component--modules-tasks): Covers the tasks module: persistence model, validated DTOs, owner-scoped REST routes, agent tools, demo seeding, module registration metadata, and the public service facade.
- [component--apps-web-modules-account](component--apps-web-modules-account): Covers the account-management UI for signed-in users: preferences, password change, Google account linking, account deletion and its status page, the user menu, and pre-sign-in appearance settings.
- [component--apps-web-modules-goals](component--apps-web-modules-goals): Covers the web UI and client-side API layer for strategic goal management, including viewing, creating, editing, deleting goals, and reviewing and accepting AI-proposed goal plans.
- [component--apps-web-modules-tasks](component--apps-web-modules-tasks): Covers the owner task management UI and client logic: listing and filtering tasks, viewing details, creating and editing tasks with revision-aware conflict handling, and deleting tasks.