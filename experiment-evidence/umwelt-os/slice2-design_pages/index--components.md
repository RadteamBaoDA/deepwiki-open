# Components

## Purpose and Scope

- [Core Auth Component](component--core-auth): Covers the authentication and account-lifecycle layer: owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, password changes, and account deletion support.
- [Goals Backend Module](component--modules-goals): Covers owner-scoped goal management: goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, digest-validated export snapshots, REST routes, agent tools, and module registration.
- [Tasks Backend Module](component--modules-tasks): Covers owner-scoped task management over REST and agent tools, including persistence, validation, export, seeding, module registration, and task-related messaging through a public facade.
- [Web Account UI Module](component--apps-web-modules-account): Covers account UI for preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance settings.
- [Web Goals UI Module](component--apps-web-modules-goals): Covers the web goal management UI and client API layer for viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans.
- [Web Tasks UI Module](component--apps-web-modules-tasks): Covers the owner task UI and client-side logic for listing, viewing, creating, editing, completing, and deleting tasks, including revision-based conflict handling.