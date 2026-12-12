# Components

## Purpose and Scope

- [Core Auth Package](component--core-auth): Handles sign-in, session management, owner bootstrap, Google OAuth sign-in, and resumable account erasure behind a public interface.
- [Goals Module](component--modules-goals): Backend owner-scoped goal management covering goal CRUD, milestone-to-task reconciliation, idempotent plan acceptance, paginated export snapshots, REST routes, agent tools, and demo seed data.
- [Tasks Module](component--modules-tasks): Backend task management with REST routes, agent tools, a public service facade, validated DTOs, a persistence model, demo seeding, and account-deletion handling for task-owned data.
- [Web Account Feature](component--apps-web-modules-account): Web account-management UI for editing preferences, changing passwords, deleting accounts and checking deletion status, linking Google, the avatar menu, and appearance and skin options.
- [Web Goals Feature](component--apps-web-modules-goals): Web UI for listing, viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans with revision-aware writes and a progress display.
- [Web Tasks Feature](component--apps-web-modules-tasks): Web UI and client logic for listing, viewing, creating, editing, completing, and deleting tasks, including shared types and the API wrapper.