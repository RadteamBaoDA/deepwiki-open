# Components

## Purpose and Scope

- [Core Auth (core/auth)](component--core-auth): Describes the authentication, session, OAuth, and account lifecycle layer, including owner bootstrap, login protection, CSRF and origin checks, and resumable account erasure.
- [Goals Module (modules/goals)](component--modules-goals): Describes the goals backend module, covering owner-scoped goal management, export, plan acceptance that creates tasks and milestones, REST and agent-tool access, and erasure.
- [Tasks Module (modules/tasks)](component--modules-tasks): Describes the tasks backend module, covering owner-scoped task management, soft delete, export, REST routes, agent tools, demo seeding, persistence, and reconciliation against goals.
- [Web Account Feature (apps/web/modules/account)](component--apps-web-modules-account): Describes the account web UI for preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance.
- [Web Goals Feature (apps/web/modules/goals)](component--apps-web-modules-goals): Describes the web goals feature for listing, creating, editing, viewing, and deleting goals, and for reviewing and accepting AI-proposed goal plans.
- [Web Tasks Feature (apps/web/modules/tasks)](component--apps-web-modules-tasks): Describes the web task management UI and client logic for listing, filtering, viewing, creating, editing, deleting, and toggling task status.