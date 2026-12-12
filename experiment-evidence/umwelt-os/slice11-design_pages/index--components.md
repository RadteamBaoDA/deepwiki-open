# Components

## Purpose and Scope

- [Core Authentication (core/auth)](component--core-auth): Core platform layer for owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, and resumable, authorized account deletion.
- [Goals Module (modules/goals)](component--modules-goals): Owner-scoped goal management: goal CRUD, export snapshots, plan acceptance that creates tasks and milestones, agent tools, and REST routes under /api/v1/goals.
- [Tasks Module (modules/tasks)](component--modules-tasks): Owner-scoped task persistence with validated create, update, read, export, and delete paths, REST routes under /api/v1/tasks, agent tools, demo seeding, and module registration.
- [Web Account UI (apps/web/modules/account)](component--apps-web-modules-account): Account-management UI covering user preferences, password change, Google account linking, account deletion and its status page, appearance and skin selection, and the header user menu.
- [Web Goals UI (apps/web/modules/goals)](component--apps-web-modules-goals): Web UI and client-side API layer for viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans.
- [Web Tasks UI (apps/web/modules/tasks)](component--apps-web-modules-tasks): Owner task management UI and client logic for listing, viewing, creating, editing, completing, and deleting tasks, including the API client and shared task types.