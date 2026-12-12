# Web goals module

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

The goals web module provides the UI and client API wrappers for viewing, creating, editing, and deleting goals, and for reviewing and accepting AI-proposed goal plans. Its main component, `GoalDetail`, renders the goal header, summary, actions, review controls, and milestone checklist, and it switches between an inline `GoalForm` and a read-only view.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577)

In the repository, the module sits in `apps/web/src/modules/goals/`, one of the feature folders under the web app's `modules/` directory. This run covers only three of the 23 module folders (account, goals, and tasks). Its public surface is the barrel `apps/web/src/modules/goals/index.ts`, which re-exports `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`. Other modules import these components from that single entry point. The client API wrapper in `apps/web/src/modules/goals/api.ts` handles calls to the backend goals API.

Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

This page follows the shared architecture, in which each feature has a web UI module with a client API wrapper and barrel exports, paired with a separate backend module. The backend goals module is documented elsewhere. This page covers only the web side, which calls the `/api/v1/goals` endpoints and does not enforce owner-scoped rules itself.

Sources: [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)

## Responsibilities

- Shows goal details through `GoalDetail`, which renders the header, summary, actions, review controls, and milestone checklist, and switches between an inline `GoalForm` and a read view.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577)

- Owns goal queries, local UI state, and revision tracking in `useGoalDetailController`. It refreshes the current goal for review and applies a reviewed revision only after the owner explicitly accepts it.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

- Runs goal delete and milestone updates through `useGoalWriteMutations`. It sends the expected revision with each write and detects 409 conflicts.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

- Opens a delete confirmation through `DeleteGoalDialog`, which blocks closing while writes are pending and calls `remove.mutate` on confirm.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152)

- Creates and edits goals in `GoalForm`. It provides a draft milestone editor (`MilestoneEditor`), scalar fields (`GoalFields`), and a save path that shows conflict and error states through `GoalSaveError`.
  Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

- Adds draft milestones through `addMilestone`, which trims the input and caps the list at 100 items.
  Sources: [apps/web/src/modules/goals/goal-form.tsx:390-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L390-L395)

- Lists goals in `GoalList` through an infinite query with keyword filters. It can show owner cursor pages or an explicit list of IDs, and renders `GoalCard` items with a `GoalPager`.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

- Reviews AI-proposed goal plans in `ProposalReview`. It shows milestones, tasks, and the acceptance receipt, and accepts the plan through `ConfirmAcceptDialog` and `AcceptPlanButton` after checking the goal's current revision.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

- Validates proposal deadlines with `proposalDeadlinesAreValid`, which rejects tasks that set both `due_at` and `due_date` and requires `due_at` to include a timezone offset.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L304-L309)

- Calls the `/api/v1/goals` endpoints through the client wrappers `fetchGoals`, `fetchGoalsByIds`, `createGoal`, `updateGoal`, `deleteGoal`, and `acceptPlan`. Mutating calls include CSRF headers.
  Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87)

- Renders a goal's progress as a 10-cell ASCII bar through `asciiProgressBar`. It clamps the percentage to 0–100 first.
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

The main entry point in this run is the goals barrel, `apps/web/src/modules/goals/index.ts`. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other modules can import them from one place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

The stylesheet `apps/web/src/modules/goals/goal-skin.css` defines the terminal display skin for goal progress bars. It hides the graphic bar and shows an ASCII bar instead. It affects presentation only.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

This run did not capture function-level symbols for these files.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

## Interfaces and Dependencies

The goals client API wrapper in `apps/web/src/modules/goals/api.ts` calls six HTTP endpoints under `/api/v1/goals`. Five are goal CRUD operations and one accepts an AI-proposed plan.

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

| Wrapper function | Method | Path |
|---|---|---|
| `fetchGoals` | GET | `/api/v1/goals` |
| `getGoal` | GET | `/api/v1/goals/{id}` |
| `createGoal` | POST | `/api/v1/goals` |
| `updateGoal` | PATCH | `/api/v1/goals/{id}` |
| `deleteGoal` | DELETE | `/api/v1/goals/{id}` |
| `acceptPlan` | POST | `/api/v1/goals/{id}/accept-plan` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

The available context does not list any events emitted by this module, any calls to other modules, or any external systems it depends on.

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

## Data and State

The goals module reads and changes Goal records through its client API functions: `getGoal`, `createGoal`, `updateGoal`, and `deleteGoal`. The table lists each data effect recorded for the module.

| Caller | Entity | Operation | Via |
|---|---|---|---|
| `ProposalReview` | Goal | read | `getGoal` |
| `ProposalReview.refreshCurrentGoal` | Goal | read | `getGoal` |
| `useGoalDetailController` | Goal | read | `getGoal` |
| `refreshCurrentGoal` (goal detail) | Goal | read | `getGoal` |
| `useGoalWriteMutations` | Goal | update | `updateGoal` |
| `useGoalWriteMutations` | Goal | delete | `deleteGoal` |
| Goal form (no named caller) | Goal | create | `createGoal` |
| Goal form (no named caller) | Goal | update | `updateGoal` |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371), [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328), [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360), [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307), [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289), [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287), [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277)

Reads of the current goal happen on two paths. The proposal review screen loads a goal with `getGoal` and reloads it through `ProposalReview.refreshCurrentGoal`. The goal detail screen loads through `useGoalDetailController` and reloads through `refreshCurrentGoal`. Changes to a goal go through `useGoalWriteMutations`, which calls `updateGoal` and `deleteGoal`, or through the goal form, which calls `createGoal` and `updateGoal`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371), [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360), [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287)

`CurrentGoalReview` is a read-only view of the current server goal. It shows the goal's revision, progress, milestones, and referenced entities. Its button calls the supplied `onAccept` callback, which adopts the goal's revision for the next write.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31), [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of the data is defined in `apps/web/src/modules/goals/types.ts`. The file declares types for goals, milestones, task proposals, plan proposals, and paginated goal pages. It contains no executable logic.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116)

`apps/web/src/modules/goals/public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` from `./types`. Data and helper code can import these types without loading the React component graph.

Sources: [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goals UI rejects bad input in the form components before a request is sent. Goal `title` is required and limited to 500 characters in `GoalFields` and `GoalForm`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Milestone input is also checked. `MilestoneEditor` limits `milestone.title` and the new milestone draft to 500 characters, and caps `milestones` at 100 items. The add control is disabled when the draft is blank or the list has reached 100 items. `GoalForm.addMilestone` enforces the same 100-item cap.

Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

`GoalFields` restricts `progress` to the range 0–100.

Sources: [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

In AI-proposed plans, `proposalDeadlinesAreValid` checks each `item.due_at` against the pattern `(Z|[+-]\d{2}:\d{2})$`, which requires a UTC `Z` or a numeric offset suffix. This is a UI-layer custom check on `proposal.tasks`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

Plan acceptance handles conflicts through `AcceptError`. When the conflict flag is set, it shows the `proposal.conflict` message and a button to load the current goal. Otherwise it maps the error through `ownerFailureKey` to `goal.ownerMissing` or `proposal.acceptFailed`. The user must refresh the goal before accepting again.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

Each goal screen has a `refreshCurrentGoal` handler. It clears the current goal and any previous refresh error, then calls `getGoal`. On failure it stores a message from `ownerFailureKey` with `goal.ownerMissing` or `goal.readFailed`. The handler in `proposal-review.tsx` reads the goal from `accept.variables`, falling back to the `goal` prop.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

`GoalReadStatus` shows a `role="status"` message while a goal query is fetching. If the query fails, it shows a `role="alert"` message with a retry button. The message comes from `ownerFailureKey` with `goal.ownerMissing` or `proposal.goalReadFailed`, and the retry button is disabled while fetching.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
