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

This component delivers the web UI for viewing, creating, editing, and deleting goals. It also covers reviewing and accepting AI-proposed plans, along with the goals API client and its types. Its public surface is collected in the barrel file, so other modules can import the goal components from one place.
Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

In the repository, the component sits in the web app under `apps/web/src/modules/goals`, one of the per-feature UI modules. Its barrel file `apps/web/src/modules/goals/index.ts` re-exports `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`.
Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

The component is the client side of the goals feature. It calls six HTTP endpoints under `/api/v1/goals`, which are defined in `apps/web/src/modules/goals/api.ts`. The backend goal routes and the server-side goal logic are outside this page.
Sources: [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)

## Responsibilities

- Lists goals for the owner through `GoalList`, which loads pages with `fetchGoals` or an explicit ID list with `fetchGoalsByIds`, and applies keyword filters.
  Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210) [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)

- Creates and edits goals through `GoalForm`, which handles scalar fields, a draft milestone editor, and save conflicts.
  Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435) [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93)

- Shows a goal's detail view through `useGoalDetailController`, which switches between a read view and an inline form and keeps the expected revision current.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

- Deletes goals with `deleteGoal` and updates milestones through `useGoalWriteMutations`. The delete dialog is hidden from admin viewers.
  Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75) [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577)

- Reviews AI-proposed goal plans in `ProposalReview` and accepts them through `usePlanAcceptance` only after the goal's current revision matches the proposal.
  Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

- Renders a goal's progress as a 10-cell text bar through `asciiProgressBar`, clamping the value to 0-100.
  Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:10-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L10-L14)

## Key Files and Symbols

The barrel file `apps/web/src/modules/goals/index.ts` is the entry point for the goals feature. It re-exports the module's public API and the `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` components, so other modules can import them from one place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

The stylesheet `apps/web/src/modules/goals/goal-skin.css` defines the terminal display skin for goal progress bars. It hides the graphic bar and shows an ASCII bar instead. It affects presentation only.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

The available context does not identify any function-level symbols for this component, so this section lists only the files above.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6) [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The goals API client in the web app calls six HTTP endpoints under `/api/v1/goals`. All six are defined in `apps/web/src/modules/goals/api.ts`.

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

| Client function | Method | Path | Source |
|---|---|---|---|
| `fetchGoals` | GET | `/api/v1/goals` | [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| `getGoal` | GET | `/api/v1/goals/{id}` | [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) |
| `createGoal` | POST | `/api/v1/goals` | [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| `updateGoal` | PATCH | `/api/v1/goals/{id}` | [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| `deleteGoal` | DELETE | `/api/v1/goals/{id}` | [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| `acceptPlan` | POST | `/api/v1/goals/{id}/accept-plan` | [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

The `acceptPlan` call is the client side of accepting an AI-proposed goal plan. It targets the `{id}` goal's `accept-plan` sub-resource.

Sources: [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The goals web module keeps no separate local store for goals. It reads the current goal from the server with `getGoal` and sends changes back through `createGoal`, `updateGoal`, and `deleteGoal`. The goal detail and proposal review screens re-read the goal after changes, so the server copy is the source of truth.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328); [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360); [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358); [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

The table below lists each data effect in the goals module, the entity and operation involved, and the API function used.

| Symbol | Operation | Entity | Via |
|---|---|---|---|
| `ProposalReview` | read | Goal | `getGoal` |
| `ProposalReview.refreshCurrentGoal` | read | Goal | `getGoal` |
| `useGoalDetailController` | read | Goal | `getGoal` |
| `refreshCurrentGoal` | read | Goal | `getGoal` |
| `useGoalWriteMutations` | update | Goal | `updateGoal` |
| `useGoalWriteMutations` | delete | Goal | `deleteGoal` |
| goal form (`goal-form.tsx`) | update | Goal | `updateGoal` |
| goal form (`goal-form.tsx`) | create | Goal | `createGoal` |

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289); [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307); [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328); [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360); [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277); [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287); [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358); [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

`CurrentGoalReview` renders a read-only view of the current server goal, including its revision, progress, milestones, and referenced entities. Its `onAccept` callback adopts the goal's revision so that the next write is made against that revision.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31); [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The types in `types.ts` cover goals, milestones, task proposals, and paginated goal pages. This file contains type declarations only. `public-api.ts` re-exports `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal` so that data code can import these types without loading the React component graph.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116); [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

`GoalFields` rejects a goal before it is saved when the title is empty or longer than 500 characters. It also limits `progress` to the range 0 to 100.
Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222)

`GoalForm` applies its own required check to the title field, so an empty title is rejected at the form level as well.
Sources: [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Milestone input has separate limits. `MilestoneEditor` caps each milestone `title` and the pending `new.milestone` text at 500 characters. It caps the `milestones` list at 100 entries and disables the add control when the pending text is blank or the list is full. `GoalForm.addMilestone` enforces the same 100-entry cap as a second guard.
Sources: [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

Before a proposal is accepted, `proposalDeadlinesAreValid` checks each `item.due_at` in `proposal.tasks`. The value must end in `Z` or in a `±HH:MM` offset. This is a custom check in the UI layer.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

When a proposal accept fails, `AcceptError` shows an alert. If the failure is a conflict, it shows the `proposal.conflict` message, offers a reload button that refreshes the current goal, and states that the proposal must be refreshed before it can be accepted. Other failures are mapped by `ownerFailureKey` to either the owner-missing message or the generic `proposal.acceptFailed` message.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

`GoalReadStatus` shows a status message while the goal loads. If the read fails, it shows an alert with the mapped message and a retry button, which is disabled while a fetch is in progress.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)

The `refreshCurrentGoal` function appears in three components. Each one clears the previous `refreshError`, fetches the goal, and on failure stores a translated message in `refreshError` instead of throwing. The goal form also returns early when there is no `goal`. That early return is a plain guard and does not report an error.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)
