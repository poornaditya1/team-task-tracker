# Product Backlog — Team Task Tracker

Maintained backlog for the Spec Kit workshop demo. Each backlog item becomes a
Spec Kit feature folder when work starts (`/speckit-specify` → plan → tasks →
implement → converge).

**Convention**

| Status | Meaning | Spec Kit artifacts |
|---|---|---|
| `done` | Delivered in the half-built app | Full folder under `specs/00N-.../` |
| `open` | Not started / not specified yet | Listed here only until specified |

---

## Backlog (10 items)

| ID | Item | Status | Spec folder | Priority |
|---|---|---|---|---|
| BL-01 | Project foundation (app shell, deps, health) | **done** | [`001-project-foundation`](./001-project-foundation/) | P0 |
| BL-02 | View shared task board | **done** | [`002-view-task-board`](./002-view-task-board/) | P1 |
| BL-03 | Create task (validated) | **done** | [`003-create-task`](./003-create-task/) | P1 |
| BL-04 | First-run seed data & persistence | **done** | [`004-seed-and-persist`](./004-seed-and-persist/) | P1 |
| BL-05 | Retrieve & update task via API | **done** | [`005-task-retrieve-update-api`](./005-task-retrieve-update-api/) | P1 |
| BL-06 | Edit task details in the UI | **open** | — (start with `/speckit-specify`) | P2 |
| BL-07 | Filter board by status, assignee, priority (UI) | **open** | — | P2 |
| BL-08 | Distinct empty states for board vs filters | **open** | — | P2 |
| BL-09 | Search tasks by title/description | **open** | — | P3 |
| BL-10 | Export tasks to CSV | **open** | — | P3 |

### Summary

- **Completed:** 5 / 10 (`BL-01` … `BL-05`)
- **Open:** 5 / 10 (`BL-06` … `BL-10`)
- **Active demo focus:** pick an open item (usually `BL-06`) and run Spec Kit commands to create its feature folder.

---

## Open item briefs (for `/speckit-specify`)

### BL-06 — Edit task details in the UI
Users open a task and edit title, description, assignee, priority, and status
through a working form. API update already exists (`BL-05`); this item is the UI.

### BL-07 — Filter board UI
Expose status / assignee / priority filters on the board with clear controls and
a clear-filters action. API query params already partially support this.

### BL-08 — Distinct empty states
When the board has no tasks vs when filters match nothing, show different copy
and actions (e.g. “create first task” vs “clear filters”).

### BL-09 — Search tasks
Add a text search over title and description, combinable with existing filters.

### BL-10 — Export CSV
Allow downloading the current (optionally filtered) task list as CSV. No cloud
integrations; local download only.

---

## How to pull the next backlog item into Spec Kit

In Cursor Agent chat (one command per turn):

```text
/speckit-specify
Start backlog item BL-06 from specs/BACKLOG.md.

Build Edit Task Details UI for Team Task Tracker.
Users must open a task and edit title, description, assignee, priority, and status.
Reuse the existing PUT /api/tasks/{id} behavior from BL-05.
No authentication, no delete, no new external services.

Write user stories, requirements, and acceptance criteria only (no tech stack).
```

Then continue: `/speckit-clarify` → `/speckit-plan` → `/speckit-checklist` →
`/speckit-tasks` → `/speckit-analyze` → `/speckit-implement` → `/speckit-converge`.

After the feature folder exists, update this backlog table: set Status to `done`
and link the new `specs/00N-.../` folder.
