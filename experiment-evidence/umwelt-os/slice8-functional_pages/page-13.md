# Docker Compose Deployment

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [docker-compose.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.yml)
- [docker-compose.base.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.base.yml)
- [docker-compose.proxy.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.proxy.yml)
- [docker-compose.pgbouncer.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.pgbouncer.yml)
- [docker-compose.limits.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.limits.yml)
- [docker-compose.connectors.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.connectors.yml)
- [docker-compose.browser.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.browser.yml)
- [tests/unit/core/test_compose_worker_contract.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_compose_worker_contract.py)
</details>

# Docker Compose Deployment

This page covers how Umwelt-OS is deployed with Docker Compose. The project defines its deployment as a base Compose file plus optional overlay files for proxy, PgBouncer, resource limits, connectors, and browser services. Only one Compose-related source file (`scripts/dev_workspace.py`) was included in the supplied context with actual code, so this page is limited to what that file shows. The contents of the Compose YAML files were not provided, so their services, images, networks, and environment settings are not documented here.

## Compose File Layout

The repository's deployment is split into the following Compose files, as listed in the source set:

| File | Role (inferred from file name only) |
|---|---|
| `docker-compose.yml` | Primary entry point |
| `docker-compose.base.yml` | Shared base services |
| `docker-compose.proxy.yml` | Reverse proxy overlay |
| `docker-compose.pgbouncer.yml` | Connection pooling overlay for PostgreSQL |
| `docker-compose.limits.yml` | Resource limit overlay |
| `docker-compose.connectors.yml` | Connector services overlay |
| `docker-compose.browser.yml` | Browser service overlay |

The roles above are inferred from file names. Their actual service definitions were not supplied, so no service-level details can be confirmed.

## Compose Project Ownership Guard

`scripts/dev_workspace.py` contains a reset path that refuses to act on containers or volumes not owned by the registered Compose workspace. Before reset, it checks each container's Compose labels and working directory against the expected project and configuration files.

```python
if (
    labels.get("com.docker.compose.project") != project
    or working_dir.casefold() != str(REPOSITORY).casefold()
    or config_files != expected_configs
):
    raise RuntimeError(
        "container ownership does not match the registered Compose workspace; refusing reset"
    )
```

Sources: [scripts/dev_workspace.py:348-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/dev_workspace.py#L348-L353)

## Named Volume Discovery

The same script lists Docker volumes filtered by the Compose project label and compares them against an expected set of named volumes. Any inspection failure aborts the reset.

```mermaid
flowchart TD
    A[Read container labels] --> B{Project and workdir match?}
    B -- No --> X[Refuse reset]
    B -- Yes --> C[List volumes by project label]
    C -- Error --> X
    C -- OK --> D[Compare to expected volumes]
    D --> E[Proceed with reset]
```

The expected volume set begins with the following names. The list is truncated in the supplied context:

| Volume name | Purpose |
|---|---|
| `app-data` | Application data volume |
| `postgres-data` | PostgreSQL data volume |

Sources: [scripts/dev_workspace.py:348-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/dev_workspace.py#L348-L375)

## Error Handling Behavior

- A non-matching container ownership check raises `RuntimeError` and refuses the reset.
- `docker volume ls` runs with `check=True`. Both `OSError` and `CalledProcessError` are converted into a `RuntimeError` with the message "could not inspect named workspace volumes; refusing reset".

Sources: [scripts/dev_workspace.py:348-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/dev_workspace.py#L348-L375)

## Missing Information

The following are not present in the supplied context and are therefore not documented:

- Service definitions, images, ports, and environment variables in any `docker-compose*.yml` file
- Overlay merge order and activation commands
- Contents of `tests/unit/core/test_compose_worker_contract.py`, which is listed as a source but whose code was not provided

## Summary

Umwelt-OS's Compose deployment is organized as a base file with optional overlays for proxy, PgBouncer, limits, connectors, and browser services. The only implementation detail confirmed by the supplied code is the safety guard in `scripts/dev_workspace.py`, which restricts reset operations to containers and named volumes labeled with the registered Compose project. Full deployment behavior requires the YAML files and the compose contract test, which should be added to the context to complete this page.