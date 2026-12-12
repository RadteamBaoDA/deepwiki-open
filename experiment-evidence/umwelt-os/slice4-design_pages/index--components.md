# Components

## Purpose and Scope

- [Core Auth Package (core/auth)](component--core-auth): Provides the shared authentication, session, account-identity, and account-erasure layer, including owner bootstrap, password and Google OAuth login, and CSRF and origin protection.
- [Goals Module (modules/goals)](component--modules-goals): Backend owner-scoped goal domain covering goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, paginated export snapshots, REST routes, agent tools, and module registration.
- [Tasks Module (modules/tasks)](component--modules-tasks): Backend tasks domain covering persistence, validation DTOs, owner-scoped REST routes, agent tools, demo seeding, and the public service facade used by other code for task reads and writes.
- [Web Account Module (apps/web/modules/account)](component--apps-web-modules-account): Account UI for signed-in users and visitors: profile preferences, password change, Google account linking, account deletion and its status page, and the user menu.
- [Web Goals Module (apps/web/modules/goals)](component--apps-web-modules-goals): Web UI and client API layer for strategic goals: viewing, creating, editing, and deleting goals, and reviewing and accepting AI-proposed goal plans.
- [Web Tasks Module (apps/web/modules/tasks)](component--apps-web-modules-tasks): Owner task management module for the web app: listing, viewing, creating, editing, deleting, and toggling task completion, with the client API wrapper and form and detail UI.