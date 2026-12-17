# Spec Kit Development Guide

## 1. Overview

This repository follows a specification-driven development approach using GitHub Spec Kit.

The goal is to ensure that development starts with clearly defined requirements and that implementation remains aligned with approved specifications.

The core lifecycle is:

    Specify → Plan → Tasks → Implement → Converge

Additional quality gates can be introduced when needed:

    Clarify → Checklist → Analyze

The constitution defines project-wide principles and constraints.

## 2. Repository layout (read this first)

The application is **not** inside `.specify/`.

```text
repo root
├── app/                 # application code
├── tests/               # tests
├── data/                # local SQLite (gitignored)
├── .venv/               # virtualenv (gitignored)
├── specs/               # backlog + feature Spec Kit artifacts
│   ├── BACKLOG.md
│   ├── backlog/         # one story MD each
│   └── 00N-feature/     # spec.md, plan.md, tasks.md, …
└── .specify/            # Spec Kit tooling only (templates, scripts, constitution)
```

For command details in this repo, also see `specs/SPECKIT-GUIDE.md`.

## 3. Repository Documentation Model

### specs/BACKLOG.md

Provides a consolidated view of all planned, in-progress, and completed features.

It should contain:

- Backlog ID.
- Feature name.
- Short description.
- Priority.
- Current status.
- Reference to the individual story.

### specs/backlog/

Contains one Markdown file per backlog item.

Example:

    specs/backlog/
        BL-01-user-authentication.md
        BL-02-document-management.md
        BL-03-reporting-dashboard.md

Each story should capture:

- Business problem.
- Objective.
- Expected capabilities.
- Scope.
- Dependencies.
- Acceptance criteria.
- Priority.
- Status.

### .specify/memory/constitution.md

Contains the engineering principles that apply across the repository.

Examples:

- Architecture standards.
- Security requirements.
- Coding standards.
- Testing principles.
- Technology constraints.
- Documentation expectations.

Keep this document focused on enduring project-wide principles.
This file is Spec Kit project metadata — not application source.

### Feature directories (`specs/00N-.../`)

Each feature has its own numbered directory under `specs/` (sibling of `app/`, not under `.specify/`).

Example:

    specs/
        001-user-authentication/
            spec.md
            plan.md
            tasks.md
            ...

The directory should contain the complete specification and implementation documentation for that feature.

## 4. Spec Kit Commands

Use the native commands installed for the configured coding agent.

| Command | Purpose |
|---|---|
| `/speckit-constitution` | Create or update project principles |
| `/speckit-specify` | Define or revise feature requirements |
| `/speckit-clarify` | Resolve ambiguity in requirements |
| `/speckit-plan` | Define the technical implementation approach |
| `/speckit-checklist` | Generate requirement quality and validation checklists |
| `/speckit-tasks` | Generate actionable implementation tasks |
| `/speckit-analyze` | Analyze consistency across specification artifacts |
| `/speckit-implement` | Execute implementation tasks |
| `/speckit-converge` | Identify gaps between implementation and approved artifacts |

The exact command syntax depends on the installed agent integration. In this repository, use the Cursor command syntax supported by the local installation.

## 5. Standard Feature Workflow

### Step 1: Specify

Create the feature specification.

The specification should define:

- What problem is being solved.
- Who the users are.
- What capabilities are required.
- Expected behavior.
- Business rules.
- Acceptance criteria.
- Scope and exclusions.

Do not prematurely define implementation details.

### Step 2: Clarify

Resolve ambiguity before technical planning.

Clarify:

- Missing requirements.
- Conflicting requirements.
- Unclear acceptance criteria.
- Unspecified error behavior.
- Unclear data ownership or permissions.
- Important edge cases.

Record meaningful decisions in the specification.

### Step 3: Plan

Define how the approved requirements will be implemented.

The plan may include:

- Architecture.
- Components and services.
- Technology choices.
- Data models.
- API contracts.
- Integration patterns.
- Security considerations.
- Deployment approach.
- Testing strategy.

### Step 4: Checklist

Generate quality checklists where useful.

Use checklists to identify missing requirements, incomplete security considerations, edge cases, and other quality concerns.

### Step 5: Tasks

Translate the plan into small, actionable tasks.

Tasks should:

- Have stable identifiers.
- Be independently understandable.
- Identify dependencies.
- Include testing activities.
- Be traceable to requirements or design decisions.

Preserve existing task identifiers when modifying an existing feature.

### Step 6: Analyze

Check consistency between the specification, plan, and tasks.

Resolve contradictions before implementation.

### Step 7: Implement

Implement the approved tasks.

The coding agent should inspect the existing codebase and follow the established architecture and conventions.

Do not silently introduce functional scope or technical decisions that conflict with approved artifacts.

### Step 8: Converge

Compare the implementation against the specification, plan, and tasks.

Review any gaps discovered.

Convergence may append missing tasks to the task list. It does not automatically implement those tasks or rewrite the specification.

Complete the additional work and run convergence again.

## 6. Active Feature Selection

Before executing feature-specific commands, inspect:

- `.specify/feature.json`
- `SPECIFY_FEATURE_DIRECTORY`, if configured.

Spec Kit may use the active feature metadata to identify the feature directory.

Do not assume the current Git branch determines the active feature.

Confirm the feature directory before changing feature artifacts.

## 7. When to Update Which Artifact

| Situation | Update |
|---|---|
| New business capability | `spec.md` |
| Changed user workflow | `spec.md` |
| Changed acceptance criteria | `spec.md` |
| Changed API architecture | `plan.md` and relevant contracts |
| Changed database design | `plan.md` and data model |
| Changed implementation sequence | `tasks.md` |
| Newly discovered implementation work | `tasks.md` |
| Project-wide engineering principle | `constitution.md` |
| Backlog status change | `BACKLOG.md` and story file |
| Implementation defect | Source code and tests, plus tasks if additional work is required |

## 8. Keeping Documentation Updated During Development

Documentation should not be treated as a one-time activity before coding.

Update artifacts when meaningful decisions change.

Examples:

### Example A: New business requirement

The original feature supports uploading PDF documents.

A new requirement introduces image uploads.

Update:

1. `spec.md` to define supported image behavior.
2. `plan.md` if the document processing architecture changes.
3. `tasks.md` to include the additional implementation and testing.
4. Analyze and implement the change.
5. Run convergence.

### Example B: Technical architecture change

The approved design uses a relational database, but the implementation requires a different storage architecture.

Update:

1. `plan.md`.
2. Relevant data model and technical documentation.
3. `tasks.md`.
4. Analyze and implement.
5. Run convergence.

Do not change the functional specification unless user-visible behavior or requirements also change.

### Example C: Implementation defect

The approved requirement says that users must be able to access only their own documents.

The implementation currently allows access to other users' documents.

Do not change the specification to match the defect.

Fix the implementation, add appropriate tests, and run convergence.

## 9. Convergence Strategy

Convergence is an important quality gate.

Use this loop:

    Implement
       ↓
    Converge
       ↓
    Review identified gaps
       ↓
    Append or refine tasks
       ↓
    Implement remaining tasks
       ↓
    Converge again
       ↓
    No material gaps remain

Do not treat convergence as a substitute for testing.

Do not delete or renumber tasks simply to make the task list appear complete.

## 10. Backlog Synchronization

Every feature should have a unique backlog ID.

Example:

    BL-06: Document Processing
    BL-07: Reporting Dashboard

Maintain both the overview and the individual story.

When a feature moves from planned to in progress, update both locations.

When a feature is complete, update both locations only after implementation, testing, and convergence have been reviewed.

## 11. Practical Working Rules

- Work on one feature at a time unless explicitly instructed otherwise.
- Run one Spec Kit command per Agent turn.
- Review generated artifacts before moving forward.
- Do not regenerate artifacts unnecessarily.
- Preserve feature numbering and backlog IDs.
- Preserve task IDs.
- Keep specifications focused on requirements.
- Keep plans focused on technical design.
- Keep tasks focused on actionable work.
- Keep tests aligned with acceptance criteria.
- Keep the backlog synchronized.
- Document unresolved assumptions.

## 12. Official References

- Spec Kit Quickstart: https://github.github.com/spec-kit/quickstart
- Spec Kit Agentic SDD Reference: https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md
- Spec Kit Converge Command: https://github.com/github/spec-kit/blob/main/templates/commands/converge.md
- Cursor Agent Skills: https://cursor.com/docs/skills
