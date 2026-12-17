# BL-03 — Create task (validated)

| Field | Value |
|---|---|
| **ID** | BL-03 |
| **Status** | done |
| **Priority** | P1 |
| **Feature folder** | [`../003-create-task/`](../003-create-task/) |

## Story

As a team member, I create a task with a required title, optional description,
assignee, priority, and status so new work appears on the board.

## Scope

- Create form on board
- `POST /api/tasks`
- Validation: non-blank title, predefined assignee, enums

## Out of scope

- Delete
- Rich field-level error UX polish (optional later)

## Acceptance (summary)

- [x] Valid create returns 201 and shows on board
- [x] Blank title rejected
- [x] Unknown assignee rejected

## Spec Kit artifacts

Full set in `specs/003-create-task/`.
