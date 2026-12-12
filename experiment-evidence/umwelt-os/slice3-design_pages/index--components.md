# Components

## Purpose and Scope

- [Core Authentication and Account Lifecycle (core/auth)](component--core-auth): Implements owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, authorization dependencies, and account lifecycle including deletion and erasure.
- [Goals Module (modules/goals)](component--modules-goals): Provides owner-scoped goal management, including persistence model, schemas, service operations, REST routes, agent tools, export snapshots, demo seed data, and module registration metadata.
- [Tasks Module (modules/tasks)](component--modules-tasks): Provides owner-scoped task management for create, read, update, soft delete, export, demo seeding, REST routes, agent tools, and validation DTOs, and publishes task change events.
- [Web Account Module (apps/web/modules/account)](component--apps-web-modules-account): Provides the account UI for user preferences, password change, Google account linking, account deletion and its status page, the user menu, and pre-sign-in appearance controls.
- [Web Goals Feature Module (apps/web/modules/goals)](component--apps-web-modules-goals): Implements the web UI for viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans.
- [Web Tasks Feature Module (apps/web/modules/tasks)](component--apps-web-modules-tasks): Implements the web UI and client logic for listing, filtering, viewing, creating, editing, and deleting tasks, and for calling the task HTTP API.