# Business Rules: External Source Content Collection

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-DAS-01 | Rejected with "CSRF_SIGNING_SECRET is required when WEB_CONCURRENCY or UVICORN_WORKERS &gt; 1" when no CSRF signing secret is set while the configured worker count is greater than 1 [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) | validation | — |  |
| BR-DAS-02 | Rejected with "CSRF_SIGNING_SECRET is required outside ENVIRONMENT=development\|test" when no CSRF signing secret is configured and the relaxed-secrets setting is not enabled [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73) | validation | — |  |
| BR-DAS-03 | Rejected with "must be a positive integer" when the worker count value read from the environment contains characters other than digits [api/main.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L67-L68) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-DAS-01 | `csrf_secret_missing_with_multiple_workers` [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) |
| BR-DAS-02 | `csrf_secret_missing_outside_dev` [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73) |
| BR-DAS-03 | `worker_count_not_integer` [api/main.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L67-L68) |
