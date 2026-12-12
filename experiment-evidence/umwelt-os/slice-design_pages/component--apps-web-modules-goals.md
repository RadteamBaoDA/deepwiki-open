# Web Goals Module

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

# Web Goals Module

## Purpose and Scope

The Web Goals Module is the goals feature of the web app. It covers the goal list, goal detail, goal create and edit forms, AI plan proposal review, client API wrappers, and shared types for strategic goal management and plan acceptance. The module's barrel file re-exports its public API so other modules can import from one place. Its non-component types are exposed through a separate public entry point, so data code can use them without loading the React component graph.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6) [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3) [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116)

## Responsibilities

- Lists goals with keyword filters, owner cursor pages, or an explicit list of IDs (`GoalList`).
- Shows a goal's detail, with an inline edit form or read view and a delete dialog (`GoalDetail`, `useGoalDetailController`).
- Creates and edits goals, including a draft milestone editor (`GoalForm`, `MilestoneEditor`).
- Reviews AI-generated plan proposals and accepts them after a confirmation step (`ProposalReview`, `usePlanAcceptance`).
- Wraps the `/api/v1/goals` endpoints for the browser client (`fetchGoals`, `getGoal`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan`).
- Renders goal progress as a 10-cell ASCII bar for the terminal skin (`asciiProgressBar`).

Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210) [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402) [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435) [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436) [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14) [apps/web/src/modules/goals/goal-progress-bar.ts:10-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L10-L14)

## Key Files and Symbols

| File | Key symbols | Role |
|---|---|---|
| `apps/web/src/modules/goals/api.ts` | `fetchGoals`, `fetchGoalsByIds`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan` | Client API wrappers |
| `apps/web/src/modules/goals/goal-list.tsx` | `GoalList`, `GoalCard`, `GoalPager` | Goal list with infinite query |
| `apps/web/src/modules/goals/goal-detail.tsx` | `useGoalDetailController`, `useGoalWriteMutations`, `GoalDetail`, `DeleteGoalDialog` | Detail view, revision handling, delete and milestone writes |
| `apps/web/src/modules/goals/goal-form.tsx` | `GoalForm`, `GoalFields`, `MilestoneEditor`, `GoalSaveError`, `draftMilestone` | Create and edit form |
| `apps/web/src/modules/goals/proposal-review.tsx` | `ProposalReview`, `usePlanAcceptance`, `ConfirmAcceptDialog`, `AcceptPlanButton`, `AcceptError` | Plan proposal review and acceptance |
| `apps/web/src/modules/goals/goal-current-review.tsx` | `CurrentGoalReview` | Read-only review of the current server goal |
| `apps/web/src/modules/goals/types.ts` | Goal, milestone, task proposal, and page types | Shared type declarations |

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87) [apps/web/src/modules/goals/goal-list.tsx:1-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L1-L243) [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [apps/web/src/modules/goals/goal-form.tsx:1-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L1-L435) [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436) [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31) [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116)

## Interfaces and Dependencies

The module consumes six HTTP endpoints. All of them go through `apiRequest`. Mutating calls add CSRF headers through `csrfHeaders`.

| Method and path | Wrapper | Location |
|---|---|---|
| GET `/api/v1/goals` | `fetchGoals` | `api.ts:13` |
| GET `/api/v1/goals/{id}` | `getGoal` | `api.ts:18` |
| POST `/api/v1/goals` | `createGoal` | `api.ts:44` |
| PATCH `/api/v1/goals/{id}` | `updateGoal` | `api.ts:56` |
| DELETE `/api/v1/goals/{id}` | `deleteGoal` | `api.ts:69` |
| POST `/api/v1/goals/{id}/accept-plan` | `acceptPlan` | `api.ts:79` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

The diagram below shows how the components reach the server through the wrappers.

```mermaid
graph TD
  A["GoalList, GoalDetail, GoalForm"] --> B["api.ts wrappers"]
  C["ProposalReview"] --> B
  B --> D["apiRequest /api/v1/goals"]
```

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87) [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436) [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

The module also reads and writes the `tasks` and `task` query caches. After a plan is accepted or a goal is deleted, it invalidates the `goals`, `tasks`, and `task` keys, because accepting a plan creates tasks.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279) [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

## Data and State

Goal data lives in the React Query cache under the key `['goal', id]`. The detail controller seeds this key with the goal it receives and marks it as not fetched yet. Local component state holds the edit flag, the delete-confirmation flag, the pending delete intent, and the revision the next write will send.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L402)

Each write sends the revision it was based on. `updateGoal` sends `expected_revision` in the body, and `deleteGoal` sends it as a query parameter. The expected revision only advances when the current server state is verified. It does not advance while a conflict is pending or while a delete is being confirmed. A reviewed snapshot is applied only when the user explicitly accepts it.

Sources: [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64) [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75) [apps/web/src/modules/goals/goal-detail.tsx:355-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L375)

After a successful save, the form and detail view write the saved goal into the cache and store its new revision. Successful deletes remove the goal's cache entry. A successful plan acceptance stores the returned goal and shows an acceptance receipt.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/goal-detail.tsx:545-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L545-L549) [apps/web/src/modules/goals/proposal-review.tsx:81-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L81-L96) [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279)

The `fetchGoalsByIds` helper de-duplicates IDs, caps the list at 100, and fetches in batches of 4. An HTTP 404 becomes a `missing` result instead of an error. New draft milestones get a UUIDv7 ID, and their `task_id` is `null`.

Sources: [apps/web/src/modules/goals/api.ts:22-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L22-L40) [apps/web/src/modules/goals/goal-form.tsx:327-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L327-L329)

## Error Handling

Client-side validation in the form:

| Rule | Target | Limit |
|---|---|---|
| Required title (UI) | `title` | Non-empty after trimming |
| Title length | `title` | 500 characters |
| Milestone title length | `milestone.title`, `new.milestone` | 500 characters |
| Milestone count | `milestones` | 100 |
| Progress range | `progress` | 0 to 100, when manual progress is enabled |

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) [apps/web/src/modules/goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) [apps/web/src/modules/goals/goal-form.tsx:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L401-L401)

Validation for plan proposals:

- A proposal task may not set both `due_date` and `due_at`.
- `due_at` must end in `Z` or a `±HH:MM` offset.
- If either check fails, an alert is shown and the accept button stays disabled.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L304-L309) [apps/web/src/modules/goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) [apps/web/src/modules/goals/proposal-review.tsx:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L328-L335)

Guards on acceptance:

- The accept button is disabled, and labeled as stale, when the proposal's `expected_revision` differs from the current goal's revision.
- The confirm button runs only if the confirmation matches the goal ID, the owner is verified, and the revision matches.
- A 409 response shows a conflict message and a button to reload the current goal. The reloaded snapshot must be applied explicitly before another write.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L147-L154) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144) [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319)

Guards on writes and deletes:

- The form submits only when the title is non-empty, saving is allowed, and no save is pending.
- The form and detail view both treat a 409 response as a conflict and offer a reload of the current goal.
- Closing the delete dialog is blocked while a write is pending, and a failed delete closes the dialog and clears the intent.
- Adding a milestone is blocked once the list reaches 100 entries.

Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435) [apps/web/src/modules/goals/goal-form.tsx:96-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L96-L114) [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/goal-detail.tsx:567-571](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L567-L571) [apps/web/src/modules/goals/goal-form.tsx:390-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L390-L395)