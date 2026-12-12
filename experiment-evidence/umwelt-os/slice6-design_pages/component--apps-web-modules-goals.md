# Web Goals Module (apps/web/modules/goals)

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/goals/goal-current-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx)
- [apps/web/src/modules/goals/goal-progress-bar.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts)
- [apps/web/src/modules/goals/goal-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx)
- [apps/web/src/modules/goals/types.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts)
- [apps/web/src/modules/goals/goal-skin.css](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css)
- [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)
- [apps/web/src/modules/goals/public-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts)
</details>

## Purpose and Scope

This component is the client-side UI for goals in the web app. It covers the goal list, goal detail, the create and edit form, and review and acceptance of AI-generated plan proposals. It also includes the client API wrappers and types that the screens use. Its job is to let an owner manage goals and check AI plan proposals before accepting them.
Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

In the repository, the module lives under `apps/web/src/modules/goals` inside the client-side web app. The architecture is modular: feature modules expose a public entry point and sit beside server-side modules and core packages. The feature's public barrel, `apps/web/src/modules/goals/index.ts`, re-exports the public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components. A separate stylesheet, `goal-skin.css`, adjusts how the progress indicator is displayed.
Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

Goal data itself is held on the server under `/api/v1/goals`, and this module reaches it through client API wrappers in `api.ts`. Account authentication, session handling, and account deletion are outside this module's scope and are handled by other parts of the system.
Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

## Responsibilities

- Lists goals with keyword filters, either as owner cursor pages or as an explicit list of IDs, and pages through the results.
Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

- Shows a goal's detail view, switching between a read view and an inline edit form, and holds the delete dialog, which is hidden from admin viewers.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:198-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L198-L217)

- Runs the goal detail controller, which owns goal queries, local UI state, and revision tracking, and refreshes the goal when a write conflicts.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

- Runs delete and milestone-update mutations, invalidates the affected query caches, and sets conflict flags from 409 responses.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

- Provides the create and edit form, including a draft milestone editor, controlled scalar fields, and a save mutation that displays conflicts and errors.
Sources: [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93)
Sources: [apps/web/src/modules/goals/goal-form.tsx:157-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L157-L231)
Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

- Reviews AI-generated plan proposals, shows their milestones and tasks, and accepts a plan only after a confirmation dialog and a check that the proposal's expected revision matches the current goal.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

- Wraps the `/api/v1/goals` endpoints in client functions, with CSRF headers on mutating calls.
Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)
Sources: [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52)
Sources: [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64)
Sources: [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75)
Sources: [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

- Renders a goal's progress as a 10-cell ASCII bar for the terminal skin, clamping the percentage to 0–100 first.
Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:10-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L10-L14)

## Key Files and Symbols

- `apps/web/src/modules/goals/index.ts`: the public barrel for the feature. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components.
  Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)
- `apps/web/src/modules/goals/goal-skin.css`: CSS rules that hide the graphic progress bar and show an ASCII bar instead.
  Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

This component consumes six HTTP endpoints under `/api/v1/goals`, all called from the client API wrappers in `api.ts`.

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

| Kind | Endpoint | Method | Source |
|---|---|---|---|
| Consumes | `/api/v1/goals` | GET | [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| Consumes | `/api/v1/goals/{id}` | GET | [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) |
| Consumes | `/api/v1/goals` | POST | [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| Consumes | `/api/v1/goals/{id}` | PATCH | [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| Consumes | `/api/v1/goals/{id}` | DELETE | [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| Consumes | `/api/v1/goals/{id}/accept-plan` | POST | [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The module keeps no separate client-side store in the material provided. Goal data lives on the server and reaches the UI through client API wrappers such as `getGoal`, `createGoal`, `updateGoal`, and `deleteGoal`. Each screen calls these wrappers directly when it loads, saves, or removes a goal.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360) [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287) [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371)

The proposal review screen reads the `Goal` entity with `getGoal`. It does this once for the initial load and again on refresh. It does not write goal data itself.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371)

The goal detail screen handles the full set of operations on a `Goal`. It reads the goal with `getGoal` on initial load and on refresh, changes it with `updateGoal`, and removes it with `deleteGoal`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360)

The goal form creates a `Goal` with `createGoal` when the form is new. When editing, it saves changes with `updateGoal`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287)

`CurrentGoalReview` is read-only. It renders the current server goal, including its revision, progress, milestones, and referenced entities. Its `onAccept` callback adopts the goal's revision so that the next write uses that revision.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31) [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of the data is defined in `types.ts`. That file declares the goal, milestone, task proposal, and paginated goal page types. It contains only type declarations and no executable logic. `public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` so that data code can import them without loading React components.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116) [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal forms and proposal review screens reject bad input in the browser before any request is sent. The rules below are client-side checks on goal titles, milestones, progress values, and proposal task due dates.

| Rule | Target | Constraint | Where enforced |
|---|---|---|---|
| `title-required` | `title` | required, UI layer | `goal-form.tsx` |
| `title-max-length` | `title` | max length 500 | `goal-form.tsx` |
| `milestone.title` | `milestone.title` | max length 500 | `goal-form.tsx` |
| `new.milestone` | `new.milestone` | max length 500 | `goal-form.tsx` |
| `progress-range` | `progress` | range 0-100 | `goal-form.tsx` |

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171), [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401), [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55), [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85), [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87), [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392), [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222), [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306), [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

Server-side failures are mapped to translation keys by `ownerFailureKey`, which takes the error and two fallback keys: `goal.ownerMissing` and either `goal.readFailed`, `proposal.acceptFailed`, or `proposal.goalReadFailed`, depending on the screen. Each goal refresh path clears the current goal, sets a refresh error on failure, and resets the refreshing flag in a `finally` block. `refreshCurrentGoal` in `goal-form.tsx` also returns early when no goal is loaded.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366), [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377), [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

When accepting a proposal fails, `AcceptError` renders an alert. If the failure is a conflict, it shows a `proposal.conflict` message and a button that reloads the current goal. The reloaded goal shows its revision, progress, and milestones, and states that the proposal must be refreshed before it can be accepted. Other failures show the mapped message.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

`GoalReadStatus` handles read failures on the proposal screen. While the goal loads, it shows a status message. If the read fails, it shows an alert with a mapped message and a retry button that is disabled while the query is fetching.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
