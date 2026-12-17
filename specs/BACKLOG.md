# Backlog overview — Team Task Tracker

High-level view of all stories. **Details live one file per story** in
[`backlog/`](./backlog/). Spec Kit feature folders sit beside this file under
`specs/00N-.../`.

**Command guide:** [`SPECKIT-GUIDE.md`](./SPECKIT-GUIDE.md) — what each
`/speckit-*` command does and when to use it.

## Status summary

| Status | Count | Meaning |
|---|---|---|
| done | 5 | Full Spec Kit folder + shipped in the half-built app |
| in progress | 1 | Feature folder exists; artifacts ready; code not finished |
| open | 4 | Story MD only — start with `/speckit-specify` |

## All items

| ID | Story | Status | Story file | Feature folder |
|---|---|---|---|---|
| BL-01 | Project foundation | done | [backlog/BL-01-…](./backlog/BL-01-project-foundation.md) | [001-project-foundation](./001-project-foundation/) |
| BL-02 | View task board | done | [backlog/BL-02-…](./backlog/BL-02-view-task-board.md) | [002-view-task-board](./002-view-task-board/) |
| BL-03 | Create task | done | [backlog/BL-03-…](./backlog/BL-03-create-task.md) | [003-create-task](./003-create-task/) |
| BL-04 | Seed & persist | done | [backlog/BL-04-…](./backlog/BL-04-seed-and-persist.md) | [004-seed-and-persist](./004-seed-and-persist/) |
| BL-05 | Retrieve & update API | done | [backlog/BL-05-…](./backlog/BL-05-task-retrieve-update-api.md) | [005-task-retrieve-update-api](./005-task-retrieve-update-api/) |
| BL-06 | Edit task UI | **in progress** | [backlog/BL-06-…](./backlog/BL-06-edit-task-ui.md) | [006-edit-task-ui](./006-edit-task-ui/) |
| BL-07 | Filter board UI | open | [backlog/BL-07-…](./backlog/BL-07-filter-board-ui.md) | — |
| BL-08 | Distinct empty states | open | [backlog/BL-08-…](./backlog/BL-08-distinct-empty-states.md) | — |
| BL-09 | Search tasks | open | [backlog/BL-09-…](./backlog/BL-09-search-tasks.md) | — |
| BL-10 | Export CSV | open | [backlog/BL-10-…](./backlog/BL-10-export-csv.md) | — |

## Layout

```text
team-task-tracker/                      # repo root
├── app/  tests/  data/  .venv/         # app + local runtime (NOT under .specify)
├── .specify/                           # Spec Kit tooling only
└── specs/
    ├── BACKLOG.md                      ← this overview
    ├── SPECKIT-GUIDE.md                ← Spec Kit commands: what / when
    ├── backlog/                        ← one MD per story
    │   ├── README.md
    │   └── BL-01-….md … BL-10-….md
    ├── 001-project-foundation/         ← done (full Spec Kit set)
    ├── 002-view-task-board/            ← done
    ├── 003-create-task/                ← done
    ├── 004-seed-and-persist/           ← done
    ├── 005-task-retrieve-update-api/   ← done
    └── 006-edit-task-ui/               ← in progress (implement open)
```

## Demo focus

1. Show this overview, then open a story file under `backlog/`.
2. For a **done** item, open its `00N-.../` folder (`spec.md` → `plan.md` → `tasks.md`).
3. For **BL-06 in progress**, show artifacts exist but the UI form is still disabled — run `/speckit-implement`.
4. For an **open** item (BL-07+), run `/speckit-specify` pointing at its `backlog/BL-0N-….md` file.

### Continue BL-06 (ongoing)

```text
/speckit-implement
Implement unchecked tasks in specs/006-edit-task-ui/tasks.md.
Wire the detail form to PUT /api/tasks/{id}. Run pytest -q.
Do not start BL-07+.
```

### Start next open item (example BL-07)

```text
/speckit-specify
Start backlog item BL-07 from specs/backlog/BL-07-filter-board-ui.md.
Describe user needs and acceptance criteria only (no tech stack).
```

After a feature ships, set its story file status to `done`, link the folder here,
and keep this overview in sync.
