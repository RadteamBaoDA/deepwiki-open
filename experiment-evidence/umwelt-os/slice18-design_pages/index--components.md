# Components

## Purpose and Scope

- [Backend goals module](component--modules-goals): Owns owner-scoped goal storage, operations, and HTTP routes, plus plan acceptance that creates tasks and milestones, export snapshots, and goal agent tools.
- [Backend tasks module](component--modules-tasks): Implements owner-scoped task persistence, validated DTOs, REST routes under /api/v1/tasks, agent tools, demo seeding, and module registration and account-erasure metadata.
- [Core auth](component--core-auth): Authenticates requests by validating live session tokens and complete active accounts, subject to the rollout gate. Also handles CSRF checks, per-address rate limits, and redacted audit logging.
- [Web goals module](component--apps-web-modules-goals): Provides the UI and client API wrappers for viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans.
- [Web account module](component--apps-web-modules-account): Provides account UI for signed-in users and visitors, including preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance settings.
- [Web tasks module](component--apps-web-modules-tasks): Provides owner task management UI, including the task list, detail view, create/edit form, client API wrapper, and task types.