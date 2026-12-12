# Web Goals Feature (apps/web/modules/goals)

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

The Web Goals Feature provides the web UI for strategic goals in the owner-scoped productivity app. Its screens list, create, edit, view, and delete goals. It also reviews AI-proposed goal plans and accepts them, and it includes client-side API wrappers for the backend calls these screens make. Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)

The feature lives in the web frontend under `apps/web/src/modules/goals`. Its barrel file, `apps/web/src/modules/goals/index.ts`, is the main entry point. It re-exports the public API and the components `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`, so other modules can import them from one place. Sources: [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)

Within the wider product, this module covers the goal half of the goal and task planning capability. Authentication, session handling, and account deletion are handled elsewhere, and task management is handled by a separate task module. For the wider system, see [Overview](overview) and [Architecture](architecture). Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210)

## Responsibilities

- Lists goals with keyword and status filters, using an infinite query that loads owner cursor pages or an explicit list of goal IDs. Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210); [apps/web/src/modules/goals/goal-list.tsx:56-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L56-L102); [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)

- Fetches single goals and batches of goals by ID, treating 404 responses as missing goals. Sources: [apps/web/src/modules/goals/api.ts:17-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L19); [apps/web/src/modules/goals/api.ts:22-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L22-L40)

- Creates, updates, and deletes goals through the `createGoal`, `updateGoal`, and `deleteGoal` wrappers. Each write sends the expected revision and CSRF headers. Sources: [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52); [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64); [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75)

- Provides the `GoalForm` create and edit form, with a `MilestoneEditor` for renaming, re-dating, removing, and adding non-task milestones, plus controls for scalar fields and manual progress. Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435); [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93); [apps/web/src/modules/goals/goal-form.tsx:157-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L157-L231)

- Shows goal details through `GoalDetail` and `useGoalDetailController`, which own the goal query, edit state, and revision tracking. Deletion goes through `DeleteGoalDialog`, and `useGoalWriteMutations` handles delete and milestone updates. Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402); [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316); [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152)

- Reviews AI-proposed goal plans in `ProposalReview`, re-reads the current goal revision before acceptance, and accepts the plan through `acceptPlan` after a confirmation dialog. Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436); [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

- Renders a goal's progress percentage as a 10-cell ASCII bar, clamping the value to 0-100 first. Sources: [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14)

## Key Files and Symbols

The barrel file `apps/web/src/modules/goals/index.ts` is the main entry point for this feature. It re-exports the module's public API and the components `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview`, so other modules can import them from one place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

The stylesheet `apps/web/src/modules/goals/goal-skin.css` defines CSS rules for the terminal display skin of goal progress bars. It hides the graphic bar and shows an ASCII bar instead. This file is presentation only and does not define any symbols.

Sources: [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The goals web module calls six backend HTTP endpoints through its client-side API wrappers in `api.ts`.

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

| Method | Path | Purpose in the wrapper |
|---|---|---|
| GET | /api/v1/goals | List goals |
| POST | /api/v1/goals | Create a goal |
| GET | /api/v1/goals/{id} | View one goal |
| PATCH | /api/v1/goals/{id} | Edit a goal |
| DELETE | /api/v1/goals/{id} | Delete a goal |
| POST | /api/v1/goals/{id}/accept-plan | Accept a goal plan |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13), [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44), [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18), [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56), [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69), [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Data and State

The goals module reads and changes Goal data through named API calls made from the web UI components.

Reads happen through `getGoal`. `goal-detail.tsx` calls it on initial load and again on refresh, and `proposal-review.tsx` does the same when it loads and refreshes a goal for review.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328); [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360); [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358); [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

Writes are split across three calls. `goal-form.tsx` calls `createGoal` to create a goal and `updateGoal` to edit one. `goal-detail.tsx` calls `updateGoal` and `deleteGoal` for changes made from the detail view.

| Operation | Entity | Via | Location |
|---|---|---|---|
| create | Goal | `createGoal` | `apps/web/src/modules/goals/goal-form.tsx:287-287` |
| update | Goal | `updateGoal` | `apps/web/src/modules/goals/goal-form.tsx:277-277` |
| update | Goal | `updateGoal` | `apps/web/src/modules/goals/goal-detail.tsx:307-307` |
| delete | Goal | `deleteGoal` | `apps/web/src/modules/goals/goal-detail.tsx:289-289` |

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287); [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277); [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307); [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289)

`CurrentGoalReview` renders a read-only view of the current server goal, including its revision, progress, milestones, and referenced entities. It does not change data itself. Its button calls the supplied `onAccept` callback, which adopts the goal's revision for the next write.

Sources: [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31); [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

The shape of this data is declared in `types.ts`, which holds only type declarations for goals, milestones, task proposals, and paginated goal pages, with no executable logic. `public-api.ts` re-exports the non-component types (`Goal`, `GoalStatus`, `Milestone`, `PlanProposal`), so data and helper code can use them without loading the React components.

Sources: [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116); [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Error Handling

The goal form in `goal-form.tsx` rejects an empty title in the UI layer. The title is required and limited to 500 characters. The same 500-character limit applies to milestone titles and to the input for a new milestone.

| Rule | Target | Constraint | Location |
|---|---|---|---|
| title-required | title | required (UI) | goal-form.tsx:171 |
| validation.title.required | title | required (UI) | goal-form.tsx:401 |
| title-max-length | title | max length 500 | goal-form.tsx:171 |
| milestone.title | milestone.title | max length 500 | goal-form.tsx:55 |
| new.milestone | new.milestone | max length 500 | goal-form.tsx:85 |
| milestones | milestones | max 100 | goal-form.tsx:87 |
| validation.milestones.max | milestones | max 100 | goal-form.tsx:392 |
| progress-range | progress | range 0-100 | goal-form.tsx:220-222 |
| proposal.tasks.due | proposal.tasks | custom check (UI) | proposal-review.tsx:305-306 |
| item.due_at.timezone | item.due_at | pattern `(Z\|[+-]\d{2}:\d{2})$` | proposal-review.tsx:307 |

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171), [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401), [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55), [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85), [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87), [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392), [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222), [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306), [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

Proposal review checks each proposed task's `due_at` value. It must end in `Z` or a `±HH:MM` offset. Proposed tasks also go through a custom UI check on their due dates before the proposal can be accepted.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306), [apps/web/src/modules/goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)

Each goal refresh function (`refreshCurrentGoal`) clears the current goal, resets the refresh error, and calls `getGoal`. If the call fails, it sets an error message using `ownerFailureKey` with the fallback keys `goal.ownerMissing` and `goal.readFailed`. The version in `goal-form.tsx` returns early when no goal is loaded. The version in `proposal-review.tsx` refreshes the goal ID from the accept request when one is present.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366), [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377), [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

The `AcceptError` component shows a `role="alert"` message when accepting a proposal fails. On a conflict, it shows the `proposal.conflict` message and a reload button for the current goal. The reloaded goal shows its title, revision, progress, and milestones, and states that the proposal must be refreshed. For other failures, it uses `ownerFailureKey` with the `proposal.acceptFailed` fallback.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

The `GoalReadStatus` component shows a loading status while a goal is being fetched. If the read fails, it shows a `role="alert"` message with a retry button. The button is disabled while the fetch is in progress.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
