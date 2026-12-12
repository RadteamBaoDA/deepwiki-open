# Components

## Purpose and Scope

- [Core Auth Package (core/auth)](component--core-auth): Provides the authentication and account-lifecycle layer, including owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, password reauthentication, and account deletion support.
- [Goals Module (modules/goals)](component--modules-goals): Owner-scoped goal management covering goal CRUD, export snapshots, milestone-to-task reconciliation, plan acceptance, REST routes, agent tools, and demo seed data.
- [Tasks Module (modules/tasks)](component--modules-tasks): Owner-scoped task management covering create, read, update, soft delete, export, filtered listing, REST routes, agent tools, demo seeding, and persistence and validation.
- [Web Account Feature (apps/web/modules/account)](component--apps-web-modules-account): Account-management UI for signed-in users, covering preferences, password change, Google account linking, account deletion and its status page, and the header user menu.
- [Web Goals Feature (apps/web/modules/goals)](component--apps-web-modules-goals): Web feature for viewing, creating, editing, deleting, and accepting AI-proposed plans for strategic goals, including the client API and shared types for those operations.
- [Web Tasks Feature (apps/web/modules/tasks)](component--apps-web-modules-tasks): Owner task management UI and client-side data layer, covering listing, viewing, creating, editing, and deleting tasks with revision-based conflict handling.