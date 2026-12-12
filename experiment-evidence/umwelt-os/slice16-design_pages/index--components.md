# Components

## Purpose and Scope

- [Core Auth Package](component--core-auth): Implements owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, account admission, and resumable, authorized erasure of account data.
- [Goals Module](component--modules-goals): Provides owner-scoped goal tracking, including goal persistence, REST and agent-tool access, export snapshots, plan acceptance that creates tasks and milestones, and demo seed data.
- [Tasks Module](component--modules-tasks): Owns the tasks domain, including owner-scoped task persistence, REST and agent-tool access, validation schemas, demo seeding, and the cross-module surface used by other components.
- [Web Goals Feature Module](component--apps-web-modules-goals): Provides the web app UI and client API for strategic goal management, including viewing, creating, editing, and deleting goals, and reviewing and accepting AI-proposed goal plans.
- [Web Account Feature Module](component--apps-web-modules-account): Provides the account-management UI for signed-in users, covering preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance settings.
- [Web Tasks Feature Module](component--apps-web-modules-tasks): Provides the web app's owner task management UI and client logic, including listing and filtering tasks, viewing details, creating, editing, and deleting tasks, and calling the task HTTP API.