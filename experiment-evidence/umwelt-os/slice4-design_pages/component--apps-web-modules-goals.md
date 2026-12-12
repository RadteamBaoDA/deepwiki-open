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

This component is the web UI and client API layer for strategic goals. It covers viewing, creating, editing, and deleting goals, and reviewing and accepting AI-proposed goal plans.

It sits in the web app at `apps/web/src/modules/goals`, which hosts feature modules for the UI and client API layers. The backend goal domain lives separately under `modules/goals`, so this page covers only the web-side counterpart. The module's public API is exposed through the `apps/web/src/modules/goals/index.ts` barrel, which re-exports `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` so other modules can import them from one place. See [Architecture](architecture) for the wider layout.

Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

## Responsibilities

- Lists goals with keyword filters, either as owner cursor pages or as an explicit list of IDs, through `GoalList` and the `fetchGoals` and `fetchGoalsByIds` wrappers.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210); [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)

- Shows a goal's detail view, switching between a read view and an inline `GoalForm`, and hides the delete dialog from admin viewers.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [apps/web/src/modules/goals/goal-detail.tsx:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L407-L407)

- Creates and edits goals with `GoalForm`, including a draft milestone editor (`MilestoneEditor`) and a save mutation that handles conflicts and shows errors.
  Sources: [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93); [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

- Deletes goals through `DeleteGoalDialog`, sending the expected revision with `deleteGoal` and handling conflicts in `useGoalWriteMutations`.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152); [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316); [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75)

- Reviews AI-proposed goal plans in `ProposalReview`, checks the goal's current revision, and accepts the plan through `usePlanAcceptance` and `acceptPlan` after a confirmation dialog.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436); [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

- Wraps the `/api/v1/goals` endpoints in client functions, with CSRF headers on create, update, delete, and accept calls.
  Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52); [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64)

- Renders a goal's progress as a 10-cell ASCII bar through `asciiProgressBar`, clamping the percentage to 0–100.
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

`apps/web/src/modules/goals/index.ts` is the public barrel for the feature. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other modules can import them from one place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

`apps/web/src/modules/goals/goal-skin.css` defines the terminal display skin for goal progress bars. It hides the graphic bar and shows an ASCII bar instead. This file affects presentation only and does not change goal data or behavior.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The goals module calls six REST endpoints under `/api/v1/goals`. The calls are defined in `apps/web/src/modules/goals/api.ts`.

| Method | Path | Purpose (inferred from the endpoint) | Source |
|---|---|---|---|
| GET | /api/v1/goals | List goals | [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| GET | /api/v1/goals/{id} | Get one goal | [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) |
| POST | /api/v1/goals | Create a goal | [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| PATCH | /api/v1/goals/{id} | Edit a goal | [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| DELETE | /api/v1/goals/{id} | Delete a goal | [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| POST | /api/v1/goals/{id}/accept-plan | Accept an AI-proposed goal plan | [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

It does not describe any events, any endpoints the component exposes to other modules, or any other external systems or internal modules it depends on. Those interfaces are not documented here.

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

## Data and State

The goals module changes goal data through three write calls, `createGoal`, `updateGoal`, and `deleteGoal`, and reads it through `getGoal`. The components in the table below make these calls directly.

Sources: [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287) [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360)

| Operation | Entity | Call | Location |
|---|---|---|---|
| Read (initial load) | Goal | `getGoal` | [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) |
| Read (refresh) | Goal | `getGoal` | [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) |
| Read (initial load) | Goal | `getGoal` | [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) |
| Read (refresh) | Goal | `getGoal` | [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) |
| Update | Goal | `updateGoal` | [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) |
| Delete | Goal | `deleteGoal` | [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) |
| Create | Goal | `createGoal` | [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) |
| Update | Goal | `updateGoal` | [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277) |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371) [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360) [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287)

The goal detail view loads a goal with `getGoal`, reloads it with `getGoal` in a refresh step, and sends edits and deletions through `updateGoal` and `deleteGoal`. The proposal review view also loads and reloads a goal with `getGoal` when it reviews an AI-proposed plan. The goal form sends new goals to `createGoal` and changes to existing goals to `updateGoal`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360) [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371) [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287)

`CurrentGoalReview` renders the current server goal as a read-only view, including its revision, progress, milestones, and referenced entities. Its button calls the `onAccept` callback to adopt the goal's revision for the next write, so the revision carried into a later write is the one the user reviewed.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31) [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shared types live in `apps/web/src/modules/goals/types.ts`. This file declares the goal, milestone, task proposal, and paginated goal page shapes used for goal management and plan acceptance. It contains only type declarations and no runtime logic. `public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` from `./types`, so data and helper code can use these types without loading the React components.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116) [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal UI validates input in the goal form and in the AI proposal review before a request is sent. Goal titles are required and limited to 500 characters. Milestone titles are also limited to 500 characters, and a goal can hold at most 100 milestones. The form enforces the same 500-character limit on the new-milestone input.

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171)

Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55)

Sources: [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)

Sources: [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87)

Sources: [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

Sources: [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Progress must fall within the range 0 to 100.

Sources: [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

The proposal review checks the due dates of proposed tasks. A due value must end with `Z` or a numeric offset in the form `±HH:MM`.

| Rule | Target | Constraint | Layer | Source |
|---|---|---|---|---|
| Title required | `title` | required | UI | goal-form.tsx:171 and 401 |
| Title length | `title` | max 500 | UI | goal-form.tsx:171 |
| Milestone title length | `milestone.title` | max 500 | UI | goal-form.tsx:55 |
| New milestone length | `new.milestone` | max 500 | UI | goal-form.tsx:85 |
| Milestone count | `milestones` | max 100 | UI | goal-form.tsx:87 and 392 |
| Progress range | `progress` | range 0-100 | UI | goal-form.tsx:220-222 |
| Proposed task due dates | `proposal.tasks` | custom | UI | proposal-review.tsx:305-306 |
| Due timezone format | `item.due_at` | pattern `(Z\|[+-]\d{2}:\d{2})$` | UI | proposal-review.tsx:307 |

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171)

Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55)

Sources: [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)

Sources: [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87)

Sources: [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306)

Sources: [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

When a goal is reloaded, each refresh helper clears the current goal and any previous refresh error before it calls `getGoal`. The form's `refreshCurrentGoal` returns early when no goal is loaded. In the goal detail and proposal review views, a failed read is mapped by `ownerFailureKey` to either an owner-missing message or a read-failed message.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366)

Sources: [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)

Sources: [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

The `AcceptError` component shows an alert for a failed proposal acceptance. When the failure is a conflict, it shows a conflict message and a button that reloads the current goal. The reloaded goal shows its revision and a note that the proposal must be refreshed before it can be accepted.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

The `GoalReadStatus` component shows a loading status while a goal is fetching. If the query fails, it shows an alert with a retry button. The retry button is disabled while the query is fetching.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
