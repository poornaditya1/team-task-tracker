# BL-05 — Retrieve & update task via API

| Field | Value |
|---|---|
| **ID** | BL-05 |
| **Status** | done |
| **Priority** | P1 |
| **Feature folder** | [`../005-task-retrieve-update-api/`](../005-task-retrieve-update-api/) |

## Story

As a client of the API (and later the edit UI), I can fetch one task and update
its fields/status, and filter the list with combined query params.

## Scope

- `GET /api/tasks/{id}`
- `PUT /api/tasks/{id}`
- List filters: status, assignee, priority (AND)

## Out of scope

- Edit UI form wiring (BL-06)
- Filter control polish (BL-07)

## Acceptance (summary)

- [x] Get/update work with validation
- [x] Combined filters work
- [x] API tests pass

## Spec Kit artifacts

Full set in `specs/005-task-retrieve-update-api/`.
