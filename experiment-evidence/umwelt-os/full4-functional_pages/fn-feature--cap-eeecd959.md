# Workspace access and account lifecycle

## What It Is For

This feature covers how people join a shared workspace, how their sign-in accounts are linked and checked, and how accounts are scheduled for deletion. - Workspace owners can create, list, and revoke invitations that bring people into a shared workspace. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

```mermaid
flowchart LR
  u1["Revoke a workspace invitation"]
  a1("User with account write access")
  e1[("WorkspaceInvitation")]
  e2[("AuthSession , Owner")]
  u2["Preview account deletion impact"]
  a2("Signed-in user")
  u3["GET /api/v1/auth/account/deletion-statu…"]
  a3("Visitor")
  u4["GET /api/v1/auth/google/callback Linked…"]
  e3[("SESSION_COOKIE")]
  e4[("AuthSession , Owner , WorkspaceInvitati…")]
  e5[("GoogleIdentity")]
  u5["List workspace invitations"]
  u6["Invite a user to a workspace"]
  e6[("Owner")]
  u7["every thirty seconds Account Deletion R…"]
  a4("Timer")
  e7[("AccountDeletionOperation")]
  e8[("GithubOAuthGrant")]
  e9[("AISettingsRecord , GithubOAuthGrant , G…")]
  e10[("AuthSession , GoogleIdentity , Owner")]
  e11[("BrowserReadJob , Document , DocumentCle…")]
  e12[("RemoteHeavyGuard , TranslationSettingsR…")]
  e13[("TranslationAdmissionSlot , TranslationS…")]
  e14[("Workspace , WorkspaceInvitation , Works…")]
  e15[("WorkspaceInvitation , WorkspaceMembersh…")]
  u8["Accept account deletion request"]
  e16[("AuthSession")]
  a1 --> u1
  u1 -->|"U"| e1
  u1 -.->|"R"| e2
  a2 --> u2
  a3 --> u3
  a2 --> u4
  u4 -->|"D"| e3
  u4 -.->|"R"| e4
  u4 -->|"U"| e5
  a2 --> u5
  a1 --> u6
  u6 -.->|"R"| e6
  u6 -->|"C"| e1
  u6 -.->|"R"| e2
  a4 --> u7
  u7 -->|"U/D"| e7
  u7 -->|"U"| e8
  u7 -->|"R/U"| e6
  u7 -.->|"R"| e9
  u7 -->|"D"| e10
  u7 -.->|"R"| e11
  u7 -->|"U"| e12
  u7 -.->|"R"| e13
  u7 -->|"D"| e14
  u7 -->|"D"| e15
  a1 --> u8
  u8 -->|"C"| e7
  u8 -->|"D"| e16
  u8 -.->|"R"| e2
```

[workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Who Uses It

- Signed-in user
- Timer
- User with owner access
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-WOR-06 | Revoke a workspace invitation | The system updates WorkspaceInvitation. | DELETE /api/v1/workspaces/{workspace_id}/invitations/{invitation_id} | [Open](fn-uc--UC-WOR-06) [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| UC-WOR-07 | Preview account deletion impact | The system checks that the request does not break this rule: Browser download limit exceeded. | GET /api/v1/auth/account/deletion-preview | below [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-WOR-02 | GET /api/v1/auth/account/deletion-status Account Deletion Request |  | GET /api/v1/auth/account/deletion-status | below [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-WOR-03 | GET /api/v1/auth/google/callback Linked Google Account | The system creates/updates Linked Google Account. | GET /api/v1/auth/google/callback | [Open](fn-uc--UC-WOR-03) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-WOR-05 | List workspace invitations | The system recalculates size. | GET /api/v1/workspaces/{workspace_id}/invitations | below [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| UC-WOR-04 | Invite a user to a workspace | The system creates WorkspaceInvitation. | POST /api/v1/workspaces/{workspace_id}/invitations | [Open](fn-uc--UC-WOR-04) [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| UC-WOR-08 | every thirty seconds Account Deletion Request | The system deletes Account Deletion Request. | every thirty seconds | [Open](fn-uc--UC-WOR-08) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-WOR-01 | Accept account deletion request | The system creates Account Deletion Request. | User with account write access starts "Accept account deletion request" on Shell dialogs | [Open](fn-uc--UC-WOR-01) [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

### UC-WOR-07: Preview account deletion impact

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-WOR-07 | The system checks that the request does not break this rule: Browser download limit exceeded. | Signed-in user | GET /api/v1/auth/account/deletion-preview | inferred [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: Preview account deletion impact
  s1->>s1: checks
  s1->>s1: checks
  s1-->>a1: result
  break http exception
  s1-->>a1: http exception
  end
  break rejected
  s1-->>a1: Browser download limit exceeded
  end
```

[auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Preconditions

- Requires account. [auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62)

#### Main Flow

1. A signed-in user requests a preview of their account deletion. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
2. The system checks a condition that the request must meet. [workspaces/public.py:1085-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1085-L1086)
3. The system checks that the request does not break this rule: Browser download limit exceeded. [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when no workspace is found for the account [workspaces/public.py:1085-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1085-L1086) | http exception |  | [BR-WOR-80](fn-rules--cap-eeecd959) |
| E2 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-3698](fn-rules--cap-gen), [BR-WOR-07](fn-rules--cap-eeecd959), [BR-WOR-80](fn-rules--cap-eeecd959) [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)

#### Test Scenarios

- [Test Scenarios: Workspace access and account lifecycle](fn-tests--cap-eeecd959) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)



### UC-WOR-02: GET /api/v1/auth/account/deletion-status Account Deletion Request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-WOR-02 | The system checks that the request does not break this rule: invariant violated: token must not be None. | Visitor | GET /api/v1/auth/account/deletion-status | inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  a1->>s1: GET /api/v1/auth/account/deletion-statu…
  s1->>s1: checks operation
  s1->>s1: checks token
  s1-->>a1: result
  break http exception
  s1-->>a1: http exception
  end
  break rejected
  s1-->>a1: invariant violated token must not be No…
  end
```

[auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

#### Main Flow

1. Visitor calls GET /api/v1/auth/account/deletion-status. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks that the request does not break this rule: deletion_receipt_unavailable. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
3. The system checks that the request does not break this rule: invariant violated: token must not be None. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the deletion receipt operation is missing (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | http exception |  | [BR-WOR-49](fn-rules--cap-eeecd959) |
| E2 | Rejected with "invariant violated: token must not be None" when the deletion status lookup carries no receipt token [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | invariant violated: token must not be None |  | [BR-WOR-72](fn-rules--cap-eeecd959) |


#### Business Rules

[BR-WOR-07](fn-rules--cap-eeecd959), [BR-WOR-49](fn-rules--cap-eeecd959), [BR-WOR-72](fn-rules--cap-eeecd959) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)

#### Test Scenarios

- [Test Scenarios: Workspace access and account lifecycle](fn-tests--cap-eeecd959) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)



### UC-WOR-05: List workspace invitations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-WOR-05 | The system recalculates size. | Signed-in user | GET /api/v1/workspaces/{workspace_id}/invitations | inferred [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: List workspace invitations
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks scope
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Workspace not found
  end
  Note over s1: 1 more exceptions: see table
```

[workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)

#### Preconditions

- Requires account. [workspaces/routes.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L217-L217)

#### Main Flow

1. A signed-in user requests the list of invitations for a workspace. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)
2. The system validates the requested limit, which must be at most 100, at most 50, or at most 200. [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
3. The system checks that the actor ID is a positive integer and rejects the request with "A positive actor ID is required" otherwise. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system resolves the workspace for the user and rejects the request with "Workspace not found" when no visible workspace exists. [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
5. The system checks that the request does not break this rule: Workspace owner required. [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)
6. The system calculates the size of the invitation list. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Workspace not found" when the user has no visible membership in the workspace [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) | Workspace not found |  | [BR-GEN-3453](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3453](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4342](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142)

#### Test Scenarios

- [Test Scenarios: Workspace access and account lifecycle](fn-tests--cap-eeecd959) [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215)



## Screens

| Screen | Route |
|---|---|
| Shell dialogs  | — |
| Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115) | — |
| Login page [login/page.tsx:65-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L65-L67) | — |

### Login page

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Login page</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Sign in to your private workspace.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Email address</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Email address must be at most 320 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Password *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div><div style="font-size:11px;opacity:.7">Password must be at least 1 characters long</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Sign in as the owner account</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Sign in</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Sign in with email</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Continue with Google</span></div></div></div>

[login/page.tsx:65-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L65-L67) [login/page.tsx:154-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L154-L163)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Email address | text | BR-AUTH-04 | — |
| Password * | password | BR-AUTH-15 | — |
| Sign in as the owner account | button (primary) | — | [UC-AUTH-25](fn-uc--UC-AUTH-25) |
| Sign in | button | — | — |
| Retry | button | — | — |
| Sign in with email | button | — | — |
| Continue with Google | button | `googleOff \|\| googleLogin.isPending` | — |

### Invite accept

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Invite accept</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Join a workspace</div><div style="font-size:12px;opacity:.7">Use a real password of at least 12 characters. You will sign in with your email and this password.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Choose a password *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div><div style="font-size:11px;opacity:.7">Choose a password must be between 12 and 128 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Accept invitation</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Continue with Google</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span></div></div></div>

[invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115) [invite/invite-accept.tsx:294-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L294-L302)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Choose a password * | password | BR-OWN-13 | — |
| Confirm password | password | — | — |
| Accept invitation | button (primary) | `!accept.isPending` | [UC-OWN-15](fn-uc--UC-OWN-15) |
| Continue with Google | button | — | — |
| Cancel | button | — | — |

### Shell dialogs

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Shell dialogs</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Your session has expired</div><div style="font-size:12px;opacity:.7">Manage the Google account used to sign in to this workspace.</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Quick chat</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[app-shell/workspace-shell.tsx:132-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-shell.tsx#L132-L134) [app-shell/workspace-shell.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-shell.tsx#L224-L226)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Quick chat | button | — | — |
| Retry | button | — | — |

## Data

```mermaid
erDiagram
  e1["AccountDeletionOperation"] {
    UUID id
    str receipt_hash
    int account_id
    UUID workspace_id
    str status "state"
    str phase "state"
    dictstr cursor
    str error_code
  }
  e2["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e3["Document"] {
    UUID workspace_id
    UUID id
    UUID source_id
    str external_id
    str title
    str content_type
    str mime_type
    str extraction_status "state"
  }
  e4["GoogleIdentity"] {
    int owner_id
    str issuer
    str subject
    str email
  }
  e5["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e6["TranslationAdmissionSlot"] {
    int id
    UUID translation_id
    int fencing_token
    datetime expires_at
  }
  e2 }o--|| e5 : "owner"
  %% {
  e4 }o--|| e5 : "owner"
  %% {
```

[auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46) [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)

## Rules

The business rules of this feature are listed in [Business Rules: Workspace access and account lifecycle](fn-rules--cap-eeecd959): 81 validation, 25 state, 2 calculation, 2 integrity [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [settings/viz-router-card.tsx:254-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L254-L265).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-14 | Which business capability do the labels of cap-eeecd959 describe?  | open |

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
