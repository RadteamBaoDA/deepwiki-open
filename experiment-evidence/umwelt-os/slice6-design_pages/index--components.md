# Components

## Purpose and Scope

- [Core Auth Package (core/auth)](component--core-auth): Core package covering owner bootstrap, password and Google OAuth login, session and CSRF handling, password reauthentication, and resumable account-data erasure.
- [Goals Module (modules/goals)](component--modules-goals): Server-side, owner-scoped goal management: persistence, REST routes, agent tools, export snapshots, plan acceptance, and demo seed data. Depends on the tasks module.
- [Tasks Module (modules/tasks)](component--modules-tasks): Server-side owner task module: persistence, validation, export, and read/write paths, exposed through REST routes, agent tools, and a public facade used by other modules.
- [Web Account Module (apps/web/modules/account)](component--apps-web-modules-account): Client UI for account management: preferences, password change, account deletion and its status page, Google account linking, user menu, and appearance controls.
- [Web Goals Module (apps/web/modules/goals)](component--apps-web-modules-goals): Client UI for goals: list, detail, create/edit form, AI plan proposal review and acceptance, plus client API wrappers and types.
- [Web Tasks Module (apps/web/modules/tasks)](component--apps-web-modules-tasks): Client UI for task management: listing and filtering, task details, create/edit, deletion, and a public entry point for other web modules.