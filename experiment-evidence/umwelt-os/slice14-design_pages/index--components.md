# Components

## Purpose and Scope

- [Core Authentication Layer](component--core-auth): Implements owner bootstrap, password and Google OAuth login, session and CSRF handling, account admission, and resumable account deletion.
- [Goals Backend Module](component--modules-goals): Provides owner-scoped goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, paginated export, REST routes, agent tools, and demo seed data.
- [Tasks Backend Module](component--modules-tasks): Provides owner-scoped task create, read, update, soft delete, export, and agent tooling, plus demo seeding, module registration, and account-erasure table ownership.
- [Web Account Settings Feature](component--apps-web-modules-account): Delivers the signed-in user's account UI: preferences, password change, Google linking, account deletion and status, the user menu, and appearance settings.
- [Web Goals Feature](component--apps-web-modules-goals): Delivers the web UI for viewing, creating, editing, and deleting goals, reviewing and accepting AI-proposed plans, and the goals API client and types.
- [Web Tasks Feature](component--apps-web-modules-tasks): Delivers the owner task UI and client logic for listing, viewing, creating, editing, completing, and deleting tasks, along with the shared types and API wrapper.