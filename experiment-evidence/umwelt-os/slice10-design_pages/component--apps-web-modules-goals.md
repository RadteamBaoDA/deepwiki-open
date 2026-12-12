# component--apps-web-modules-goals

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

This component is the goals module of the web application, located at `apps/web/src/modules/goals`. It provides the browser-side user interface and client API layer for strategic goal management. Owners use it to view, create, edit, and delete goals, and to review and accept AI-proposed goal plans. Its public entry point is the barrel file `apps/web/src/modules/goals/index.ts`, which re-exports `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`.
Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

Within the repository, the module sits in the web app's `modules` folder and calls the backend REST API for goal reads, writes, and AI plan acceptance. Its outbound contracts are defined in the module's `api.ts`. For the wider system design, see [Architecture](architecture). For the end-to-end user flows that use this module, see [Flows](key_flows).
Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

## Responsibilities

- Lists goals as cards with keyword filters, showing either owner cursor pages or an explicit list of IDs, via `GoalList`.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

- Shows a goal's detail view, with an inline edit form or read view and a delete dialog, through `GoalDetail` and `useGoalDetailController`. The delete dialog is hidden from admin viewers.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402) [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152)

- Creates and edits goals with `GoalForm`, including a draft milestone editor (rename, re-date, remove, add non-task milestones).
  Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435) [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93)

- Deletes goals and updates milestones through `useGoalWriteMutations`, using the goal's revision for conflict detection.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

- Reviews AI-proposed goal plans in `ProposalReview`, shows the acceptance receipt, and accepts the plan only after a confirmation dialog.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

- Blocks plan acceptance when the proposal's expected revision differs from the current goal revision, or when proposal deadlines are invalid.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436) [apps/web/src/modules/goals/proposal-review.tsx:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L304-L309)

- Wraps the `/api/v1/goals` endpoints in client functions (`fetchGoals`, `createGoal`, `getGoal`, `updateGoal`, `deleteGoal`, `acceptPlan`), with CSRF headers on mutating calls.
  Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87)

- Renders a goal's progress as a 10-cell ASCII bar, with the percentage clamped to 0–100 (`asciiProgressBar`).
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

The barrel file `apps/web/src/modules/goals/index.ts` is the public entry point for the goals feature. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other modules can import them from one place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

The stylesheet `apps/web/src/modules/goals/goal-skin.css` defines the terminal display skin for goal progress bars. It hides the graphic bar and shows an ASCII bar in its place. The file is presentation only and does not define any key symbols.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The goals module in the web app calls the backend REST API for goal reads, writes, and AI plan acceptance.

| Contract | Symbol | Method | Path |
|---|---|---|---|
| contract.http.consumes | `fetchGoals` | GET | /api/v1/goals |
| contract.http.consumes | `getGoal` | GET | /api/v1/goals/{id} |
| contract.http.consumes | `createGoal` | POST | /api/v1/goals |
| contract.http.consumes | `updateGoal` | PATCH | /api/v1/goals/{id} |
| contract.http.consumes | `deleteGoal` | DELETE | /api/v1/goals/{id} |
| contract.http.consumes | `acceptPlan` | POST | /api/v1/goals/{id}/accept-plan |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13), [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18), [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44), [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56), [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69), [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The goals module reads and writes Goal data through client functions, and the React components do not keep their own copy of the goal. Reads go through `getGoal`. `ProposalReview` calls it at `proposal-review.tsx` line 358, and its `refreshCurrentGoal` calls it again at line 371. In the goal detail screen, `useGoalDetailController` calls `getGoal` at `goal-detail.tsx` line 328, and `refreshCurrentGoal` calls it at line 360.

| Caller | Operation | Client function | Location |
|---|---|---|---|
| `ProposalReview` | read | `getGoal` | proposal-review.tsx:358-358 |
| `ProposalReview.refreshCurrentGoal` | read | `getGoal` | proposal-review.tsx:371-371 |
| `useGoalDetailController` | read | `getGoal` | goal-detail.tsx:328-328 |
| `refreshCurrentGoal` | read | `getGoal` | goal-detail.tsx:360-360 |
| `useGoalWriteMutations` | update | `updateGoal` | goal-detail.tsx:307-307 |
| `useGoalWriteMutations` | delete | `deleteGoal` | goal-detail.tsx:289-289 |
| goal form | create | `createGoal` | goal-form.tsx:287-287 |
| goal form | update | `updateGoal` | goal-form.tsx:277-277 |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277)

Writes are revision-aware. `CurrentGoalReview` renders a read-only view of the current server goal, including its revision, progress, milestones, and referenced entities. Its `onAccept` callback adopts that revision for the next write, so a later update is made against the revision the user reviewed.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31) [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shapes of the data are declared in `types.ts`. This file defines the goal, milestone, task proposal, and paginated goal page types used for strategic goals and plan proposal acceptance. It contains only type declarations and no executable logic.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116)

`public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` from `./types`. Data and helper code can import these types from this entry point without loading the React component graph.

Sources: [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal form rejects bad input in the browser before any request is sent. `GoalFields` requires a non-empty `title` and caps it at 500 characters. It also constrains `progress` to the range 0-100.

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

`GoalForm` repeats the required-title check, so an empty title cannot be submitted from the form.

Sources: [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Milestones are validated in `MilestoneEditor`. Each milestone `title` and the pending `new.milestone` input are limited to 500 characters. The add control is disabled when the pending input is blank or when `milestones.length` has reached 100. `GoalForm.addMilestone` enforces the same 100-item limit as a second check.

Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

In the proposal review screen, `proposalDeadlinesAreValid` is a UI-layer custom check on `proposal.tasks`. It requires each `item.due_at` to end with either a `Z` suffix or a numeric offset in the form `+HH:MM` or `-HH:MM`. A proposal with a deadline that does not match this pattern is rejected before acceptance.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

`AcceptError` reports a failed acceptance. When the failure is a conflict, it shows a conflict message and a refresh button. The refresh loads the current goal, and the user is told that the proposal must be refreshed before it can be accepted. Other failures show a message selected by `ownerFailureKey`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

`GoalReadStatus` shows a loading status while the goal query is fetching. When the query fails, it shows an alert with a message chosen by `ownerFailureKey` and a retry button that calls `refetch`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)

Each refresh handler clears the current goal and then reloads it. If the read fails, the handler catches the error and sets a refresh message through `ownerFailureKey`. `refreshCurrentGoal` in `goal-detail` handles the current goal, and the one in `proposal-review` handles the goal tied to the acceptance request. The `goal-form` version returns immediately when no goal is set.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)
