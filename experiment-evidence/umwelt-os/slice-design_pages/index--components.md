# Components

## Purpose and Scope

- [Core Auth](component--core-auth): Authentication, session, and account lifecycle layer in core/auth. Covers login and password verification, session and CSRF/origin enforcement for API requests, and owner and bootstrap account handling.
- [Goals Module](component--modules-goals): Backend feature module for goals. Provides goal HTTP endpoints, data entities, and validation and guard rules for goal behavior, including export-related entities.
- [Tasks Module](component--modules-tasks): Backend feature module for tasks. Provides task HTTP endpoints, data entity handling, validation and state transition rules, and task event producers.
- [Web Account Module](component--apps-web-modules-account): Account UI for preferences, password change, Google account linking, account deletion and its status page, the user menu, and pre-sign-in appearance controls.
- [Web Goals Module](component--apps-web-modules-goals): Web app goals feature covering goal list, goal detail, create and edit forms, AI plan proposal review, client API wrappers, and shared types for strategic goal management and plan acceptance.
- [Web Tasks Module](component--apps-web-modules-tasks): Web app owner task management, including client-side API access, task types, and the React UI for listing, viewing, creating, editing, and deleting tasks.