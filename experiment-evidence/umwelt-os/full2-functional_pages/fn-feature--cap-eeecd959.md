# Manage workspace invitations and owner account access

## What It Is For

Owners can create invitations, list the ones they have issued, and revoke them. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) Invitation email addresses must be between 3 and 320 characters long. [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) Listing invitations also recalculates a size figure for the list. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) Invitees accept an invitation to read a shared workspace and join it. Owners can sign in with a password or with Google sign-in. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) When an owner uses Google sign-in, the system creates or updates a Google sign-in identity linked to that account. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) Before confirming anything, they can preview what deleting the account would involve, so the effects are visible in advance. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) Accepting a deletion request creates a deletion request record. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) When a deletion status is checked, the system confirms that the request meets its rules, including that a required token is present. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) A recovery job runs every thirty seconds and deletes deletion request records as it processes them. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

## Who Uses It

- External client
- owner_admin_viewer_role
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-WOR-06 | [Revoke workspace invitation](fn-uc--UC-WOR-06) | command | External client [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| UC-WOR-07 | Preview account deletion | command | External client [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-WOR-02 | GET /api/v1/auth/account/deletion-status Account Deletion Request | command | External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-WOR-03 | [GET /api/v1/auth/google/callback Google Sign-In Identity](fn-uc--UC-WOR-03) | command | External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-WOR-05 | List workspace invitations | command | External client [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| UC-WOR-04 | [POST /api/v1/workspaces/{workspace_id}/invitations WorkspaceInvitation](fn-uc--UC-WOR-04) | command | External client [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| UC-WOR-08 | [every thirty seconds Account Deletion Request](fn-uc--UC-WOR-08) | command | Timer [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-WOR-01 | [Accept account deletion request](fn-uc--UC-WOR-01) | command | require account write [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

### UC-WOR-07: Preview account deletion

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-WOR-07 [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Goal: Let an external client see what deleting an account would involve before any deletion is confirmed. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Actors: External client [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Trigger: GET /api/v1/auth/account/deletion-preview [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Confidence: inferred [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Preconditions

- Requires account. [auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62)

#### Main Flow

1. The external client requests a preview of the account deletion. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Business Rules

- BR-WOR-07: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)

#### Test Scenarios

- [Test Scenarios: Manage workspace invitations and owner account access](fn-tests--cap-eeecd959) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)


> Coverage: the analysed code path for this use case is incomplete.


### UC-WOR-02: GET /api/v1/auth/account/deletion-status Account Deletion Request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-WOR-02 [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Goal: The system checks that the request does not break this rule: invariant violated: token must not be None. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Actors: External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Trigger: GET /api/v1/auth/account/deletion-status [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Confidence: inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

#### Main Flow

1. External client calls GET /api/v1/auth/account/deletion-status. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks that the request does not break this rule: deletion_receipt_unavailable. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
3. The system checks that the receipt token is present. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (http exception). [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- If the condition is not met, the system shows "invariant violated: token must not be None". [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Business Rules

- BR-WOR-07: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)
- BR-WOR-43: The condition of this rule could not be worded in business terms. (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- BR-WOR-65: Rejected with "invariant violated: token must not be None" when the token is missing and the state is None [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Test Scenarios

- [Test Scenarios: Manage workspace invitations and owner account access](fn-tests--cap-eeecd959) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)



### UC-WOR-05: List workspace invitations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-WOR-05 [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Goal: The system recalculates size. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Actors: External client [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Trigger: GET /api/v1/workspaces/{workspace_id}/invitations [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
- Confidence: inferred [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)

#### Preconditions

- Requires account. [workspaces/routes.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L217-L217)

#### Main Flow

1. An external client requests the list of invitations for a given workspace. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
2. The request is validated so that the limit is at most 100, at most 50, or at most 200, depending on the rule applied. [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
3. The system checks that the actor ID is a positive value. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the workspace exists and is visible to the requester, returning "Workspace not found" otherwise. [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
5. The system checks that the request does not break this rule: Workspace owner required. [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)
6. The system calculates the size of the invitation list. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387)

#### Alternative and Exception Flows

- The request fails with "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request fails with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The request fails with "Workspace not found" when the workspace does not exist or is not visible to the requester. [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2838: Rejected with "Workspace not found" when the access scope is missing [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) [workspaces/public.py:865-866](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L865-L866)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-3618: The condition of this rule could not be worded in business terms. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387) [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)

#### Test Scenarios

- [Test Scenarios: Manage workspace invitations and owner account access](fn-tests--cap-eeecd959) [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)



## Screens

| Screen | Route |
|---|---|
| Shell dialogs  | — |
| Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115) | — |
| Login page [login/page.tsx:65-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L65-L67) | — |

## Data

- AISettingsRecord 
- Account Deletion Request [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)
- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- BrowserReadJob 
- Document [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)
- DocumentCleanupOperation 
- GithubOAuthGrant 
- Google Sign-In Identity [auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- RemoteHeavyGuard 
- SESSION_COOKIE 
- Translation Admission Slot [translations/models.py:186-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L186-L202)
- TranslationSettingsRecord 
- Workspace 
- WorkspaceInvitation 
- WorkspaceMembership 
- WorkspaceShare 
- table 
- table_name 

## Rules

The business rules of this feature are listed in [Business Rules: Manage workspace invitations and owner account access](fn-rules--cap-eeecd959) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [settings/viz-router-card.tsx:254-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L254-L265).

## Traceability

| Use case | Code |
|---|---|
| UC-WOR-06 | `invitation_revoke` [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| UC-WOR-07 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-WOR-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-WOR-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-WOR-05 | `invitation_list` [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| UC-WOR-04 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| UC-WOR-08 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-WOR-01 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
