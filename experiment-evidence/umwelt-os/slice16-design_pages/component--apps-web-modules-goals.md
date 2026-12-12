# Web Goals Feature Module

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

This component is the goals feature module of the web app. It provides the UI and client API for strategic goal management: viewing, creating, editing, and deleting goals, and reviewing and accepting AI-proposed goal plans. It lives under `apps/web/src/modules/goals/` and is one of the feature modules that make up the web app.

The module's public barrel, `apps/web/src/modules/goals/index.ts`, re-exports its public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other web modules can import them from one place.
Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

## Responsibilities

- Lists goals with keyword filters, owner cursor paging, or an explicit list of IDs, and shows a create-goal button when allowed. The list is built by `GoalList`.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:1-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L1-L243) [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

- Shows a goal's details as a read view or an inline edit form, and hides the delete dialog from admin viewers. The section body is `GoalDetail`, and its state comes from `useGoalDetailController`.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

- Creates and edits goals through `GoalForm`, which includes a draft milestone editor (`MilestoneEditor`) and scalar fields (`GoalFields`).
  Sources: [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93) [apps/web/src/modules/goals/goal-form.tsx:157-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L157-L231) [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

- Deletes goals against an expected revision and saves milestone changes, with 409 conflicts detected in `useGoalWriteMutations`.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/api.ts:55-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L75)

- Reviews AI-proposed goal plans in `ProposalReview`, checks that the goal's current revision matches the proposal, and accepts the plan through `usePlanAcceptance`.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436) [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279)

- Wraps the `/api/v1/goals` endpoints in client functions (`fetchGoals`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan`), with CSRF headers on mutating calls.
  Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14) [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52) [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

- Renders a goal's progress as a 10-cell ASCII bar for the terminal skin, clamping the percentage to 0–100 first (`asciiProgressBar`).
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

`apps/web/src/modules/goals/index.ts` is the public barrel for the goals feature. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other modules can import them from one place.
Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

`apps/web/src/modules/goals/goal-skin.css` defines the terminal display skin for goal progress bars. It hides the graphic bar and shows an ASCII bar instead. This file affects presentation only and defines no symbols of its own.
Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The goals module's client API in `apps/web/src/modules/goals/api.ts` consumes six HTTP endpoints under `/api/v1/goals`. Each endpoint is called by one exported function.

| Symbol | Method | Path |
|---|---|---|
| `fetchGoals` | GET | `/api/v1/goals` |
| `getGoal` | GET | `/api/v1/goals/{id}` |
| `createGoal` | POST | `/api/v1/goals` |
| `updateGoal` | PATCH | `/api/v1/goals/{id}` |
| `deleteGoal` | DELETE | `/api/v1/goals/{id}` |
| `acceptPlan` | POST | `/api/v1/goals/{id}/accept-plan` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The web goals module keeps no local copy of goal data. It reads goals from the server through `getGoal` and sends changes back through `createGoal`, `updateGoal`, and `deleteGoal`. The server remains the source of truth.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328)

Reads happen in several places. `useGoalDetailController` loads the goal with `getGoal` (goal-detail.tsx:328), and `refreshCurrentGoal` in the same file calls `getGoal` again to reload it (goal-detail.tsx:360). `ProposalReview` also calls `getGoal` (proposal-review.tsx:358), and its `ProposalReview.refreshCurrentGoal` reloads the goal the same way (proposal-review.tsx:371).

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371), [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360)

Writes are split between the form and the detail view. `goal-form.tsx` calls `createGoal` to create a goal (goal-form.tsx:287) and `updateGoal` to modify one (goal-form.tsx:277). In the detail view, `useGoalWriteMutations` calls `updateGoal` (goal-detail.tsx:307) and `deleteGoal` (goal-detail.tsx:289).

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287), [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277), [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289), [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307)

`CurrentGoalReview` renders the server goal as a read-only view, including its revision, progress, milestones, and referenced entities. Its onAccept callback adopts the goal's revision for the next write, so the write is tied to the revision the user reviewed.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31), [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of this data is defined in `apps/web/src/modules/goals/types.ts`. It declares the goal, milestone, task proposal, and paginated goal page types, and holds only type declarations with no runtime logic. `public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` from `./types`, so data and helper code can use them without loading the React components.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116), [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal form validates the title as required in the UI, and it limits the title to 500 characters. `GoalFields` also rejects a `progress` value outside 0-100. Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

Milestone input is guarded in two places. `MilestoneEditor` caps each `milestone.title` and the pending `new.milestone` at 500 characters, and it caps `milestones` at 100 entries. The add control is disabled when the new milestone is blank or the list is full. `GoalForm.addMilestone` enforces the same 100-entry limit. Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

`GoalForm` also requires a title as a UI-layer check. Sources: [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

AI-proposed plans are checked in the review screen before they are accepted. `proposalDeadlinesAreValid` runs a custom UI-layer check over `proposal.tasks`, and it requires each `item.due_at` to match a pattern that ends in `Z` or a `±HH:MM` offset. Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

| Rule | Target | Constraint | Layer | Source |
|---|---|---|---|---|
| Title required | `title` in `GoalFields` and `GoalForm` | required | UI | [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) |
| Title length | `title` in `GoalFields` | max 500 | UI | [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) |
| Milestone length | `milestone.title`, `new.milestone` | max 500 | UI | [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) |
| Milestone count | `milestones` | max 100 | UI | [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) |
| Progress range | `progress` | 0-100 | UI | [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) |
| Deadline format | `item.due_at` | ends in `Z` or `±HH:MM` | UI | [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) |

Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

When a goal refresh fails, the component records a message instead of throwing. `refreshCurrentGoal` clears the current goal, calls `getGoal`, and on failure sets `refreshError` from `ownerFailureKey`, which selects `goal.ownerMissing` or `goal.readFailed`. `goal-form.tsx` also returns early when no goal is loaded. Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

`AcceptError` shows an alert for a rejected plan acceptance. On a conflict, it displays `proposal.conflict` and a reload button, and it tells the user the goal must be refreshed before accepting again. Other failures use `ownerFailureKey` to choose between `goal.ownerMissing` and `proposal.acceptFailed`. Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

`GoalReadStatus` shows a loading status while the goal detail is fetching. If the read fails, it shows an alert with a retry button, and the message comes from `ownerFailureKey` with `proposal.goalReadFailed` as the fallback. Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
