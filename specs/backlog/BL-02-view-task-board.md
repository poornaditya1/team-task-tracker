# BL-02 — View shared task board

| Field | Value |
|---|---|
| **ID** | BL-02 |
| **Status** | done |
| **Priority** | P1 |
| **Feature folder** | [`../002-view-task-board/`](../002-view-task-board/) |

## Story

As a team member, I open the app and see a shared board of tasks with title,
assignee, priority, and status so everyone has one view of work.

## Scope

- Board HTML list
- Empty state when no tasks
- `GET /api/tasks`
- Link to task detail (read view)

## Out of scope

- Editing on detail page (BL-06)
- Filter UI (BL-07)

## Acceptance (summary)

- [x] Seeded tasks visible on `/`
- [x] Empty state when list is empty
- [x] List API covered by tests

## Spec Kit artifacts

Full set in `specs/002-view-task-board/`.
