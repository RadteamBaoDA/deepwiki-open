# Components

## Purpose and Scope

- [Core Auth Package](component--core-auth): Covers the authentication, authorization, and account lifecycle layer, including owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, and guards and state transitions for account state.
- [Goals Backend Module](component--modules-goals): Implements owner-scoped goal management on the backend: persistence, validation, service operations, REST routes, agent tools, export snapshots, demo seeding, and module registration metadata.
- [Tasks Backend Module](component--modules-tasks): Owns the backend tasks module: owner-scoped task persistence, validation, read and write paths, REST routes, agent tools, demo seeding, and the descriptor and data-erasure declarations.
- [Web Account Management Module](component--apps-web-modules-account): Provides the account-management UI for signed-in users and the pre-sign-in appearance control, covering preferences, password change, Google account linking, account deletion and its status page, and related guards and validation.
- [Web Goals Feature Module](component--apps-web-modules-goals): Provides the web feature module for strategic goals, including the goal list, detail view, create/edit form, AI plan proposal review and acceptance, client API wrappers, and shared types.
- [Web Tasks Feature Module](component--apps-web-modules-tasks): Provides the owner task management UI and client-side data access, covering listing, viewing, creating, editing, completing, and deleting tasks with revision-based conflict handling.