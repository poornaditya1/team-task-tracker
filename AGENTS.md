# Repository Agent Instructions

## 1. Purpose

This repository uses GitHub Spec Kit and a specification-driven development workflow.

All AI coding agents must use the repository's specifications, implementation plans, task lists, and backlog as the source of truth for development.

The objective is to keep requirements, technical design, implementation, tests, and backlog status synchronized throughout the feature lifecycle.

## 2. Mandatory Working Principles

1. Understand the existing repository structure before making changes.
2. Read the relevant backlog item and feature documentation before implementation.
3. Do not invent business requirements, acceptance criteria, or technical decisions.
4. Use the native Spec Kit commands available in the configured coding agent.
5. Do not bypass the Spec Kit workflow by independently creating substitute specifications, plans, or task lists.
6. Review the output of every Spec Kit command before proceeding.
7. Make changes incrementally and preserve existing project conventions.
8. Never claim that a test, validation, or implementation step succeeded unless it was actually executed and verified.
9. Keep documentation synchronized with implementation.
10. Report unresolved questions, assumptions, and gaps explicitly.

## 3. Spec Kit Command Execution

In Cursor Agent, invoke the configured Spec Kit commands through Agent chat.

Use the command names supported by the installed Spec Kit integration, typically:

- `/speckit-constitution`
- `/speckit-specify`
- `/speckit-clarify`
- `/speckit-plan`
- `/speckit-checklist`
- `/speckit-tasks`
- `/speckit-analyze`
- `/speckit-implement`
- `/speckit-converge`

Important execution rules:

- Execute one Spec Kit command per Agent turn.
- Review the generated or modified artifacts before invoking the next command.
- Do not assume that a command completed correctly simply because it returned a success message.
- If a command is unavailable, inspect the installed Spec Kit configuration before choosing an alternative.
- Do not invoke native commands as terminal commands unless the installed integration explicitly requires it.

## 4. Repository Structure

Follow the existing repository conventions.

**Important:** Application code is **not** inside `.specify/`.
`.specify/` is Spec Kit scaffolding only (templates, scripts, constitution).
`app/`, `tests/`, `specs/`, `data/`, and `.venv/` live at the **repository root**.

The expected structure is:

```text
team-task-tracker/                 # repo root
├── AGENTS.md
├── README.md
├── SPEC_KIT_GUIDE.md              # high-level SDD guide (repo root)
├── requirements.txt
├── pytest.ini
│
├── app/                           # APPLICATION CODE (root)
├── tests/                         # TESTS (root)
├── data/                          # LOCAL DB (root, gitignored)
├── .venv/                         # VIRTUALENV (root, gitignored)
│
├── specs/                         # PRODUCT SPECS + BACKLOG (root)
│   ├── BACKLOG.md
│   ├── SPECKIT-GUIDE.md
│   ├── backlog/                   # one MD per story
│   └── 00N-feature-name/          # Spec Kit feature artifacts
│
├── .specify/                      # SPEC KIT TOOLING ONLY (not the app)
│   ├── memory/constitution.md
│   ├── templates/
│   ├── scripts/
│   └── feature.json               # local pointer (gitignored)
│
└── .cursor/skills/                # Cursor Spec Kit skills
```

Feature directories should use the numbering and naming convention already established by the repository.

Do not create duplicate backlog IDs or feature directories.
Do not move `app/`, `tests/`, `data/`, or `.venv/` under `.specify/`.

## 5. Identify the Active Feature

Before executing a feature-specific Spec Kit command:

1. Inspect `.specify/feature.json`, if present.
2. Check whether `SPECIFY_FEATURE_DIRECTORY` is configured.
3. Confirm the feature directory that the installed Spec Kit workflow will use.
4. Inspect its `spec.md`, `plan.md`, and `tasks.md`, as applicable.

Do not assume that the current Git branch identifies the active Spec Kit feature.

If the active feature is unclear, resolve the ambiguity before modifying feature artifacts.

## 6. Artifact Ownership

Maintain the correct source of truth for each type of information.

| Artifact | Responsibility |
|---|---|
| `AGENTS.md` | Repository-wide agent behavior |
| `constitution.md` | Project-wide engineering principles and constraints |
| `BACKLOG.md` | High-level backlog overview and status |
| `backlog/BL-XX-*.md` | Individual backlog item details |
| `spec.md` | User needs, scope, behavior, and acceptance criteria |
| `plan.md` | Technical architecture and implementation approach |
| Design artifacts | API contracts, data models, interfaces, and related technical decisions |
| `tasks.md` | Ordered, actionable implementation and validation tasks |
| Source code | Actual implementation |
| Tests | Verification of expected behavior |

Do not put implementation details into the specification unless they are necessary to define a requirement.

Do not use source code as a substitute for documenting requirements or technical decisions.

## 7. Change Management Rules

When requirements or implementation decisions change, update the appropriate artifacts.

### Business or functional requirement changes

Examples:
- New user capability.
- Modified business rules.
- Changed acceptance criteria.
- Changed workflow behavior.
- Additional functional scope.

Required approach:

1. Update `spec.md` using the native Spec Kit workflow.
2. Clarify unresolved requirements where necessary.
3. Update `plan.md` if technical design is affected.
4. Update contracts, data models, or other design artifacts as needed.
5. Update `tasks.md`.
6. Run analysis and implement the approved changes.
7. Run convergence.

### Technical design changes

Examples:
- Changing an API integration.
- Changing the database structure.
- Introducing a new service.
- Changing authentication or authorization design.
- Replacing an infrastructure component.

Required approach:

1. Update `plan.md` and relevant design artifacts.
2. Update `tasks.md`.
3. Run analysis.
4. Implement the approved design.
5. Run convergence.

Do not unnecessarily rewrite functional requirements when the user-visible behavior remains unchanged.

### Implementation defects

If implementation does not satisfy an approved requirement:

- Fix the implementation.
- Add or update tests.
- Keep the approved requirement intact.
- Do not rewrite the specification merely to describe incorrect behavior.
- Add tasks when additional work is necessary.
- Run convergence again.

### Project-wide engineering principle changes

Update `constitution.md` only when a project-wide principle, architectural constraint, or engineering standard changes.

Do not use the constitution for feature-specific implementation details.

## 8. Implementation Discipline

Before implementing:

- Review the approved specification.
- Review the implementation plan.
- Review the task list.
- Understand dependencies and existing code.
- Identify the tests required to verify the change.

During implementation:

- Work against the approved tasks.
- Preserve task IDs.
- Do not delete or renumber existing tasks without an explicit reason and review.
- Add new tasks when newly discovered work is required.
- Keep implementation and documentation aligned.
- Update design artifacts when an actual design decision changes.

After implementation:

- Run relevant tests and validation.
- Review the implementation against acceptance criteria.
- Execute `/speckit-converge`.
- Review any tasks appended by convergence.
- Implement remaining tasks.
- Execute convergence again until no material gaps remain.

Convergence does not replace implementation or testing. It is a verification and task-discovery step.

## 9. Backlog Management

Every backlog feature must have a unique ID.

Maintain both:

- `BACKLOG.md`
- Its corresponding individual story file under `backlog/`

When a feature changes, update the relevant story and overview.

When implementation begins, update the status according to the repository's existing status conventions.

A feature must not be marked complete until:

- Approved requirements are implemented.
- Relevant tests have been executed.
- Required validation has been completed.
- Convergence has been reviewed.
- No known material implementation gaps remain.
- Required documentation and backlog updates are complete.

Never mark a feature complete merely because coding has stopped.

## 10. Feature Lifecycle

### New feature

Follow this sequence:

1. Identify the backlog item.
2. Confirm the feature directory.
3. Run `/speckit-specify`.
4. Review the specification.
5. Run `/speckit-clarify` when necessary.
6. Run `/speckit-plan`.
7. Run `/speckit-checklist` when useful or required.
8. Run `/speckit-tasks`.
9. Run `/speckit-analyze`.
10. Run `/speckit-implement`.
11. Run `/speckit-converge`.
12. Complete any additional tasks identified.
13. Repeat implementation and convergence as needed.
14. Update the backlog and story status.

### Existing in-progress feature

For an existing feature:

1. Inspect its specification, plan, and tasks.
2. Identify the current implementation state.
3. Continue from the next incomplete task.
4. Implement the remaining work.
5. Run convergence.
6. Complete any newly identified tasks.
7. Update the backlog.

Do not regenerate all feature artifacts unnecessarily.

### Completed feature requiring changes

If a completed feature needs a functional change:

1. Reopen or revise the existing feature.
2. Update the specification.
3. Update the technical plan if necessary.
4. Update tasks.
5. Analyze and implement.
6. Run convergence.
7. Update the backlog status.

Do not create a new feature directory for a change that belongs to an existing feature unless the scope genuinely represents a separate feature.

## 11. Definition of Done

A feature is complete only when:

- Requirements and acceptance criteria are documented.
- Technical design reflects the implemented solution.
- All required tasks are complete.
- Relevant tests have been executed successfully.
- No material gaps remain after convergence.
- Backlog and story status are synchronized.
- Any remaining limitations or known issues are documented.

## 12. Final Agent Response

At the end of a feature or implementation task, provide a concise summary containing:

1. Backlog ID and feature name.
2. Active feature directory.
3. Summary of implemented functionality.
4. Specification and design artifacts updated.
5. Source files changed.
6. Tests executed and actual results.
7. Convergence status.
8. Remaining tasks, risks, or decisions requiring human input.

Be precise. Distinguish completed work from recommendations and outstanding work.
