# Web Goals Feature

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

The Web Goals Feature is the web UI module for goals. It lets an owner list, view, create, edit, and delete goals, and review and accept AI-proposed goal plans. Writes are revision-aware, and the screens include a progress display. The goal list, with its create, notice, and paging controls, is provided by `GoalList`.
Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

In the repository, the component lives in `apps/web/src/modules/goals`, one of the modular feature packages in the web app. The feature's public symbols are exported from `apps/web/src/modules/goals/index.ts`, including `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`. The backend counterpart is covered in [Architecture](architecture), and the overall system is described in [Overview](overview).
Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

## Responsibilities

- Lists goals in cursor-paged or ID-based views, applies keyword filters, and shows a goal list with create, notice, and paging controls through `GoalList`.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

- Loads, shows, edits, and deletes a single goal in `GoalDetail`, using `useGoalDetailController` for queries, local UI state, and revision handling.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

- Runs goal delete and milestone writes through `useGoalWriteMutations`, which sends `expected_revision` and treats HTTP 409 responses as conflicts.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

- Creates and edits goals with `GoalForm`, including a draft milestone editor (`MilestoneEditor`), scalar fields (`GoalFields`), and a save flow that handles conflicts.
  Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

- Reviews AI-proposed goal plans in `ProposalReview`, checks the goal's current revision before acceptance, and confirms acceptance through a dialog.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

- Wraps the `/api/v1/goals` endpoints in `fetchGoals`, `createGoal`, `updateGoal`, `deleteGoal`, and `acceptPlan`, with CSRF headers on mutating calls.
  Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87)

- Shows progress as a 10-cell ASCII bar for the terminal skin via `asciiProgressBar`, clamping the percentage to 0–100.
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

| File | Role | Key symbols |
|---|---|---|
| `apps/web/src/modules/goals/index.ts` | Public barrel for the goals feature | `GoalDetail`, `GoalForm`, `GoalList`, `ProposalReview` |
| `apps/web/src/modules/goals/goal-skin.css` | Terminal skin for goal progress bars; presentation only | None listed |

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6) [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The Web Goals Feature calls six HTTP endpoints through its goals API module.

| Function | Method | Path |
|---|---|---|
| `fetchGoals` | GET | `/api/v1/goals` |
| `getGoal` | GET | `/api/v1/goals/{id}` |
| `createGoal` | POST | `/api/v1/goals` |
| `updateGoal` | PATCH | `/api/v1/goals/{id}` |
| `deleteGoal` | DELETE | `/api/v1/goals/{id}` |
| `acceptPlan` | POST | `/api/v1/goals/{id}/accept-plan` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13), [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18), [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44), [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56), [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69), [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The goals web module keeps no local store of goal data. Components read the current goal from the server through `getGoal` and send changes through `createGoal`, `updateGoal`, and `deleteGoal`. The server copy is the source of truth, and the screens re-read it after changes.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328); [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360); [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358); [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

The table below lists each data effect in the module, the entity it touches, the operation, and the function that performs it.

| Caller | Entity | Operation | Via |
|---|---|---|---|
| `ProposalReview` | Goal | read | `getGoal` |
| `ProposalReview.refreshCurrentGoal` | Goal | read | `getGoal` |
| `useGoalDetailController` | Goal | read | `getGoal` |
| `refreshCurrentGoal` | Goal | read | `getGoal` |
| `useGoalWriteMutations` | Goal | update | `updateGoal` |
| `useGoalWriteMutations` | Goal | delete | `deleteGoal` |
| goal form | Goal | create | `createGoal` |
| goal form | Goal | update | `updateGoal` |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371); [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360); [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287)

Writes are revision-aware. `CurrentGoalReview` renders the server goal read-only, showing its revision, progress, milestones, and referenced entities. Its button calls the supplied `onAccept` callback, which adopts the goal's revision as the basis for the next write. A write therefore carries the revision the user actually reviewed, and the page does not write against a revision it has not seen.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31); [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of the data is defined in `apps/web/src/modules/goals/types.ts`. That file declares types for goals, milestones, task proposals, plan proposal acceptance, and paginated goal pages, and it contains no executable logic. `apps/web/src/modules/goals/public-api.ts` re-exports the non-component types (`Goal`, `GoalStatus`, `Milestone`, `PlanProposal`) so that data and helper code can import them without loading the React component graph.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116); [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal form rejects a missing goal title. `GoalFields` marks `title` as required at the UI layer, and `GoalForm` applies the same required check.
Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171)
Sources: [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Titles are capped at 500 characters. `GoalFields` enforces `max_length=500` on `title`.
Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171)

Milestone input is validated in `MilestoneEditor`. Each milestone title and the new-milestone draft are limited to 500 characters. The add button is disabled when the draft is blank after trimming, or when the list already holds 100 milestones.
Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55)
Sources: [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
Sources: [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87)

`GoalForm.addMilestone` repeats the 100-milestone cap as a guard, so a milestone cannot be added past the limit even if the control state is bypassed.
Sources: [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

Progress is checked against a range of 0 to 100 in `GoalFields`.
Sources: [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

AI-proposed tasks are checked in the UI layer before acceptance. `proposalDeadlinesAreValid` is applied to `proposal.tasks`, and each `item.due_at` must end in `Z` or a `±HH:MM` offset.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306)
Sources: [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

When acceptance fails because the goal has changed (a revision conflict), `AcceptError` shows a conflict message instead of the generic failure text. It offers a button to load the current goal and states that the proposal must be refreshed before it can be accepted. The button is disabled while a refresh is running.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

Goal reads that fail are reported with a role="alert" message and a retry button, which is disabled while a fetch is in progress. The error text is chosen by `ownerFailureKey`, so an owner-access failure and a general read failure show different messages.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)

Refreshing the current goal follows the same pattern in each screen. `refreshCurrentGoal` clears the stored goal and any previous error before fetching, and it sets a refresh error on failure using `ownerFailureKey`. The goal detail view and the proposal review refresh the goal by its id. The proposal review uses the goal id from the accept request when one is available. The goal form returns early when no goal is loaded.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366)
Sources: [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)
Sources: [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)
