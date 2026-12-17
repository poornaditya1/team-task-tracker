# Team Task Tracker — Spec Kit Demo (Half-Built)

Half-built app for showing how Spec Kit works: backlog stories, full artifacts
for completed work, and one **in-progress** feature ready for `/speckit-implement`.

## Backlog layout

| File / folder | Role |
|---|---|
| [`specs/BACKLOG.md`](./specs/BACKLOG.md) | **Overview** of all 10 items |
| [`specs/backlog/`](./specs/backlog/) | **One MD per story** (BL-01 … BL-10) |
| [`specs/SPECKIT-GUIDE.md`](./specs/SPECKIT-GUIDE.md) | **What each Spec Kit command does / when to use it** |
| `specs/001-…` … `005-…` | **Done** — full Spec Kit artifact folders |
| `specs/006-edit-task-ui/` | **In progress** — spec/plan/tasks ready; code open |

| Status | Count | Items |
|---|---|---|
| done | 5 | BL-01 … BL-05 |
| in progress | 1 | BL-06 Edit task UI |
| open | 4 | BL-07 … BL-10 |

### Full repo layout (what lives where)

```text
team-task-tracker/                 # REPO ROOT
├── app/                           # FastAPI application  ← NOT under .specify
├── tests/                         # pytest suite
├── data/                          # SQLite DB (gitignored)
├── .venv/                         # Python venv (gitignored)
├── requirements.txt
├── pytest.ini
├── README.md
├── AGENTS.md
├── SPEC_KIT_GUIDE.md
│
├── specs/                         # backlog + feature specs
│   ├── BACKLOG.md
│   ├── SPECKIT-GUIDE.md
│   ├── backlog/                   # one MD per story
│   ├── 001-… through 005-…        # done features
│   └── 006-edit-task-ui/          # in progress
│
├── .specify/                      # Spec Kit tooling ONLY
│   ├── memory/constitution.md
│   ├── templates/
│   └── scripts/
│
└── .cursor/skills/                # /speckit-* skills for Cursor
```

| Path | Role | In git? |
|---|---|---|
| `app/`, `tests/`, `specs/` | Source + specs | yes |
| `.specify/` | Spec Kit scaffolding (not the app) | yes (except local `feature.json`) |
| `data/`, `.venv/`, `__pycache__/` | Local runtime | **no** (gitignored) |

**App today:** list/create/seed + get/update/filter APIs work. Detail edit form
is still disabled (BL-06 implement demo).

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

> Spec Kit commands are typed in **Cursor Agent chat**, not the terminal.

---

## Spec Kit commands that update specs / backlog

Full guide: [`specs/SPECKIT-GUIDE.md`](./specs/SPECKIT-GUIDE.md)

| Command | Updates | Use when |
|---|---|---|
| `/speckit-constitution` | `.specify/memory/constitution.md` | Principles change |
| `/speckit-specify` | `specs/00N-.../spec.md` (+ may create folder) | Start/update a feature from a backlog story |
| `/speckit-clarify` | `spec.md` | Resolve ambiguity |
| `/speckit-plan` | `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` | Technical design |
| `/speckit-checklist` | `checklists/*.md` | Requirements quality review |
| `/speckit-tasks` | `tasks.md` | Work breakdown |
| `/speckit-analyze` | report (read-only) | Consistency check |
| `/speckit-implement` | code + `tasks.md` checkboxes | Execute open tasks |
| `/speckit-converge` | may append to `tasks.md` | Close gaps |

Also keep [`specs/BACKLOG.md`](./specs/BACKLOG.md) and the matching
`specs/backlog/BL-0N-….md` status fields in sync (`open` → `in progress` → `done`).

### Demo A — continue ongoing BL-06

```text
/speckit-implement
Implement unchecked tasks in specs/006-edit-task-ui/tasks.md.
Wire the detail form to PUT /api/tasks/{id}. Run pytest -q.
Do not start BL-07+.
```

```text
/speckit-converge
Compare specs/006-edit-task-ui implementation to its spec/plan/tasks.
Append remaining tasks if needed.
```

Then mark BL-06 **done** in `specs/backlog/BL-06-edit-task-ui.md` and `specs/BACKLOG.md`.

### Demo B — start next open item (BL-07)

```text
/speckit-specify
Start backlog item BL-07 from specs/backlog/BL-07-filter-board-ui.md.
Describe user needs and acceptance criteria only (no tech stack).
```

Then: `/speckit-clarify` → `/speckit-plan` → `/speckit-checklist` →
`/speckit-tasks` → `/speckit-analyze` → `/speckit-implement` → `/speckit-converge`.

### Demo C — update a completed feature’s specs

```text
/speckit-specify
Update specs/002-view-task-board/spec.md.
Add a requirement that the board list shows updated_at for each task.
Do not choose tech stack here.
```

```text
/speckit-plan
Update specs/002-view-task-board plan/data-model/contracts for board updated_at.
```

```text
/speckit-tasks
Refresh specs/002-view-task-board/tasks.md. Keep completed tasks checked; add open work for updated_at UI.
```

---

## Suggested team walkthrough

1. Open `specs/BACKLOG.md` (overview).
2. Open `specs/backlog/` — one file per story.
3. Open a **done** folder (e.g. `003-create-task/`) — full Spec Kit set.
4. Open `006-edit-task-ui/` — show in-progress artifacts + open tasks.
5. Run the app — edit form still blocked.
6. Run `/speckit-implement` on BL-06, then `/speckit-converge`.
7. Optionally start BL-07 from its backlog story MD.

**Teaching rule:** change intent via backlog + Spec Kit commands before “just code.”

Facilitator guide: `../speckit-workshop-guide.md`  
Docs: https://github.github.com/spec-kit/quickstart
