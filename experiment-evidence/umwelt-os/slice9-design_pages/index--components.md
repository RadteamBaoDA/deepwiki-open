# Components

## Purpose and Scope

- [Core Auth Package (core/auth)](component--core-auth): Provides the authentication and account-lifecycle layer: owner bootstrap, password and Google OAuth login, session and CSRF handling, password hashing, and account access rules.
- [Goals Backend Module (modules/goals)](component--modules-goals): Owns owner-scoped goal management, including goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, export snapshots, and REST, agent-tool, and registration surfaces.
- [Tasks Backend Module (modules/tasks)](component--modules-tasks): Owns owner-scoped task persistence, validated create, update, read, and delete paths, export, REST routes under /api/v1/tasks, agent tools, demo seeding, and registration metadata.
- [Web Account Module (apps/web/modules/account)](component--apps-web-modules-account): Provides the account-management UI for signed-in users: preferences, password change, Google account linking, account deletion and its status, and the user menu.
- [Web Goals Module (apps/web/modules/goals)](component--apps-web-modules-goals): Provides the web goals feature: listing, creating, editing, viewing, and deleting goals, reviewing and accepting AI-proposed goal plans, and client-side API wrappers.
- [Web Tasks Module (apps/web/modules/tasks)](component--apps-web-modules-tasks): Provides the web UI for owner task management: listing, viewing, creating, editing, deleting, and completing tasks, plus the client API wrapper and shared task types.