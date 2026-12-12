# Business Rules: Data Ingestion and Dashboard Gadgets

## Rules

| Class | Rules |
|---|---|
| validation | 3 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-DAS-01 | Rejected with "CSRF_SIGNING_SECRET is required when WEB_CONCURRENCY or UVICORN_WORKERS &gt; 1" when the CSRF signing secret is not set and the worker count is greater than 1 [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) | validation | — |  |
| BR-DAS-02 | Rejected with "CSRF_SIGNING_SECRET is required outside ENVIRONMENT=development\|test" when the CSRF signing secret is not set and relaxed secret mode is not enabled [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73) | validation | — |  |
| BR-DAS-03 | Rejected with "must be a positive integer" when the web concurrency or uvicorn worker count setting is not made only of digits [api/main.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L67-L68) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-DAS-01 | `csrf_secret_missing_with_multiple_workers` [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) |
| BR-DAS-02 | `csrf_secret_missing_outside_dev` [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73) |
| BR-DAS-03 | `worker_count_not_integer` [api/main.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L67-L68) |
