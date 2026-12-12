# Components

## Purpose and Scope

- [Core Authentication (core/auth)](component--core-auth): Provides authentication, session management, and authorization for the core auth package, plus resumable account deletion and erasure with receipt-based status polling.
- [Goals Module (modules/goals)](component--modules-goals): Owner-scoped goal management: persistence, validation, service operations, REST routes, agent tools, demo seeding, and descriptor and erasure metadata for goals.
- [Tasks Module (modules/tasks)](component--modules-tasks): Owner-scoped task persistence, validation, read, write and export paths, REST routes under /api/v1/tasks, agent tools, demo seeding, and module registration metadata.
- [Web Account Feature (apps/web/modules/account)](component--apps-web-modules-account): Account UI and client logic: preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance and skin controls.
- [Web Goals Feature (apps/web/modules/goals)](component--apps-web-modules-goals): Web UI feature for listing, creating, editing, viewing, and deleting strategic goals, reviewing and accepting AI-proposed goal plans, with client-side API wrappers.
- [Web Tasks Feature (apps/web/modules/tasks)](component--apps-web-modules-tasks): Owner task management UI and client logic: listing and filtering tasks, viewing details, creating and editing tasks, deleting with confirmation, and calling the tasks API.