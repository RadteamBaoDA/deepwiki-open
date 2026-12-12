# Business Rules: Owner authentication and account management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | The condition of this rule could not be worded in business terms. [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) | validation | domain |  |
| BR-OWN-02 | Google sign-in is unavailable when it is not configured in the settings, and attempts are rejected with the message "Google sign-in is not configured". [core/auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | validation | — |  |
| BR-OWN-03 | The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | validation | — |  |
| BR-OWN-04 | The condition of this rule could not be worded in business terms. [core/auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) | validation | — |  |
| BR-OWN-05 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | validation | — |  |
| BR-OWN-06 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | validation | — |  |
| BR-OWN-07 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:437-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L440) | validation | — |  |
| BR-OWN-08 | The condition of this rule could not be worded in business terms. [core/auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) | validation | — |  |
| BR-OWN-09 | The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [core/auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | validation | — |  |
| BR-OWN-10 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-11 | The condition of this rule could not be worded in business terms. [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-12 | The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | validation | — |  |
| BR-OWN-13 | Reject the request with "Authentication required" when the session has been idle for longer than the allowed idle period. [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | validation | — |  |
| BR-OWN-14 | The condition of this rule could not be worded in business terms. [core/auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) | validation | — |  |
| BR-OWN-15 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | validation | — |  |
| BR-OWN-16 | If the session is missing or has expired, the system returns the message 'Authentication required.' [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | validation | — |  |
| BR-OWN-17 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | validation | — |  |
| BR-OWN-18 | Account Owner can change from disabled to active. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) | state | — |  |
| BR-OWN-19 | The condition of this rule could not be worded in business terms. [core/auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30) | integrity | db |  |
| BR-OWN-20 | The condition of this rule could not be worded in business terms. [core/auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48) | integrity | db |  |
| BR-OWN-21 | id must be at least 1. [core/auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `validation:account_email:syntax` Condition: `account email email` [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) |
| BR-OWN-02 | `google_start:configured` [core/auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| BR-OWN-03 | `account_session.account_inactive` Condition: `account is None` [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| BR-OWN-04 | `guard:get_active_account:legacy-or-flag` Condition: `account_id != 1 and not multi_workspace_enabled` [core/auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| BR-OWN-05 | `guard:reauth-age-window` Condition: `age is None or age < timedelta(0) or age > timedelta(minutes=5)` [core/auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| BR-OWN-06 | `auth_session_missing_foreign_or_expired` Condition: `auth_session is None or auth_session.owner_id != owner_id or auth_session.expires_at <= datetime.now(UTC)` [core/auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| BR-OWN-07 | `guard:owner-lock-busy-sqlstate` Condition: `getattr(cause, "sqlstate", None) == "55P03"` [core/auth/routes.py:437-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L440) |
| BR-OWN-08 | `guard:normalize_account_email:identifier-invalid` Condition: `len(normalized) > 320 or normalized.count("@") != 1 or any(char.isspace() for char in normalized)` [core/auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| BR-OWN-09 | `authorize_owner_write.csrf_invalid`, `require_account_write.csrf_invalid` Condition: `not _valid_csrf(...) or not compare_digest(auth_session.csrf_hash, _hash(csrf_token or ""))` [core/auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [core/auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| BR-OWN-10 | `create_owner:configured_token` Condition: `not configured_token` [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-11 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` Condition: `not password_hash` [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-12 | `account_session.token_missing` Condition: `not token` [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| BR-OWN-13 | `account_session.idle_timeout` [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| BR-OWN-14 | `guard:get_active_account:incomplete-owner` Condition: `owner is None or owner.account_state != "active" or not owner.password_hash or owner.default_workspace_id is None` [core/auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) |
| BR-OWN-15 | `owner_not_found` Condition: `owner is None` [core/auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| BR-OWN-16 | `account_session.row_missing_or_expired` [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| BR-OWN-17 | `google_start:state_stored` Condition: `stored` [core/auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| BR-OWN-18 | `Owner.account_state` [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
| BR-OWN-19 | `owner.account_state:in_check` Condition: `accountstate custom` [core/auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30) |
| BR-OWN-20 | `owner.email:unique` Condition: `email unique` [core/auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48) |
| BR-OWN-21 | `owner.id:min` [core/auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29) |
