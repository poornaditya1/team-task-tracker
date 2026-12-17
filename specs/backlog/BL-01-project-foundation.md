# BL-01 — Project foundation

| Field | Value |
|---|---|
| **ID** | BL-01 |
| **Status** | done |
| **Priority** | P0 |
| **Feature folder** | [`../001-project-foundation/`](../001-project-foundation/) |

## Story

As a developer, I need a runnable local app shell with health check, dependency
file, and test harness so the team can build features on a stable base.

## Scope

- FastAPI app entrypoint
- Health endpoint
- Project layout (`app/`, `tests/`)
- Requirements + gitignore

## Out of scope

- Domain task features (later backlog items)
- Authentication

## Acceptance (summary)

- [x] App starts locally
- [x] `GET /api/health` returns OK
- [x] Automated health test passes

## Spec Kit artifacts

Full set in `specs/001-project-foundation/` (`spec.md`, `plan.md`, `tasks.md`, …).
