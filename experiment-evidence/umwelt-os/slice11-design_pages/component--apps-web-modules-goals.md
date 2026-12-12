# Web Goals UI (apps/web/modules/goals)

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

This component is the web UI and client-side API layer for goals. It lets users view, create, edit, and delete goals, and review and accept AI-proposed goal plans. It sits in the web app under `apps/web/modules/goals`, and its source files live in `apps/web/src/modules/goals`. It is the browser-side counterpart to the goals feature module, which exposes its facade, REST routes under `/api/v1`, and agent tools.

The component wraps the `/api/v1/goals` endpoints in client-side functions such as `fetchGoals`, `createGoal`, `updateGoal`, `deleteGoal`, and `acceptPlan`. It covers the goal screens and the related checks, but it does not own the server-side goal rules or the authentication and account features, which are handled elsewhere in the system.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Responsibilities

- Lists goals with keyword filters and owner cursor paging, or from an explicit list of IDs, through `GoalList`, which can also show a create-goal button.
- Creates and edits goals through `GoalForm`, including a draft milestone editor, scalar fields, manual progress, and save conflict handling.
- Shows a goal's details through `GoalDetail` and `useGoalDetailController`, with an inline form or read-only view.
- Deletes goals through `DeleteGoalDialog` after confirmation. The delete control is hidden from admin viewers.
- Reviews AI-proposed goal plans in `ProposalReview`, checks the goal's current revision before acceptance, and accepts the plan after a confirmation dialog.
- Wraps the `/api/v1/goals` endpoints in client-side functions (`fetchGoals`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan`) and sends CSRF headers on mutating calls.
- Renders goal progress as a 10-cell ASCII bar, with the percentage clamped to 0–100 by `asciiProgressBar`.

Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210), [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435), [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402), [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152), [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436), [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87), [apps/web/src/modules/goals/goal-progress-bar.ts:10-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L10-L14)

## Key Files and Symbols

The most important file in this area is `apps/web/src/modules/goals/goal-skin.css`. It defines the CSS rules for the terminal display skin of goal progress bars. The rules hide the graphic bar and show an ASCII bar in its place. The file affects presentation only.
Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

The public entry point is `apps/web/src/modules/goals/index.ts`. It is a barrel module that re-exports the goals feature's public API, including the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components. Other modules import these from this single location.
Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

The available context does not name any individual functions or other symbols in these files, so this section lists only the files and the components they export.
Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20); [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

## Interfaces and Dependencies

The goals client API module calls six REST endpoints under `/api/v1/goals`. Each call is a function in `apps/web/src/modules/goals/api.ts`.

| Function | Method | Path |
|---|---|---|
| `fetchGoals` | GET | `/api/v1/goals` |
| `getGoal` | GET | `/api/v1/goals/{id}` |
| `createGoal` | POST | `/api/v1/goals` |
| `updateGoal` | PATCH | `/api/v1/goals/{id}` |
| `deleteGoal` | DELETE | `/api/v1/goals/{id}` |
| `acceptPlan` | POST | `/api/v1/goals/{id}/accept-plan` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13), [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18), [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44), [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56), [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69), [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79), [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)



## Data and State

The component reads and changes goal data through client-side API functions. It does not keep its own persistent store. Components read the current server goal, adopt its revision, and send writes back through the API.

Reads of the current goal go through `getGoal`. `ProposalReview` calls it, and `refreshCurrentGoal` in `ProposalReview` calls it again to reload the goal. `useGoalDetailController` and `refreshCurrentGoal` in the goal detail view also call `getGoal`.

| Operation | Caller | API function | Location |
|---|---|---|---|
| Read | `ProposalReview` | `getGoal` | `proposal-review.tsx:358` |
| Read | `ProposalReview.refreshCurrentGoal` | `getGoal` | `proposal-review.tsx:371` |
| Read | `useGoalDetailController` | `getGoal` | `goal-detail.tsx:328` |
| Read | `refreshCurrentGoal` | `getGoal` | `goal-detail.tsx:360` |
| Update | `useGoalWriteMutations` | `updateGoal` | `goal-detail.tsx:307` |
| Delete | `useGoalWriteMutations` | `deleteGoal` | `goal-detail.tsx:289` |
| Create | goal form | `createGoal` | `goal-form.tsx:287` |
| Update | goal form | `updateGoal` | `goal-form.tsx:277` |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371), [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289), [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307), [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328), [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360), [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277), [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287)

`CurrentGoalReview` renders a read-only view of the current server goal, including its revision, progress, milestones, and referenced entities. Its button calls the supplied `onAccept` callback, which adopts the goal's revision for the next write. The revision therefore links a review to later updates.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31), [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of the data is declared in `types.ts`, which holds the goal, milestone, task proposal, and paginated goal page types. The file contains only type declarations. `public-api.ts` re-exports the non-component types (`Goal`, `GoalStatus`, `Milestone`, `PlanProposal`) from `./types`, so data and helper code can import them without loading the React component graph.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116), [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goals web UI rejects bad input in the browser before it sends a request. The checks sit in the goal form, the milestone editor, and the AI proposal review screen. The table lists each rule, the symbol that enforces it, and where it lives.

| Rule | Symbol | Constraint | Location |
|---|---|---|---|
| `title` | `GoalFields` | Required, max length 500 | `goal-form.tsx:171` |
| `title` | `GoalForm` | Required (UI layer) | `goal-form.tsx:401` |
| `milestone.title` | `MilestoneEditor` | Max length 500 | `goal-form.tsx:55` |
| `new.milestone` | `MilestoneEditor` | Max length 500 | `goal-form.tsx:85` |
| `milestones` | `MilestoneEditor` | Max 100; add control disabled when the new title is blank or the list is full | `goal-form.tsx:87` |
| `milestones` | `GoalForm.addMilestone` | Max 100 | `goal-form.tsx:392` |
| `progress` | `GoalFields` | Range 0–100 | `goal-form.tsx:220-222` |
| `item.due_at` | `proposalDeadlinesAreValid` | Pattern: must end in `Z` or a `±hh:mm` offset | `proposal-review.tsx:307` |
| `proposal.tasks` | `proposalDeadlinesAreValid` | Custom UI check | `proposal-review.tsx:305-306` |

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401) [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306)

Refresh actions reset state before they run and report failures without throwing. In `refreshCurrentGoal` in `goal-detail.tsx`, the component clears `currentGoal`, calls `getGoal`, and on error sets `refreshError` to a message chosen by `ownerFailureKey`, either `goal.ownerMissing` or `goal.readFailed`. The proposal review and goal form versions follow the same pattern. The proposal review version reads the goal ID from `accept.variables` and falls back to `goal.id`. The goal form version returns early when no goal is loaded.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

The `AcceptError` component handles failures when a user accepts an AI-proposed plan. If the failure is a conflict, it shows the `proposal.conflict` message and a reload button. Otherwise it maps the error through `ownerFailureKey`, using `goal.ownerMissing` or `proposal.acceptFailed`. After a reload, the component shows the current goal revision, milestones, and linked tasks, and warns that the proposal must be refreshed before it can be accepted. The component's error container uses `role="alert"`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

`GoalReadStatus` covers the read path for goal details in proposal review. While a fetch is running, it shows a status message. If the fetch fails, it shows an alert with a retry button. The button is disabled while the fetch is in progress, which prevents duplicate requests.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
