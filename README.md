# Team Task Tracker — Spec Kit Demo (Half-Built)

Half-built app for showing a team how Spec Kit works in Cursor: maintain a
backlog, keep full artifacts for completed items, and pull the next open item
through specify → plan → tasks → implement → converge.

## Backlog at a glance

Source of truth: [`specs/BACKLOG.md`](./specs/BACKLOG.md)

| | Count | Spec Kit artifacts |
|---|---|---|
| **Completed** | 5 (`BL-01` … `BL-05`) | Full folders: `spec.md`, `plan.md`, `tasks.md`, `data-model.md`, `contracts/`, `checklists/`, … |
| **Open** | 5 (`BL-06` … `BL-10`) | Listed in backlog only — create the feature folder with `/speckit-specify` |

```text
specs/
├── BACKLOG.md                          ← maintain all 10 items here
├── 001-project-foundation/             ← BL-01 done
├── 002-view-task-board/                ← BL-02 done
├── 003-create-task/                    ← BL-03 done
├── 004-seed-and-persist/               ← BL-04 done
└── 005-task-retrieve-update-api/       ← BL-05 done
# BL-06…BL-10: no folders yet (demo starting the next item)
```

**App today:** list/create/seed + get/update/filter **APIs** work. Edit UI,
filter UX polish, empty-state differentiation, search, and CSV export are still
open backlog items.

---

## Quick start

```bash
cd /Users/poornadityamishra/Documents/Work/speckit-workshop/team-task-tracker
source .venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

- UI: http://127.0.0.1:8000/
- API docs: http://127.0.0.1:8000/docs
- Tests: `pytest -q`

Open this folder as the Cursor workspace root so `/speckit-...` skills load.

> Spec Kit commands are typed in **Cursor Agent chat**, not the terminal.

---

## Spec Kit commands that update spec / backlog artifacts

Run **one command per turn**, then review the files with the team.

| Command | Updates | Use when |
|---|---|---|
| `/speckit-constitution` | `.specify/memory/constitution.md` | Project principles change |
| `/speckit-specify` | new/updated `specs/00N-.../spec.md` | Pull an open backlog item into a feature |
| `/speckit-clarify` | `spec.md` | Resolve ambiguity before planning |
| `/speckit-plan` | `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` | Technical design |
| `/speckit-checklist` | `checklists/*.md` | Requirements-quality review |
| `/speckit-tasks` | `tasks.md` | Work breakdown |
| `/speckit-analyze` | report (read-only; fix owning artifacts) | Consistency check |
| `/speckit-implement` | code + checkboxes in `tasks.md` | Execute open tasks |
| `/speckit-converge` | may append to `tasks.md` | Compare code vs artifacts |

Also manually update [`specs/BACKLOG.md`](./specs/BACKLOG.md) when an item moves
`open` → `done` (status + link to its `specs/00N-.../` folder).

### Demo: start the next open backlog item (BL-06)

```text
/speckit-specify
Start backlog item BL-06 from specs/BACKLOG.md.

Build Edit Task Details UI for Team Task Tracker.
Users must open a task and edit title, description, assignee, priority, and status.
Reuse existing PUT /api/tasks/{id} from BL-05.
No authentication, no delete, no new external services.

Write user stories, requirements, and acceptance criteria only (no tech stack).
```

Then, in order:

```text
/speckit-clarify
Focus on edit validation, status changes, and cancel/save UX. Ask before assuming. Update spec.md with answers.
```

```text
/speckit-plan
Plan BL-06 using FastAPI + Jinja (existing stack). Wire the disabled detail form to PUT /api/tasks/{id}. No new services.
```

```text
/speckit-checklist
Create a requirements-quality checklist for BL-06 edit UI behavior.
```

```text
/speckit-tasks
Generate tasks for BL-06 from the approved spec and plan. Keep tasks small and ordered.
```

```text
/speckit-analyze
Check BL-06 spec, plan, and tasks for gaps or conflicts with BL-05 API behavior.
```

```text
/speckit-implement
Implement unchecked BL-06 tasks only. Run pytest -q. Do not start BL-07+.
```

```text
/speckit-converge
Compare BL-06 implementation to its spec/plan/tasks. Append remaining tasks if needed.
```

Finally: mark `BL-06` as **done** in `specs/BACKLOG.md` and link the new folder.

### Demo: update an already-completed item’s artifacts

Example — refine BL-02 board requirements:

```text
/speckit-specify
Update specs/002-view-task-board/spec.md.
Add a requirement that the board list shows updated_at for each task.
Keep scope otherwise unchanged. Do not choose tech stack here.
```

```text
/speckit-plan
Update specs/002-view-task-board plan/data-model/contracts for board updated_at display.
```

```text
/speckit-tasks
Refresh specs/002-view-task-board/tasks.md. Keep completed tasks checked; add open tasks for updated_at UI.
```

---

## Suggested team walkthrough

1. Open `specs/BACKLOG.md` — 10 items, 5 done / 5 open.
2. Open any done folder (e.g. `003-create-task/`) — show `spec.md` → `plan.md` → `tasks.md`.
3. Run the app — show working create/list; open a task and show edit still blocked (BL-06).
4. Run `/speckit-specify` for BL-06 — watch a new feature folder appear.
5. Continue clarify → plan → tasks → implement → converge.
6. Update `BACKLOG.md` status.

**Teaching rule:** change intent with Spec Kit commands (and the backlog) before asking the agent to “just code.”

---

## Completed feature folders (each has full details)

| Backlog | Folder | What shipped in the half-built app |
|---|---|---|
| BL-01 | `specs/001-project-foundation/` | App shell, health, deps, tests harness |
| BL-02 | `specs/002-view-task-board/` | Board list UI + `GET /api/tasks` |
| BL-03 | `specs/003-create-task/` | Create form + `POST /api/tasks` validation |
| BL-04 | `specs/004-seed-and-persist/` | SQLite + seed-once sample data |
| BL-05 | `specs/005-task-retrieve-update-api/` | `GET/PUT` by id + API filters |

Each completed folder includes: `spec.md`, `plan.md`, `tasks.md`, `research.md`,
`data-model.md`, `quickstart.md`, `contracts/`, `checklists/`.

Facilitator guide: `../speckit-workshop-guide.md`  
Docs: https://github.github.com/spec-kit/quickstart
