# Components

## Purpose and Scope

- [Core Authentication and Session Layer](component--core-auth): Provides the authentication, session, and authorization layer for owner and account access, including first-run owner setup, password and Google OAuth login, CSRF and origin protection, and resumable account erasure.
- [Goals Server Module](component--modules-goals): Implements owner-scoped goal management, including goal CRUD, milestone-to-task reconciliation, plan acceptance, paginated export snapshots, REST routes, agent tools, demo seed data, and account-erasure support.
- [Tasks Server Module](component--modules-tasks): Implements owner-scoped task management for the web app, covering REST routes, persistence, validation, agent tools, demo seeding, and module registration through its public facade.
- [Web Account Feature](component--apps-web-modules-account): Provides the account-related web UI for signed-in users, including preferences, password change, Google account linking, account deletion and its status page, the user menu, and pre-sign-in appearance controls.
- [Web Goals Feature](component--apps-web-modules-goals): Provides the web-app goals feature, including goal detail, create and edit forms, the goal list, AI plan-proposal review UI, client API wrappers, types, and display helpers.
- [Web Tasks Feature](component--apps-web-modules-tasks): Provides the owner task management UI and client-side data layer for listing, viewing, creating, editing, toggling, and deleting tasks, along with formatting and type contracts.