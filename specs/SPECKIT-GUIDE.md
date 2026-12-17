# Spec Kit command guide

How to use Spec Kit commands in this repo (Cursor Agent chat).

> Commands are **not** terminal commands. Type them in Cursor Agent chat as
> `/speckit-...`. Run **one command per turn**, review the files it touched, then
> continue.

Related files in this project:

| File | Purpose |
|---|---|
| [`BACKLOG.md`](./BACKLOG.md) | Overview of all backlog items |
| [`backlog/`](./backlog/) | One story MD per backlog item |
| `00N-feature-name/` | Spec Kit feature folders (spec, plan, tasks, …) |
| [`.specify/memory/constitution.md`](../.specify/memory/constitution.md) | Project-wide principles |
| [`../app/`](../app/) | Application code at **repo root** (not under `.specify/`) |
| `../data/`, `../.venv/` | Local DB + venv at **repo root** (gitignored) |

---

## Workflow at a glance

```text
/speckit-constitution     Project rules (once, then rarely)
        │
        v
/speckit-specify          What to build & why  →  spec.md
        │
        v
/speckit-clarify          Resolve ambiguity    →  updated spec.md
        │
        v
/speckit-plan             How to build it      →  plan.md + design artifacts
        │
        v
/speckit-checklist        Requirements quality →  checklists/
        │
        v
/speckit-tasks            Work breakdown       →  tasks.md
        │
        v
/speckit-analyze          Consistency check    →  report (usually read-only)
        │
        v
/speckit-implement        Build the code       →  app/ + task checkboxes
        │
        v
/speckit-converge         Compare result       →  report; may append tasks
        │
        +---- gaps remain? → implement again → converge again
        v
    Done (update BACKLOG.md + backlog story status)
```

**Core path (always):** specify → plan → tasks → implement → converge  

**Quality gates (recommended):** clarify · checklist · analyze  

---

## When to use what (decision table)

| Situation | Use |
|---|---|
| New project / engineering rules change | `/speckit-constitution` |
| Start a backlog story or rewrite *what* to build | `/speckit-specify` |
| Spec is unclear (edge cases, validation, UX) | `/speckit-clarify` |
| Ready to choose stack / architecture / APIs | `/speckit-plan` |
| Want a reviewer checklist before coding | `/speckit-checklist` |
| Need actionable implementation steps | `/speckit-tasks` |
| Spec / plan / tasks look inconsistent | `/speckit-analyze` |
| Tasks exist; time to write code | `/speckit-implement` |
| Code may not match the artifacts yet | `/speckit-converge` |
| Converge added tasks | `/speckit-implement` again, then `/speckit-converge` |

---

## Command reference

### `/speckit-constitution`

| | |
|---|---|
| **What it does** | Creates or updates project-wide engineering principles and guardrails. |
| **Writes** | `.specify/memory/constitution.md` |
| **When to use** | Once at project start; again when principles change. |
| **When not to** | Do not put feature requirements or tech stack details for one story here. |
| **Notes** | Constitution is **project-wide**. Feature specs live under `specs/00N-.../`. |

---

### `/speckit-specify`

| | |
|---|---|
| **What it does** | Turns a backlog idea / natural-language request into a structured feature specification. |
| **Writes** | `specs/00N-.../spec.md` (may create the feature folder); sometimes a requirements checklist |
| **When to use** | Starting an open backlog item, or updating *what/why* for an existing feature. |
| **When not to** | Do not prescribe frameworks, databases, or file layouts here — that belongs in `/speckit-plan`. |
| **Focus** | User stories, requirements, acceptance criteria, out-of-scope. |
| **This repo tip** | Point at a story file, e.g. `specs/backlog/BL-07-filter-board-ui.md`. |

---

### `/speckit-clarify`

| | |
|---|---|
| **What it does** | Asks targeted questions about ambiguous requirements, then updates the spec with your answers. |
| **Writes** | Updated `spec.md` (and related checklist if present) |
| **When to use** | After specify, before plan — especially for validation, lifecycle, empty states, first-run behavior. |
| **When not to** | Skip only if the spec is already unambiguous and reviewed. |
| **Notes** | You (human) decide; the agent should not invent business rules silently. |

---

### `/speckit-plan`

| | |
|---|---|
| **What it does** | Turns approved requirements into a technical design. |
| **Writes** | `plan.md`, and typically `research.md`, `data-model.md`, `quickstart.md`, `contracts/` |
| **When to use** | After specify (and ideally clarify). This is where you state FastAPI, SQLite, Jinja, etc. |
| **When not to** | Do not plan before the *what* is clear — you will encode wrong assumptions. |
| **Focus** | Architecture, stack, data model, API contracts, test approach, local run. |

---

### `/speckit-checklist`

| | |
|---|---|
| **What it does** | Creates a **requirements-quality** checklist for reviewers. |
| **Writes** | `checklists/*.md` under the feature folder |
| **When to use** | After plan (or after a solid spec) when you want a quality gate before coding. |
| **When not to** | Do not treat checked boxes as “feature implemented.” They mean “requirement reviewed.” |
| **Notes** | Optional but valuable in demos and production SDD. |

---

### `/speckit-tasks`

| | |
|---|---|
| **What it does** | Breaks the plan into small, dependency-ordered implementation tasks. |
| **Writes** | `tasks.md` |
| **When to use** | After plan (and checklist if you use one), before implement. |
| **When not to** | Do not jump to implement from a vague one-line prompt. |
| **Focus** | Ordered work, file scope, user-story mapping, parallelizable `[P]` tasks where useful. |

---

### `/speckit-analyze`

| | |
|---|---|
| **What it does** | Read-only consistency review of spec + plan + tasks (and related design files). |
| **Writes** | Usually a report only — it should **not** silently rewrite source artifacts |
| **When to use** | After tasks, before implement. Also after you change an artifact mid-stream. |
| **When not to** | Do not expect it to “fix” the project for you. |
| **How to fix findings** | Requirement issue → `spec.md` · design issue → `plan.md` / contracts · missing work → `tasks.md` |

---

### `/speckit-implement`

| | |
|---|---|
| **What it does** | Executes open tasks in order: writes/changes code and tests; marks task checkboxes. |
| **Writes** | Application code under `app/`, tests, updates `tasks.md` checkboxes |
| **When to use** | When tasks are reviewed and (ideally) analyze is clean enough to proceed. |
| **When not to** | Do not use as a substitute for specify/plan when requirements are still fuzzy. |
| **This repo tip** | For the live demo, run it on `specs/006-edit-task-ui/tasks.md` (in progress). |

---

### `/speckit-converge`

| | |
|---|---|
| **What it does** | Compares the codebase to the approved spec, plan, and tasks; reports gaps; may append tasks. |
| **Writes** | Convergence report; may append items to `tasks.md` |
| **When to use** | After an implement pass. Repeat until converged (or you accept documented gaps). |
| **When not to** | Do not treat “tests passed” alone as “matches the spec.” |
| **Loop** | implement → converge → (if gaps) implement → converge |

---

## Artifact cheat sheet

| Artifact | Answers | Owned / updated by |
|---|---|---|
| Constitution | What principles guide this project? | `/speckit-constitution` |
| Backlog story MD | What is the raw ask / status? | Humans (+ link after Spec Kit work) |
| `spec.md` | What are we building and why? | `/speckit-specify`, `/speckit-clarify` |
| `plan.md` + design files | How will we build it? | `/speckit-plan` |
| `checklists/` | Are requirements clear enough? | `/speckit-checklist` |
| `tasks.md` | What work, in what order? | `/speckit-tasks`, `/speckit-implement`, `/speckit-converge` |
| Source + tests | What was actually built? | `/speckit-implement` |

---

## Recommended order for this workshop repo

### Continue the in-progress item (BL-06)

1. Open [`006-edit-task-ui/tasks.md`](./006-edit-task-ui/tasks.md) — show open checkboxes.
2. `/speckit-implement`
3. `/speckit-converge`
4. Update [`BACKLOG.md`](./BACKLOG.md) + [`backlog/BL-06-edit-task-ui.md`](./backlog/BL-06-edit-task-ui.md) → `done`

### Start a brand-new open item (e.g. BL-07)

1. Open [`backlog/BL-07-filter-board-ui.md`](./backlog/BL-07-filter-board-ui.md)
2. `/speckit-specify` → `/speckit-clarify` → `/speckit-plan`
3. `/speckit-checklist` → `/speckit-tasks` → `/speckit-analyze`
4. `/speckit-implement` → `/speckit-converge`
5. Sync status in `BACKLOG.md` + the story file

### Change an already-done feature

1. `/speckit-specify` (update that feature’s `spec.md`)
2. `/speckit-plan` and/or `/speckit-tasks` as needed
3. `/speckit-analyze` if the change is non-trivial
4. `/speckit-implement` → `/speckit-converge`

---

## Common mistakes

| Mistake | Better approach |
|---|---|
| Putting tech stack in `/speckit-specify` | Keep specify business-focused; put stack in `/speckit-plan` |
| Asking the agent to “just build it” | Use tasks + `/speckit-implement` |
| Skipping clarify when behavior is fuzzy | `/speckit-clarify` before plan |
| Treating checklist boxes as “feature done” | Checklist = requirements quality only |
| Expecting analyze to auto-fix files | Fix the owning artifact, then continue |
| Stopping after first implement | Always `/speckit-converge` |
| Forgetting the backlog overview | Update `BACKLOG.md` + `backlog/BL-0N-….md` when status changes |

---

## Official references

- Quickstart: https://github.github.com/spec-kit/quickstart
- Command cheat sheet: https://github.github.com/spec-kit/cheat-sheet.html
- Agentic SDD reference: https://github.github.com/spec-kit/reference/agentic-sdd
- Workshop facilitator guide: [`../speckit-workshop-guide.md`](../speckit-workshop-guide.md) (sibling folder)
