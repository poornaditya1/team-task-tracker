# Team Task Tracker — Spec Kit Workshop Repo

Prepared local repository for facilitating the Spec Kit workshop described in
`../speckit-workshop-guide.md`.

This project is intentionally **mid-implementation**:

- Spec Kit scaffolding + Cursor skills are installed
- Constitution, spec, plan, tasks, and contracts exist
- List / create / seed / API filter paths work
- Edit UI, filter UX polish, and a few checklist/test items remain open

Use it to demonstrate Spec-Driven Development without building everything live.

---

## 1. Prerequisites (one-time on the machine)

```bash
python3 --version   # 3.11+
git --version
uv --version
```

Install tools if needed:

```bash
# uv: https://docs.astral.sh/uv/
uv tool install specify-cli
specify version
specify check
```

This repo was initialized with:

```bash
specify init team-task-tracker --integration cursor-agent --non-interactive --ignore-agent-tools
```

Do **not** run `specify init` again inside this folder.

---

## 2. Open the project in Cursor

```bash
cd /Users/poornadityamishra/Documents/Work/speckit-workshop/team-task-tracker
```

Open this directory as the Cursor workspace root so Spec Kit skills under
`.cursor/skills/` are available as `/speckit-...` commands.

Confirm:

```bash
specify version
specify check
ls .cursor/skills
ls specs/001-team-task-tracker
```

---

## 3. Install app dependencies and run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the app:

```bash
uvicorn app.main:app --reload --port 8000
```

- UI: http://127.0.0.1:8000/
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/api/health

Run tests (separate terminal, venv activated):

```bash
pytest -q
```

---

## 4. Spec Kit commands — what to run and when

Commands are invoked **in Cursor Agent chat**, not in the terminal.
Spelling for Cursor: `/speckit-...`

| When | Command | Why / what to inspect |
|---|---|---|
| Project start (already done here) | `/speckit-constitution` | Creates `.specify/memory/constitution.md` |
| After constitution | `/speckit-specify` | Creates `specs/.../spec.md` (what/why only) |
| After specify, before plan | `/speckit-clarify` | Resolve ambiguity; updates `spec.md` |
| After clarifications | `/speckit-plan` | Creates `plan.md`, `data-model.md`, `contracts/`, `quickstart.md` |
| After plan (quality gate) | `/speckit-checklist` | Requirements-quality checklist under `checklists/` |
| After plan/checklist | `/speckit-tasks` | Creates dependency-ordered `tasks.md` |
| After tasks, before coding | `/speckit-analyze` | Read-only consistency report |
| After analysis looks good | `/speckit-implement` | Executes unchecked tasks; updates code + checkboxes |
| After an implement pass | `/speckit-converge` | Compares code vs artifacts; may append tasks |
| If converge adds work | `/speckit-implement` again, then `/speckit-converge` | Repeat until converged |

### Suggested live demo order with this prepared repo

1. **Show artifacts already present** (constitution → spec → plan → tasks).
2. Open `tasks.md` and point out checked vs unchecked items.
3. Run the app and demonstrate working create/list/seed behavior.
4. Continue remaining work with:

```text
/speckit-implement
Continue only the unchecked tasks in specs/001-team-task-tracker/tasks.md.
Start with T025–T027 (edit UI) and T031–T032 (filter UX). Follow the constitution,
spec, and plan. Do not expand scope. Run pytest and report results.
```

5. Then:

```text
/speckit-converge
Compare the implementation against spec.md, plan.md, and tasks.md.
If gaps remain, append concrete tasks to tasks.md and summarize evidence.
```

### Full workflow prompts (for a clean/from-scratch branch)

If you reset to a clean Spec Kit scaffold for a longer session, use the prompts
from `../speckit-workshop-guide.md` sections 6.1–6.10 in order. Do **one**
command per turn; inspect files before moving on.

---

## 5. What is already complete vs still open

### Complete (demo these)

- Constitution principles
- Clarified feature specification
- Technical plan, data model, API contract, quickstart
- Sample analysis report
- Working FastAPI app with SQLite seed data
- `GET/POST /api/tasks`, `GET/PUT /api/tasks/{id}`, `GET /api/members`, health
- Board UI list + create form
- Automated tests for health, seed-once, create/validation, get/update, filters

### Intentionally open (use for implement/converge)

See unchecked boxes in `specs/001-team-task-tracker/tasks.md`, especially:

- T021 — richer create-form error UX
- T025–T027 — editable task detail page wiring
- T031–T032 — filter control polish / empty-state distinction
- T037–T040 — polish, final validation, converge

Checklist also has a few unchecked reviewer items on purpose.

---

## 6. Repository map

```text
team-task-tracker/
├── .cursor/skills/          # Cursor Spec Kit skills (/speckit-*)
├── .specify/                # Spec Kit memory, templates, scripts
├── specs/001-team-task-tracker/
│   ├── spec.md
│   ├── plan.md
│   ├── tasks.md             # mixed [x]/[ ] for workshop
│   ├── research.md
│   ├── data-model.md
│   ├── quickstart.md
│   ├── analysis.md
│   ├── contracts/
│   └── checklists/
├── app/                     # FastAPI + Jinja UI
├── tests/
├── requirements.txt
└── README.md
```

---

## 7. Facilitator tips

- Keep a clean initialized copy/branch if you want to demo `specify init` live.
- Keep this prepared repo for the implementation/fallback segment.
- Never claim prepared code was generated live.
- Review every generated artifact; Spec Kit structures work, humans decide.
- Official docs: https://github.github.com/spec-kit/quickstart
